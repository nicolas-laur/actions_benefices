"""Maquettes de mise en page (02/12) : textes et plaques de verre de chaque scène, sur décor PROVISOIRE
(images du 28/11) en attendant les décors Gemini. usage : python3 maquettes.py → prev/maquette_<n>.png + prev/planche.jpg"""
import os, sys
import numpy as np, cv2
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, f'{ROOT}/episodes/2026-11-28_patrimoine_age')
import scenes as S
from nty import text, surface, to_img, rr, col, W, H
NB = ' '; GD, ICE, WH = S.GD, S.ICE, S.WHITE
SRC = f'{ROOT}/episodes/2026-11-28_patrimoine_age/decors'
NOTE = 'MSCI World net en €, au 30/11/2026 · frais 0,20 %/an et prélèvements sociaux 18,6 % déduits'.replace(' %', NB+'%').replace(' €', NB+'€')

def fond(name, pos=.5, nuit=False):
    cap = cv2.VideoCapture(f'{SRC}/decor_{name}.mp4'); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(n*pos)); ok, f = cap.read(); cap.release()
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    if nuit: g = g*np.array([.62, .72, 1.0])*.8
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert('RGBA')

def coin(cv, pose, cx=540, feet=1650, h=430):
    im = Image.open(f'{ROOT}/mister_coin/poses/{pose}.png').convert('RGBA'); bb = im.getbbox(); im = im.crop(bb)
    s = h/im.height; im = im.resize((int(im.width*s), h), Image.LANCZOS); cv.alpha_composite(im, (int(cx-im.width/2), int(feet-h)))

def carte(cv, lignes, cy, w=900, h=None):
    """plaque de verre : lignes = [(texte, police, taille, couleur)]"""
    h = h or 60+sum(l[2]*1.25 for l in lignes)
    def d(k, ww, hh):
        y = 34
        for s_, f, sz, c_ in lignes:
            y += sz*.62; text(k, s_, ww/2, y, f, sz, c_, 'c'); y += sz*.63
    S.tp(cv, w, int(h), d, 540, cy, 'or', rx=.03, bev=24)

def sous_titre(cv, mots, cle):
    s, c = surface(); x = 540
    txt = ' '.join(mots); text(c, txt, 540, 1050, 'xb', 46, WH, 'c')
    cv.alpha_composite(to_img(s))

def provisoire(cv):
    s, c = surface(); rr(c, 330, 205, 420, 44, 22); col(c, '000000', .55); c.fill()
    text(c, 'décor provisoire', 540, 227, 'sb', 26, ICE, 'c'); cv.alpha_composite(to_img(s))

def m(n, decor, pose, cartes, st, pos=.5, nuit=False, cx=540, emo=()):
    cv = fond(decor, pos, nuit)
    for lignes, cy in cartes: carte(cv, lignes, cy)
    for ch, x, y in emo: S.put_emoji(cv, ch, x, y, 64)
    sous_titre(cv, st.split(), None); coin(cv, pose, cx); provisoire(cv)
    cv.convert('RGB').save(f'{D}/prev/maquette_{n}.png'); return cv

e = lambda v: v.replace(' ', NB)
P = []
NOTE = 'MSCI World net en €, frais 0,20 %/an déduits'.replace(' %', NB+'%').replace(' €', NB+'€')
def age(n, decor, pose, titre, verse, valeur, st, pos=.5, nuit=False, coul=GD, extra=None):
    l = [(titre, 'xb', 42, ICE), (e(valeur), 'k', 100, coul), (e(verse), 'sb', 34, WH)]
    if extra: l.append((e(extra), 'sb', 30, ICE))
    l.append((NOTE, 'sb', 22, ICE))
    return m(n, decor, pose, [(l, 560)], st, pos, nuit)
P.append(m(1, 'couloir', 'salut_chapeau', [([('Et si tes parents avaient placé', 'xb', 50, WH), ('50 €/mois depuis ta naissance ?', 'k', 66, GD), ('Né en janvier 2001', 'sb', 34, ICE)], 480),
        ([(' ', 'xb', 60, ICE), ('Enregistre   ·   Envoie à tes parents', 'xb', 40, ICE)], 790)], 'Disons que tu es né en janvier deux mille un.', .2, emo=[('🔖', 365, 770), ('📤', 670, 770)]))
P.append(age(2, 'horloge', 'sueur', '8 ans · février 2009', '4 900 € versés', '3 281 €  ·  −33 %', 'Il fallait tenir.', .5, True, 'FFA63D'))
P.append(age(3, 'horloge', 'site_tirelire', '10 ans', '6 000 € versés', '6 865 €', 'le bocal est remonté', .3))
P.append(age(4, 'horloge', 'loupe', '18 ans', '10 800 € versés', '20 459 €', 'À dix-huit ans :', .6))
P.append(age(5, 'horloge', 'etoiles', 'Aujourd’hui · 25 ans', '15 550 € versés', '67 960 €', 'dans le bocal', .8, extra='58 212 € nets si tu retires tout (prélèvements sociaux 18,6 %)'))
P.append(m(6, 'horloge', 'site_graphique', [([('Depuis début 2024', 'xb', 42, ICE), (e('+ 25 739 €'), 'k', 100, GD), (e('pour 1 750 € versés'), 'sb', 34, WH), ('Les gains font des gains', 'xb', 34, ICE)], 560)],
        'Le plus fou :', .9))
P.append(m(7, 'horloge', 'reflechit', [([('Rente en dividendes', 'xb', 42, ICE), (e('74,71 €/mois'), 'k', 96, GD), (e('rendement de l’indice 1,54 % (MSCI, 30/10/2026)'), 'sb', 26, ICE)], 560)],
        'près de soixante-quinze euros par mois', .9))
P.append(m(8, 'couloir', 'site_arrosoir', [([('Le temps compte plus que le montant', 'xb', 40, WH), ('Commence tôt', 'k', 64, GD), ('pour toi ou pour un enfant', 'sb', 32, ICE)], 400),
        ([('Après cette vidéo, tu comptes', 'xb', 42, WH), ('faire pareil pour tes enfants ?', 'xb', 42, WH), (' ', 'xb', 56, WH)], 650),
        ([('Performances passées, pas une promesse', 'sb', 26, ICE), ('Contenu pédagogique, pas un conseil en investissement', 'sb', 26, ICE)], 860)],
        'tu comptes faire pareil pour tes enfants ?', .9, True, emo=[('👇', 540, 710)]))
th = [p.convert('RGB').resize((270, 480), Image.LANCZOS) for p in P]
pl = Image.new('RGB', (270*4+50, 480*2+30), (20, 20, 20))
for i, t in enumerate(th): pl.paste(t, (10+(i % 4)*(270+10), 10+(i//4)*(480+10)))
pl.save(f'{D}/prev/planche.jpg', quality=88); print('ok')
