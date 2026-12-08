"""Comment savoir si une action est intéressante ? (09/12/2026) : bureau d'enquêteur, exemple Schneider Electric, cinq calculs en motion design dans le verre,
puis le cours à la craie sur le tableau noir. Aides communes reprises du 08/12 (5 pièges), partie propre à l'épisode à la fin du fichier.
usage : python3 video_col.py info | png t1 t2 … | video out.mp4 f0 f1   (APERCU=1 : décors sans interpolation 60 i/s)"""
import os, sys, math, functools, subprocess
import numpy as np, cv2, cairo
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import scenes as S
import video as V
import veo_coin as VC
from scenes import surface, to_img, rr, col, W, H, clamp, ease, rgb, NB
FPS = 60; DUR = V.DUR; DUR_TOTAL = V.DUR; VOICE = V.VOICE; sh = V.sh
def inout(x): x = clamp(x); return x*x*(3-2*x)
def lerp(a, b, u): return a+(b-a)*u
def ent(k, d=.45): return ease(k/d)
def back(x, s=1.9): x = clamp(x); return max(1e-3, 1+(s+1)*(x-1)**3+s*(x-1)**2)      # rebond « caoutchouc », jamais 0 (cairo)
GOLD = ('FFE27A', 'F2B82E', 'B97A12', '6B4006'); INKC = '0D0D0D'; PAPER = 'F4F1EA'
# ---------- effets de pellicule ----------
@functools.lru_cache(maxsize=1)
def vignette():
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xs-W/2)/(W*.62))**2+((ys-H/2)/(H*.62))**2)
    return np.clip(1-.55*np.clip(r-.55, 0, 1)**1.4*2.2, .3, 1)
def film(img, t):
    f = int(t*24); rng = np.random.default_rng(7000+f)
                                                                                                   # pas de flottement de l'image (il saccadait à 24 i/s)
    img = img*(1+rng.normal(0, .010))                                                                 # scintillement
    g = cv2.resize(rng.normal(0, 1, (H//2, W//2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    img = img+g[..., None]*9                                                                           # grain
    for _ in range(rng.integers(2, 7)):                                                                # poussières
        x, y = rng.integers(0, W), rng.integers(0, H); r = rng.uniform(1.5, 4.5); v = 0 if rng.random() < .7 else 240
        cv2.circle(img, (int(x), int(y)), int(r), (v, v, v), -1, lineType=cv2.LINE_AA)
    if rng.random() < .35:                                                                             # rayure verticale
        x = int(rng.uniform(80, W-80)); cv2.line(img, (x, 0), (x+int(rng.normal(0, 6)), H), (210, 210, 210), 1, cv2.LINE_AA)
    return np.clip(img*vignette()[..., None], 0, 255)
def iris(img, u, cx=540, cy=1250):
    """fermeture à l'iris : u = 0 ouvert, 1 fermé"""
    if u <= 0: return img
    R = (1-u)*1300; m = np.zeros((H, W), np.float32); cv2.circle(m, (cx, cy), max(0, int(R)), 1, -1, lineType=cv2.LINE_AA)
    return img*m[..., None]

# ================= décors Technicolor : lecture séquentielle, ralentie pour couvrir tout le passage, sans boucle ni retour arrière =================
DECC = {}                                                                     # décors interpolés en 60 i/s (decors_hd.py), un fichier par passage
class _Reader:
    def __init__(self): self.name = None; self.cap = None; self.i = -1; self.f = None
    def get(self, name, i):
        if name != self.name or i < self.i:
            if self.cap: self.cap.release()
            self.cap = cv2.VideoCapture(f'{D}/decors/hd/{name}.mp4'); self.name = name; self.i = -1; self.f = None
        while self.i < i:
            ok, f = self.cap.read()
            if not ok: break
            self.f = f; self.i += 1
        return self.f
_RD = _Reader()
_NF = {}
def nframes(name):
    if name not in _NF: c = cv2.VideoCapture(DECC[name]); _NF[name] = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); c.release()
    return _NF[name]
def blk(t, name):
    return next((a, b) for (a, b, d) in BLOCS if d == name and a <= t < b+.5)
def src_index(name, a, b, t):
    """image source (24 i/s) montrée au temps t du passage [a, b] : images SRC[(nom, a)] = (i0, i1) étirées sur le passage"""
    i0, i1 = SRC[(name, round(a, 2))]; return i0+(i1-i0)*clamp((t-a)/max(.1, b-a))
def decor_c(name, t):
    a, b = blk(t, name); key = f'{name}_{a:.2f}'
    i = int(round(max(0, t-a)*60))
    f = _RD.get(key, i) if os.path.exists(f'{D}/decors/hd/{key}.mp4') and not os.environ.get('APERCU') else None
    zoom = 1.0
    if f is None:                                                                       # aperçu : image du décor d'origine (agrandi comme l'affinage le fera)
        cap = cv2.VideoCapture(f'{D}/decors/decor_{name}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(src_index(name, a, b, t)))); ok, f = cap.read(); cap.release()
        zoom = ZOOM_SR.get(name, 1.0)
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    if zoom > 1: g = cv2.resize(g, (int(W*zoom), int(H*zoom)), interpolation=cv2.INTER_LINEAR); x0 = (g.shape[1]-W)//2; g = g[:H, x0:x0+W]
    g = g+.2*(g-cv2.GaussianBlur(g, (0, 0), 1.0))                               # légère accentuation (décors déjà agrandis par Real-ESRGAN)
    g = np.clip((g-128)*1.06+130, 0, 255)
    if a >= V.T['fin']-.01: g = g*np.array([1.02, .90, .74])*.86                       # chute : le prêteur à la lumière du soir
    return g
@functools.lru_cache(maxsize=1)
def _newsmask():
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (0, 760), (320, 1920), 1, -1); return cv2.GaussianBlur(m, (0, 0), 30)
MCX = []
def mcx(t): return [x for (a, x) in MCX if t >= a][-1]
def feet(t):
    return V.FEET
_RXC = {}
def _rx_layer(t, X, Y):
    """réaction muette (V.RX) : images f0 à f1 du clip étirées sur la fenêtre du silence ; None hors fenêtre"""
    for (t0, clip, f0, f1), t1 in zip(V.RX, V.RX_FIN):
        if t0 <= t < t1:
            if clip not in _RXC: _RXC[clip] = VC.VeoCoin([(0.0, clip, 'une')], x=540, pieds=V.FEET, largeur_piece=170)
            fr = f0+(f1-f0)*(t-t0)/(t1-t0); return _RXC[clip].layer((fr+.5)/24, X, Y)
    return None
def coin_col(cv_rgb, t):
    d_ = dos_at(t)
    if d_: return dos_col(cv_rgb, t, d_[0], d_[2])
    F = feet(t); r = _rx_layer(t, mcx(t), F)
    if r is None: Y = F+V.MC.hop_dy(t); rgb_, al = V.MC.layer(t, mcx(t), Y)
    else: Y = F; rgb_, al = r
    fx = V.MC.feet_x(al, Y)
    if fx is not None:
        m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(fx), F-3), (95, 15), 0, 0, 360, .5, -1); cv_rgb *= (1-cv2.GaussianBlur(m, (0, 0), 9)[..., None])
    return cv_rgb*(1-al[..., None])+rgb_.astype(np.float32)*al[..., None]
RED = 'B3161B'; CREAM = 'F6E7C1'; BROWN = '3B2412'; CHALK = 'F3F1E8'; SKY = '4361EE'
# ================= accessoires Gemini (détourés, dossier props/) =================
_PS = {}
def psurf(name):
    if name not in _PS:
        im = Image.open(f'{D}/props/{name}.png').convert('RGBA'); a = np.asarray(im).astype(np.float32)
        pre = a.copy(); pre[..., :3] *= a[..., 3:4]/255
        buf = np.ascontiguousarray(pre[..., [2, 1, 0, 3]].astype(np.uint8))
        _PS[name] = (cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height), im.width, im.height)
    return _PS[name]
def prop(c, name, x, y, h=None, w=None, k=1.0, rot=0.0, a=1.0, shadow=True, ax=.5, ay=.5):
    """pose un accessoire (centre x, y) ; taille par hauteur h ou largeur w ; k = pop caoutchouc"""
    if k <= 0 or a <= 0: return 0, 0
    sf, iw, ih = psurf(name); s = (h/ih) if h else (w/iw); s *= back(k/.35)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if shadow:
        c.save(); c.translate(10/s, 16/s); c.set_source_surface(sf, -iw*ax, -ih*ay); c.paint_with_alpha(.0); c.restore()
    c.set_source_surface(sf, -iw*ax, -ih*ay); c.paint_with_alpha(a); c.restore()
    return iw*s, ih*s
def paint(c, s_, x, y, size, fill=CREAM, a=1.0, align='c', rot=0.0, fam='Inter Display'):
    """lettres peintes : crème/or, contour brun chaud, ombre portée"""
    if a <= 0: return
    c.save(); c.select_font_face(fam, 0, 1); c.set_font_size(size); e = c.text_extents(s_)
    xx = -e.x_advance/2 if align == 'c' else (-e.x_advance if align == 'r' else 0)
    c.translate(x, y); c.rotate(rot); c.translate(xx, size*.35); ol = max(3, size*.09)
    c.move_to(ol*.6, ol*.9); c.text_path(s_); c.set_source_rgba(0, 0, 0, .5*a); c.fill()
    c.move_to(0, 0); c.text_path(s_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(ol*2); col(c, BROWN, a); c.stroke_preserve(); col(c, fill, a); c.fill()
    c.restore()
def fit(c, s_, size, maxw, fam='Inter Display'):
    c.save(); c.select_font_face(fam, 0, 1); c.set_font_size(size); w = c.text_extents(s_).x_advance; c.restore()
    return size if w <= maxw else int(size*maxw/w)
YEL = 'FFE27A'; PINK = 'FF8A8A'
def title(c, s_, t, t0, y=290, size=64, fill=CREAM, t1=None, maxw=920):
    """titre peint qui arrive en rebond (et repart en fondu à t1)"""
    k = t-t0
    if k <= 0: return
    a = 1-ent(t-t1, .3) if t1 and t > t1 else 1
    if a <= 0: return
    sz = fit(c, s_, size, maxw); sc = back(k/.35); c.save(); c.translate(540, y); c.scale(sc, sc); paint(c, s_, 0, 0, sz, fill, a=a); c.restore()
def pop_text(c, s_, x, y, size, t, t0, fill=CREAM, rot=0.0, a=1.0):
    k = t-t0
    if k <= 0 or a <= 0: return
    sc = back(k/.35); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); paint(c, s_, 0, 0, size, fill, a=a); c.restore()
