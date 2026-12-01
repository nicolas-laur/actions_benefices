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
P.append(m(1, 'couloir', 'salut_chapeau', [([('Et si tes parents avaient placé', 'xb', 50, WH), ('50 €/mois à ta naissance ?', 'k', 66, GD)], 470),
        ([(' ', 'xb', 60, ICE), ('Enregistre   ·   Envoie à tes parents', 'xb', 40, ICE)], 760)], 'Enregistre cette vidéo, et envoie-la-leur.', .2, emo=[('🔖', 365, 740), ('📤', 670, 740)]))
P.append(m(2, 'couloir', 'loupe', [([('MSCI World', 'k', 72, GD), ('dividendes réinvestis', 'xb', 40, ICE)], 430),
        ([('Dans un PEA', 'xb', 46, WH), ('frais et prélèvements sociaux déduits', 'sb', 34, ICE), ('vrais cours, janvier 2001 → novembre 2026', 'sb', 28, ICE)], 720)],
        'avec les vrais cours de l’indice mondial', .5))
P.append(m(3, 'horloge', 'site_tirelire', [([('Né en 2016', 'xb', 40, ICE), (e('12 347 €'), 'k', 96, GD), (e('6 550 € versés'), 'sb', 34, WH), (NOTE, 'sb', 20, ICE)], 560)],
        'Né en deux mille seize :', .3))
P.append(m(4, 'horloge', 'etoiles', [([('Né en 2001', 'xb', 40, ICE), (e('58 212 €'), 'k', 120, GD), (e('15 550 € versés  ·  × 3,74'), 'sb', 36, WH), (NOTE, 'sb', 20, ICE)], 560)],
        'Cinquante-huit mille deux cent douze euros', .7))
P.append(m(5, 'horloge', 'sueur', [([('Février 2009', 'xb', 42, ICE), (e('4 900 € versés'), 'sb', 38, WH), (e('3 281 €  ·  −33 %'), 'k', 80, 'FFA63D'), (e('il fallait tenir : 58 212 € aujourd’hui'), 'sb', 30, ICE)], 560)],
        'le bocal valait un tiers de moins', .5, True))
P.append(m(6, 'horloge', 'reflechit', [([('Rente en dividendes', 'xb', 42, ICE), (e('74,71 €/mois'), 'k', 96, GD), (e('rendement de l’indice 1,54 % (MSCI, 30/10/2026)'), 'sb', 26, ICE)], 560)],
        'près de soixante-quinze euros par mois', .9))
P.append(m(7, 'horloge', 'site_balance', [([('50 €/mois depuis 2001', 'xb', 38, WH), (e('15 550 € versés'), 'sb', 30, ICE), (e('58 212 €'), 'k', 84, GD)], 450),
        ([('100 €/mois depuis 2011', 'xb', 38, WH), (e('19 100 € versés'), 'sb', 30, ICE), (e('48 999 €'), 'k', 84, ICE)], 760)],
        'Le temps compte plus que le montant.', .6))
P.append(m(8, 'couloir', 'site_arrosoir', [([('Pour toi ou pour un enfant :', 'xb', 42, WH), ('le plus tôt possible', 'k', 64, GD)], 450),
        ([('Et toi, tu es né en quelle année ?', 'xb', 42, WH), (' ', 'xb', 56, WH)], 680),
        ([('Performances passées, pas une promesse', 'sb', 26, ICE), ('Contenu pédagogique, pas un conseil en investissement', 'sb', 26, ICE)], 900)],
        'Et toi, tu es né en quelle année ?', .9, True, emo=[('👇', 540, 717)]))
th = [p.convert('RGB').resize((270, 480), Image.LANCZOS) for p in P]
pl = Image.new('RGB', (270*4+50, 480*2+30), (20, 20, 20))
for i, t in enumerate(th): pl.paste(t, (10+(i % 4)*(270+10), 10+(i//4)*(480+10)))
pl.save(f'{D}/prev/planche.jpg', quality=88); print('ok')
