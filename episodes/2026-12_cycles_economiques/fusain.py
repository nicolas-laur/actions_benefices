"""Outils du dessin au fusain (cycles économiques, 15/12) : papier kraft, grain, trait qui frémit à 12 i/s, traits de charbon,
écriture tracée lettre par lettre, flèches dessinées, plaque de verre épais (lib/verre_epais.py)."""
import os, sys, math
import numpy as np, cv2, cairo
from skimage.morphology import skeletonize
from scipy import ndimage as ndi
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, f'{R}/lib')
import verre_epais as VE
W, H = 1080, 1920
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3
def ein(x): x = clamp(x); return x**3

# ---------------- papier kraft et grain (calculés une fois, gardés sur disque) ----------------
_cache = f'{D}/decors/papier.npz'
if os.path.exists(_cache):
    z = np.load(_cache); paper, G, FIB = z['paper'], z['G'], z['fib']
else:
    rng = np.random.default_rng(3)
    def _noise(scale, amp):
        n = rng.normal(0, 1, (H//scale+2, W//scale+2)).astype(np.float32)
        return cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (W, H), interpolation=cv2.INTER_CUBIC)*amp
    paper = np.ones((H, W, 3), np.float32)*np.array([196, 157, 108], np.float32)
    paper += (_noise(64, 9)+_noise(16, 4))[..., None]*np.array([1, .95, .85], np.float32)
    FIB = np.zeros((H, W), np.float32)
    for _ in range(2600):
        x, y = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(0, math.pi); l = rng.uniform(6, 30)
        cv2.line(FIB, (int(x), int(y)), (int(x+l*math.cos(a)), int(y+l*math.sin(a))), float(rng.choice([-1, 1])*rng.uniform(.4, 1)), 1, cv2.LINE_AA)
    paper += cv2.GaussianBlur(FIB, (0, 0), .7)[..., None]*7
    paper += rng.normal(0, 3.2, (H, W, 1)).astype(np.float32)
    ys_, xs_ = np.mgrid[0:H, 0:W].astype(np.float32)
    paper *= (1-.30*np.clip(np.hypot((xs_-W/2)/(W*.75), (ys_-H/2)/(H*.62))-.45, 0, 1)**1.5)[..., None]
    G = cv2.GaussianBlur(rng.random((H, W)).astype(np.float32), (0, 0), .9); G = (G-G.min())/(G.max()-G.min())
    G = np.clip(.5+(G-.5)*2.6+cv2.GaussianBlur(FIB, (0, 0), 1)*.4, 0, 1).astype(np.float32)
    paper = paper.astype(np.float32); np.savez(_cache, paper=paper, G=G, fib=FIB)
COAL = np.array([38, 30, 27], np.float32)
GOLD_HI, GOLD_LO = np.array([255, 226, 150], np.float32), np.array([200, 138, 40], np.float32)
XS = np.arange(W, dtype=np.float32)[None, :].repeat(H, 0)

# ---------------- trait qui frémit (12 i/s) ----------------
BOIL = {'k': -1, 'G': G}
def set_boil(t):
    k = int(t*12)
    if k != BOIL['k']:
        r = np.random.default_rng(7000+k); BOIL['k'] = k
        BOIL['G'] = np.roll(G, (int(r.integers(-3, 4)), int(r.integers(-3, 4))), axis=(0, 1))
def charcoal(m, hard=1.0):
    Gb = BOIL['G']; return np.clip(m*(.55+.75*Gb)*hard-(1-Gb)*.12, 0, 1)

# ---------------- géométrie ----------------
def resample(P, step=4):
    P = np.asarray(P, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    if d[-1] < step: return P, d[-1]
    s = np.arange(0, d[-1], step)
    return np.c_[np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])], d[-1]
def normals(P):
    t = np.gradient(P, axis=0); return np.c_[-t[:, 1], t[:, 0]]/(np.hypot(*t.T)[:, None]+1e-6)
def offset(P, d):
    if len(P) < 3: return P
    return P+normals(P)*d
def jitter(P, seed, amp=2.5):
    s = np.arange(len(P), dtype=float); seed = abs(int(seed)); r = np.random.default_rng(seed); off = np.zeros(len(P))
    for k in range(4): off += np.sin(s/r.uniform(6, 40)+r.uniform(0, 6))*r.uniform(.3, 1)
    rb = np.random.default_rng(seed*131+BOIL['k']+1000)
    off += np.sin(s/rb.uniform(10, 30)+rb.uniform(0, 6))*.55/max(amp, .5)*2
    return P+normals(P)*(off*amp/2)[:, None] if len(P) > 2 else P

