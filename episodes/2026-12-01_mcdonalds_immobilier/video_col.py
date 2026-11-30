"""McDonald's, un empire immobilier (01/12/2026) : décors réalistes Gemini (diner 1930), fil rouge : le burger qui cache les murs.
Comptoir (accroche), burger qui s'ouvre (réseau), coupe (exemple du Royaume-Uni, loyers), balance (marge), bureau aux clés (Sonneborn),
maquette (parc), registre (leçon, question) ; plaques de verre, Mister Coin debout sur le comptoir verni, intégré par lib/coin_integration.py.
Aides communes (verre, textes peints, pellicule) reprises du 26/11, partie propre à l'épisode à la fin du fichier.
usage : python3 video_col.py info | png t1 t2 … | video out.mp4 f0 f1   (APERCU=1 : décors d'origine, sans interpolation de Mister Coin)"""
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
    key = (int(x), int(y), int(w), int(h), mood); b = int(_T*12)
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
SC_PRICES = dict(apple=5.145e12, alphabet=3.43e12, netflix=234.9e9)  # capitalisations à la clôture du 24/11/2026 (sources.md)


# ======================================================================================================================
# Épisode du 01/12 : « McDonald's, un empire immobilier ». (Ce qui précède : aides communes reprises du 28/11.)
# ======================================================================================================================
sys.path.insert(0, f'{D}/../../lib')
import coin_integration as CI, json
T_ = V.T; sh = V.sh
SC_ORDER = [(0.0, 'comptoir'), (T_['ouvre'], 'burger_ouvre'), (T_['coupe'], 'burger_coupe'), (T_['balance'], 'balance'),
            (T_['bureau'], 'bureau_cles'), (T_['maquette'], 'maquette'), (T_['registre'], 'registre')]
BLOCS = [(a, (SC_ORDER[i+1][0] if i+1 < len(SC_ORDER) else V.DUR), d) for i, (a, d) in enumerate(SC_ORDER)]
BLOCS_MIX = BLOCS
# images source (vidéo Gemini, 24 i/s) montrées à chaque instant : on n'utilise que le début des travellings avant (les pieds restent dans le cadre)
KN = {('comptoir', 0.0): [(0.0, 0), (T_['ouvre'], 96)],
      ('burger_ouvre', T_['ouvre']): [(T_['ouvre'], 0), (12.8, 28), (15.4, 80), (T_['coupe'], 100)],      # le pain s'ouvre sur « …et souvent les murs »
      ('burger_coupe', T_['coupe']): [(T_['coupe'], 0), (18.3, 30), (19.8, 60), (T_['balance'], 128)],   # la coupe se révèle sur « sur cent livres de ventes »
      ('balance', T_['balance']): [(T_['balance'], 0), (T_['bureau'], 100)],
      ('bureau_cles', T_['bureau']): [(T_['bureau'], 0), (T_['maquette'], 118)],
      ('maquette', T_['maquette']): [(T_['maquette'], 0), (T_['registre'], 188)],
      ('registre', T_['registre']): [(T_['registre'], 0), (V.DUR, 76)]}
ZOOM = {'bureau_cles': 1.13}                       # agrandi depuis le haut, recadré au centre : le bureau descend sous les sous-titres
def bloc(t):
    i = max(j for j, (a, d) in enumerate(SC_ORDER) if t >= a or j == 0); a, d = SC_ORDER[i]
    b = SC_ORDER[i+1][0] if i+1 < len(SC_ORDER) else V.DUR
    return a, b, d
def src_f(d, a, t):
    k = KN[(d, a)]; return float(np.interp(t, [u for u, _ in k], [v for _, v in k]))
