"""Les 5 pièges qui visent ta génération (08/12/2026) ; ancien en-tête : Comment mes parents investissaient (06/12/2026), décors réalistes en Technicolor,
fil rouge : le ponton de pêche au crépuscule. Ponton (accroche), cinq appâts dorés qui pivotent et montrent leur hameçon
(enveloppe, parchemin, coffret, balance, masque), puis le phare qui s'allume (réflexes de vérification, question finale). Aides communes reprises du 05/12, partie propre à l'épisode à la fin du fichier.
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
# Épisode du 08/12 : « Les 5 pièges qui visent ta génération ». (Ce qui précède : aides communes.)
# ======================================================================================================================
sys.path.insert(0, f'{D}/../../lib')
import coin_integration as CI, json
T_ = V.T; sh = V.sh; DUR = V.DUR
NOMS = ['ponton', 'appat_enveloppe', 'appat_parchemin', 'appat_coffret', 'appat_balance', 'appat_masque', 'phare']
SC_ORDER = [(0.0, 'ponton'), (T_['enveloppe'], 'appat_enveloppe'), (T_['parchemin'], 'appat_parchemin'), (T_['coffret'], 'appat_coffret'),
            (T_['balance'], 'appat_balance'), (T_['masque'], 'appat_masque'), (T_['phare'], 'phare')]
# images source (vidéo Veo, 24 i/s) montrées à chaque instant : enveloppe arrêtée avant qu'elle dérive au centre (image 170),
# coffret arrêté avant que l'hameçon descende vers Mister Coin (image 150) ; le phare est étiré jusqu'à la fin
KN = {('ponton', 0.0): [(0.0, 0), (T_['enveloppe'], 239)],
      ('appat_enveloppe', T_['enveloppe']): [(T_['enveloppe'], 0), (T_['parchemin'], 170)],
      ('appat_parchemin', T_['parchemin']): [(T_['parchemin'], 0), (T_['coffret'], 110)],
      ('appat_coffret', T_['coffret']): [(T_['coffret'], 0), (T_['balance'], 150)],
      ('appat_balance', T_['balance']): [(T_['balance'], 0), (T_['masque'], 239)],
      ('appat_masque', T_['masque']): [(T_['masque'], 0), (T_['phare'], 239)],
      ('phare', T_['phare']): [(T_['phare'], 0), (DUR, 72)]}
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
BORD = {}                                                                                   # planches du ponton jusqu'au bas de l'image : pas de bord
def ground(t):
    a, b, d = bloc(t)
    s = src_f(d, a, t); tr = _track(d)
    p = _interp_track(tr['p'], s-tr['i0']); sc = float(np.interp(s-tr['i0'], range(len(tr['s'])), tr['s']))
    sc = 1+(sc-1)*.3                                                                      # il grandit à peine avec le travelling : taille quasi constante
    return p[0], p[1], sc, (p[1]+BORD[d]*sc if d in BORD else None), REFLET[d]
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

# ---------------- chiffres (sources.md) ----------------
LAB_C = 'EEF1F6'
def hbars(cv, t, t0, head, rows, foot, cy=560, w=980, h=520, t1=None, vmax=None):
    """barres horizontales sur une plaque de verre : rows = [(t_apparition, libellé, sous-libellé, valeur, texte de la valeur, couleurs)]"""
    vm = vmax or max(r[3] for r in rows)
    def d(kk, ww, hh):
        S.text(kk, head, ww/2, 50, 'xb', 30, LAB_C, 'c', .95, 2)
        X0, X1 = 60, ww-60; n = len(rows); step = (hh-150)/n
        for i, (ta, lab, sub, v, vt, cc) in enumerate(rows):
            if t < ta: continue
            y = 120+i*step; al = ent(t-ta, .3); u = inout((t-ta)/.9)
            S.text(kk, lab, X0, y, 'xb', 32, WHITE, 'l', al)
            if sub: S.text(kk, sub, X0, y+34, 'sb', 22, LAB_C, 'l', .8*al)
            bw = max(6, (X1-X0-190)*v/vm*u); yb = y+(58 if sub else 40)
            rr(kk, X0, yb, bw, 34, 10); g = cairo.LinearGradient(0, yb, 0, yb+34)
            for st, c_ in ((0, cc[0]), (1, cc[1])): r_, g_, b_ = rgb(c_)[:3]; g.add_color_stop_rgba(st, r_, g_, b_, .95*al)
            kk.set_source(g); kk.fill()
            S.text(kk, vt, X0+bw+18, yb+17, 'k', 42, cc[0], 'l', al)
        if foot: S.text(kk, foot, ww/2, hh-28, 'sb', 20, LAB_C, 'c', .75)
    glass_card(cv, t, t0, d, cy=cy, w=w, h=h, t1=t1)
def liste(cv, t, t0, head, rows, cy=520, w=960, t1=None, foot=None):
    """liste à pictos : rows = [(t_apparition, émoji, texte, couleur)] ; émojis Noto posés par EMO, lignes en fondu"""
    h = 120+len(rows)*96+(40 if foot else 0); k = t-t0
    def d(kk, ww, hh):
        S.text(kk, head, ww/2, 52, 'xb', 30, LAB_C, 'c', .95, 2)
        for i, (ta, e, txt, cc) in enumerate(rows):
            if t < ta: continue
            S.text(kk, txt, 150, 128+i*96, 'xb', 40, cc, 'l', ent(t-ta, .3))
        if foot: S.text(kk, foot, ww/2, hh-28, 'sb', 20, LAB_C, 'c', .75)
    glass_card(cv, t, t0, d, cy=cy, w=w, h=h, t1=t1)
    a = ent(k, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1); top = cy+30*(1-ent(k, .45))-h/2
    for i, (ta, e, txt, cc) in enumerate(rows):
        if t > ta and a > .01: EMO.append((e, 540-w/2+92, top+128+i*96, 60*back((t-ta)/.35), a))

# ---------------- plaques de l'épisode (dans le ciel, entre y = 200 et y = 660 : les appâts pendent juste en dessous) ----------------
LAB_C = 'EEF1F6'; RED_F = 'FF8A8A'
def card(cv, t, t0, draw, cy, w, h, t1=None, cx=540):
    k = t-t0
    if k <= 0: return
    a = ent(k, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1)
    if a <= 0: return
    f = lambda x: S.tp(x, w, h, draw, cx, cy+30*(1-ent(k, .45)), 'or', rx=round(.05+.25*(1-ent(k, .45)), 3), bev=26)
    if a < .999: return _fade(cv, f, a)
    f(cv)
def titre(c, t, t0, t1, n, nom, cy=285):
    """bandeau du piège : « PIÈGE N°x » puis son nom"""
    a = ent(t-t0, .3)*(1-ent(t-(t1-.25), .3))
    if a <= 0: return
    plate(c, 540, cy, 980, 160, a)
    pop_text(c, f"PIÈGE N°{n}", 540, cy-38, 30, t, t0, CREAM, a=a)
    pop_text(c, nom, 540, cy+24, 58, t, t0+.25, YEL, a=a, maxw=900)
def alertes(cv, t, t0, rows, cy=525, t1=None, w=980, cx=540, size=40, sub=None):
    """drapeaux rouges : rows = [(t_apparition, émoji, texte)] ; une ligne par signal d'alerte"""
    n = len(rows); h = 56+n*70+(34 if sub else 0); k = t-t0
    def d(kk, ww, hh):
        for i, (ta, e, txt) in enumerate(rows):
            if t >= ta: S.text(kk, txt, 112, 62+i*70, 'xb', size, WHITE, 'l', ent(t-ta, .3))
        if sub: S.text(kk, sub, ww/2, hh-26, 'sb', 20, LAB_C, 'c', .75)
    card(cv, t, t0, d, cy, w, h, t1, cx)
    a = ent(k, .35)*(1-ent(t-(t1-.3), .3) if t1 else 1); top = cy+30*(1-ent(k, .45))-h/2
    for i, (ta, e, txt) in enumerate(rows):
        if t > ta and a > .01: EMO.append((e, cx-w/2+60, top+62+i*70, 42*back((t-ta)/.35), a))