YEL = 'FFE27A'; PINK = 'FF8A8A'; MINT = '9DF2B5'; WHITE = 'FFFFFF'
def title(c, s_, t, t0, y=290, size=64, fill=CREAM, t1=None, maxw=920):
    k = t-t0
    if k <= 0: return
    a = 1-ent(t-t1, .3) if t1 and t > t1 else 1
    if a <= 0: return
    sz = fit(c, s_, size, maxw); sc = back(k/.35); c.save(); c.translate(540, y); c.scale(sc, sc); paint(c, s_, 0, 0, sz, fill, a=a); c.restore()
def pop_text(c, s_, x, y, size, t, t0, fill=CREAM, rot=0.0, a=1.0, maxw=None):
    k = t-t0
    if k <= 0 or a <= 0: return
    if maxw: size = fit(c, s_, size, maxw)
    sc = back(k/.35); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); paint(c, s_, 0, 0, size, fill, a=a); c.restore()
def ink(c, s_, x, y, size, colr, a=1.0, maxw=None):
    """lettres peintes à l'encre sur un support (pancarte, certificat) : pleines, sans contour"""
    c.select_font_face('Inter Display', 0, 1); c.set_font_size(size); e = c.text_extents(s_)
    if maxw and e.x_advance > maxw: size *= maxw/e.x_advance; c.set_font_size(size); e = c.text_extents(s_)
    c.move_to(x-e.x_advance/2, y+e.height/2-(e.height+e.y_bearing)/2); c.text_path(s_); col(c, colr, a); c.fill()
BOARD = (30, 975, 1195, 1715)                                           # planche seule de la pancarte (sans les cordes), coordonnées de pancarte.png
def board(c, x, y, w, k, rot=0.0, lines=()):
    """planche de la pancarte sans cordes, clouée sur un support du décor ; lignes de texte à l'encre"""
    if k <= 0: return
    sf, iw, ih = psurf('pancarte'); x0, y0, x1, y1 = BOARD; s = w/(x1-x0)*back(k/.35)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(-(x0+x1)/2, -(y0+y1)/2)
    c.rectangle(x0, y0, x1-x0, y1-y0); c.clip(); c.set_source_surface(sf, 0, 0); c.paint()
    n = len(lines); cy = (y0+y1)/2
    for i, (tx, sz, colr) in enumerate(lines): ink(c, tx, (x0+x1)/2, cy+(i-(n-1)/2)*sz*1.15, sz, colr, maxw=(x1-x0)*.8)
    for (nx, ny) in ((x0+55, y0+55), (x1-55, y0+55), (x0+55, y1-55), (x1-55, y1-55)):     # clous
        c.arc(nx, ny, 18, 0, 2*math.pi); col(c, '5A4A3A'); c.fill()
    c.restore()
def fade(t, t0, t1=None, d=.3): return ent(t-t0, d)*(1-ent(t-t1, d) if t1 is not None else 1)
def on_prop(c, name, x, y, w=None, h=None, k=1.0, rot=0.0, a=1.0, texts=()):
    """accessoire + textes écrits dessus, en coordonnées de l'image de l'accessoire : (texte, px, py, taille, couleur)"""
    sf, iw, ih = psurf(name); s = (w/iw if w else h/ih)*back(k/.35) if k > 0 else 0
    if s <= 0 or a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_surface(sf, -iw/2, -ih/2); c.paint_with_alpha(a)
    for (tx, px, py, sz, colr) in texts: ink(c, tx, px-iw/2, py-ih/2, sz, colr, a=a, maxw=iw*.78)
    c.restore()
COUPONS = [(70, 250), (290, 470), (510, 690), (736, 916), (960, 1140), (1180, 1360)]; CY0, CY1 = 1530, 1840
def bond(c, x, y, h, t, k=1.0, a=1.0, gone=0, tgo=(), label=True):
    """obligation à coupons : les coupons détachés (gone) s'envolent vers la gauche et deviennent des pièces (intérêts)"""
    sf, iw, ih = psurf('obligation_coupons'); s = h/ih*back(k/.35) if k > 0 else 0
    if s <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-iw/2, -ih/2)
    c.rectangle(0, 0, iw, ih); 
    for i in range(gone): x0, x1 = COUPONS[i]; c.rectangle(x1+8, CY0-12, x0-x1-16, CY1-CY0+24)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_source_surface(sf, 0, 0); c.paint_with_alpha(a); c.restore()
    if label:
        c.save(); c.translate(x, y); c.scale(s, s); c.translate(-iw/2, -ih/2); ink(c, "OBLIGATION", 715, 292, 110, '1E3A5F', a=a, maxw=480); c.restore()
    for i in range(gone):                                              # coupons en vol, puis pièce
        kk = t-tgo[i]
        if kk < 0 or kk > 1.3: continue
        x0, x1 = COUPONS[i]; cx_, cy_ = x+((x0+x1)/2-iw/2)*s, y+((CY0+CY1)/2-ih/2)*s
        u = ease(kk/1.1); px, py = cx_+(250-cx_)*u, cy_-260*math.sin(u*math.pi)+(820-cy_)*u
        if kk < .55:
            c.save(); c.translate(px, py); c.rotate(-1.5*kk); c.scale(s, s); c.rectangle(-(x1-x0)/2, -(CY1-CY0)/2, x1-x0, CY1-CY0); c.clip()
            c.set_source_surface(sf, -(x0+x1)/2, -(CY0+CY1)/2); c.paint(); c.restore()
        else:
            r = 26*(1-ent(kk-1.1, .2)); c.arc(px, py, r, 0, 2*math.pi); col(c, 'F2B82E'); c.fill_preserve(); c.set_line_width(4); col(c, BROWN); c.stroke()
            paint(c, "€", px, py, 26*r/26, BROWN) if r > 8 else None
def star(c, x, y, r):
    c.move_to(x, y-r)
    for i in range(1, 8): rr_ = r if i % 2 == 0 else r*.28; th = -math.pi/2+i*math.pi/4; c.line_to(x+rr_*math.cos(th), y+rr_*math.sin(th))
    c.close_path(); col(c, 'FFF6C8', .95); c.fill()
def cross(c, x, y, r, u):
    """grande croix rouge tracée à la main (u de 0 à 1)"""
    if u <= 0: return
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(22)
    for (x0, y0, x1, y1), uu in (((x-r, y-r, x+r, y+r), clamp(u*2)), ((x+r, y-r, x-r, y+r), clamp(u*2-1))):
        if uu <= 0: continue
        c.move_to(x0, y0); c.line_to(x0+(x1-x0)*uu, y0+(y1-y0)*uu); col(c, 'D7262B', .92); c.stroke()
def arrow(c, x0, y0, x1, y1, u, colr=CREAM, wd=12):
    if u <= 0: return
    xe, ye = x0+(x1-x0)*u, y0+(y1-y0)*u; ang = math.atan2(ye-y0, xe-x0)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(wd); c.move_to(x0, y0); c.line_to(xe, ye); col(c, BROWN); c.set_line_width(wd+8); c.stroke_preserve(); c.set_line_width(wd); col(c, colr); c.stroke()
    for s_ in (1, -1):
        c.move_to(xe, ye); c.line_to(xe-34*math.cos(ang+s_*.5), ye-34*math.sin(ang+s_*.5)); c.set_line_width(wd+8); col(c, BROWN); c.stroke_preserve(); c.set_line_width(wd); col(c, colr); c.stroke()
def twinkle(c, t, pts, r=22):
    for i, (x, y) in enumerate(pts):
        u = .5+.5*math.sin(t*3.1+i*1.7)
        if u > .25: star(c, x, y, r*u)
def _fade(cv, f, a):
    tmp = cv.copy(); f(tmp); cv.paste(Image.blend(cv.convert('RGBA'), tmp.convert('RGBA'), clamp(a)))

_CV = None; _T = 0.0                                          # image du décor en cours et temps (posés par raw) : les plaques de verre s'y dessinent sous les textes
_PC = {}
def plate(c, x, y, w, h, a, mood='or'):
    """plaque de verre 3D (scenes.tp, notre signature) derrière un texte, apparition et disparition en fondu.
    Le verre est recalculé 12 fois par seconde (assez pour le décor flouté derrière) et posé avec son masque : rendu 4 à 5 fois plus rapide."""
    if a <= 0 or _CV is None: return
    key = (int(x), int(y), int(w), int(h), mood); b = (bloc(_T)[2], int(round(_T*60)))
    hit = _PC.get(key)
    if hit is None or hit[0] != b:
        P = 260; x0, y0 = max(0, int(x-w/2-P)), max(0, int(y-h/2-P)); x1, y1 = min(W, int(x+w/2+P)), min(H, int(y+h/2+P))
        tmp = _CV.copy(); S.tp(tmp, w, h, lambda kk, ww, hh: None, x, y, mood, rx=.03, bev=int(max(12, min(26, h*.3))))
        o = np.asarray(_CV.convert('RGB').crop((x0, y0, x1, y1))).astype(np.int16); n_ = tmp.convert('RGB').crop((x0, y0, x1, y1))
        m = (np.abs(np.asarray(n_).astype(np.int16)-o).max(2) > 2).astype(np.uint8)*255
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 1.5)
        patch = n_.convert('RGBA'); patch.putalpha(Image.fromarray(m)); hit = (b, patch, (x0, y0)); _PC[key] = hit
        if len(_PC) > 40: _PC.clear(); _PC[key] = hit
    patch, pos = hit[1], hit[2]
    if a < .999: patch = patch.copy(); patch.putalpha(Image.fromarray((np.asarray(patch.getchannel('A')).astype(np.float32)*a).astype(np.uint8)))
    _CV.alpha_composite(patch, pos)