_CAPS = {}
def _orig(d, i):
    key = (d, i)
    if key not in _CAPS:
        if len(_CAPS) > 30: _CAPS.clear()
        cap = cv2.VideoCapture(f'{D}/decors/decor_{d}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); cap.release()
        _CAPS[key] = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
    return _CAPS[key]
def _zoom(g, z):
    if z <= 1: return g
    g = cv2.resize(g, (int(W*z), int(H*z)), interpolation=cv2.INTER_LINEAR); x0 = (g.shape[1]-W)//2; return g[:H, x0:x0+W]
def decor_c(name, t):
    """décor : vidéo Gemini agrandie (Lanczos, accentuation légère : décors réalistes, Real-ESRGAN « dessin animé » y dessinait des vermicelles)"""
    a, b, d = bloc(t); key = f'{d}_{a:.2f}'; i = int(round(max(0, t-a)*60))
    f = _RD.get(key, i) if os.path.exists(f'{D}/decors/hd/{key}.mp4') and not os.environ.get('APERCU') else None
    if f is None:
        s = src_f(d, a, t); i0 = int(s); u = s-i0
        g0 = _orig(d, i0).astype(np.float32); g = g0 if u < .02 else g0*(1-u)+_orig(d, min(i0+1, 239)).astype(np.float32)*u
        g = _zoom(cv2.resize(g, (W, H), interpolation=cv2.INTER_LANCZOS4), ZOOM.get(d, 1.0))
    else: g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2RGB), (W, H)).astype(np.float32)
    g = g+.35*(g-cv2.GaussianBlur(g, (0, 0), 1.2))
    return np.clip(g, 0, 255)
@functools.lru_cache(maxsize=1)
def _ledger_mask():
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (380, 560), (1080, 1330), 1, -1); return cv2.GaussianBlur(m, (0, 0), 25)

# ---------------- où se tiennent ses pieds : surfaces suivies (suivi_sols.py), maquette fixe ----------------
_TR = {}
def _track(name):
    if name not in _TR: _TR[name] = json.load(open(f'{D}/decors/sol_{name}.json'))
    return _TR[name]
SEAT = [(T_['coupe'], sh(24.5), 'burger_coupe_bord'), (T_['balance'], sh(38.95)-1.2, 'balance_bord')]   # assis au bord de l'assiette, puis du socle (30/11)
# clips assis de la banque (jambes pendantes), comme au 25/11 et au 26/11 : des pieds pendants au bas de la pièce, mesuré sur chaque clip
SEAT_DY = {'classique_parle_compte_doigts': 136, 'classique_loupe_parle': 154}
def seated(t): return next((n for (a, b, n) in SEAT if a <= t < b), None)
def ground(t):
    """(x, y des pieds ou du siège, échelle, bord avant de la surface ou None, reflet ?) au temps t"""
    a, b, d = bloc(t)
    if d == 'maquette': return 540.0, 1690.0, 1.0, None, True                        # avenue laquée, fixe au centre (la caméra recule le long)
    st = seated(t); s = src_f(d, a, t); tr = _track(st or ('balance_bord' if d == 'balance' else d)); P = np.asarray(tr['p']); i = int(np.clip(s, 0, len(P)-1.001)); u = s-i
    p = P[i]*(1-u)+P[min(i+1, len(P)-1)]*u; sc = float(np.interp(s, range(len(tr['s'])), tr['s']))
    z = ZOOM.get(d, 1.0); x, y = (p[0]-540)*z+540-(0 if st or d == 'balance' else 60), p[1]*z-(6 if d == 'balance' and not st else 0)                # debout : 60 px à gauche, sa main reste hors de la zone des boutons
    return x, y, 1+(sc-1)*.6, None, not st and d != 'balance'                                           # il grandit un peu avec le travelling, sans gros plan
IRIS = [a for (a, b, d) in BLOCS[1:]]
def feet(t):
    """pieds de Mister Coin : suivis sur la surface ; petit saut en arc au changement de décor"""
    for ta in IRIS+[sh(24.5)]:
        j0, j1 = ta-.3, ta+.3
        if j0 <= t < j1:
            u = inout((t-j0)/(j1-j0)); g0 = ground(j0-1e-3); g1 = ground(j1)
            x = lerp(g0[0], g1[0], u); yg = lerp(g0[1], g1[1], u); hgt = 90*math.sin(math.pi*u)
            return x, yg-hgt, lerp(g0[2], g1[2], u), (g0[1] if u < .5 else g1[1]), hgt, True
    g = ground(t); return (*g, False)

