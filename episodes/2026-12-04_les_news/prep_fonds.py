"""Préparation des fonds Gemini du 04/12 (fonds/src/ → fonds/) : Gemini laisse un liseré vert de 2 à 3 lignes tout en bas de chaque image, on retire les 4 dernières lignes ; le détroit (pétrole) est mis en miroir pour que Mister Coin ait des rochers sous les pieds ; fond() du gabarit recadre et assombrit ensuite."""
import cv2, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
for f in sorted(os.listdir(f'{D}/fonds/src')):
    if not f.endswith('.jpg'): continue
    a = cv2.imread(f'{D}/fonds/src/{f}')[:-4]
    if f == 'fond_petrole.jpg':                     # miroir : la falaise passe à gauche, Mister Coin se tient sur ses rochers et non sur l'eau
        a = a[:, ::-1]; g = cv2.resize(np.ascontiguousarray(a[:, :300]), (420, a.shape[0]), interpolation=cv2.INTER_CUBIC)
        a = np.concatenate([g, a[:, 300:-120]], axis=1)   # bord de la falaise étiré de 120 px (sans raccord visible) : les deux pieds sur la roche
    cv2.imwrite(f'{D}/fonds/{f}', a, [cv2.IMWRITE_JPEG_QUALITY, 95])
print('ok')