# ================= panneaux de verre (compteurs, jauges) =================
def glass_counter(cv, t, t0, v1, t_a, t_b, sub, cy=780, w=860, h=230, colr=None, a=1.0, t1=None):
    k = t-t0
    if k <= 0: return
    if t1 and t > t1-.3:
        return _fade(cv, lambda x: glass_counter(x, t, t0, v1, t_a, t_b, sub, cy, w, h, colr, a), 1-ent(t-(t1-.3), .3))
    def d(kk, ww, hh):
        v = v1*inout((t-t_a)/max(.01, t_b-t_a))
        S.text(kk, euro(v), ww/2, hh/2-14, 'a', 92, colr or S.GD, 'c', ent(k, .3))
        S.text(kk, sub, ww/2, hh-36, 'sb', 34, S.ICE, 'c', .9*ent(k-.3, .3))
    S.tp(cv, w, h, d, 540, cy+30*(1-ent(k, .45)), 'or', rx=round(.05+.25*(1-ent(k, .45)), 3), bev=26)
def glass_bar(cv, t, t0, parts, cy=700, w=920, h=400, note=None, t1=None, head=None):
    """apparition en fondu sur 0,35 s, disparition en fondu sur 0,3 s avant t1"""
    a = ent(t-t0, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1)
    if t-t0 <= 0 or a <= 0: return
    if a < .999: return _fade(cv, lambda x: _glass_bar(x, t, t0, parts, cy, w, h, note, head), a)
    _glass_bar(cv, t, t0, parts, cy, w, h, note, head)
def _glass_bar(cv, t, t0, parts, cy=700, w=920, h=400, note=None, head=None):
    """barre empilée : parts = [(fraction, couleur haute, couleur basse, texte haut, sous-texte, t_apparition, côté)]"""
    k = t-t0
    if k <= 0: return
    def d(kk, ww, hh):
        x0, x1 = 70, ww-70; y = 150+(50 if head else 0); bh = 130; L = x1-x0; x = x0
        if head and t > head[1]: S.text(kk, head[0], ww/2, 62, 'a', 54, S.GD, 'c', ent(t-head[1], .3))
        for (fr, c0, c1, lab, sub, ta, side) in parts:
            u = inout((t-ta)/1.0); bw = L*fr*u
            if bw > 2:
                rr(kk, x+(6 if x > x0 else 0), y, bw-(6 if x > x0 else 0), bh, 14); g = cairo.LinearGradient(0, y, 0, y+bh)
                for st, cc in ((0, c0), (1, c1)): r_, g_, b_ = rgb(cc)[:3]; g.add_color_stop_rgba(st, r_, g_, b_, .96)
                kk.set_source(g); kk.fill()
            if t > ta:
                tx = x0+8 if side == 'l' else x1-8
                S.text(kk, lab, tx, y-46, 'a', 50, c0, side, ent(t-ta-.1, .3)); S.text(kk, sub, tx, y+bh+44, 'sb', 34, S.ICE, side, .9*ent(t-ta-.2, .3))
            x += L*fr
        if note: S.text(kk, note, ww/2, hh-24, 'sb', 28, S.ICE, 'c', .8*ent(k-.6, .3))
    S.tp(cv, w, h, d, 540, cy+30*(1-ent(k, .45)), 'or', rx=round(.05+.25*(1-ent(k, .45)), 3), bev=30)
ZOOM_SR = {'preteur': 1.12, 'garage': 1.22}                                       # même cadrage que sr_decors.ZOOM_TOP (comptoir et établi sous les sous-titres)
GOLDC = ('FFE27A', 'B97A12'); REDC = ('FFFFFF', 'BDB6C8');   # pas de rouge dans le verre (21/11) : blanc
MINTC = ('9DF2B5', '2E8B57'); GREYC = ('C9C2D6', '6E6680')
def num(v, d=0): return f"{v:,.{d}f}".replace(',', ' ').replace('.', ',').replace(' ', NB)
def glass_value(cv, t, t0, v1, t_a, t_b, fmt, sub, cy=700, w=860, h=220, colr=None, t1=None, head=None):
    """compteur en verre épais : la valeur monte de 0 à v1 entre t_a et t_b ; fmt(v) -> texte"""
    k = t-t0
    if k <= 0: return
    if t1 and t > t1-.3:
        return _fade(cv, lambda x: glass_value(x, t, t0, v1, t_a, t_b, fmt, sub, cy, w, h, colr, None, head), 1-ent(t-(t1-.3), .3))
    def d(kk, ww, hh):
        v = v1*inout((t-t_a)/max(.01, t_b-t_a)); y0 = 0
        if head: S.text(kk, head, ww/2, 42, 'xb', 28, S.ICE, 'c', .9*ent(k, .3), 2); y0 = 22
        S.text(kk, fmt(v), ww/2, hh/2-14+y0, 'a', 88, colr or S.GD, 'c', ent(k, .3))
        S.text(kk, sub, ww/2, hh-34, 'sb', 32, S.ICE, 'c', .9*ent(k-.3, .3))
    S.tp(cv, w, h, d, 540, cy+30*(1-ent(k, .45)), 'or', rx=round(.05+.25*(1-ent(k, .45)), 3), bev=26)
def glass_card(cv, t, t0, draw, cy=600, w=900, h=300, mood='or', t1=None):
    k = t-t0
    if k <= 0: return
    a = ent(k, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1)
    if a <= 0: return
    f = lambda x: S.tp(x, w, h, draw, 540, cy+30*(1-ent(k, .45)), mood, rx=round(.05+.25*(1-ent(k, .45)), 3), bev=26)
    if a < .999: return _fade(cv, f, a)
    f(cv)
def stamp(c, s_, x, y, size, t, t0, colr='D7262B', rot=-.12, a=1.0):
    """tampon encré : cadre et lettres rouges, arrive en écrasant (grand puis taille normale)"""
    k = t-t0
    if k <= 0 or a <= 0: return
    sc = 1+1.2*(1-ent(k, .22)); al = a*ent(k, .12)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.select_font_face('Inter Display', 0, 1); c.set_font_size(size); e = c.text_extents(s_); pw, ph = e.x_advance+size*.7, size*1.45
    rr(c, -pw/2, -ph/2, pw, ph, size*.18); c.set_line_width(size*.11); col(c, colr, al); c.stroke()
    c.move_to(-e.x_advance/2, size*.36); c.text_path(s_); col(c, colr, al); c.fill(); c.restore()
def row(cv, c, t, t0, y, txt, colr=CREAM, emo=None, sub=None, a=1.0, size=48, w=980):
    """ligne d'information sur une pastille sombre (lisible sur un décor chargé), avec émoji à droite"""
    k = t-t0
    if k <= 0 or a <= 0: return
    al = ent(k, .25)*a; hh = 118 if sub else 96
    plate(c, 540, y, w, hh, al)
    pop_text(c, txt, 520 if emo else 540, y-(16 if sub else 0), size, t, t0, colr, a=a, maxw=w-(190 if emo else 90))
    if sub: paint(c, sub, 520 if emo else 540, y+34, 28, a=ent(k-.2, .3)*a)
    if emo and k > .15: EMO.append((emo, 540+w/2-62, y, 58, al))
EMO = []
def dissolve_bar(c, t, t0, x0, x1, y, h, lab, dur=1.2, a=1.0):
    """la barre « PLUS-VALUE » se désagrège de gauche à droite en poussière d'or qui s'envole (et scintille), au lieu d'un simple fondu"""
    cs = 12; nx, ny = int((x1-x0)/cs)+1, int(h/cs)+1; rng_ = np.random.default_rng(7); noise = rng_.random((nx, ny)); drift = rng_.random((nx, ny))
    keep = []
    for i in range(nx):
        for j in range(ny):
            d = (i/nx)*dur*.75+noise[i, j]*dur*.25; u = (t-t0-d)/.9
            cx_, cy_ = x0+i*cs, y-h/2+j*cs
            if u <= 0: keep.append((cx_, cy_))
            elif u < 1:
                px = cx_+140*u+25*math.sin(6*u+i); py = cy_-(120+160*drift[i, j])*u**1.2; r_ = cs*(1-.7*u)
                c.rectangle(px, py, r_, r_); c.set_source_rgba(1.0, .80+.12*drift[i, j], .35, a*(1-u)); c.fill()
                if drift[i, j] > .93: c.arc(px, py, 3+4*(1-u), 0, 2*math.pi); c.set_source_rgba(1, 1, .9, a*(1-u)); c.fill()
    if keep:
        c.save()
        for (cx_, cy_) in keep: c.rectangle(cx_, cy_, cs+.5, cs+.5)
        c.clip(); gold_bar(c, x0, x1, y, h, a, lab); c.restore()
def gold_bar(c, x0, x1, y, h, a, lab):
    rr(c, x0, y-h/2, x1-x0, h, 18); g = cairo.LinearGradient(0, y-h/2, 0, y+h/2)
    for st, cc in ((0, 'FFE27A'), (1, 'B97A12')): r_, g_, b_ = rgb(cc)[:3]; g.add_color_stop_rgba(st, r_, g_, b_, a)
    c.set_source(g); c.fill_preserve(); c.set_line_width(5); col(c, BROWN, a); c.stroke()
    paint(c, lab, (x0+x1)/2, y, 46, BROWN if False else CREAM, a=a)


def value_card(cv, t, t0, t1, label, value, subs, cy=760, w=880, h=250, vsize=112):
    """fiche de verre : étiquette, montant, puis lignes de précision qui se succèdent (l'ancienne s'efface avant la nouvelle)"""
    def d(kk, ww, hh):
        k = t-t0
        S.text(kk, label, ww/2, 46, 'xb', 32, S.ICE, 'c', .95*ent(k, .3), 3)
        S.text(kk, value, ww/2, hh/2+6, 'a', vsize, S.GD, 'c', ent(k-.1, .3))
        for j, (ts, s_) in enumerate(subs):
            te = subs[j+1][0] if j+1 < len(subs) else None
            a = ent(t-ts-.05, .25)*(1-ent(t-(te-.25), .2) if te else 1)
            if a > 0: S.text(kk, s_, ww/2, hh-38, 'sb', 34, WHITE, 'c', a)
    glass_card(cv, t, t0, d, cy=cy, w=w, h=h, t1=t1)