# ---------------- Mister Coin (repris du 28/11) ----------------
_POSE = {}
def _rx(t, X, Y):
    for (t0, clip, f0, f1), t1 in zip(V.RX, V.RX_FIN):
        if t0 <= t < t1:
            if clip not in _RXC: _RXC[clip] = VC.VeoCoin([(0.0, clip, 'une')], x=540, pieds=V.FEET, largeur_piece=170)
            fr = f0+(f1-f0)*(t-t0)/(t1-t0); r, al = _RXC[clip].layer((fr+.5)/24, X, Y); return r.astype(np.float32), al
    return None
def _layer24(t, X, Y):
    r = _rx(t, X, Y)
    if r is not None: return r
    rgb_, al = V.MC.layer(t, X, Y+V.MC.hop_dy(t)); return rgb_.astype(np.float32), al.astype(np.float32)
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
@functools.lru_cache(maxsize=1)
def _legs():
    """jambes pendantes de la pose « assis » (mister_coin/poses/assis.png) : bas de la pièce (trou entre les jambes au centre), largeur de la pièce"""
    im = np.asarray(Image.open(f'{D}/../../mister_coin/poses/assis.png').convert('RGBA')).astype(np.float32); a = im[..., 3]/255
    h, w = a.shape; wid = [(np.nonzero(a[y] > .5)[0]) for y in range(h)]
    cw = max((r.max()-r.min()) for r in wid[int(h*.15):int(h*.5)] if len(r))
    cols = np.nonzero(a[int(h*.35):int(h*.5)].max(0) > .5)[0]; cx = (cols.min()+cols.max())/2
    yb = next(y for y in range(int(h*.4), h) if a[y, int(cx)] < .5)
    return im, a, cx, yb, cw
def asseoir(C, A, y_seat, sc=1.0):
    """Mister Coin assis sur un bord : on garde le haut du clip (visage, bras, synchro) et on remplace ses jambes par des jambes pendantes ;
    le bas de la pièce est posé sur le bord (y_seat), les jambes passent devant la face du support."""
    m = A > .5; ys, xs = np.nonzero(m)
    if not len(ys): return C, A
    yc = int(np.median(ys)); row = np.nonzero(m[yc])[0]; cx = int(np.median(xs[(ys > yc-40) & (ys < yc+40)]))
    yb = next((y for y in range(yc, H) if not m[y, cx]), None)
    if yb is None: return C, A
    cw = 170*sc                                                                        # largeur de la pièce (largeur_piece de VeoCoin)
    im, la, lcx, lyb, lcw = _legs(); k = cw/lcw
    x0 = max(0, int(cx-.85*cw)); x1 = int(cx+.85*cw)
    A = A.copy(); A[yb+6:, x0:x1] = 0
    A[yb-8:yb+6, x0:max(x0, int(cx-.21*cw))] = 0; A[yb-8:yb+6, int(cx+.21*cw):x1] = 0          # hauts des anciennes jambes, de part et d'autre                                                   # jambes du clip effacées (sous la pièce, au centre)
    sub = im[int(lyb-14):, int(lcx-.40*lcw):int(lcx+.40*lcw)].copy(); q = int(.40*lcw-.22*lcw); sub[:60, :q, 3] = 0; sub[:60, -q:, 3] = 0   # sans le bout des gants de la pose
    sub = cv2.resize(sub, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); hh, ww = sub.shape[:2]
    L = np.zeros_like(C); LA = np.zeros_like(A); X0 = int(cx-ww/2); Y0 = int(yb-14*k)
    xa, ya, xb, yb2 = max(0, X0), max(0, Y0), min(W, X0+ww), min(H, Y0+hh)
    L[ya:yb2, xa:xb] = sub[ya-Y0:yb2-Y0, xa-X0:xb-X0, :3]; LA[ya:yb2, xa:xb] = sub[ya-Y0:yb2-Y0, xa-X0:xb-X0, 3]/255
    C = C*A[..., None]+L*(LA*(1-A))[..., None]; A2 = A+LA*(1-A); C = C/np.maximum(A2, 1e-4)[..., None]
    M = np.float32([[1, 0, 0], [0, 1, y_seat-yb]])
    return cv2.warpAffine(C, M, (W, H)), cv2.warpAffine(A2, M, (W, H))
