"""Couverture des cycles économiques : image de la scène « aujourd'hui » (Mister Coin sur la crête de la vague actuelle, « on est ici »),
sans sous-titres ni plaque, titre de la maison en haut sur le kraft. TITRE, SOUS, QUESTION, T (instant), SORTIE réglables."""
import os, sys, cairo, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
import video as V
T = float(os.environ.get('T', '30.2'))                 # v2 (16/12) : Mister Coin en haut de la vague type, pendant la surchauffe
TITRE = os.environ.get('TITRE', 'Comprendre simplement|les cycles économiques')   # | = retour à la ligne
V.CHUNKS = []; V.plates = lambda img, t: img; V.ANN_DONE = True; V.NOTES = []
img = V.frame(int(round(T*V.FPS))).astype(np.float32)
W, H = V.W, V.H
y = np.arange(H)[:, None, None]; veil = np.interp(y, [0, 120, 300, 520, 720], [.0, .0, .42, .42, 0])      # voile doux derrière le titre
img = img*(1-veil)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
def put(txt, yy, fam, size, rgb, maxw=940, a=1.0, bold=0):
    c.select_font_face(fam, 0, bold); c.set_font_size(size)
    while c.text_extents(txt).x_advance > maxw: size -= 2; c.set_font_size(size)
    e = c.text_extents(txt); c.move_to(W/2-e.x_advance/2, yy); c.set_source_rgba(*rgb, a); c.show_text(txt)
l1, l2 = TITRE.split('|')
put(l1, 370, 'Poppins', 84, (1, .76, .29), bold=1); put(l2, 475, 'Poppins', 84, (1, .76, .29), bold=1)
s.flush(); ov = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)/255
img = img*(1-ov[..., 3:])+ov[..., [2, 1, 0]]*255
sys.path.insert(0, os.path.abspath(f'{D}/../../lib'))
out = os.environ.get('SORTIE', f'{D}/couverture.png')
cv2.imwrite(out, cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)); print('ok', out)
