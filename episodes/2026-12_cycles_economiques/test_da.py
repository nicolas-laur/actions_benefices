"""Test de DA (15/12) : la surchauffe, environ 8,5 s. Vague au fusain sur papier kraft qui gonfle et se trace au rythme de la voix
(timing estimé tant que la voix n'est pas livrée), rehauts dorés, annotations manuscrites, Mister Coin surfeur à 60 i/s
avec l'intégration habituelle (lib/coin_integration.py).
Mister Coin : clip Veo classique_surf_parle (miroir, planche resserrée et verrouillée), voix réelle (voix/voice_full.wav, à partir de T0).
usage : python3 test_da.py still 0 3 6 8   → images fixes still_<t>.jpg
        python3 test_da.py                 → test_surchauffe.mp4"""
import sys, os, math, subprocess
import numpy as np, cv2, cairo
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
for p in ('lib', 'mister_coin'): sys.path.insert(0, f'{R}/{p}')
import veo_coin as VC
from coin_integration import fluidite60, integrer
W, H, FPS, DUR = 1080, 1920, 60, 7.4
T0 = 21.25                                   # début de la scène dans voix/voice_full.wav
N = int(DUR*FPS)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3

# ---------------- papier kraft (calculé une fois) ----------------
rng = np.random.default_rng(3)
def _noise(scale, amp):
    n = rng.normal(0, 1, (H//scale+2, W//scale+2)).astype(np.float32)
    return cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (W, H), interpolation=cv2.INTER_CUBIC)*amp
base = np.array([196, 157, 108], np.float32)
paper = np.ones((H, W, 3), np.float32)*base
paper += (_noise(64, 9)+_noise(16, 4))[..., None]*np.array([1, .95, .85], np.float32)
fib = np.zeros((H, W), np.float32)
for _ in range(2600):
    x, y = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(0, math.pi); l = rng.uniform(6, 30)
    cv2.line(fib, (int(x), int(y)), (int(x+l*math.cos(a)), int(y+l*math.sin(a))), float(rng.choice([-1, 1])*rng.uniform(.4, 1)), 1, cv2.LINE_AA)
paper += cv2.GaussianBlur(fib, (0, 0), .7)[..., None]*7
paper += rng.normal(0, 3.2, (H, W, 1)).astype(np.float32)
ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
vig = 1-.30*np.clip(np.hypot((xs-W/2)/(W*.75), (ys-H/2)/(H*.62))-.45, 0, 1)**1.5
paper *= vig[..., None]
# grain du papier pour le fusain : le charbon accroche les bosses, saute les creux
G = cv2.GaussianBlur(rng.random((H, W)).astype(np.float32), (0, 0), .9); G = (G-G.min())/(G.max()-G.min())
G = np.clip(.5+(G-.5)*2.6+cv2.GaussianBlur(fib, (0, 0), 1)*.4, 0, 1)
COAL = np.array([38, 30, 27], np.float32)
GOLD_HI, GOLD_LO = np.array([255, 226, 150], np.float32), np.array([200, 138, 40], np.float32)

BOIL = {'k': 0, 'G': G}                       # trait qui frémit : le dessin « respire » à 12 i/s, comme un dessin animé à la main
def set_boil(t):
    k = int(t*12)
    if k != BOIL['k'] or t == 0:
        r = np.random.default_rng(7000+k); BOIL['k'] = k
        BOIL['G'] = np.roll(G, (int(r.integers(-3, 4)), int(r.integers(-3, 4))), axis=(0, 1))   # le grain du charbon change à chaque dessin
def charcoal(m, hard=1.0):
    """masque de tracé (0..1) -> opacité de fusain granuleuse"""
    Gb = BOIL['G']
    return np.clip(m*(.55+.75*Gb)*hard-(1-Gb)*.12, 0, 1)

# ---------------- géométrie de la vague (g : gonflement 0..1) ----------------
def catmull(P, n=24):
    P = np.array(P, float); P = np.vstack([P[0], P, P[-1]]); out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    out.append(P[-2]); return np.array(out)
XS = 670                                     # Mister Coin surfe au pied de la face, x = 670 avant miroir (410 à l écran) ; ses pieds restent à y = 1650
K0 = [(-150, 1500), (60, 1290), (220, 960), (330, 820), (430, 770), (540, 785), (620, 830), (665, 900), (650, 945), (625, 950),
      (600, 985), (585, 1100), (615, 1270), (690, 1450), (820, 1600), (1000, 1680), (1250, 1700)]
K1 = [(-150, 1500), (60, 1250), (220, 860), (330, 680), (420, 610), (560, 620), (680, 690), (740, 800), (700, 845), (640, 830),
      (575, 880), (560, 1050), (600, 1250), (680, 1450), (820, 1600), (1000, 1680), (1250, 1700)]
NSEG = 24
def wave(g, t=None):
    K = [(a[0]+(b[0]-a[0])*g, a[1]+(b[1]-a[1])*g) for a, b in zip(K0, K1)]
    if t is not None:                                      # la lèvre respire : elle avance et recule doucement
        for i, w_ in ((4, .4), (5, 1.0), (6, 1.0), (7, .8), (8, .5)):
            x, y = K[i]; K[i] = (x+w_*14*math.sin(t*1.35), y+w_*7*math.sin(t*1.35+.7))
    K = [(640+(x-640)*1.08, 1700-(1700-y)*1.18) for x, y in K]     # vague plus grande que le surfeur
    P = catmull(K, NSEG)
    i_face = 11*NSEG                                       # début de la face (sous la lèvre)
    seg = P[i_face:]; j = i_face+int(np.argmin(np.abs(seg[:, 0]-XS))); dy = 1722-P[j, 1]   # dessous de la planche ; ses semelles arrivent vers y = 1650
    P = P.copy(); P[:, 1] += dy; P[:, 0] = W-P[:, 0]       # vague en miroir : elle déferle vers la gauche, l'angle droit (boutons des applis) reste au décor
    if t is not None:                                      # houle : une ondulation lente court le long du contour (la planche monte et descend avec)
        tg_ = np.gradient(P, axis=0); nn = np.c_[-tg_[:, 1], tg_[:, 0]]/(np.hypot(*tg_.T)[:, None]+1e-6)
        sidx = np.arange(len(P), dtype=float)
        P = P+nn*(5.5*np.sin(2*math.pi*(sidx/150-t*.42)))[:, None]
    ic = int(np.argmin(P[:8*NSEG, 1]))                    # sommet de la crête
    il = 7*NSEG                                            # bout de la lèvre
    return P, dy, ic, il

def resample(P, step=4):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.arange(0, d[-1], step)
    return np.c_[np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])], d[-1]