HEAD = [0.0]
def coin_col(cv_rgb, t):
    x, y, sc, bord, reflet, saut = feet(t)
    st = seated(t) if not saut else None; ys = y
    if st: y = ys+(SEAT_DY['classique_parle_compte_doigts' if st == 'burger_coupe_bord' else 'classique_loupe_parle']-12)*sc   # la pièce repose sur le bord, les jambes pendent devant
    C, A = coin_layer(t, x, y)
    if abs(sc-1) > 1e-3:
        M = np.float32([[sc, 0, x*(1-sc)], [0, sc, y*(1-sc)]]); C = cv2.warpAffine(C, M, (W, H)); A = cv2.warpAffine(A, M, (W, H))
    rows = np.nonzero((A > .5).any(1))[0]; HEAD[0] = rows.min() if len(rows) else y-420
    yb = _pieds_bas(A, x)
    if saut:
        sol, hgt = bord, reflet
        if yb is not None and abs(yb-y) > 2: M = np.float32([[1, 0, 0], [0, 1, y-yb]]); C = cv2.warpAffine(C, M, (W, H)); A = cv2.warpAffine(A, M, (W, H))
        m = np.zeros((H, W), np.float32); k = 1-hgt/140
        cv2.ellipse(m, (int(x), int(sol)), (int(110*k), int(16*k)), 0, 0, 360, .55*k, -1); cv_rgb = cv_rgb*(1-cv2.GaussianBlur(m, (0, 0), 10)[..., None])
        return CI.integrer(cv_rgb, C, A, (x, y), sc, reflet=False, sol=max(0.0, 1-hgt/25))
    if st:
        return CI.integrer(cv_rgb, C, A, (x, ys), sc, reflet=False, sol=.55)
    C, A = CI.poser_au_sol(C, A, x, y)
    return CI.integrer(cv_rgb, C, A, (x, y), sc, bord_y=bord, reflet=reflet)

# ---------------- plaques de verre et bulles ----------------
SRC10K = "McDonald's, rapport annuel 2025"
def lines_card(cv, c, t, t0, t1, rows, cy=360, w=960, h=300, logo=None):
    """plaque de verre : lignes (texte, taille, couleur, t d'apparition, police) centrées ; logo = tuile à gauche"""
    def d(kk, ww, hh):
        n = len(rows); tot = sum(r[1]*1.32 for r in rows); y = hh/2-tot/2
        for (s_, sz, colr, ta, f) in rows:
            y += sz*1.32/2
            if t > ta: S.text(kk, s_, ww/2+(55 if logo else 0), y, f, sz, colr, 'c', ent(t-ta, .3))
            y += sz*1.32/2
    glass_card(cv, t, t0, d, cy=cy, w=w, h=h, t1=t1)
    if logo: tile(c, logo, 540-w/2+95, cy+30*(1-ent(t-t0, .45)), 110, t, t0+.15, a=1-ent(t-(t1-.3), .3) if t1 else 1)
