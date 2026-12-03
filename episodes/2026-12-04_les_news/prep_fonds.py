"""Préparation des fonds Gemini du 04/12 (fonds/src/ → fonds/) : Gemini laisse un liseré vert de 2 à 3 lignes tout en bas de chaque image, on retire les 4 dernières lignes ; fond() du gabarit recadre et assombrit ensuite."""
import cv2, os
D = os.path.dirname(os.path.abspath(__file__))
for f in sorted(os.listdir(f'{D}/fonds/src')):
    if not f.endswith('.jpg'): continue
    a = cv2.imread(f'{D}/fonds/src/{f}')[:-4]
    cv2.imwrite(f'{D}/fonds/{f}', a, [cv2.IMWRITE_JPEG_QUALITY, 95])
print('ok')