# ================= images : tuiles logos et Polaroïds =================
_IS = {}
def isurf(path):
    if path not in _IS:
        im = Image.open(path).convert('RGBA'); a = np.asarray(im).astype(np.float32); pre = a.copy(); pre[..., :3] *= a[..., 3:4]/255
        buf = np.ascontiguousarray(pre[..., [2, 1, 0, 3]].astype(np.uint8))
        _IS[path] = (cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height), im.width, im.height)
    return _IS[path]
def tile(c, name, x, y, w, t, t0, a=1.0):
    """tuile logo façon icône d'appli (logos/<nom>.png) qui arrive en rebond, ombre douce"""
    k = t-t0
    if k <= 0 or a <= 0: return
    sf, iw, ih = isurf(f'{D}/logos/{name}.png'); s_ = w/iw*back(k/.35)
    c.save(); c.translate(x, y); c.scale(s_, s_)
    rr(c, -iw/2+14, -ih/2+22, iw, ih, 115); c.set_source_rgba(0, 0, 0, .35*a); c.fill()
    c.set_source_surface(sf, -iw/2, -ih/2); c.paint_with_alpha(a); c.restore()
_PH = {}
def photo_sq(name):
    """photo carrée (visage) recadrée depuis photos/<nom>.* : carré de la largeur, calé un peu sous le haut ; tons chauds légèrement passés (Polaroïd)"""
    if name not in _PH:
        import glob
        im = Image.open(glob.glob(f'{D}/photos/{name}.*')[0]).convert('RGB'); w, h = im.size; s_ = min(w, h)
        y0 = int(min(h-s_, max(0, h*.06))) if h > w else 0; x0 = (w-s_)//2
        im = im.crop((x0, y0, x0+s_, y0+s_)).resize((420, 420), Image.LANCZOS)
        a = np.asarray(im).astype(np.float32); a = a*.9+np.array([18, 10, 0])+6; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
        im.save(f'{D}/tmp/ph_{name}.png'); _PH[name] = f'{D}/tmp/ph_{name}.png'
    return _PH[name]
def polaroid(c, name, label, x, y, w, t, t0, rot=0.0, a=1.0, hl=False):
    """Polaroïd : cadre crème, photo, nom écrit à l'encre dans la marge du bas ; hl = liseré or (personne mise en avant)"""
    k = t-t0
    if k <= 0 or a <= 0: return
    sf, iw, ih = isurf(photo_sq(name)); P = w*.07; Wd = w+2*P; Hd = w+P+w*.30; s_ = back(k/.35)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s_, s_)
    rr(c, -Wd/2+10, -Hd/2+16, Wd, Hd, 10); c.set_source_rgba(0, 0, 0, .40*a); c.fill()
    rr(c, -Wd/2, -Hd/2, Wd, Hd, 10); col(c, 'F7F1E3', a); c.fill()
    if hl: rr(c, -Wd/2, -Hd/2, Wd, Hd, 10); c.set_line_width(9); col(c, 'F2B82E', a); c.stroke()
    c.save(); c.translate(-w/2, -Hd/2+P); c.scale(w/iw, w/iw); c.set_source_surface(sf, 0, 0); c.paint_with_alpha(a); c.restore()
    ink(c, label, 0, -Hd/2+P+w+w*.15, w*.115, '2B1A0E', a=a, maxw=w*.95)
    c.restore()
# ================= étiquette de prix qui grimpe =================
def money(v):
    """montant en dollars lisible : 800 $, 750 000 $, 50 millions $, 5 100 milliards $"""
    if v < 1e6: return f"{num(v)}{NB}$"
    if v < 1e9: return f"{num(v/1e6)}{NB}millions{NB}$" if v < 1e7 else f"{num(v/1e6)}{NB}millions{NB}$"
    return f"{num(v/1e9)}{NB}milliards{NB}$"
def price_tag(cv, c, t, t0, t1, v0, v1, ta, tb, head, sub, cy=560, extra=None, logo=None, final=None):
    """plaque de verre en étiquette de prix : le montant part de v0 et grimpe (échelle logarithmique) jusqu'à v1 entre ta et tb, puis se pose ;
    extra = (texte, t) affiché sous le montant à la fin (multiplicateur)"""
    def d(kk, ww, hh):
        k = t-t0; u = inout((t-ta)/max(.01, tb-ta)); v = v0*(v1/v0)**u
        S.text(kk, head, ww/2, 50, 'xb', 30, S.ICE, 'c', .95*ent(k, .3), 3)
        txt = final if (u >= 1 and final) else money(round(v, -int(max(0, math.log10(max(v, 1))-2))))
        S.text(kk, txt, ww/2, hh/2+4, 'a', 92 if v < 1e9 else 84, S.GD, 'c', ent(k-.05, .3))
        if extra and t > extra[1]: S.text(kk, extra[0], ww/2, hh-42, 'a', 38, S.GD, 'c', ent(t-extra[1], .25))      # multiplicateur à la place de la ligne du bas
        else: S.text(kk, sub, ww/2, hh-40, 'sb', 30, WHITE, 'c', .9*ent(k-.2, .3))
    glass_card(cv, t, t0, d, cy=cy, w=920, h=270, t1=t1)
    if logo: tile(c, logo, 540-460+92, cy+28+30*(1-ent(t-t0, .45)), 100, t, t0+.15, a=1-ent(t-(t1-.3), .3) if t1 else 1)   # logo dans la plaque, à gauche du montant
def year_card(cv, c, t, t0, t1, n, logo, year, cy=330):
    """carte d'ouverture d'une histoire : tuile logo à gauche, « HISTOIRE N°x », année en grand"""
    def d(kk, ww, hh):
        k = t-t0
        S.text(kk, f"HISTOIRE N°{n}", ww/2+100, 62, 'xb', 32, S.ICE, 'c', .95*ent(k, .3), 4)
        S.text(kk, year, ww/2+100, hh/2+28, 'a', 150, S.GD, 'c', ent(k-.08, .3))
    glass_card(cv, t, t0, d, cy=cy, w=820, h=260, t1=t1)
    a = 1-ent(t-(t1-.3), .3) if t1 else 1
    tile(c, logo, 540-410+130, cy+30*(1-ent(t-t0, .45)), 170, t, t0+.15, a=a)                  # logo dans la plaque, à gauche


# ======================================================================================================================


# ======================================================================================================================
# Épisode du 09/12 : « Comment savoir si une action est intéressante ? » (Ce qui précède : aides communes.)
# ======================================================================================================================
sys.path.insert(0, f'{D}/../../lib')
import coin_integration as CI, json
T_ = V.T; sh = V.sh; DUR = V.DUR
SC_ORDER = [(0.0, 'enquete'), (T_['liege_a'], 'liege'), (T_['registre_a'], 'registre'), (T_['liege_b'], 'liege'),
            (T_['registre_b'], 'registre'), (T_['tableau'], 'tableau_noir'), (T_['fin'], 'enquete')]
NOMS = sorted({d for _, d in SC_ORDER})
# images source montrées (24 i/s) : bureau 100 → 150 puis 150 → 185 (Mister Coin assis au bord avant du plateau) ; liège 0 → 130 (panoramique lent) ;
# registre 0 → 60 puis retour 60 → 0 (au-delà, Veo fait disparaître le plateau verni) ; tableau noir 0 → 70 (travelling avant)
KN = {('enquete', 0.0): [(0.0, 100), (T_['liege_a'], 150)],
      ('liege', T_['liege_a']): [(T_['liege_a'], 0), (T_['registre_a'], 60)],
      ('registre', T_['registre_a']): [(T_['registre_a'], 0), (T_['liege_b'], 60)],
      ('liege', T_['liege_b']): [(T_['liege_b'], 60), (T_['registre_b'], 130)],
      ('registre', T_['registre_b']): [(T_['registre_b'], 60), (T_['tableau'], 0)],
      ('tableau_noir', T_['tableau']): [(T_['tableau'], 0), (T_['fin'], 70)],
      ('enquete', T_['fin']): [(T_['fin'], 150), (DUR, 185)]}
XOFF = {('liege', T_['liege_a']): 60, ('liege', T_['liege_b']): 183}       # sur l'étagère du liège, il démarre un peu à droite et suit le panoramique
def bloc(t):
    i = max(j for j, (a, d) in enumerate(SC_ORDER) if t >= a or j == 0); a, d = SC_ORDER[i]
    b = SC_ORDER[i+1][0] if i+1 < len(SC_ORDER) else DUR
    return a, b, d
BLOCS = [(a, (SC_ORDER[i+1][0] if i+1 < len(SC_ORDER) else DUR), d) for i, (a, d) in enumerate(SC_ORDER)]
BLOCS_MIX = BLOCS
def src_f(d, a, t):
    k = KN[(d, a)]; return float(np.interp(t, [u for u, _ in k], [v for _, v in k]))
_CAPS = {}
def _orig(d, i):
    key = (d, i)
    if key not in _CAPS:
        if len(_CAPS) > 30: _CAPS.clear()
        cap = cv2.VideoCapture(f'{D}/decors/sr/decor_{d}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); cap.release()
        _CAPS[key] = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
    return _CAPS[key]
def decor_c(name, t):
    a, b, d = bloc(t); key = f'{d}_{a:.2f}'; i = int(round(max(0, t-a)*60))
    f = _RD.get(key, i) if os.path.exists(f'{D}/decors/hd/{key}.mp4') and not os.environ.get('APERCU') else None
    if f is None:
        s = src_f(d, a, t); i0 = int(s); u = s-i0
        g0 = _orig(d, i0).astype(np.float32); g = g0 if u < .02 else g0*(1-u)+_orig(d, min(239, i0+1)).astype(np.float32)*u
    else: g = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32)
    return np.clip((g-128)*1.04+129, 0, 255)

# ---------------- où se tiennent ses pieds : surfaces suivies (suivi_sols.py) ----------------
_TR = {}
def _track(name):
    if name not in _TR: _TR[name] = json.load(open(f'{D}/decors/sol_{name}.json'))
    return _TR[name]
def _interp_track(P, s):
    P = np.asarray(P); i = int(np.clip(s, 0, len(P)-1.001)); u = s-i; return P[i]*(1-u)+P[min(i+1, len(P)-1)]*u