def bubble(c, s_, t, t0, t1, side=-1):
    """bulle courte accrochée à Mister Coin (à côté de sa tête), jamais sur un texte important"""
    a = ent(t-t0, .2)*(1-ent(t-(t1-.2), .2))
    if a <= 0: return
    x, y = feet(t)[:2]; hy = HEAD[0] or y-420
    c.select_font_face('Inter Display', 0, 1); c.set_font_size(38); e = c.text_extents(s_); bw, bh = e.x_advance+56, 76
    bx = x+side*(150+bw/2); by = hy+40; sc = back((t-t0)/.35)
    c.save(); c.translate(bx, by); c.scale(sc, sc)
    rr(c, -bw/2+6, -bh/2+8, bw, bh, 34); c.set_source_rgba(0, 0, 0, .25*a); c.fill()
    c.move_to(-side*(bw/2-30), 10); c.line_to(-side*(bw/2+34), 46); c.line_to(-side*(bw/2-60), 30); col(c, 'FFFFFF', a); c.fill()
    rr(c, -bw/2, -bh/2, bw, bh, 34); col(c, 'FFFFFF', a); c.fill()
    c.move_to(-e.x_advance/2, 13); c.text_path(s_); col(c, '1B1B1B', a); c.fill(); c.restore()
def bars_card(cv, c, t, t0, t1, cy=380):
    """loyers contre ventes des restaurants en propre, à même échelle"""
    def d(kk, ww, hh):
        k = t-t0; L = ww-430
        S.text(kk, "EN 2025", ww/2+50, 46, 'xb', 30, S.ICE, 'c', .95*ent(k, .3), 4)
        for j, (lab, v, ta, c0, c1) in enumerate((("Loyers des franchisés", 9.5, sh(26.05), 'FFE27A', 'B97A12'),
                                                  ("Ventes de ses restaurants", 8.8, sh(28.43), 'FFFFFF', 'BDB6C8'))):
            y = 100+j*112; u = inout((t-ta)/1.2); bw = L*v/9.5*u
            if t > ta:
                S.text(kk, lab, 170, y, 'sb', 30, WHITE, 'l', ent(t-ta, .3))
                if bw > 4:
                    rr(kk, 170, y+18, bw, 46, 12); g = cairo.LinearGradient(0, y+18, 0, y+64)
                    for st, cc in ((0, c0), (1, c1)): r_, g_, b_ = rgb(cc)[:3]; g.add_color_stop_rgba(st, r_, g_, b_, .96)
                    kk.set_source(g); kk.fill()
                S.text(kk, f"{num(v*u, 1)}{NB}Md€", 170+bw+14, y+42, 'a', 40, c0 if j == 0 else WHITE, 'l', ent(t-ta, .3))
        S.text(kk, SRC10K, ww/2, hh-24, 'sb', 22, S.ICE, 'c', .7*ent(k-.3, .3))
    glass_card(cv, t, t0, d, cy=cy, w=980, h=330, t1=t1)
    tile(c, 'MCD', 540-490+85, cy-112+30*(1-ent(t-t0, .45)), 96, t, t0+.15, a=1-ent(t-(t1-.3), .3))
def keep_card(cv, c, t, t0, t1, cy=380):
    def d(kk, ww, hh):
        k = t-t0
        S.text(kk, "SUR 100 € ENCAISSÉS, IL GARDE", ww/2+50, 50, 'xb', 30, S.ICE, 'c', .95*ent(k, .3), 3)
        for j, (v, lab, ta, colr) in enumerate(((84, "venus des franchisés", sh(33.25), S.GD), (15, "vendus dans ses restaurants", sh(37.86), WHITE))):
            x = ww/2+50+(j*2-1)*215; u = inout((t-ta)/.9)
            if t > ta-.9:
                S.text(kk, f"{int(round(v*u))}{NB}€", x, 150, 'a', 92, colr, 'c', ent(t-ta+.9, .3))
                S.text(kk, lab, x, 222, 'sb', 28, WHITE, 'c', .92*ent(t-ta+.9, .3))
        if t > sh(38.0): S.text(kk, "plus de 90 % de sa marge vient des franchisés", ww/2, hh-58, 'sb', 28, S.GD, 'c', ent(t-sh(38.0), .3))
        S.text(kk, SRC10K+" · calcul Actions_Bénéfices", ww/2, hh-22, 'sb', 22, S.ICE, 'c', .7*ent(k-.3, .3))
    glass_card(cv, t, t0, d, cy=cy, w=980, h=340, t1=t1)
    tile(c, 'MCD', 540-490+85, cy-115+30*(1-ent(t-t0, .45)), 96, t, t0+.15, a=1-ent(t-(t1-.3), .3))