def chiffre(cv, t, t0, big, line, sub, cy=525, t1=None, w=980, h=250, cx=540, bsize=80, colr='FFE27A', t_line=None):
    def d(kk, ww, hh):
        S.text(kk, big, ww/2, 78, 'k', bsize, colr, 'c', 1)
        if t >= (t_line or t0): S.text(kk, line, ww/2, 158, 'xb', 36, WHITE, 'c', ent(t-(t_line or t0), .3))
        if sub: S.text(kk, sub, ww/2, hh-28, 'sb', 20, LAB_C, 'c', .75)
    card(cv, t, t0, d, cy, w, h, t1, cx)

# ---------------- scènes ----------------
def b_ponton(cv, c, t, k):
    a0 = (1 if t < .3 else 1)*(1-ent(t-2.45, .25))                                           # image 0 : le titre de l'épisode
    if a0 > 0:
        plate(c, 540, 400, 980, 280, a0)
        paint(c, "LES 5 PIÈGES", 540, 345, 76, YEL, a=a0)
        paint(c, "QUI VISENT TA GÉNÉRATION", 540, 440, 46, CREAM, a=a0)
        EMO.append(('🎣', 905, 300, 70, a0))
    a = ent(t-2.55, .25)*(1-ent(t-(sh(6.40)), .3))                                          # le lien avec la vidéo d'hier
    if a > 0:
        plate(c, 540, 400, 980, 280, a)
        paint(c, "HIER", 540, 320, 34, CREAM, a=a)
        for i, (ta, e, lab) in enumerate(((2.75, '📚', "S'INFORMER"), (4.35, '⚖️', "COMPARER"), (5.3, '🎯', "CHOISIR"))):
            if t > ta:
                x = 540+(i-1)*320; EMO.append((e, x, 395, 64*back((t-ta)/.35), a)); pop_text(c, lab, x, 470, 40, t, ta, YEL, a=a)
    a2 = ent(t-sh(6.64), .3)*(1-ent(t-sh(9.85), .3))                                       # le revers
    if a2 > 0:
        plate(c, 540, 400, 980, 260, a2)
        pop_text(c, f"LE REVERS{NB}?", 540, 360, 80, t, sh(6.64), YEL, a=a2)
        if t > sh(8.20): pop_text(c, "les arnaqueurs l'ont compris aussi", 540, 450, 40, t, sh(8.20), CREAM, a=a2, maxw=900)
        if t > sh(6.9): EMO.append(('🎣', 905, 300, 70*back((t-sh(6.9))/.35), a2))
    def d(kk, ww, hh):                                                                     # repère choc, tenu pendant le silence
        S.text(kk, f"57{NB}%", ww/2, 92, 'k', 120, 'FFE27A', 'c', 1)
        S.text(kk, "des victimes d'arnaques crypto", ww/2, 192, 'xb', 38, WHITE, 'c', 1)
        if t >= sh(12.02): S.text(kk, "ont moins de 35 ans", ww/2, 242, 'xb', 44, 'FFE27A', 'c', ent(t-sh(12.02), .3))
        if t >= sh(12.6): S.text(kk, "alors qu'ils ne sont qu'un adulte sur quatre", ww/2, 298, 'sb', 28, LAB_C, 'c', ent(t-sh(12.6), .3))
        S.text(kk, "Étude Audirep pour l'AMF, publiée le 02/12/2026", ww/2, hh-28, 'sb', 20, LAB_C, 'c', .75)
    card(cv, t, sh(9.91), d, 430, 980, 400, t1=sh(13.65))
    a3 = ent(t-sh(13.69), .3)*(1-ent(t-(T_['enveloppe']-.2), .3))                          # invitation au partage
    if a3 > 0:
        plate(c, 540, 420, 980, 300, a3)
        for i, (e, lab, sub) in enumerate((('📤', 'ENVOIE-LA', 'à ton pote qui suit des traders'), ('🔖', 'ENREGISTRE', 'avant de te faire avoir'))):
            x = 540+(i-.5)*460; k_ = t-(sh(13.75)+i*.8)
            if k_ > 0:
                bob = 10*math.sin(max(0, k_-.4)*5)*math.exp(-max(0, k_-.4)*1.2)
                EMO.append((e, x, 360-bob, 96*back(k_/.35), a3)); paint(c, lab, x, 455, 40, YEL, a=a3*ent(k_, .3))
                paint(c, sub, x, 505, 24, CREAM, a=a3*ent(k_-.1, .3))
