"""Couverture des cycles économiques : image de la scène « aujourd'hui » (Mister Coin sur la crête de la vague actuelle, « on est ici »),
sans sous-titres ni plaque, titre de la maison en haut sur le kraft. TITRE, SOUS, QUESTION, T (instant), SORTIE réglables."""
import os, sys, cairo, numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
import video as V
T = float(os.environ.get('T', '46.6'))
TITRE = os.environ.get('TITRE', "OÙ EN EST LA VAGUE ?"); SOUS = os.environ.get('SOUS', "Les 5 phases d'un cycle économique")
QUESTION = os.environ.get('QUESTION', "Et toi, tu la vois retomber ?")
V.CHUNKS = []; V.plates = lambda img, t: img
img = V.frame(int(round(T*V.FPS))).astype(np.float32)
W, H = V.W, V.H
y = np.arange(H)[:, None, None]; veil = np.interp(y, [0, 140, 260, 680, 800], [.0, .0, .55, .55, 0])      # voile sombre doux sous le titre
img = img*(1-veil)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
def put(txt, yy, fam, size, rgb, maxw=940, a=1.0):
    c.select_font_face(fam, 0, 0); c.set_font_size(size)
    while c.text_extents(txt).x_advance > maxw: size -= 2; c.set_font_size(size)
    e = c.text_extents(txt); c.move_to(W/2-e.x_advance/2, yy); c.set_source_rgba(*rgb, a); c.show_text(txt)
put(TITRE, 410, 'Poppins SemiBold', 100, (1, .76, .29))
put(SOUS, 495, 'Poppins Light', 48, (1, 1, 1), a=.92)
c.new_path(); c.move_to(500, 545); c.line_to(580, 545); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(2); c.stroke()
put(QUESTION, 630, 'Poppins Light', 56, (1, 1, 1))
s.flush(); ov = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)/255
img = img*(1-ov[..., 3:])+ov[..., [2, 1, 0]]*255
sys.path.insert(0, os.path.abspath(f'{D}/../../lib'))
out = os.environ.get('SORTIE', f'{D}/couverture.png')
cv2.imwrite(out, cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)); print('ok', out)