def b_comptoir(cv, c, t, k):
    a = ent(t, .3)*(1-ent(t-2.85, .3))
    if a > 0:
        plate(c, 540, 380, 980, 330, a)
        pop_text(c, "TU PENSAIS QUE McDONALD'S", 540, 290, 54, t, .05, CREAM, a=a, maxw=900)
        pop_text(c, "GAGNAIT SON ARGENT", 540, 375, 66, t, .7, YEL, a=a, maxw=900)
        pop_text(c, f"AVEC LES BURGERS{NB}?", 540, 465, 66, t, 1.5, YEL, a=a, maxw=900)
    a2 = ent(t-5.2, .3)*(1-ent(t-(T_['ouvre']-.15), .3))
    if a2 > 0:                                                                            # invitation : grande, trois pictos en rebond (25/11)
        plate(c, 540, 400, 960, 300, a2)
        for i, (e, lab) in enumerate((('❤️', 'AIME'), ('🔖', 'ENREGISTRE'), ('↗️', 'PARTAGE'))):
            x = 540+(i-1)*300; k_ = t-(5.25+i*.3)
            if k_ > 0:
                bob = 10*math.sin(max(0, k_-.4)*5)*math.exp(-max(0, k_-.4)*1.2)
                EMO.append((e, x, 365-bob, 96*back(k_/.35), a2)); paint(c, lab, x, 470, 34, YEL if i == 1 else CREAM, a=a2*ent(k_, .3))
def b_ouvre(cv, c, t, k):
    def d(kk, ww, hh):
        k_ = t-8.1; u = inout((t-8.4)/1.3); v = 45356*u
        S.text(kk, "RESTAURANTS McDONALD'S", ww/2+50, 50, 'xb', 30, S.ICE, 'c', .95*ent(k_, .3), 3)
        S.text(kk, num(round(v)), ww/2+50, 140, 'a', 104, S.GD, 'c', ent(k_, .3))
        if t > 10.25: S.text(kk, "dont environ 95 % tenus par des franchisés", ww/2+50, 218, 'sb', 30, WHITE, 'c', ent(t-10.25, .3))
        S.text(kk, "fin 2025 · "+SRC10K, ww/2, hh-24, 'sb', 22, S.ICE, 'c', .7*ent(k_-.3, .3))
    glass_card(cv, t, 8.1, d, cy=330, w=960, h=300, t1=12.9)
    tile(c, 'MCD', 540-480+90, 330-75+30*(1-ent(t-8.1, .45)), 100, t, 8.25, a=1-ent(t-12.6, .3))
    a = ent(t-15.38, .3)*(1-ent(t-(T_['coupe']-.15), .3))
    if a > 0: plate(c, 540, 330, 560, 130, a); pop_text(c, "ET LES MURS", 500, 330, 60, t, 15.38, YEL, a=a); EMO.append(('🏠', 750, 330, 70*back((t-15.38)/.35), a))
def b_coupe(cv, c, t, k):
    t1 = sh(24.5)
    lines_card(cv, c, t, 16.9, t1, [("AU ROYAUME-UNI", 30, S.ICE, 16.9, 'xb'), ("Sur 100 £ de ventes du franchisé", 40, WHITE, 18.35, 'sb'),
                                    ("5 £ de redevance", 54, S.GD, 19.8, 'a'), ("8 à 18 £ de loyer", 54, S.GD, 22.3, 'a'),
                                    ("ventes hors taxes, 2025 · bail de 20 ans · McDonald's UK", 22, S.ICE, 18.35, 'sb')], cy=360, w=980, h=380)
    bars_card(cv, c, t, sh(24.65), T_['balance']+.1)