def jitter(P, seed, amp=2.5):
    """déplacement lent le long du trait (stable d'une image à l'autre : pas de tremblement)"""
    s = np.arange(len(P), dtype=float); r = np.random.default_rng(seed); off = np.zeros(len(P))
    for k in range(4): off += np.sin(s/r.uniform(6, 40)+r.uniform(0, 6))*r.uniform(.3, 1)
    rb = np.random.default_rng(seed*131+BOIL['k'])                 # frémissement : petit écart qui change 12 fois par seconde
    off += np.sin(s/rb.uniform(10, 30)+rb.uniform(0, 6))*.55/max(amp, .5)*2
    t = np.gradient(P, axis=0); n = np.c_[-t[:, 1], t[:, 0]]/(np.hypot(*t.T)[:, None]+1e-6)
    return P+n*(off*amp/2)[:, None]

def mask_surface():
    s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s, c
def to_np(s): s.flush(); st = s.get_stride(); return np.frombuffer(s.get_data(), np.uint8).reshape(H, st)[:, :W].astype(np.float32)/255

def stroke(c, P, w0, w1=None, a=.35, prog=1.0, seed=0, passes=3, amp=2.5):
    """trait de fusain : plusieurs passages décalés, largeur qui varie, tracé jusqu'à prog (0..1)"""
    if len(P) < 2 or prog <= 0: return
    n = max(2, int(len(P)*clamp(prog)))
    w1 = w0 if w1 is None else w1
    for k in range(passes):
        Q = jitter(P[:n], seed*7+k, amp)
        for i in range(0, n-1, 6):
            u = i/max(1, len(P)-1); ww = (w0+(w1-w0)*u)*(.75+.5*math.sin(i*.07+k*2+seed))
            c.set_line_width(max(.6, ww)); c.set_source_rgba(0, 0, 0, a)
            c.move_to(*Q[i]); [c.line_to(*Q[j]) for j in range(i+1, min(n, i+7))]; c.stroke()
    if prog < 1:                                           # pointe du fusain : petit amas au bout du trait en cours
        c.set_source_rgba(0, 0, 0, .55); c.arc(*P[n-1], w0*.7, 0, 2*math.pi); c.fill()