def b_enveloppe(cv, c, t, k):
    titre(c, t, sh(16.14), T_['parchemin'], 1, "LE FAUX CONSEILLER")
    alertes(cv, t, sh(18.64), [(sh(18.64), '🚩', "Il t'écrit en premier, en privé"), (sh(20.56), '🚩', "Il t'emmène sur une messagerie"),
                               (sh(21.83), '🚩', "Il te presse de décider vite")], cy=520, t1=T_['parchemin'])
def b_parchemin(cv, c, t, k):
    titre(c, t, T_['parchemin']+.05, T_['coffret'], 2, "LA FORMATION AU TRADING")
    chiffre(cv, t, sh(25.91), f"89{NB}%", "des particuliers perdants sur le Forex", "Étude AMF sur 15 000 clients, 2009 à 2012",
            cy=520, h=230, t1=sh(29.80), t_line=sh(27.74))
    alertes(cv, t, sh(29.86), [(sh(29.86), '🚩', "Recruter tes amis = une pyramide"), (sh(32.82), '🔺', "Comme un Ponzi : les nouveaux"),
                               (sh(34.11), '💸', "paient les anciens")], cy=520, t1=T_['coffret'], sub="Mise en garde de l'AMF sur les formations au trading")
def b_coffret(cv, c, t, k):
    titre(c, t, sh(36.13), T_['balance'], 3, "LE RENDEMENT GARANTI")
    chiffre(cv, t, sh(38.23), f"Plus en 1 mois qu'un livret en 1 an{NB}?", "promesse relevée par l'AMF dans de faux articles", None,
            cy=500, h=190, t1=sh(41.55), bsize=44, colr=WHITE, t_line=sh(39.6))
    alertes(cv, t, sh(41.60), [(sh(41.60), '🚩', "Haut rendement sans risque :"), (sh(41.95), '❌', "ça n'existe pas")], cy=500, t1=T_['balance'])