def b_balance(cv, c, t, k):
    keep_card(cv, c, t, T_['balance']+.05, T_['bureau']+.1)
def b_bureau(cv, c, t, k):
    t0 = T_['bureau']+.05
    def d(kk, ww, hh):
        k_ = t-t0
        S.text(kk, "HARRY SONNEBORN", ww/2, 52, 'xb', 32, S.ICE, 'c', .95*ent(k_, .3), 4)
        S.text(kk, "premier président de McDonald's (1959-1967)", ww/2, 96, 'sb', 28, WHITE, 'c', .9*ent(k_-.2, .3))
        if t > sh(42.72):
            S.text(kk, "« Nous ne sommes pas vraiment", ww/2, 172, 'a', 46, S.GD, 'c', ent(t-sh(42.72), .3))
            S.text(kk, "dans la restauration,", ww/2, 228, 'a', 46, S.GD, 'c', ent(t-sh(43.6), .3))
        if t > sh(44.78): S.text(kk, "nous sommes dans l'immobilier. »", ww/2, 290, 'a', 46, YEL, 'c', ent(t-sh(44.78), .3))
        S.text(kk, "propos rapportés (J. F. Love, Behind the Arches, 1986)", ww/2, hh-24, 'sb', 22, S.ICE, 'c', .7*ent(t-sh(42.72), .3))
    glass_card(cv, t, t0, d, cy=330, w=1000, h=370, t1=T_['maquette']+.1)
def b_maquette(cv, c, t, k):
    t0 = T_['maquette']+.05; tb = sh(52.0)
    lines_card(cv, c, t, t0, tb, [("CE QUE McDONALD'S POSSÈDE", 30, S.ICE, t0, 'xb'), ("80 % des bâtiments", 60, S.GD, sh(47.4), 'a'),
                                  ("56 % des terrains", 60, S.GD, sh(49.6), 'a'), ("de ses restaurants · marchés gérés en direct · fin 2025", 22, S.ICE, sh(47.4), 'sb')],
               cy=330, w=980, h=340, logo='MCD')
    lines_card(cv, c, t, tb, T_['registre']+.1, [("DANS SES COMPTES", 30, S.ICE, tb, 'xb'), (f"25,8{NB}Md€", 96, S.GD, tb+.1, 'a'),
                                                 ("terrains et bâtiments, au prix d'achat, après amortissement", 26, WHITE, tb+.3, 'sb'),
                                                 (SRC10K+" · 1 € = 1,0957 $ (BCE, 27/11/2026)", 22, S.ICE, tb+.3, 'sb')], cy=330, w=980, h=320, logo='MCD')
def b_registre(cv, c, t, k):
    t0 = T_['registre']+.05
    lines_card(cv, c, t, t0, sh(60.45), [("LA LEÇON", 32, S.ICE, t0, 'xb'), ("Le produit qu'on voit", 54, WHITE, sh(55.17), 'a'),
                                         ("n'est pas forcément", 54, WHITE, sh(55.9), 'a'), ("ce qui rapporte", 60, YEL, sh(56.9), 'a')], cy=340, w=960, h=330)
    lines_card(cv, c, t, sh(60.5), sh(62.5), [("FICHE COMPLÈTE McDONALD'S", 46, S.GD, sh(60.5), 'a'), ("bientôt sur le profil", 34, WHITE, sh(60.8), 'sb')],
               cy=340, w=960, h=200)
    a = ent(t-sh(62.55), .3)
    if a > 0:
        plate(c, 540, 380, 1000, 330, a)
        pop_text(c, f"ET TOI{NB}?", 540, 290, 88, t, sh(62.55), YEL, a=a)
        pop_text(c, "TU CONNAIS UNE ENTREPRISE", 540, 390, 44, t, sh(63.2), CREAM, a=a, maxw=900)
        pop_text(c, f"QUI GAGNE SON ARGENT AILLEURS{NB}?", 540, 450, 44, t, sh(64.4), CREAM, a=a, maxw=900)
    a3 = ent(t-(V.DUR-2.4), .4)
    if a3 > 0:
        plate(c, 540, 640, 1000, 110, a3*.9)
        paint(c, "Sources : McDonald's, rapport annuel 2025 (10-K) et site franchise UK", 540, 620, 24, a=a3)
        paint(c, "Contenu pédagogique, pas un conseil en investissement.", 540, 660, 24, a=a3)
