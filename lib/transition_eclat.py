"""Transition « éclat de lumière » (validée le 13/12, test 3 inspiré de GPT-6.3 Astra).

Un éclat de lumière chaude traverse le sujet en diagonale ; derrière lui, la nouvelle matière (ou la nouvelle image)
a remplacé l'ancienne. Pendant ce temps, les formes glissent de l'une à l'autre (flux optique), si bien qu'un sujet
qui change un peu de proportions ne « saute » pas. Puis quelques étincelles se posent sur le résultat.

Elle sert partout où quelque chose change de nature : un personnage qui passe d'une matière à une autre, un objet
banal qui devient précieux, un graphique « avant » qui devient « après », deux plans de décor au même cadrage.

Entrées : deux couches de même taille, déjà calées l'une sur l'autre (même cadrage, même position du sujet).
  - soit des images opaques BGR (uint8 ou float 0-1) : décors, cartes, captures ;
  - soit des couches BGRA float 0-1 prémultipliées (sujet détouré) : l'éclat ne brille alors que sur le sujet.

Usage :
    from transition_eclat import Eclat, etincelles
    tr = Eclat(avant, apres)                 # calcule le flux optique une fois (morph=False pour s'en passer)
    for i in range(n):                       # u va de 0 à 1 sur la durée voulue (1,2 s donne un bon rythme)
        couche = tr.image(i/(n-1))           # même format que l'entrée, éclat compris
    etincelles(ctx_cairo, t, [(x, y, t0), ...])   # facultatif, après la transition (une étincelle dure 0,55 s)

Réglages par défaut, ceux du test validé : bande de 55 px, front fondu sur 90 px, intensité 0,6, diagonale du haut
gauche vers le bas droit, lumière blanc chaud. Pour une matière mate (pâte, bois), garder 0,6 ; ne pas dépasser 0,8 :
au-delà, les gants blancs et les chaussures sombres « brûlent » (constaté sur le test).
"""
import math, cv2, numpy as np


def lisse(x):
    x = min(max(x, 0.), 1.)
    return x*x*(3-2*x)


def _float(im):
    im = im.astype(np.float32)
    return im/255 if im.max() > 1.5 else im


class Eclat:
    def __init__(self, avant, apres, morph=True, angle=56, largeur=55, douceur=90, intensite=.6,
                 couleur=(.75, .92, 1.0), centre=None, preset_flux=cv2.DISOPTICAL_FLOW_PRESET_MEDIUM):
        """angle : direction de la traversée en degrés (0 = de gauche à droite, 90 = de haut en bas).
        couleur : BGR 0-1 de la lumière (blanc chaud par défaut). centre : point par où passe l'éclat à mi-course."""
        self.a, self.b = _float(avant), _float(apres)
        assert self.a.shape == self.b.shape, 'les deux couches doivent avoir la même taille'
        self.h, self.w = self.a.shape[:2]
        self.alpha = self.a.shape[2] == 4
        self.largeur, self.douceur, self.intensite = largeur, douceur, intensite
        self.couleur = np.float32(couleur)
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
        self.yy, self.xx = yy, xx
        # zone traversée : tout le cadre pour des images opaques, la boîte du sujet pour des couches détourées
        x0, y0, bw, bh = 0, 0, self.w, self.h
        if self.alpha:
            ys, xs = np.nonzero(np.maximum(self.a[..., 3], self.b[..., 3]) > .05)
            x0, y0, bw, bh = xs.min(), ys.min(), xs.max()-xs.min(), ys.max()-ys.min()
        cx, cy = centre if centre else (x0+bw/2, y0+bh/2)
        th = math.radians(angle)
        self.axe = (xx-cx)*math.cos(th) + (yy-cy)*math.sin(th)       # coordonnée le long de la traversée
        self.course = (abs(bw*math.cos(th)) + abs(bh*math.sin(th)))/2 + douceur + largeur
        self.fab = self.fba = None
        if morph:
            self.fab, self.fba = self._flux(self.a, self.b), self._flux(self.b, self.a)
        self.preset = preset_flux

    def _gris(self, c):
        rgb = c[..., :3] + (.5*(1-c[..., 3:]) if self.alpha else 0)
        return cv2.cvtColor(np.clip(rgb*255, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)

    def _flux(self, x, y):
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        w2, h2 = self.w//2, self.h//2                               # demi-résolution : lisse et rapide
        f = dis.calc(cv2.resize(self._gris(x), (w2, h2)), cv2.resize(self._gris(y), (w2, h2)), None)
        f = cv2.GaussianBlur(f, (0, 0), 6)
        return cv2.resize(f, (self.w, self.h))*2

    def _deforme(self, c, f, k):
        return cv2.remap(c, self.xx - k*f[..., 0], self.yy - k*f[..., 1], cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT if self.alpha else cv2.BORDER_REFLECT)

    def image(self, u):
        """u de 0 (avant) à 1 (après). Renvoie la couche composée, au format de l'entrée, en float 0-1."""
        u = min(max(u, 0.), 1.)
        if u <= 0: return self.a.copy()
        if u >= 1: return self.b.copy()
        ug = lisse(u)
        if self.fab is not None:
            A, B = self._deforme(self.a, self.fab, ug), self._deforme(self.b, self.fba, 1-ug)
        else:
            A, B = self.a, self.b
        pos = -self.course + 2*self.course*ug
        m = np.clip((pos-self.axe)/self.douceur, 0, 1)[..., None]    # derrière le front : la nouvelle couche
        c = A*(1-m) + B*m
        bande = (np.exp(-((self.axe-pos)/self.largeur)**2)*self.intensite)[..., None]
        # reflet plus franc sur les matières claires, discret sur les sombres (chapeau, chaussures restent sombres)
        al = c[..., 3:] if self.alpha else 1.
        lum = (c[..., :3].mean(axis=2, keepdims=True)/np.maximum(al, 1e-3)) if self.alpha else c.mean(axis=2, keepdims=True)
        reflet = bande*np.minimum(.35 + np.clip(lum, 0, 1), 1.2)*self.couleur
        c[..., :3] += reflet*al                                      # en mode détouré, la lumière ne touche que le sujet
        return np.clip(c, 0, 1)


def etincelles(ctx, t, points, taille=46, duree=.55):
    """Petites étoiles de lumière à quatre branches (cairo). points : liste de (x, y, instant de départ)."""
    import cairocffi as cairo
    for x, y, t0 in points:
        u = (t-t0)/duree
        if not 0 < u < 1: continue
        k = math.sin(math.pi*u); L = taille*k
        ctx.save(); ctx.translate(x, y); ctx.rotate(.6*u)
        for ang in (0, math.pi/2):
            ctx.save(); ctx.rotate(ang)
            g = cairo.LinearGradient(-L, 0, L, 0)
            g.add_color_stop_rgba(0, 1, .9, .6, 0); g.add_color_stop_rgba(.5, 1, .98, .9, .95*k)
            g.add_color_stop_rgba(1, 1, .9, .6, 0)
            ctx.set_source(g); ctx.move_to(-L, 0); ctx.line_to(0, -3.2*k); ctx.line_to(L, 0); ctx.line_to(0, 3.2*k)
            ctx.close_path(); ctx.fill(); ctx.restore()
        rg = cairo.RadialGradient(0, 0, 0, 0, 0, 22*k+.1)
        rg.add_color_stop_rgba(0, 1, .97, .85, .9*k); rg.add_color_stop_rgba(1, 1, .8, .4, 0)
        ctx.set_source(rg); ctx.arc(0, 0, 22*k+.1, 0, 2*math.pi); ctx.fill()
        ctx.restore()