def b_balance(cv, c, t, k):
    titre(c, t, sh(43.38), T_['masque'], 4, "LA CRYPTO À EFFET DE LEVIER")
    chiffre(cv, t, sh(46.07), "LEVIER ×100", f"−1{NB}% suffit à perdre toute la mise", "calcul hors frais", cy=500, h=220, t1=sh(49.20), t_line=sh(46.83))
    alertes(cv, t, sh(49.27), [(sh(49.27), '🚩', "Souvent une plateforme"), (sh(49.9), '🚫', "non autorisée en France")], cy=500, t1=T_['masque'],
            sub="36 sites de dérivés crypto ajoutés aux listes noires en 2026")
def b_masque(cv, c, t, k):
    titre(c, t, sh(51.57), T_['phare'], 5, "L'USURPATION")
    alertes(cv, t, sh(53.37), [(sh(53.37), '🚩', "Un site à une lettre près"), (sh(54.96), '🚩', "Une fausse vidéo de personnalité"),
                               (sh(56.77), '🚩', "Un faux agent de l'AMF")], cy=520, t1=sh(58.40))
    chiffre(cv, t, sh(58.45), f"2{NB}137 cas", "d'usurpation relevés par l'AMF en 2025", "AMF, rapport annuel 2025", cy=500, h=230, t1=T_['phare'])