REFLET = {d: True for d in NOMS}
BORD = {'liege': 50, 'tableau_noir': 90, 'enquete': 95, 'registre': 140}      # bord avant de la surface sous ses pieds : le reflet s'arrête là
BORDS = json.load(open(f'{D}/decors/bords.json'))                                  # bord avant du plateau (y à l'écran) par image source, polynôme
ASSIS = {'enquete', 'registre'}                                                        # au bord du bureau, jambes pendantes (clips assis)
SEAT_DY = {'classique_parle_compte_doigts': 136, 'classique_loupe_parle': 154}         # des pieds pendants au bas de la pièce (mesuré le 25/11)
SEAT_X = {'enquete': 560, 'registre': 540}
def clip_at(t):
    try: return V.MC.clip(t)
    except Exception: return 'classique_loupe_parle'
def ground(t):
    a, b, d = bloc(t)
    if d in ASSIS:
        s = src_f(d, a, t); e = float(np.polyval(BORDS[d], s))
        return SEAT_X[d], e+SEAT_DY.get(clip_at(t), 145)-12, 1.0, e, False
    s = src_f(d, a, t); tr = _track(d)
    p = _interp_track(tr['p'], s-tr['i0']); sc = float(np.interp(s-tr['i0'], range(len(tr['s'])), tr['s']))
    sc = 1+(sc-1)*.3                                                                      # il grandit à peine avec le travelling : taille quasi constante
    return p[0]+XOFF.get((d, a), 0), p[1], sc, (p[1]+BORD[d]*sc if d in BORD else None), REFLET[d]
IRIS = [a for (a, d) in SC_ORDER[1:]]
def feet(t):
    for ta in IRIS:                                                                    # petit saut à chaque changement de décor
        j0, j1 = ta-.3, ta+.3
        if j0 <= t < j1:
            u = inout((t-j0)/(j1-j0)); g0 = ground(j0-1e-3); g1 = ground(j1)
            x = lerp(g0[0], g1[0], u); yg = lerp(g0[1], g1[1], u); hgt = 90*math.sin(math.pi*u)
            return x, yg-hgt, lerp(g0[2], g1[2], u), (g0[1] if u < .5 else g1[1]), hgt, True
    g = ground(t); return (*g, False)
# ---------------- Mister Coin : clip en 60 i/s, pose fixe dans un silence, intégration lumière ----------------
_POSE = {}
def _pose(name, X, Y):
    if name not in _POSE:
        im = np.asarray(Image.open(f'{D}/../../mister_coin/poses/{name}.png').convert('RGBA')).astype(np.float32)
        a = im[..., 3]; ys, xs = np.nonzero(a > 20); im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]
        k = 170*2.45/im.shape[0]; _POSE[name] = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    p = _POSE[name]; h, w = p.shape[:2]; C = np.zeros((H, W, 3), np.float32); A = np.zeros((H, W), np.float32)
    x0, y0 = int(X-w/2), int(Y-h); xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0+w), min(H, y0+h)
    if xb > xa and yb > ya:
        C[ya:yb, xa:xb] = p[ya-y0:yb-y0, xa-x0:xb-x0, :3]; A[ya:yb, xa:xb] = p[ya-y0:yb-y0, xa-x0:xb-x0, 3]/255
    return C, A
def _rx(t, X, Y):
    for (t0, clip, f0, f1), t1 in zip(V.RX, V.RX_FIN):
        if t0 <= t < t1:
            if clip.startswith('pose:'):
                br = 1+.012*math.sin((t-t0)*2*math.pi*.8); C, A = _pose(clip[5:], X, Y)
                if abs(br-1) > 1e-4:
                    M = np.float32([[1, 0, 0], [0, br, Y*(1-br)]]); C = cv2.warpAffine(C, M, (W, H)); A = cv2.warpAffine(A, M, (W, H))
                return C, A
            if clip not in _RXC: _RXC[clip] = VC.VeoCoin([(0.0, clip, 'une')], x=540, pieds=V.FEET, largeur_piece=170)
            fr = f0+(f1-f0)*(t-t0)/(t1-t0); r, al = _RXC[clip].layer((fr+.5)/24, X, Y); return r.astype(np.float32), al
    return None
def _layer24(t, X, Y):
    r = _rx(t, X, Y)
    if r is not None: return r
    hop = 0 if bloc(t)[2] in ASSIS else V.MC.hop_dy(t)                         # pas de petit saut quand il est assis
    rgb_, al = V.MC.layer(t, X, Y+hop); return rgb_.astype(np.float32), al.astype(np.float32)
def coin_layer(t, X, Y):
    i = math.floor(t*24+1e-6); u = t*24-i
    C0, A0 = _layer24((i+.5)/24, X, Y)
    if u < .05 or os.environ.get('APERCU'): return C0, A0
    C1, A1 = _layer24((i+1.5)/24, X, Y)
    m = (A0 > .01) | (A1 > .01)
    if not m.any(): return C0, A0
    ys, xs = np.nonzero(m); y0, y1 = max(0, ys.min()-24), min(H, ys.max()+25); x0, x1 = max(0, xs.min()-24), min(W, xs.max()+25)
    fr = [np.clip(C0[y0:y1, x0:x1], 0, 255).astype(np.uint8), np.clip(C1[y0:y1, x0:x1], 0, 255).astype(np.uint8)]
    al = [(A0[y0:y1, x0:x1]*255).astype(np.uint8), (A1[y0:y1, x0:x1]*255).astype(np.uint8)]
    c, (a,) = CI.fluidite60(fr, u, (al,), fps=1, src_fps=1)
    C = C0.copy(); A = A0.copy(); C[y0:y1, x0:x1] = c.astype(np.float32); A[y0:y1, x0:x1] = a.astype(np.float32)/255
    return C, A
def _pieds_bas(A, x):
    band = A[:, max(0, int(x)-160):min(W, int(x)+160)] > .5; rows = np.nonzero(band.any(1))[0]
    return rows.max() if len(rows) else None
def coin_col(cv_rgb, t):
    x, y, sc, bord, reflet, saut = feet(t)
    C, A = coin_layer(t, x, y)
    if abs(sc-1) > 1e-3:
        M = np.float32([[sc, 0, x*(1-sc)], [0, sc, y*(1-sc)]]); C = cv2.warpAffine(C, M, (W, H)); A = cv2.warpAffine(A, M, (W, H))
    yb = _pieds_bas(A, x)
    if saut:
        sol, hgt = bord, reflet
        if yb is not None and abs(yb-y) > 2: M = np.float32([[1, 0, 0], [0, 1, y-yb]]); C = cv2.warpAffine(C, M, (W, H)); A = cv2.warpAffine(A, M, (W, H))
        m = np.zeros((H, W), np.float32); k = max(.12, 1-hgt/260)
        cv2.ellipse(m, (int(x), int(sol)), (int(110*k), int(16*k)), 0, 0, 360, .55*k, -1); cv_rgb = cv_rgb*(1-cv2.GaussianBlur(m, (0, 0), 10)[..., None])
        return CI.integrer(cv_rgb, C, A, (x, y), sc, reflet=False, sol=max(0.0, 1-hgt/25))
    if bloc(t)[2] in ASSIS:                                                    # assis : la pièce repose sur le bord, ombre de contact sur le plateau
        return CI.integrer(cv_rgb, C, A, (x, bord+2), sc, reflet=False)
    C, A = CI.poser_au_sol(C, A, x, y)
    return CI.integrer(cv_rgb, C, A, (x, y), sc, bord_y=bord, reflet=reflet)

