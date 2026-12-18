"""Préparation des fonds Gemini du 18/12 (fonds/src/ → fonds/) : fond_paquebots arrive avec un cadre crème façon affiche (environ 36 px) ; on le retire en rognant 48 px sur chaque bord. Les autres sont copiés tels quels ; fond() du gabarit recadre et assombrit ensuite."""
import cv2, os
D = os.path.dirname(os.path.abspath(__file__))
ROGNE = {'fond_paquebots.jpg': 48}
for f in sorted(os.listdir(f'{D}/fonds/src')):
    if not f.endswith('.jpg'): continue
    a = cv2.imread(f'{D}/fonds/src/{f}'); m = ROGNE.get(f, 0)
    if m: a = a[m:-m, m:-m]
    cv2.imwrite(f'{D}/fonds/{f}', a, [cv2.IMWRITE_JPEG_QUALITY, 95])
print('ok')