def offset(P, d):
    if len(P) < 3: return P
    t = np.gradient(P, axis=0); n = np.c_[-t[:, 1], t[:, 0]]/(np.hypot(*t.T)[:, None]+1e-6); return P+n*d

# ---------------- annotations manuscrites ----------------
def text_mask(txt, x, y, size, fam='Permanent Marker', rot=0.0):
    s, c = mask_surface(); c.select_font_face(fam); c.set_font_size(size)
    e = c.text_extents(txt); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.set_source_rgba(0, 0, 0, 1); c.show_text(txt)
    return to_np(s), (x, x+e.x_advance)
from skimage.morphology import skeletonize
from scipy import ndimage as ndi
def prep_write(m):
    """ordre d'écriture : squelette des lettres, parcouru lettre par lettre de gauche à droite ; chaque pixel prend l'ordre de son point de squelette le plus proche"""
    b = m > .45; sk = skeletonize(b); lab, n = ndi.label(b, structure=np.ones((3, 3)))
    comps = sorted(range(1, n+1), key=lambda i: np.nonzero(lab == i)[1].min())
    order = np.full((H, W), np.inf, np.float32); seq = []; pos = 0
    for ci in comps:
        ys, xs = np.nonzero(sk & (lab == ci))
        if not len(ys): continue
        pts = set(zip(ys.tolist(), xs.tolist()))
        def nb(p): return [(p[0]+dy, p[1]+dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx) and (p[0]+dy, p[1]+dx) in pts]
        ends = [p for p in pts if len(nb(p)) == 1] or list(pts)
        start = min(ends, key=lambda p: (p[1], p[0])); seen = set(); stack = [start]
        while len(seen) < len(pts):
            if not stack: stack = [min(pts-seen, key=lambda p: (p[1], p[0]))]
            p = stack.pop()
            if p in seen: continue
            seen.add(p); order[p] = pos; seq.append((p[1], p[0])); pos += 1
            nbs = [q for q in nb(p) if q not in seen]; nbs.sort(key=lambda q: -q[1]); stack.extend(nbs)
    L = max(pos, 1); skm = np.isfinite(order)
    d, (iy, ix) = ndi.distance_transform_edt(~skm, return_indices=True)
    om = order[iy, ix]/L; om[~b & (m < .02)] = 2
    return om.astype(np.float32), np.array(seq, np.float32), L
def write(m, om, u):
    return m*np.clip((u*1.03-om)/.012, 0, 1)

def wipe(m, xr, u, soft=60):
    x0, x1 = xr; xe = x0+(x1-x0+soft)*eout(u)
    return m*np.clip((xe-xs)/soft, 0, 1)

T = {'titre': .3, 'demande': 1.75, 'prix': 4.1, 'taux': 6.35, 'or': .9, 'hach': 1.5, 'ecume': 4.4}   # secondes depuis T0, calées sur la voix (mots estimés dans leur segment)
ANN = [  # (clé, texte, x, y, taille, police, rotation, durée d'écriture)
    ('titre', 'SURCHAUFFE', 90, 330, 104, 'Permanent Marker', -.03, 1.1),
    ('demande', 'demande  >  production', 90, 470, 54, 'Caveat Brush', -.04, 1.4),
    ('prix', 'prix', 100, 650, 76, 'Caveat Brush', -.02, .6),
    ('taux', 'taux', 100, 800, 76, 'Caveat Brush', -.02, .6),
]
MASKS = {k: text_mask(s, x, y, sz, f, r) for k, s, x, y, sz, f, r, d in ANN}
WRITE = {k: prep_write(m) for k, (m, xr) in MASKS.items()}
DURW = {k: d for k, s, x, y, sz, f, r, d in ANN}