def mask_surface():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s, c
def to_np(s): s.flush(); st = s.get_stride(); return np.frombuffer(s.get_data(), np.uint8).reshape(H, st)[:, :W].astype(np.float32)/255

def stroke(c, P, w0, w1=None, a=.35, prog=1.0, seed=0, passes=3, amp=2.5, tip=True):
    """trait de fusain : plusieurs passages décalés, largeur qui varie, tracé jusqu'à prog (0..1)"""
    P = np.asarray(P, float)
    if len(P) < 2 or prog <= 0 or a <= 0: return
    n = max(2, int(len(P)*clamp(prog))); w1 = w0 if w1 is None else w1
    for k in range(passes):
        Q = jitter(P[:n], seed*7+k, amp)
        for i in range(0, n-1, 6):
            u = i/max(1, len(P)-1); ww = (w0+(w1-w0)*u)*(.75+.5*math.sin(i*.07+k*2+seed))
            c.set_line_width(max(.6, ww)); c.set_source_rgba(0, 0, 0, a)
            c.move_to(*Q[i]); [c.line_to(*Q[j]) for j in range(i+1, min(n, i+7))]; c.stroke()
    if prog < 1 and tip:
        c.set_source_rgba(0, 0, 0, min(1, a*1.6)); c.arc(*P[n-1], w0*.7, 0, 2*math.pi); c.fill()

def arrow(c, x, y, kind, size, u, seed, a=.6):
    """flèche dessinée (↑ ↓ →) dont le pied est en (x, y)"""
    if u <= 0: return
    if kind == '↑': P0, P1 = (x, y), (x, y-size)
    elif kind == '↓': P0, P1 = (x, y-size), (x, y)
    else: P0, P1 = (x, y-size*.4), (x+size, y-size*.4)
    L = np.linspace(P0, P1, 20); stroke(c, L, size*.09, size*.07, a, prog=u*1.6, seed=seed, passes=3, amp=1.2)
    if u > .62:
        v = clamp((u-.62)/.38); d = np.subtract(P1, P0); d = d/np.hypot(*d); nrm = np.array([-d[1], d[0]])
        for sg in (-1, 1):
            Q = np.linspace(P1, np.array(P1)-d*size*.32+nrm*sg*size*.26, 10)
            stroke(c, Q, size*.09, size*.07, a, prog=v, seed=seed+sg, passes=3, amp=.8)

# ---------------- écriture tracée ----------------
def text_mask(txt, x, y, size, fam='Caveat Brush', rot=0.0):
    s, c = mask_surface(); c.select_font_face(fam); c.set_font_size(size)
    e = c.text_extents(txt); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.set_source_rgba(0, 0, 0, 1); c.show_text(txt)
    return to_np(s), (x, y, e.x_advance)