FN = {'comptoir': b_comptoir, 'burger_ouvre': b_ouvre, 'burger_coupe': b_coupe, 'balance': b_balance, 'bureau_cles': b_bureau,
      'maquette': b_maquette, 'registre': b_registre}
SC = [(a, b, FN[d], d) for (a, b, d) in BLOCS]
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
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    s, c = surface(); cap_c(c, t)
    i = max(j for j, s_ in enumerate(SC) if t >= s_[0] or j == 0); a, b, f, dec = SC[i]
    if dec == 'burger_coupe': bubble(c, "Ah ouais, quand même !", t, 30.95, 32.4, side=-1)
    if dec == 'maquette': bubble(c, "Le roi du loyer !", t, sh(52.6), T_['registre']-.1, side=-1)
    out.alpha_composite(to_img(s))
    return out
def cap_c(c, t):
    for k, (a, b, s_, hl) in enumerate(V.CAPS):
        nxt = V.CAPS[k+1][0] if k+1 < len(V.CAPS) else DUR; end = min(nxt, b+.45)
        if a-.05 <= t < end:
            al = ease((t-a+.05)/.12)*(1-ease((t-(end-.12))/.12) if end-b > .1 or k+1 >= len(V.CAPS) else 1)
            yc = 780 if T_['coupe']+.2 <= t < sh(24.5) else (740 if T_['balance'] <= t < T_['bureau'] else 1060)   # coupe, balance : sous-titres plus haut (cave visible, Mister Coin assis)
            S.caption(c, s_, hl=S.GD, a=al, y=yc); return
def main():
    if sys.argv[1] == 'info': print(DUR_TOTAL); return
    if sys.argv[1] == 'png':
        os.makedirs(f'{D}/prev', exist_ok=True)
        for ts in sys.argv[2:]: frame(float(ts)).convert('RGB').save(f'{D}/prev/c_{ts}.png')
        return
    out, a_, b_ = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '11', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for k in range(a_, min(b_, int(DUR_TOTAL*FPS))): ff.stdin.write(frame(k/FPS).convert('RGB').tobytes())
    ff.stdin.close(); ff.wait(); print('done', int(DUR_TOTAL*FPS))
if __name__ == '__main__': main()
def events():
    ev = list(V.events()) + [(ta-XF/2, 'whoosh') for ta in IRIS]
    ev += [(.05, 'swish'), (5.25, 'pop'), (5.55, 'pop'), (5.85, 'pop'), (8.4, 'tick'), (9.7, 'impact'), (15.38, 'pop'),
           (18.35, 'pop'), (19.8, 'impact'), (22.3, 'impact'), (sh(26.05), 'tick'), (sh(26.05)+1.2, 'impact'), (sh(28.43), 'tick'), (sh(28.43)+1.2, 'impact'),
           (30.95, 'pop'), (sh(33.25)-.9, 'tick'), (sh(33.25), 'impact'), (sh(37.86)-.9, 'tick'), (sh(37.86), 'impact'), (sh(38.0), 'glint'),
           (sh(42.72), 'pop'), (sh(44.78), 'glint'), (sh(47.4), 'pop'), (sh(49.6), 'pop'), (sh(52.0), 'impact'), (sh(52.6), 'pop'),
           (sh(55.17), 'pop'), (sh(56.9), 'glint'), (sh(60.5), 'pop'), (sh(62.55), 'impact')]
    return sorted(ev)