# ---------------- verre épais accéléré (recalculé 12 fois par seconde, à chaque image quand la caméra bouge vite) ----------------
import verre_epais as VE
from bglass import tilt_quad
_TPC = {}
FAST = set()
def tp_fast(cv, w, h, draw, cx, cy, mood='or', rx=.05, ry=0.0, bev=30):
    P = bev-10; W2, H2 = w+2*P, h+2*P; m = VE.MARGIN; Wb, Hb = W2+2*m, H2+2*m
    quad = tilt_quad(cx, cy, W2, H2, ry=ry, rx=rx); key = (w, h, int(cx), int(cy), mood, round(rx, 3), round(ry, 3), bev)
    bk = (bloc(_T)[2], int(round(_T*60)))                                   # verre recalculé à chaque image et par décor (04/12 : fantômes du décor dans les plaques)
    hit = _TPC.get(key)
    if hit is None or hit[0] != bk:
        base = np.asarray(cv.convert('RGB')).astype(np.float32)/255
        src = np.float32([[m, m], [m+W2, m], [m+W2, m+H2], [m, m+H2]]); Hm = cv2.getPerspectiveTransform(src, np.float32(quad))
        L = cv2.warpPerspective(base, Hm, (Wb, Hb), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        pr = dict(VE.MOODS[mood]); pr.update(bevel=bev, r=40, frost=30, dim=.45)
        G = VE.glass_local(L, W2, H2, m, back=.22, **pr); hit = (bk, G-L, L, Hm); _TPC[key] = hit
        if len(_TPC) > 30: _TPC.clear(); _TPC[key] = hit
    _, delta, L, Hm = hit
    def dd(k, ww, hh): k.translate(P, P); draw(k, w, h)
    cr, ca = VE._content(W2, H2, m, dd)
    dl = delta*(1-ca)+cr-L*ca
    corners = cv2.perspectiveTransform(np.float32([[[0, 0]], [[Wb, 0]], [[Wb, Hb]], [[0, Hb]]]), Hm).reshape(-1, 2)
    x0, y0 = np.floor(corners.min(0)).astype(int); x1, y1 = np.ceil(corners.max(0)).astype(int)
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, cv.width), min(y1, cv.height)
    if x1 <= x0 or y1 <= y0: return
    T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]])@Hm
    dw = cv2.warpPerspective(dl, T, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    arr = np.asarray(cv).copy(); sub = arr[y0:y1, x0:x1, :3].astype(np.float32)/255
    arr[y0:y1, x0:x1, :3] = (np.clip(sub+dw, 0, 1)*255+.5).astype(np.uint8); cv.paste(Image.fromarray(arr, cv.mode))
S.tp = tp_fast

# ---------------- plaques de l'épisode : entre y = 200 et y = 980 (sous-titres vers 1060, Mister Coin dessous) ----------------
LAB_C = 'EEF1F6'; YEL2 = 'FFE27A'; SKYB = '8FD3FF'; GOLDL = 'FFE3A0'; LOSS = 'FF8A8A'
def card(cv, t, t0, draw, cy, w, h, t1=None, cx=540, mood='or'):
    k = t-t0
    if k <= 0: return
    a = ent(k, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1)
    if a <= 0: return
    f = lambda x: S.tp(x, w, h, draw, cx, cy+30*(1-ent(k, .45)), mood, rx=round(.05+.25*(1-ent(k, .45)), 3), bev=26)
    if a < .999: return _fade(cv, f, a)
    f(cv)
_LG = {}
def logo_c(k, key, cx, cy, size, a=1.0):
    """logo de l'entreprise (dossier logos/ de la fiche Schneider), toujours dans une plaque"""
    if a <= .01: return
    if key not in _LG: _LG[key] = cairo.ImageSurface.create_from_png(f'{D}/../2026-11-26_fiche_schneider/logos/{key}.png')
    sf = _LG[key]; s_ = size/max(sf.get_width(), sf.get_height())
    k.save(); k.translate(cx-sf.get_width()*s_/2, cy-sf.get_height()*s_/2); k.scale(s_, s_); k.set_source_surface(sf, 0, 0); k.paint_with_alpha(a); k.restore()
def etape(cv, t, t0, t1, n, nom, cy=270):
    """bandeau de l'étape : numéro dans une pastille dorée, puis la question"""
    def d(kk, ww, hh):
        u = back((t-t0)/.4); kk.save(); kk.translate(78, hh/2); kk.scale(u, u)
        kk.arc(0, 0, 40, 0, 2*math.pi); col(kk, S.GD, .95); kk.fill(); S.text(kk, str(n), 0, 0, 'k', 50, S.INK, 'c', 1); kk.restore()
        S.text(kk, nom, 145, hh/2, 'k', 50, WHITE, 'l', ent(t-t0-.15, .3))
    card(cv, t, t0, d, cy, 900, 120, t1)
def fr1(v, dgt=1): return f"{v:.{dgt}f}".replace('.', ',')
E_ = f'{NB}€'; PC = f'{NB}%'

# ---------------- scènes ----------------
def b_accroche(cv, c, t, k):
    t1 = sh(4.30)+.55                                                                     # image 0 : la question, puis « pas à n'importe quel prix »
    def d0(kk, ww, hh):
        S.text(kk, f"Une action qui te fait envie{NB}?", ww/2, 78, 'k', 52, WHITE, 'c', 1)
        if t >= sh(2.30):
            u = back((t-sh(2.30))/.4); kk.save(); kk.translate(ww/2, 178); kk.scale(u, u)
            S.text(kk, f"PAS À N'IMPORTE QUEL PRIX{NB}!", 0, 0, 'k', 58, YEL2, 'c', 1); kk.restore()
    card(cv, t, -1, d0, 400, 980, 260, t1)
    def d1(kk, ww, hh):                                                                   # Schneider, puis les 5 calculs
        logo_c(kk, 'SU', 120, 92, 130, ent(t-sh(4.68)-.1, .3))
        S.text(kk, "Schneider Electric", 210, 70, 'k', 56, WHITE, 'l', ent(t-sh(4.68), .3))
        if t >= sh(6.43): S.text(kk, "Je n'en ai pas encore", 210, 128, 'xb', 34, LAB_C, 'l', ent(t-sh(6.43), .3))
        if t >= sh(8.24):
            S.text(kk, "5 calculs avant d'acheter", ww/2, 232, 'k', 44, YEL2, 'c', ent(t-sh(8.24), .3))
            for i in range(5):
                ta = sh(8.6)+i*.28
                if t >= ta:
                    u = back((t-ta)/.35); x = ww/2+(i-2)*120; kk.save(); kk.translate(x, 322); kk.scale(u, u)
                    kk.arc(0, 0, 40, 0, 2*math.pi); col(kk, S.GD, .95); kk.fill(); S.text(kk, str(i+1), 0, 0, 'k', 48, S.INK, 'c', 1); kk.restore()
    card(cv, t, sh(4.68), d1, 450, 940, 400, sh(10.95))
    a3 = ent(t-sh(11.02), .3)*(1-ent(t-(T_['liege_a']-.25), .25))                         # invitation à enregistrer, dès le début
    if a3 > 0:
        plate(c, 540, 440, 940, 330, a3)
        k_ = t-sh(11.02); bob = 10*math.sin(max(0, k_-.4)*5)*math.exp(-max(0, k_-.4)*1.2)
        EMO.append(('🔖', 540, 350-bob, 104*back(k_/.35), a3))
        paint(c, "ENREGISTRE-LES", 540, 470, 58, YEL, a=a3*ent(k_, .3))
        paint(c, "pour tes actions", 540, 530, 34, CREAM, a=a3*ent(k_-.15, .3))
        paint(c, "Contenu pédagogique, pas un conseil en investissement", 540, 580, 22, CREAM, a=.85*a3)
def b_croissance(cv, c, t, k):
    etape(cv, t, sh(12.81), sh(19.60), 1, f"Est-ce qu'elle grandit{NB}?")
    def d(kk, ww, hh):                                                                    # ventes 2021 et 2025 en barres, puis la croissance annuelle moyenne
        base = 395; X = (170, 400); V_ = (28.9, 40.2); TA = (sh(14.84)+.1, sh(16.1)); vmax = 42
        for i in range(2):
            u = inout((t-TA[i])/.9)
            if u <= 0: continue
            hb = 275*V_[i]/vmax*u; x = X[i]
            g = cairo.LinearGradient(0, base-hb, 0, base); g.add_color_stop_rgba(0, *rgb('FFE27A'), .97); g.add_color_stop_rgba(1, *rgb('B97A12'), .97)
            rr(kk, x-68, base-hb, 136, hb, 14); kk.set_source(g); kk.fill()
            S.text(kk, f"{fr1(V_[i]*u)}{NB}Md€", x, base-hb-34, 'k', 40, WHITE, 'c', ent(t-TA[i], .3))
            S.text(kk, ('2021', '2025')[i], x, base+34, 'xb', 30, LAB_C, 'c', ent(t-TA[i], .3))
        if t > sh(17.14):                                                                 # flèche courbe et compteur
            u = inout((t-sh(17.14))/.6); kk.set_line_width(7); col(kk, GOLDL, .95)
            x0_, y0_ = 170, 395-275*28.9/42-80; x1_, y1_ = 400, 395-275*40.2/42-80
            kk.move_to(x0_, y0_); kk.curve_to(x0_+60, y0_-70, x1_-80, y1_-60, x0_+(x1_-x0_)*u, y0_+(y1_-y0_)*u); kk.stroke()
            v = 8.6*inout((t-sh(17.3))/1.0)
            S.text(kk, f"+{fr1(v)}{PC}", 735, 190, 'k', 96, S.GD, 'c', ent(t-sh(17.3), .3))
            S.text(kk, "par an en moyenne", 735, 262, 'xb', 32, WHITE, 'c', ent(t-sh(17.5), .3))
            S.text(kk, "(40,2 ÷ 28,9)^(1/4) − 1", 735, 322, 'sb', 28, LAB_C, 'c', .85*ent(t-sh(18.0), .3))
        S.text(kk, "Chiffre d'affaires de Schneider Electric", 735, 380, 'sb', 22, LAB_C, 'c', .75)
    card(cv, t, sh(14.84), d, 610, 980, 470, sh(19.60))
    etape(cv, t, sh(19.75), T_['registre_a'], 2, f"Il lui reste du cash{NB}?")
    def d2(kk, ww, hh):                                                                   # 100 pièces = 100 € de ventes ; il en reste 11,5
        S.text(kk, f"Sur 100{E_} de ventes", ww/2, 52, 'xb', 38, WHITE, 'c', ent(t-sh(22.07), .3))
        tf = sh(23.40)
        for i in range(100):
            r_, c_ = divmod(i, 20); x = 105+c_*39; y = 120+r_*40; ta = sh(22.07)+.1+i*.008
            if t < ta: continue
            keep = i < 12; a_ = ent(t-ta, .2)
            if not keep: a_ *= 1-.8*ent(t-tf-.2-(99-i)*.004, .3)
            part = .5 if i == 11 else 1
            kk.arc(x, y, 15, 0, 2*math.pi*part if i == 11 and t > tf+.3 else 2*math.pi); col(kk, S.GD if keep and t > tf else 'FFE27A', a_)
            if i == 11 and t > tf+.3: kk.line_to(x, y)
            kk.fill()
        if t > tf:
            v = 11.5*inout((t-tf-.2)/1.0)
            S.text(kk, f"{fr1(v, 2)}{E_}", ww/2-130, 368, 'k', 84, S.GD, 'c', ent(t-tf, .3))
            S.text(kk, "de trésorerie libre", ww/2+170, 368, 'xb', 36, WHITE, 'c', ent(t-tf-.3, .3))
        S.text(kk, "Flux de trésorerie libre 2025 : 4,6 Md€ ÷ ventes 40,2 Md€ = 11,5 %", ww/2, hh-24, 'sb', 22, LAB_C, 'c', .75)
    card(cv, t, sh(22.07), d2, 610, 980, 470, T_['registre_a'])
def b_dette(cv, c, t, k):
    etape(cv, t, sh(25.53), T_['liege_b'], 3, f"Combien elle doit{NB}?")
    def d(kk, ww, hh):
        base = 400; sc = 15.5 if t < sh(29.54) else lerp(15.5, 31.5, inout((t-sh(29.54))/.8))   # échelle : l'axe se dézoome quand PTC arrive
        H_ = 290
        u = inout((t-sh(26.72))/.8); hd = H_*14.9/sc*u                                 # dette nette
        rr(kk, 130, base-hd, 150, hd, 12); col(kk, 'D9D2E6', .95); kk.fill()
        S.text(kk, "Dette nette", 205, base+32, 'xb', 28, LAB_C, 'c', ent(t-sh(26.72), .3))
        S.text(kk, f"14,9{NB}Md€", 205, base-max(hd, 60)/2, 'k', 34 if hd > 90 else 28, S.INK, 'c', ent(t-sh(26.72), .3))
        if t > sh(29.54):                                                                 # obligations PTC qui tombent sur la pile
            ud = ent(t-sh(29.54)-.2, .5); hp = H_*15.1/sc; y0 = base-hd-hp-120*(1-ud)
            rr(kk, 130, y0, 150, hp-6, 12); col(kk, LOSS, .9*ud); kk.fill()
            S.text(kk, f"+15{NB}Md€", 205, y0+hp/2, 'k', 36, S.INK, 'c', ud)
        for i in range(4):                                                                # blocs « 1 an de cash » (4,6 Md€) empilés à côté
            ta = sh(27.73)+i*.35
            if t < ta: continue
            fr_ = min(1, 14.9/4.6-i); hb = H_*4.6/sc*fr_; ub = ent(t-ta, .35)
            yb = base-H_*4.6/sc*i-hb-60*(1-ub)
            rr(kk, 420, yb+3, 150, hb-6, 10); col(kk, S.GD, .92*ub); kk.fill()
            if fr_ >= 1: S.text(kk, f"1 an", 495, yb+hb/2, 'xb', 26, S.INK, 'c', ub)
        if t > sh(27.73):
            S.text(kk, "Flux libre annuel", 495, base+32, 'xb', 28, LAB_C, 'c', ent(t-sh(27.73), .3))
            S.text(kk, "≈ 3,2 ans", 770, 160, 'k', 72, S.GD, 'c', ent(t-sh(28.6), .3))
            S.text(kk, "de cash pour tout rembourser", 770, 220, 'xb', 26, WHITE, 'c', ent(t-sh(28.8), .3))
            S.text(kk, "14,9 ÷ 4,6", 770, 266, 'sb', 28, LAB_C, 'c', .85*ent(t-sh(29.0), .3))
        if t > sh(30.2):
            logo_c(kk, 'PTC', 665, 340, 72, ent(t-sh(30.2), .3))
            S.text(kk, "pour racheter PTC", 705, 340, 'xb', 28, LOSS, 'l', ent(t-sh(30.2), .3))
        S.text(kk, "Dette nette au 30/06/2026 ; obligations émises pour PTC : 6 Md€ + 10 Md$", ww/2, hh-24, 'sb', 22, LAB_C, 'c', .75)
    card(cv, t, sh(26.72), d, 610, 980, 520, T_['liege_b'])
def b_per(cv, c, t, k):
    etape(cv, t, sh(33.36), sh(53.40), 4, "Et surtout, le prix")
    t1 = sh(42.45)
    def d(kk, ww, hh):                                                                    # la division posée (test validé le 08/12)
        words = ['PER', '=', 'cours', '÷', 'bénéfice par action']
        x = ww/2-S.tw(kk, ' '.join(words), 'xb', 42)/2
        for i, wd in enumerate(words):
            u = ent(t-(sh(34.95)+.18*i), .3)
            S.text(kk, wd, x, 60+18*(1-u), 'xb', 42, GOLDL if wd == 'PER' else LAB_C, 'l', u)
            x += S.tw(kk, wd+' ', 'xb', 42)
        cx = 250; u1 = ent(t-sh(35.6), .35); u2 = inout((t-sh(35.95))/.4); u3 = ent(t-sh(36.3), .35)
        S.text(kk, f'228,05{NB}€', cx-60*(1-u1), 165, 'k', 78, WHITE, 'c', u1)
        S.text(kk, 'cours du 07/12/2026', cx, 218, 'sb', 28, LAB_C, 'c', .8*u1)
        if u2 > 0: col(kk, S.GD, .95); rr(kk, cx-185, 250, 370*u2, 8, 4); kk.fill()
        S.text(kk, f'8,59{NB}€', cx+60*(1-u3), 312, 'k', 78, WHITE, 'c', u3)
        S.text(kk, 'bénéfice par action 2025', cx, 366, 'sb', 28, LAB_C, 'c', .8*u3)
        S.text(kk, '=', 462, 255, 'k', 80, S.GD, 'c', ent(t-sh(38.4), .3))
        if t > sh(38.52):
            v = 26.5*inout((t-sh(38.52))/1.2); s_ = 1+.12*(back((t-sh(38.52)-1.2)/.35)-1) if t > sh(38.52)+1.2 else 1
            g = inout((t-sh(40.34))/.9)
            kk.save(); kk.translate(690, 258); kk.scale(s_, s_); S.text(kk, fr1(v), 0, -12*g, 'k', 140, S.GD, 'c', 1-g*.65); kk.restore()
            S.text(kk, 'fois les bénéfices 2025', 690, 340, 'sb', 30, LAB_C, 'c', .8*ent(t-sh(38.9), .3)*(1-g*.5))
            if g > 0:
                gg = ent(t-sh(40.34), .5)
                col(kk, GOLDL, .9*gg); kk.set_line_width(5); kk.move_to(690, 368); kk.line_to(690, 368+30*gg); kk.stroke()
                S.text(kk, '≈ 22', 690, 440-20*(1-gg), 'k', 96, GOLDL, 'c', gg)
                S.text(kk, 'attendu en 2026 (analystes)', 690, 500, 'sb', 28, LAB_C, 'c', .8*ent(t-sh(40.7), .3))
    card(cv, t, sh(34.95), d, 640, 980, 560, t1)
    t3 = sh(42.55)
    def d2(kk, ww, hh):                                                                   # règle croissance / value, définitions, puis l'OAT
        S.text(kk, "Croissance ou value ?", ww/2, 58, 'k', 50, WHITE, 'c', ent(t-t3-.1, .3))
        x0, x1, y = 70, ww-70, 250
        u = inout((t-t3-.2)/.6); col(kk, LAB_C, .85); rr(kk, x0, y-3, (x1-x0)*u, 6, 3); kk.fill()
        for v in range(0, 41, 5):
            xx = x0+(x1-x0)*v/40
            if (xx-x0)/(x1-x0) <= u:
                hh_ = 22 if v % 10 == 0 else 12; col(kk, LAB_C, .8); kk.rectangle(xx-1.5, y-hh_, 3, 2*hh_); kk.fill()
                if v % 10 == 0: S.text(kk, str(v), xx, y+50, 'sb', 30, LAB_C, 'c', .7)
        def cursor(val, name, kind, colr, tc, defi, tdef):
            uu = ent(t-tc, .5)
            if uu <= 0: return
            xx = x0+(x1-x0)*val/40*inout((t-tc)/.8)
            col(kk, colr, .98); kk.move_to(xx, y-14); kk.line_to(xx-18, y-46); kk.line_to(xx+18, y-46); kk.close_path(); kk.fill()
            S.text(kk, name, xx, y-128, 'xb', 40, colr, 'c', uu)
            S.text(kk, f'PER ≈ {val}', xx, y-82, 'sb', 30, LAB_C, 'c', .9*uu)
            if t > tdef:
                ud = ent(t-tdef, .35); yy = 358 if kind == 'croissance' else 402
                S.text(kk, defi, ww/2, yy, 'xb', 32, colr, 'c', ud)
        cursor(22, 'Schneider', 'croissance', S.GD, t3+.9, "Croissance : bénéfices en forte hausse", sh(43.4))
        cursor(7, 'TotalEnergies', 'value', SKYB, sh(46.97), "Value : entreprise mûre, gros dividende", sh(48.6))
        if t > sh(51.2):
            ua = ent(t-sh(51.2), .4)
            col(kk, 'FFFFFF', .18*ua); kk.rectangle(60, 440, ww-120, 2); kk.fill()
            S.text(kk, f"À l'envers : 100{E_} d'actions = 3,77{E_} de bénéfice par an", ww/2, 478, 'xb', 30, WHITE, 'c', ua)
            S.text(kk, f"100{E_} prêtés à l'État (OAT 10 ans) = 4,47{E_} par an", ww/2, 520, 'xb', 30, GOLDL, 'c', ent(t-sh(51.8), .4))
        S.text(kk, "PER estimés 2026 (consensus) · OAT au 07/12/2026", ww/2, hh-24, 'sb', 22, LAB_C, 'c', .75)
    card(cv, t, t3, d2, 640, 980, 580, T_['registre_b'])
def b_dividende(cv, c, t, k):
    etape(cv, t, sh(53.66), T_['tableau'], 5, "Enfin, le dividende")
    def d(kk, ww, hh):                                                                    # camembert : la moitié versée, la moitié gardée
        cx_, cy_, R = 250, 245, 150; u = inout((t-sh(55.25))/.8)
        col(kk, 'D9D2E6', .35); kk.arc(cx_, cy_, R, 0, 2*math.pi); kk.fill()
        ang = 2*math.pi*.49*u; kk.move_to(cx_, cy_); kk.arc(cx_, cy_, R, -math.pi/2, -math.pi/2+ang); kk.close_path(); col(kk, S.GD, .95); kk.fill()
        if t > sh(56.6):
            ua = ent(t-sh(56.6), .3)
            S.text(kk, "49 %", cx_+70, cy_-10, 'k', 40, S.INK, 'c', ua); S.text(kk, "versé", cx_+70, cy_+26, 'xb', 24, S.INK, 'c', ua)
            S.text(kk, "gardé", cx_-70, cy_+10, 'xb', 26, WHITE, 'c', ua)
        S.text(kk, f"4,20{E_} par action", 680, 120, 'k', 54, WHITE, 'c', ent(t-sh(55.25), .3))
        v = 1.84*inout((t-sh(55.4))/1.0)
        S.text(kk, f"{fr1(v)}{PC}", 680, 230, 'k', 100, S.GD, 'c', ent(t-sh(55.4), .3))
        S.text(kk, "du cours (4,20 ÷ 228,05)", 680, 300, 'xb', 28, LAB_C, 'c', ent(t-sh(55.8), .3))
        if t > sh(56.6): S.text(kk, "la moitié du bénéfice (4,20 ÷ 8,59)", 680, 360, 'xb', 28, LAB_C, 'c', ent(t-sh(56.6), .3))
        S.text(kk, "Dividende versé en 2026 au titre de 2025", ww/2, hh-24, 'sb', 22, LAB_C, 'c', .75)
    card(cv, t, sh(55.25), d, 610, 980, 470, T_['tableau'])
# ---------------- le graphique du cours, à la craie sur le tableau noir ----------------
_SER = None
def serie():
    global _SER
    if _SER is None:
        import csv as _csv; r = list(_csv.reader(open(f'{D}/cours_su.csv')))[1:]; _SER = [float(x[1]) for x in r]
    return _SER
GX0, GX1, GY0, GY1 = 230, 860, 430, 900; PMIN, PMAX = 200, 320       # cadre du graphique à l'écran (dans le tableau noir)
def gxy(i, p): s = serie(); return GX0+(GX1-GX0)*i/(len(s)-1), GY1-(GY1-GY0)*(p-PMIN)/(PMAX-PMIN)
def chalk_line(c, pts, w, colr=CHALK, a=1.0):
    if len(pts) < 2: return
    for dx, dy, al in ((0, 0, .95), (1.2, .8, .35), (-1, -1.1, .25)):
        c.move_to(pts[0][0]+dx, pts[0][1]+dy)
        for (x, y) in pts[1:]: c.line_to(x+dx, y+dy)
        c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); col(c, colr, al*a); c.stroke()