PX = 455                                                                                    # plaques du phare décalées à gauche : le phare reste visible
def b_phare(cv, c, t, k):
    a = ent(t-sh(61.05), .3)*(1-ent(t-sh(68.80), .3))
    if a > 0:
        plate(c, PX, 265, 790, 120, a)
        pop_text(c, f"AVANT D'ENVOYER UN EURO{NB}:", PX, 245, 36, t, sh(61.05), CREAM, a=a, maxw=760)
        pop_text(c, "VÉRIFIE", PX, 300, 50, t, sh(61.6), YEL, a=a)
    def d(kk, ww, hh):
        rows = [(sh(63.21), "REGAFI · ORIAS · liste blanche crypto", WHITE, 34), (sh(64.54), "Listes noires de l'AMF", WHITE, 34),
                (sh(66.09), "AMF Épargne Info Service", 'FFE27A', 34), (sh(66.6), "01 53 45 62 00 · amf-france.org", 'FFE27A', 34)]
        for i, (ta, txt, cc, sz) in enumerate(rows):
            if t >= ta: S.text(kk, txt, 100, 52+i*64, 'xb', sz, cc, 'l', ent(t-ta, .3))
    card(cv, t, sh(63.21), d, 500, 790, 300, t1=sh(68.80), cx=PX)
    kk_ = t-sh(63.21); a2 = ent(kk_, .35)*(1-ent(t-(sh(68.80)-.3), .3)); top = 500+30*(1-ent(kk_, .45))-150
    for i, (ta, e) in enumerate(((sh(63.21), '✅'), (sh(64.54), '🚫'), (sh(66.09), '📱'))):
        if t > ta and a2 > .01: EMO.append((e, PX-395+52, top+52+i*64, 36*back((t-ta)/.35), a2))
    a3 = ent(t-sh(68.87), .3)*(1-ent(t-(T_['fin']-.2), .3))                                  # la règle de l'AMF
    if a3 > 0:
        plate(c, PX, 420, 790, 260, a3)
        pop_text(c, "IL N'EST JAMAIS URGENT", PX, 375, 48, t, sh(68.87), CREAM, a=a3, maxw=760)
        pop_text(c, "DE PERDRE SON ARGENT", PX, 445, 48, t, sh(69.9), YEL, a=a3, maxw=760)
        if t > sh(70.4): paint(c, "règle de l'AMF", PX, 510, 26, a=a3*ent(t-sh(70.4), .3))
    a4 = ent(t-(T_['fin']+.05), .3)
    if a4 > 0:
        plate(c, PX, 400, 790, 300, a4)
        pop_text(c, f"ET TOI{NB}?", PX, 315, 78, t, T_['fin']+.1, YEL, a=a4)
        pop_text(c, "ON T'A DÉJÀ FAIT", PX, 405, 44, t, sh(72.3), CREAM, a=a4, maxw=760)
        pop_text(c, f"UNE DE CES PROPOSITIONS{NB}?", PX, 465, 44, t, sh(72.8), CREAM, a=a4, maxw=760)
        if t > sh(73.3): EMO.append(('👇', PX+330, 300, 66*back((t-sh(73.3))/.35), a4))
    a5 = ent(t-(DUR-3.4), .4)
    if a5 > 0:
        plate(c, PX, 640, 790, 110, a5*.9)
        paint(c, "Contenu de prévention, pas un conseil en investissement", PX, 622, 21, a=a5)
        paint(c, "Sources officielles en commentaire", PX, 660, 21, a=a5)
FN = {d: f for d, f in zip(NOMS, (b_ponton, b_enveloppe, b_parchemin, b_coffret, b_balance, b_masque, b_phare))}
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
    fl = film(arr.copy(), t); arr = arr*.80+fl*.20                                     # décors réalistes : grain de pellicule plus léger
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
    ev += [(.0, 'impact'), (2.75, 'pop'), (4.35, 'pop'), (5.3, 'pop'), (sh(6.64), 'impact'), (sh(9.91), 'impact'), (sh(12.02), 'tick'), (sh(13.75), 'pop'), (sh(13.75)+.8, 'pop')]
    for ta in (sh(16.14), T_['parchemin']+.05, sh(36.13), sh(43.38), sh(51.57)): ev.append((ta, 'swish'))
    ev += [(sh(x), 'tick') for x in (18.64, 20.56, 21.83, 29.86, 32.82, 34.11, 41.60, 49.27, 53.37, 54.96, 56.77)]
    ev += [(sh(25.91), 'impact'), (sh(38.23), 'glint'), (sh(46.07), 'impact'), (sh(58.45), 'impact')]
    ev += [(sh(61.05), 'glint'), (sh(63.21), 'pop'), (sh(64.54), 'pop'), (sh(66.09), 'pop'), (sh(68.87), 'impact'), (T_['fin']+.1, 'impact')]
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