def prep_write(m):
    """ordre d'écriture : squelette des lettres parcouru de gauche à droite ; chaque pixel prend l'ordre du point de squelette le plus proche"""
    ys, xs = np.nonzero(m > .02); y0, y1, x0, x1 = max(0, ys.min()-4), min(H, ys.max()+5), max(0, xs.min()-4), min(W, xs.max()+5)
    sub = m[y0:y1, x0:x1]; b = sub > .45; sk = skeletonize(b); lab, n = ndi.label(b, structure=np.ones((3, 3)))
    comps = sorted(range(1, n+1), key=lambda i: np.nonzero(lab == i)[1].min())
    order = np.full(sub.shape, np.inf, np.float32); seq = []; pos = 0
    for ci in comps:
        yy, xx = np.nonzero(sk & (lab == ci))
        if not len(yy): continue
        pts = set(zip(yy.tolist(), xx.tolist()))
        def nb(p): return [(p[0]+dy, p[1]+dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (p[0]+dy, p[1]+dx) in pts]
        ends = [p for p in pts if len(nb(p)) == 1] or list(pts)
        start = min(ends, key=lambda p: (p[1], p[0])); seen = set(); stack = [start]
        while len(seen) < len(pts):
            if not stack: stack = [min(pts-seen, key=lambda p: (p[1], p[0]))]
            p = stack.pop()
            if p in seen: continue
            seen.add(p); order[p] = pos; seq.append((p[1]+x0, p[0]+y0)); pos += 1
            nbs = [q for q in nb(p) if q not in seen]; nbs.sort(key=lambda q: -q[1]); stack.extend(nbs)
    L = max(pos, 1); skm = np.isfinite(order)
    _, (iy, ix) = ndi.distance_transform_edt(~skm, return_indices=True)
    om = np.full((H, W), 2, np.float32); om[y0:y1, x0:x1] = order[iy, ix]/L
    return om, np.array(seq, np.float32), L
def write(m, om, u): return m*np.clip((u*1.03-om)/.012, 0, 1)

class Note:
    """annotation manuscrite écrite au fusain (avec flèche éventuelle), puis estompée au doigt"""
    def __init__(self, txt, x, y, size, t0, dur, t1=None, fam='Caveat Brush', rot=-.02, arrow_=None, gold_under=False):
        self.m, (self.x, self.y, self.w) = text_mask(txt, x, y, size, fam, rot)
        self.om, self.seq, self.L = prep_write(self.m)
        self.t0, self.dur, self.t1, self.size, self.arrow, self.gold = t0, dur, t1, size, arrow_, gold_under
    def alpha(self, t):
        if t < self.t0: return 0
        if self.t1 is not None and t > self.t1: return 1-clamp((t-self.t1)/.45)
        return 1
    def draw(self, t, anno_c, gold_c):
        """renvoie le masque de texte écrit ; dessine la pointe, la flèche et le soulignement dans les contextes donnés"""
        a = self.alpha(t)
        if a <= 0: return None
        u = (t-self.t0)/self.dur
        if 0 < u < 1:
            px, py = self.seq[min(len(self.seq)-1, int(u*self.L))]
            anno_c.set_source_rgba(0, 0, 0, .7); anno_c.arc(px, py, self.size*.075, 0, 2*math.pi); anno_c.fill()
            r_ = np.random.default_rng(int(t*60))
            for q in range(5):
                age = r_.uniform(0, .5); anno_c.set_source_rgba(0, 0, 0, .5*(1-age/.5))
                anno_c.arc(px+r_.uniform(-8, 8), py+age*90+r_.uniform(0, 6), r_.uniform(.8, 2), 0, 2*math.pi); anno_c.fill()
        if self.arrow:
            ua = clamp((t-self.t0-self.dur)/.45)
            arrow(anno_c, self.x+self.w+self.size*.35, self.y+self.size*.08, self.arrow, self.size*.9, ua, int(self.x+self.y), .6*a)
        if self.gold:
            ug = clamp((t-self.t0-self.dur*.8)/.6)
            if ug > 0:
                Q = np.c_[np.linspace(self.x, self.x+self.w, 50), self.y+self.size*.14+np.sin(np.linspace(0, 2.5, 50))*5]
                stroke(gold_c, Q, self.size*.08, self.size*.045, .8*a, prog=ug, seed=int(self.y), passes=2, amp=1.4)
        return write(self.m, self.om, u)*a

# ---------------- plaque de verre épais (notre signature) ----------------
def glass_plate(img, cx, cy, w, h, draw, a=1.0, mood='or'):
    """img : float 0..255 H×W×3, modifiée et renvoyée"""
    if a <= 0: return img
    m = VE.MARGIN; x0, y0 = int(cx-w/2-m), int(cy-h/2-m); W2, H2 = int(w)+2*m, int(h)+2*m
    pad = cv2.copyMakeBorder(img, m+2, m+2, m+2, m+2, cv2.BORDER_REPLICATE)
    reg = pad[y0+m+2:y0+m+2+H2, x0+m+2:x0+m+2+W2]/255.
    pr = dict(VE.MOODS[mood]); pr.update(bevel=26, r=40, frost=30, dim=.45)
    Gl = VE.glass_local(reg.astype(np.float32), int(w), int(h), m, back=.22, **pr)
    cr, ca = VE._content(int(w), int(h), m, draw)
    out = (Gl*(1-ca)+cr)*a+reg*(1-a)
    pad[y0+m+2:y0+m+2+H2, x0+m+2:x0+m+2+W2] = out*255
    return pad[m+2:m+2+H, m+2:m+2+W]