def arrow_up(c, x, y, h, u, seed):
    P = np.c_[np.full(20, x), np.linspace(y, y-h, 20)]
    stroke(c, P, 8, 6, .55, prog=u*1.6, seed=seed, passes=3, amp=1.5)
    if u > .62:
        v = clamp((u-.62)/.38)
        for sgn in (-1, 1):
            Q = np.array([[x, y-h], [x+sgn*24, y-h+30]]); Q = np.linspace(Q[0], Q[1], 10)
            stroke(c, Q, 8, 6, .55, prog=v, seed=seed+sgn, passes=3, amp=1)

# ---------------- Mister Coin surfeur (clip Veo classique_surf_parle, en miroir) ----------------
CX, DECK, BOT = 643, 561, 637                 # centre, dessus et dessous de la planche dans le clip (mesurés)
x0c, x1c, y0c, y1c = CX-450, CX+450, 0, 690
SRC0, SRC1 = 70, 240                          # fin de l'enthousiasme, inquiétude, question, retour au neutre
SP = (SRC1-SRC0-1)/(DUR*24)                   # vitesse de lecture (un peu moins de 1)
S = 193/182                                   # pièce à 193 px comme d'habitude
SQ, KEEP = .42, 115                           # planche trop longue dans le clip : on resserre ses deux bouts (lignes de la planche seulement)
cap = cv2.VideoCapture(f'{R}/mister_coin/veo/classique_surf_parle.mp4'); COLS, ALPS = [], []; n = 0
cw = x1c-x0c; mx = np.arange(cw, dtype=np.float32)-cw/2
srcx = np.where(np.abs(mx) <= KEEP, mx, np.sign(mx)*(KEEP+(np.abs(mx)-KEEP)/SQ))+cw/2
mapx = np.tile(srcx.astype(np.float32), (y1c-y0c, 1)); gy, gx = np.mgrid[0:y1c-y0c, 0:cw].astype(np.float32)
rowsq = (gy >= DECK-8)                         # sous les semelles : la planche
MX = np.where(rowsq, mapx, gx).astype(np.float32)
while True:
    ok, f = cap.read()
    if not ok: break
    if SRC0 <= n < SRC1:
        f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)[y0c:y1c, x0c:x1c][:, ::-1]
        cc, aa = VC._key(np.ascontiguousarray(f)); cc = np.clip(cc, 0, 255).astype(np.float32); aa = aa.astype(np.float32)
        col_ = aa[:, cw//2-150:cw//2+150] > .5; rws = np.nonzero(col_.any(1))[0]          # planche verrouillée : son dessous au même endroit
        sh = BOT-rws.max() if len(rws) else 0
        Mv = np.float32([[1, 0, 0], [0, 1, sh]]); cc = cv2.warpAffine(cc, Mv, (cw, y1c-y0c)); aa = cv2.warpAffine(aa, Mv, (cw, y1c-y0c))
        cc = cv2.remap(cc, MX, gy, cv2.INTER_LINEAR); aa = cv2.remap(aa, MX, gy, cv2.INTER_LINEAR)
        COLS.append(cc.astype(np.uint8)); ALPS.append((aa*255).astype(np.uint8))
    n += 1

def coin_layer(k, fx, fy, ang):
    """planche posée par son dessous (centre) sur (fx, fy), inclinée de ang avec Mister Coin"""
    c, (a,) = fluidite60(COLS, k, (ALPS,), sp=SP); c = c.astype(np.float32); a = a.astype(np.float32)/255
    ax, ay = cw/2, BOT-4
    M = cv2.getRotationMatrix2D((ax, ay), -math.degrees(ang), S); M[0, 2] += fx-ax; M[1, 2] += fy-ay
    return cv2.warpAffine(c, M, (W, H)), cv2.warpAffine(a, M, (W, H))

# ---------------- sous-titres (style maison, timing estimé) ----------------
sys.path.insert(0, f'{R}/episodes/2026-12-05_cout_patron')
from nty import text as ntext, rr, col, tw
SUBS = [(0, 1.55, "Vient la [surchauffe] :"), (1.55, 3.95, "on achète plus vite que l'économie ne peut produire."),
        (3.95, 5.0, "Les [prix] grimpent,"), (5.0, 7.4, "alors la banque centrale monte ses [taux] pour freiner.")]
def caption(c, s, y=1060, size=44):
    NB = ' '; words = []
    for tok in s.split(' '):
        k = tok.startswith('[');  words.append((tok.strip('[]'), k))
    sp = tw(c, ' ', 'b', size); wd = [tw(c, w, 'b', size)+(20 if k else 0) for w, k in words]
    lines, cur, cw = [], [], 0
    for i, w in enumerate(wd):
        need = w+(sp if cur else 0)
        if cur and cw+need > 760: lines.append((cur, cw)); cur, cw = [], 0; need = w
        cur.append(i); cw += need
    lines.append((cur, cw)); y0 = y-(len(lines)-1)*36
    bw = max(l for _, l in lines)+60; bh = len(lines)*72+28
    rr(c, 540-bw/2, y0-50, bw, bh, 26); col(c, '0B0E14', .72); c.fill()
    for li, (idx, lw) in enumerate(lines):
        x = 540-lw/2; yy = y0+li*72
        for i in idx:
            w, k = words[i]
            if k: rr(c, x, yy-34, wd[i], 64, 14); col(c, 'FFC24A'); c.fill(); ntext(c, w, x+10, yy, 'b', size, '14213D', 'l')
            else: ntext(c, w, x, yy, 'b', size, 'FFFFFF', 'l')
            x += wd[i]+sp

# ---------------- image ----------------
GHOSTS = (0.0, .35, .7)
def frame(k):
    t = k/FPS; g = ease(t/DUR); set_boil(t)
    P, dy, ic, il = wave(g, t)
    img = paper.copy()
    # 1. fantômes des crêtes précédentes (repentirs de fusain, gommés à moitié)
    s, c = mask_surface()
    for gg in GHOSTS:
        if gg < g-.12:
            Q, _, i0, i1 = wave(gg); Q, _ = resample(Q[2*NSEG:9*NSEG])
            stroke(c, Q, 5, 5, .10, seed=int(gg*100)+50, passes=2)
    ghost = to_np(s)
    # 2. corps de la vague : estompe (fond), bande sombre le long de la face, hachures
    s, c = mask_surface()
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.line_to(W+200, H+50); c.line_to(-200, H+50); c.close_path()
    c.set_source_rgba(0, 0, 0, .20); c.fill()
    body = cv2.GaussianBlur(to_np(s), (0, 0), 6)
    s, c = mask_surface()
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.line_to(W+200, H+50); c.line_to(-200, H+50); c.close_path(); c.clip()
    Pf, _ = resample(P[8*NSEG:], 6); c.set_line_width(110); c.set_source_rgba(0, 0, 0, .30)
    c.move_to(*Pf[0]); [c.line_to(*p) for p in Pf[1:]]; c.stroke()
    band = cv2.GaussianBlur(to_np(s), (0, 0), 22)
    s, c = mask_surface(); Tb = P[7*NSEG:12*NSEG+6]                # creux du tube sous la lèvre : la zone la plus sombre
    c.move_to(*Tb[0]); [c.line_to(*p) for p in Tb[1:]]; c.close_path(); c.set_source_rgba(0, 0, 0, .62); c.fill()
    band = band+cv2.GaussianBlur(to_np(s), (0, 0), 12)
    # hachures parallèles à la face, qui apparaissent une à une à partir de T['hach']
    s, c = mask_surface()
    Pfa, Lf = resample(P[11*NSEG:], 5)
    nh = 34
    for h in range(nh):
        th = T['hach']+h*.12
        if t < th: break
        u = clamp((t-th)/.22); r_ = np.random.default_rng(h)
        ln = int(r_.uniform(18, 45)); span = len(Pfa)*.62
        ph = (r_.uniform(0, 1)+(t-th)*r_.uniform(.10, .18)) % 1.0              # l'eau coule : chaque hachure descend la face puis renaît en haut
        a0 = int(len(Pfa)*.02+ph*span); a1 = min(len(Pfa)-1, a0+ln)
        if a1-a0 < 4: continue
        env = math.sin(math.pi*ph)**.3
        Q = offset(Pfa[a0:a1], -r_.uniform(28, 150))
        stroke(c, Q, 3.4, 1.7, .46*env, prog=u, seed=100+h, passes=2, amp=1.4)
    # lignes de courant : traits parallèles au contour, à l'intérieur, qui montent le dos et passent la crête
    Pb, _ = resample(P[:8*NSEG], 5)
    poly = np.r_[P, [[-200, H+50], [W+200, H+50]]].astype(np.float32)
    probe = offset(Pb, 30)[len(Pb)//3]; sg = 1 if cv2.pointPolygonTest(poly, (float(probe[0]), float(probe[1])), False) > 0 else -1
    for li, dd in enumerate((34, 72, 118, 172, 236)):
        Ql = offset(Pb, sg*dd*(1+.08*math.sin(t*.9+li))); n_ = len(Ql); dash = 46+li*6; gap = 30+li*8; per = dash+gap
        ph = (t*(60-li*7)+li*37) % per                     # le motif avance vers la crête
        st = -per+ph
        while st < n_:
            a0, a1 = int(max(0, st)), int(min(n_-1, st+dash))
            if a1-a0 > 4:
                mid = (a0+a1)/2/n_; env = math.sin(math.pi*min(1, max(0, mid)))**.7*(1-li*.12)
                stroke(c, Ql[a0:a1], 3.6-li*.3, 1.8, .52*env*clamp(t/.8), seed=700+li*50+int(st), passes=2, amp=1.2)
            st += per
    # mer devant la vague : traits qui défilent vers le rivage (à gauche)
    for h in range(11):
        r_ = np.random.default_rng(300+h); y = 1748+h*17+r_.uniform(-4, 4); ln = r_.uniform(90, 240)
        xa = (r_.uniform(0, 1400)-t*r_.uniform(30, 55)) % 1400-200
        Q = np.c_[np.linspace(xa, xa+ln, 30), y+np.sin(np.linspace(0, 3, 30)+h+t*2)*2.5]
        stroke(c, Q, 2.6, 1.2, .26, seed=300+h, passes=2, amp=1)
    hatch = to_np(s)
    # 3. contour principal (déjà tracé) + écume en fin de scène
    s, c = mask_surface()
    Pr, _ = resample(P, 4); stroke(c, Pr, 8, 5, .42, seed=1, passes=4)
    for q, tq in enumerate((.35, 2.4, 4.4, 6.0)):                       # la crête repassée en coups rapides
        if t < tq: break
        Qc, _ = resample(P[2*NSEG:8*NSEG], 4); Qc = offset(Qc, (q-1.5)*2.2)
        stroke(c, Qc, 5, 3, .30, prog=clamp((t-tq)/.28), seed=60+q, passes=2, amp=2)
    for e in range(14):                                                   # écume : griffures de charbon qui tournent
        te = T['ecume']+e*.14
        if t < te: break
        r_ = np.random.default_rng(500+e); j = min(len(P)-1, int(ic+(il-ic)*r_.uniform(.2, 1.05)))
        cx_, cy_ = P[j][0]+r_.uniform(-16, 16), P[j][1]-r_.uniform(4, 30); rad = r_.uniform(8, 17)
        A_ = np.linspace(0, 2*math.pi*r_.uniform(1.3, 2.2)*clamp((t-te)/.3), 40)+(t-te)*r_.choice([-3, 3])
        rr_ = rad*(1-.35*np.linspace(0, 1, len(A_)))*(1+.25*np.sin(A_*3+e))
        Q = np.c_[cx_+rr_*np.cos(A_), cy_+rr_*.7*np.sin(A_)]
        if len(Q) > 2: stroke(c, Q, 2.6, 1.4, .5, seed=500+e, passes=1, amp=.8)
    if t > 3.2:                                                           # embruns : poussière de fusain projetée par la lèvre
        r_ = np.random.default_rng(42)
        for i in range(int((t-3.2)/.022)):
            tb = 3.2+i*.022; age = t-tb
            if age > 1.1: continue
            j = min(len(P)-1, int(ic+(il-ic)*r_.uniform(0, .75))); src = P[j]          # le long du haut de la lèvre
            vx, vy = r_.uniform(-230, -60), r_.uniform(-260, -90)
            x_ = src[0]+vx*age; y_ = src[1]-6+vy*age+300*age*age
            c.set_source_rgba(0, 0, 0, .6*(1-age/1.1)); c.arc(x_, y_, r_.uniform(1.2, 3.4)*(1+age*.6), 0, 2*math.pi); c.fill()
    for f_ in range(8):                                                  # écume en griffes : doigts qui s'allongent et se recourbent vers l'avant
        r_ = np.random.default_rng(900+f_); j = min(len(P)-2, int(ic+(il-ic)*(.35+.65*f_/7)))
        base = P[j]; grow = clamp((t-.6-f_*.25)/1.6)*(.75+.25*math.sin(t*2.1+f_))
        if grow <= 0: continue
        Lf_ = (26+34*r_.uniform(.5, 1))*grow*(.6+.6*g); ang0 = math.pi+r_.uniform(.15, .55)       # vers l'avant (gauche) et un peu vers le haut
        ss = np.linspace(0, 1, 18); curl = 2.4*ss**1.6*(1+.15*math.sin(t*3+f_))
        Q = np.c_[base[0]+np.cumsum(np.cos(ang0+curl))*Lf_/18, base[1]-6+np.cumsum(np.sin(ang0+curl))*Lf_/18]
        stroke(c, Q, 3.2, 1.0, .5, seed=900+f_, passes=2, amp=.8)
    line = to_np(s)
    # 4. annotations et flèches
    s, c = mask_surface()
    if t > T['prix']: arrow_up(c, 250, 660, 84, clamp((t-T['prix']-.45)/.5), 900)
    if t > T['taux']: arrow_up(c, 250, 810, 84, clamp((t-T['taux']-.45)/.5), 910)
    if t > T['demande']+.6:                               # trait sous « demande » qui pointe vers la crête
        u = clamp((t-T['demande']-.6)/.6); Q = np.c_[np.linspace(90, 600, 40), 492+np.linspace(0, 6, 40)]
        stroke(c, Q, 3, 2, .35, prog=u, seed=930, passes=2, amp=1)
    # pointe de fusain sur le mot en cours d'écriture, avec un peu de poussière de charbon qui tombe
    for key in MASKS:
        u = (t-T[key])/DURW[key]
        if 0 < u < 1:
            om, seq, L = WRITE[key]; px, py = seq[min(len(seq)-1, int(u*L))]
            c.set_source_rgba(0, 0, 0, .7); c.arc(px, py, 5.5, 0, 2*math.pi); c.fill()
            r_ = np.random.default_rng(int(t*60)); 
            for q in range(5):
                age = r_.uniform(0, .5); c.set_source_rgba(0, 0, 0, .5*(1-age/.5))
                c.arc(px+r_.uniform(-8, 8), py+age*90+r_.uniform(0, 6), r_.uniform(.8, 2), 0, 2*math.pi); c.fill()
    anno = to_np(s)
    for key, (m, xr) in MASKS.items():
        if t > T[key]: anno = np.maximum(anno, write(m, WRITE[key][0], (t-T[key])/DURW[key])*.95)
    rb = np.random.default_rng(8000+BOIL['k'])                        # les mots frémissent aussi
    anno = cv2.warpAffine(anno, np.float32([[1, 0, rb.uniform(-.7, .7)], [0, 1, rb.uniform(-.7, .7)]]), (W, H))
    # composition fusain
    dark = np.clip(charcoal(body+band*.9, .9)*.85+charcoal(hatch)+charcoal(line, 1.15)+charcoal(ghost)*.7+charcoal(anno, 1.2), 0, 1)
    img = img*(1-dark[..., None])+COAL*dark[..., None]
    # 5. rehauts dorés : crête et lèvre, tracés à partir de T['or'] puis reflet qui court
    s, c = mask_surface()
    Pg, Lg = resample(P[2*NSEG:il+1], 4); Pg = offset(Pg, 7)
    stroke(c, Pg, 10, 4, .85, prog=clamp((t-T['or'])/1.4), seed=70, passes=3, amp=1.4)
    for h in (2, 7, 12, 17, 22):                           # hachures dorées sur la face
        th = T['hach']+h*.12+.05
        if t < th: continue
        r_ = np.random.default_rng(h+40); a0 = int(len(Pfa)*r_.uniform(.05, .5)); a1 = min(len(Pfa)-1, a0+int(r_.uniform(20, 40)))
        if a1-a0 < 4: continue
        stroke(c, offset(Pfa[a0:a1], -r_.uniform(20, 90)), 3.4, 1.4, .8, prog=clamp((t-th)/.25), seed=40+h, passes=2, amp=1.2)
    if t > T['titre']+.9:                                  # soulignement doré du titre
        Q = np.c_[np.linspace(90, 640, 50), 352+np.sin(np.linspace(0, 2.5, 50))*5]
        stroke(c, Q, 7, 4, .8, prog=clamp((t-T['titre']-.9)/.6), seed=71, passes=2, amp=1.4)
    for e in range(int(t*3.2)):                                          # éclats dorés : petites étoiles qui scintillent sur la crête et la face
        r_ = np.random.default_rng(1200+e); te = e/3.2; age = t-te
        if age > .55: continue
        j = int(r_.uniform(2*NSEG, len(P)*.75)); px, py = P[j]+offset(P, 18)[j]-P[j] if False else P[j]
        px += r_.uniform(-25, 25); py += r_.uniform(5, 60); sz = 11*math.sin(math.pi*age/.55)
        c.set_source_rgba(0, 0, 0, .95); c.set_line_width(2.2)
        c.move_to(px-sz, py); c.line_to(px+sz, py); c.stroke(); c.move_to(px, py-sz*1.3); c.line_to(px, py+sz*1.3); c.stroke()
    gm = np.clip(to_np(s)*(.6+.6*G), 0, 1)
    sh = .5+.5*np.cos((xs-(-300+(t*260) % 1700))/90)        # reflet qui glisse sur l'or
    goldc = GOLD_LO[None, None]+(GOLD_HI-GOLD_LO)[None, None]*np.clip(sh, 0, 1)[..., None]**3
    glow = cv2.GaussianBlur(gm, (0, 0), 9)*.35
    img = img*(1-gm[..., None])+goldc*gm[..., None]+glow[..., None]*np.array([255, 190, 80], np.float32)*.5
    # 6. Mister Coin sur sa planche, posé sur la face de la vague
    j = int(np.argmin(np.abs(P[11*NSEG:, 0]-(W-XS))))+11*NSEG
    tg = P[min(j+3, len(P)-1)]-P[max(j-3, 0)]; tg = -tg if tg[0] < 0 else tg; ang = clamp(math.atan2(tg[1], tg[0]), -.16, .16)
    fx, fy = W-XS, P[j, 1]+6                                 # la planche s'enfonce à peine dans l'eau
    C, A = coin_layer(k, fx, fy, ang)
    img = integrer(img, C, A, (fx, fy), 1.0, reflet=False, lueur=.85)
    # 7. sous-titres
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cx = cairo.Context(sf)
    for a_, b_, s_ in SUBS:
        if a_ <= t < b_: caption(cx, s_)
    sf.flush(); ov = np.frombuffer(sf.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)/255
    img = img*(1-ov[..., 3:])+ov[..., [2, 1, 0]]*255
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    os.chdir(D)
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            k = int(float(ts)*FPS); cv2.imwrite(f'essais/still_{ts}.jpg', cv2.cvtColor(frame(min(k, N-1)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-ss', str(T0), '-t', str(DUR), '-i', 'voix/voice_full.wav', '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-shortest', 'essais/test_surchauffe_v4.mp4'], stdin=subprocess.PIPE)
    for k in range(N):
        ff.stdin.write(frame(k).tobytes())
        if k % 60 == 0: print(k, flush=True)
    ff.stdin.close(); ff.wait()