def bandeau(cv, t, t0, t1, l1, l2, c1=YEL2, c2=WHITE, mood='or'):
    """plaque du haut, au-dessus du tableau noir : une information à la fois"""
    def d(kk, ww, hh):
        S.text(kk, l1, ww/2, 50, 'k', 46, c1, 'c', ent(t-t0, .3))
        if l2: S.text(kk, l2, ww/2, 104, 'xb', 32, c2, 'c', ent(t-t0-.25, .3))
    card(cv, t, t0, d, 285, 940, 150 if l2 else 100, t1, mood=mood)
def b_prix(cv, c, t, k):
    etape(cv, t, sh(58.35), sh(60.45), '€', "Le prix change tout", cy=285)
    bandeau(cv, t, sh(60.52), sh(63.40), f"Acheté au plus haut : 311,00{E_}", "le 12/08/2026, à 36 fois les bénéfices")
    bandeau(cv, t, sh(63.50), sh(64.88), f"Le 07/12 : 228,05{E_} · −27{PC}", "hors dividende", c1='FFD0D0', mood='rouge')
    bandeau(cv, t, sh(64.93), sh(67.10), "Même entreprise, ventes record", f"3e trimestre 2026 : 11,5{NB}Md€, un record")
    bandeau(cv, t, sh(67.15), T_['fin'], f"Le point bas{NB}? 216,65{E_} le 25/11", f"qui l'avait vu venir{NB}?", c1='BFE6FF')
    s = serie(); n = len(s); a_ = 1-ent(t-(T_['fin']-.3), .3)
    if a_ <= 0: return
    ua = ent(t-T_['tableau']-.1, .4)*a_
    chalk_line(c, [(GX0, GY0-10), (GX0, GY1), (GX1+10, GY1)], 4, a=.8*ua)                # axes
    for p in (220, 260, 300):
        x, y = gxy(0, p); col(c, CHALK, .22*ua); c.rectangle(GX0, y-1, GX1-GX0, 2); c.fill(); paint(c, f"{p}{E_}", GX0-14, y, 24, CHALK, a=.85*ua, align='r')
    for i, lab in ((0, 'janv.'), (n//2, 'juin'), (n-1, 'déc.')): x, y = gxy(i, PMIN); paint(c, lab, x, GY1+30, 24, CHALK, a=.85*ua)
    u = inout((t-sh(58.5))/1.8); m = max(2, int(n*u))                                   # la courbe se trace
    chalk_line(c, [gxy(i, s[i]) for i in range(m)], 5, a=ua)
    ih = int(np.argmax(s)); il = int(np.argmin(s))
    if t > sh(60.52):                                                                     # point d'achat au plus haut
        x, y = gxy(ih, s[ih]); ub = back((t-sh(60.52))/.35)
        c.arc(x, y, 14*ub, 0, 2*math.pi); col(c, S.GD, a_); c.fill(); paint(c, f"311{E_}", x, y-36, 28, YEL, a=ent(t-sh(60.52), .3)*a_)
    if t > sh(62.64):                                                                     # flèche jusqu'au cours du 07/12
        x0, y0 = gxy(ih, s[ih]); x1, y1 = gxy(n-1, s[-1]); ua2 = inout((t-sh(62.64))/.7)
        arrow(c, x0+14, y0+12, x0+14+(x1-x0-14)*ua2, y0+12+(y1-y0-28)*ua2, ua2, colr=LOSS, wd=8)
        c.arc(x1, y1, 12, 0, 2*math.pi); col(c, CHALK, a_); c.fill()
        if t > sh(63.5): paint(c, f"−27{PC}", x1-40, (y0+y1)/2-10, 44, 'FFB0B0', a=ent(t-sh(63.5), .3)*a_, align='r')
    if t > sh(67.15):                                                                     # le point bas
        x, y = gxy(il, s[il]); ub = back((t-sh(67.15))/.35)
        c.arc(x, y, 12*ub, 0, 2*math.pi); col(c, SKYB, a_); c.fill(); paint(c, f"216,65{E_}", x-10, y+38, 24, 'BFE6FF', a=ent(t-sh(67.15), .3)*a_, align='r')
    paint(c, "Clôtures du 31/12/2025 au 07/12/2026", 540, GY1+66, 20, CHALK, a=.75*ua)
def b_fin(cv, c, t, k):
    def d(kk, ww, hh):
        S.text(kk, "Mes calculs = mon prix", ww/2, 70, 'k', 54, WHITE, 'c', ent(t-sh(69.89), .3))
        S.text(kk, "d'achat maximum", ww/2, 140, 'k', 54, YEL2, 'c', ent(t-sh(70.9), .3))
    card(cv, t, sh(69.89), d, 400, 900, 220, sh(72.85))
    a4 = ent(t-sh(72.95), .3)
    if a4 > 0:
        plate(c, 540, 420, 900, 290, a4)
        pop_text(c, f"ET TOI{NB}?", 540, 340, 78, t, sh(72.95), YEL, a=a4)
        pop_text(c, "QUELLE ACTION", 540, 430, 48, t, sh(73.62), CREAM, a=a4, maxw=860)
        pop_text(c, f"TE FAIT ENVIE{NB}?", 540, 490, 48, t, sh(74.0), CREAM, a=a4, maxw=860)
        if t > sh(74.86): EMO.append(('👇', 840, 340, 62*back((t-sh(74.86))/.35), a4))
    a5 = ent(t-sh(73.2), .4)
    if a5 > 0:
        plate(c, 540, 650, 900, 110, a5*.9)
        paint(c, "Contenu pédagogique, pas un conseil en investissement", 540, 632, 22, a=a5)
        paint(c, "Je ne détiens pas d'actions Schneider · sources en commentaire", 540, 670, 22, a=a5)
FNS = [b_accroche, b_croissance, b_dette, b_per, b_dividende, b_prix, b_fin]
SC = [(a, b, f, d) for (a, b, d), f in zip(BLOCS, FNS)]
def raw_bg(t):
    i = max(j for j, s_ in enumerate(SC) if t >= s_[0] or j == 0); a, b, f, dec = SC[i]
    img = decor_c(dec, t)
    cv = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
    global _CV, _T
    s, c = surface(); EMO.clear(); _CV = cv; _T = t; f(cv, c, t, max(0.0, t-a)); _CV = None; cv.alpha_composite(to_img(s))
    for (ch, x, y, sz, al) in EMO:
        if al > .01 and sz > 2:
            e = S.emoji(ch, int(sz)).copy()
            if al < .999: e.putalpha(Image.fromarray((np.asarray(e.getchannel('A')).astype(np.float32)*al).astype(np.uint8)))
            cv.alpha_composite(e, (int(x-e.width/2), int(y-e.height/2)))
    return np.asarray(cv.convert('RGB')).astype(np.float32)
XF = .3
def frame(t):
    for ta in IRIS:
        if ta-XF/2 <= t < ta+XF/2:
            k = inout((t-(ta-XF/2))/XF); arr = raw_bg(min(t, ta-1/FPS))*(1-k)+raw_bg(max(t, ta))*k; break
    else: arr = raw_bg(t)
    arr = coin_col(arr, t)
    fl = film(arr.copy(), t); arr = arr*.85+fl*.15
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    s, c = surface(); cap_c(c, t); out.alpha_composite(to_img(s))
    return out
def cap_c(c, t):
    for k, (a, b, s_, hl) in enumerate(V.CAPS):
        nxt = V.CAPS[k+1][0] if k+1 < len(V.CAPS) else DUR; end = min(nxt, b+.45)
        if a-.05 <= t < end:
            al = ease((t-a+.05)/.12)*(1-ease((t-(end-.12))/.12) if end-b > .1 or k+1 >= len(V.CAPS) else 1)
            S.caption(c, s_, hl=S.GD, a=al, y=1060); return
def events():
    ev = list(V.events()) + [(ta-XF/2, 'whoosh') for ta in IRIS]
    ev += [(.0, 'impact'), (sh(2.30), 'impact'), (sh(4.68), 'swish'), (sh(11.02), 'pop')] + [(sh(8.6)+i*.28, 'pop') for i in range(5)]
    for ta in (sh(12.81), sh(19.75), sh(25.53), sh(33.36), sh(53.66), sh(58.35)): ev.append((ta, 'swish'))
    ev += [(sh(17.3), 'tick'), (sh(23.40), 'glint'), (sh(29.54)+.5, 'impact'), (sh(38.52), 'tick'), (sh(40.34), 'pop'), (sh(51.2), 'glint')]
    ev += [(sh(55.4), 'tick'), (sh(60.52), 'pop'), (sh(63.5), 'impact'), (sh(67.15), 'pop'), (sh(69.89), 'glint'), (sh(72.95), 'impact')]
    return sorted(ev)
def main():
    if sys.argv[1] == 'info': print(DUR); return
    if sys.argv[1] == 'png':
        os.makedirs(f'{D}/prev', exist_ok=True)
        for ts in sys.argv[2:]: frame(float(ts)).convert('RGB').save(f'{D}/prev/c_{ts}.png')
        return
    out, a_, b_ = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '11', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for k in range(a_, min(b_, int(DUR*FPS))): ff.stdin.write(frame(k/FPS).convert('RGB').tobytes())
    ff.stdin.close(); ff.wait(); print('done', int(DUR*FPS))
if __name__ == '__main__': main()
