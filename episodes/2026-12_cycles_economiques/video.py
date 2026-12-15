"""Les cycles économiques (60 s) : grand livre (Veo) → mer agitée au fusain → les 12 cycles du NBER → vague type parcourue
par Mister Coin (la position dit la phase) → retour à la mer, Mister Coin à la crête de la vague actuelle.
usage : python3 video.py png 2 5.5 …   → maquettes essais/maq_<t>.jpg
        python3 video.py rendu         → rendu complet (tranches de 120 images dans tmp/chunks)"""
import os, sys, math, json, subprocess
import numpy as np, cv2, cairo
from scipy.interpolate import PchipInterpolator
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
for p in ('lib', 'mister_coin', D): sys.path.insert(0, p if p == D else f'{R}/{p}')
import veo_coin as VC
from coin_integration import fluidite60, integrer
from nty import text as ntext, rr, col, tw
from fusain import *
FPS, DUR = 60, 62.5
SIL0, SIL = 40.8, 2.0                                  # silence de réaction ajouté au montage après « 10 mois en moyenne »
def vt(tv): return tv if tv < SIL0 else tv+SIL        # temps de la voix → temps du montage
# v2 (15/12, retour « 5 premières secondes trop rapides ») : deux pauses dans l'intro, la vidéo passe à 62,5 s.
# Tout le code de dessin reste écrit dans l'ancien temps (vt) ; frame() convertit le temps réel avec warp().
INS = [(2.45, 1.6), (6.2, 0.9)]                          # (temps de la voix, pause insérée) : après « vagues ? » et après « 12. »
EXT = sum(d for _, d in INS)
def vt2(tv): return vt(tv)+sum(d for s0, d in INS if tv >= s0)   # temps de la voix → temps réel du montage v2
WARP = [(0, 0), (1.0, 1.0), (3.0, 2.5), (5.9, 4.3), (8.85, 6.35), (9.1, 6.6)]   # (temps réel, ancien temps) : livre plus lent, plongée, mer des cycles
def warp(t): return float(np.interp(t, *zip(*WARP))) if t < WARP[-1][0] else t-EXT

# ======================= sous-titres (en haut, y ≈ 300 ; mot clé surligné) =======================
SEGS = [(0.02, 2.36, "Savais-tu que l'histoire économique s'écrit en [vagues] ?"), (2.59, 6.1, "Depuis [1948], les États-Unis en ont connu [12]."),
        (6.32, 7.68, "On la lit en [cinq phases]."), (7.91, 9.29, "D'abord, la [reprise] :"), (9.53, 11.54, "après une crise, l'activité repart."),
        (11.78, 13.66, "Les prix sont calmes, les taux bas :"), (13.9, 14.91, "emprunter coûte peu."), (15.14, 16.21, "Puis l'[expansion] :"),
        (16.44, 19.99, "la croissance s'installe. Les entreprises embauchent et investissent,"), (20.13, 21.11, "le chômage baisse."),
        (21.34, 22.59, "Vient la [surchauffe] :"), (22.82, 28.56, "on achète plus vite que l'économie ne peut produire. Les [prix] grimpent, alors la banque centrale monte ses [taux] pour freiner."),
        (28.79, 30.34, "Ensuite, la [stagflation] :"), (30.58, 33.24, "la croissance stagne, mais les prix continuent de monter."),
        (33.46, 34.84, "Enfin, la [récession] :"), (35.07, 39.0, "l'activité recule, le chômage monte, et les taux baissent pour relancer."),
        (39.24, 40.69, "Elle dure [10 mois] en moyenne."), (40.91, 41.44, "Et aujourd'hui ?"), (41.66, 43.89, "Les États-Unis sont plutôt en haut de la [crête] :"),
        (44.13, 47.71, "une croissance forte, une inflation de fond à [3,3 %],"), (47.91, 49.46, "et la Fed vient de relever ses taux."),
        (49.7, 50.85, "Mais l'emploi cale."), (51.07, 52.1, "Quand la vague retombera,"), (52.29, 53.09, "personne ne le sait."),
        (53.32, 55.1, "Prochaines données le [23 décembre]."), (55.33, 55.69, "Et toi ?"), (55.95, 57.68, "Tu la vois retomber en douceur ?")]
CHUNKS = []                                             # morceaux de 6 mots au plus, temps au prorata des lettres
WORDT = []                                              # (temps du montage, mot) pour caler les annotations
import re
for a, b, s in SEGS:
    s = re.sub(r'\[[^\]]+\]', lambda m: m.group(0).replace(' ', '\u00a0'), s)
    words = s.split(' '); L = sum(len(w)+1 for w in words); acc = 0; cur = []; c0 = None
    for i, w in enumerate(words):
        tw0 = a+(b-a)*acc/L; acc += len(w)+1; WORDT.append((vt(tw0), w.strip('[],.:?')))
        if c0 is None: c0 = tw0
        cur.append(w)
        if len(cur) == 8 or w.endswith((',', '.', ':', '?')) or i == len(words)-1:
            CHUNKS.append((vt2(c0), vt2(a+(b-a)*acc/L), ' '.join(cur))); cur = []; c0 = None
for i in range(len(CHUNKS)-1):                          # chaque morceau reste jusqu'au suivant (sauf longue pause)
    a, b, s = CHUNKS[i]; n0 = CHUNKS[i+1][0]
    if n0-b < .6: CHUNKS[i] = (a, n0, s)
def word_t(w, after=0.0):
    for t, x in WORDT:
        if t >= after and x.lower().startswith(w.lower()): return t
    raise KeyError(w)

def caption(c, s, y=285, size=46):
    words = [(w.replace('[', '').replace(']', '').replace('\u00a0', ' '), '[' in w) for w in s.split(' ')]
    sp = tw(c, ' ', 'b', size); wd = [tw(c, w, 'b', size)+(20 if k else 0) for w, k in words]
    lines, cur, cw = [], [], 0
    for i, w in enumerate(wd):
        need = w+(sp if cur else 0)
        if cur and cw+need > 780: lines.append((cur, cw)); cur, cw = [], 0; need = w
        cur.append(i); cw += need
    lines.append((cur, cw)); bw = max(l for _, l in lines)+60; bh = len(lines)*72+28; y0 = y-(len(lines)-1)*36
    rr(c, 540-bw/2, y0-50, bw, bh, 26); col(c, '0B0E14', .72); c.fill()
    for li, (idx, lw) in enumerate(lines):
        x = 540-lw/2; yy = y0+li*72
        for i in idx:
            w, k = words[i]
            if k: rr(c, x, yy-34, wd[i], 64, 14); col(c, 'FFC24A'); c.fill(); ntext(c, w, x+10, yy, 'b', size, '14213D', 'l')
            else: ntext(c, w, x, yy, 'b', size, 'FFFFFF', 'l')
            x += wd[i]+sp

# ======================= 1. le grand livre (Veo) =======================
def read_all(p):
    cap = cv2.VideoCapture(p); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        out.append(f)
    return out
_V = {}
def veo(name):
    if name not in _V: _V[name] = read_all(f'{D}/decors/{name}.mp4')
    return _V[name]
def up(f): return cv2.cvtColor(cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB).astype(np.float32)
T_OPEN0, T_OPEN1, T_PL0, T_PL1 = 1.0, 2.5, 2.5, 4.3       # ouverture puis plongée
OPEN_A, OPEN_B = 186, 0                                     # fermeture lue à l'envers : image 186 (fermé) → 12 (ouvert)
PL_A, PL_B = 0, 200                                         # plongée utilisée (accélérée)
CART = np.float32([[675, 832], [900, 882], [852, 975], [640, 925]])   # cadre doré de la couverture (image tenue)
FEATHER = np.clip(np.minimum.reduce([XS, W-1-XS, np.arange(H, dtype=np.float32)[:, None].repeat(W, 1), H-1-np.arange(H, dtype=np.float32)[:, None].repeat(W, 1)])/120, 0, 1).astype(np.float32)
PQ = json.load(open(f'{D}/decors/page_quads.json')); HS = [np.array(h, np.float64) for h in PQ['H']]
def title_layer():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 240); c = cairo.Context(s); c.select_font_face('Permanent Marker')
    for k, (l, sz) in enumerate((('LE GRAND LIVRE', 48), ('DES CYCLES', 52), ('ÉCONOMIQUES', 50))):
        c.set_font_size(sz); e = c.text_extents(l); c.move_to(300-e.x_advance/2, 70+k*70)
        g = cairo.LinearGradient(0, 30+k*70, 0, 80+k*70); g.add_color_stop_rgb(0, 1, .9, .6); g.add_color_stop_rgb(1, .78, .52, .16); c.set_source(g); c.show_text(l)
    s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(240, 600, 4).astype(np.float32)/255
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [600, 0], [600, 240], [0, 240]]), CART)
    return cv2.warpPerspective(a[..., [2, 1, 0]]*255, M, (W, H)), cv2.warpPerspective(a[..., 3], M, (W, H))
TITLE = None

# ======================= 2. la mer agitée (dessinée sur la page) =======================
def rough_sea(c, t, prog=1.0, cf=None):
    """mer agitée façon gravure au fusain : quatre rangées de vagues qui déferlent (volutes, griffes d'écume, hachures), plus grandes vers le bas"""
    rows = [(820, .5), (1010, .7), (1260, .95), (1600, 1.3)]
    for ri, (yb, sc) in enumerate(rows):
        r = np.random.default_rng(40+ri); drift = (t*14*sc) % (300*sc); x = -260*sc-drift+r.uniform(0, 80)
        while x < W+200:
            wv = 300*sc*r.uniform(.85, 1.15); hgt = 150*sc*r.uniform(.8, 1.2); p = r.uniform(.58, .7)
            u = np.linspace(0, 1, 50); ys_ = yb-hgt*wave_shape(u, p); P = np.c_[x+u*wv, ys_]; sd = ri*1000+int(abs(x))
            if cf is not None:                                               # ombre sous la vague
                cf.move_to(*P[0]); [cf.line_to(*q) for q in P[1:]]; cf.line_to(P[-1, 0], yb+60*sc); cf.line_to(P[0, 0], yb+60*sc); cf.close_path(); cf.set_source_rgba(0, 0, 0, .16); cf.fill()
            stroke(c, P, 6*sc+1, 3.5*sc+1, .62, prog=prog, seed=sd, passes=3, amp=1.4)
            i = int(p*49); cx_, cy_ = P[i]; th = np.linspace(-1.3, 3.5, 30); rad = 46*sc*np.exp(-.24*th)
            V = np.c_[cx_+12*sc+rad*np.cos(th-1.57)*1.15, cy_+rad+rad*np.sin(th-1.57)]
            stroke(c, V, 5*sc+1, 2.2*sc, .7, prog=prog, seed=sd+1, passes=3, amp=1)
            for f_ in range(5):                                              # griffes d'écume
                b0 = V[min(len(V)-1, 4+f_*3)]; ang0 = -.9+f_*.25; ss = np.linspace(0, 1, 12); cu = 2.0*ss**1.5
                Lf_ = (18+10*f_)*sc; Q = np.c_[b0[0]+np.cumsum(np.cos(ang0+cu))*Lf_/12, b0[1]+np.cumsum(np.sin(ang0+cu))*Lf_/12]
                stroke(c, Q, 2.6*sc+.5, 1, .55, prog=prog, seed=sd+10+f_, passes=2, amp=.6)
            for h in range(9):                                               # hachures qui épousent le dos
                uu = .12+.06*h; xx = x+wv*uu; yy = np.interp(xx, P[:, 0], P[:, 1]); L_ = (30+50*math.sin(math.pi*uu/p if uu < p else 1))*sc
                stroke(c, [(xx, yy+5*sc), (xx-10*sc, yy+L_)], 2.2*sc, 1, .42, prog=prog, seed=sd+30+h, passes=1, amp=.5)
            x += wv*.9
    for k in range(9):                                                       # ciel : traits d'horizon
        r = np.random.default_rng(90+k); y = 560+k*22; xa = r.uniform(-50, 700)
        stroke(c, np.c_[np.linspace(xa, xa+r.uniform(150, 380), 20), y+np.sin(np.linspace(0, 2, 20))*3], 2.2, 1.2, .3, prog=prog, seed=90+k, passes=1, amp=1)

# ======================= 3. les 12 cycles du NBER =======================
CYC = [('1945-10', '1948-11', '1949-10'), ('1949-10', '1953-07', '1954-05'), ('1954-05', '1957-08', '1958-04'), ('1958-04', '1960-04', '1961-02'),
       ('1961-02', '1969-12', '1970-11'), ('1970-11', '1973-11', '1975-03'), ('1975-03', '1980-01', '1980-07'), ('1980-07', '1981-07', '1982-11'),
       ('1982-11', '1990-07', '1991-03'), ('1991-03', '2001-03', '2001-11'), ('2001-11', '2007-12', '2009-06'), ('2009-06', '2020-02', '2020-04')]
def mo(s): y, m = map(int, s.split('-')); return y*12+m-1
NOW = mo('2026-12'); M0 = mo('1945-10'); FUT = 70                  # vagues à venir : largeur indicative, en pointillés
def wave_shape(u, p):
    return np.where(u <= p, (1-np.cos(np.pi*np.clip(u/p, 0, 1)))/2, (1+np.cos(np.pi*np.clip((u-p)/(1-p), 0, 1)**.8))/2)
def sea_waves(sx, x0, ytr, hfun):
    """liste des vagues (polylignes écran) : 12 passées, l'actuelle (jusqu'à aujourd'hui), deux à venir"""
    out = []
    for k, (a, p, b) in enumerate(CYC):
        L = mo(b)-mo(a); e = mo(p)-mo(a); u = np.linspace(0, 1, 90); h = hfun(L*sx)
        out.append(dict(P=np.c_[x0+(mo(a)-M0+u*L)*sx, ytr-h*wave_shape(u, e/L)], crest=(x0+(mo(p)-M0)*sx, ytr-h), year=b[:4], kind='passe', h=h))
    L = NOW-mo('2020-04'); h = hfun(96*sx); u = np.linspace(0, 1, 60)
    out.append(dict(P=np.c_[x0+(mo('2020-04')-M0+u*L)*sx, ytr-h*(1-np.cos(np.pi*u*.97))/2], crest=(x0+(NOW-M0)*sx, ytr-h*(1-np.cos(np.pi*.97))/2), year='', kind='actuelle', h=h))
    for j in range(2):
        u = np.linspace(0, 1, 40); xa = x0+(NOW-M0+j*FUT)*sx; hh = h*.95
        if j == 0: P = np.c_[xa+u*FUT*sx, ytr-hh*(1+np.cos(np.pi*u**.8))/2*(1-np.cos(np.pi*.97))/2/1.0]
        else: P = np.c_[xa+u*FUT*sx, ytr-hh*wave_shape(u, .7)]
        out.append(dict(P=P, kind='avenir', h=hh))
    return out
def hsea_intro(wpx): return min(470, 230+1.7*wpx)
SX_I, X0_I, YTR_I = 1.0, 40, 1300                                  # v2 : les 12 vagues tiennent dans l'écran, vue d'ensemble sans travelling
SEA_W = X0_I+(NOW-M0+2*FUT)*SX_I+40
def sea_cam(t):
    prog = clamp((t-4.45)/1.7); head = X0_I+prog*(SEA_W-X0_I); return 0.0                                 # vue d'ensemble de la mer des cycles
def sea_scene(c, gold_c, t, prog, fade_others=0.0, keep=10, alpha=1.0, sx=SX_I, x0=X0_I, ytr=YTR_I, hfun=hsea_intro, labels=True, lw=1.0, cf=None):
    waves = sea_waves(sx, x0, ytr, hfun); xmax = waves[-1]['P'][-1, 0]
    for k, wv in enumerate(waves):
        P = wv['P']; xa = P[0, 0]; pr = clamp((prog*(xmax-x0+40)-(xa-x0))/max(1, P[-1, 0]-xa))
        if pr <= 0: continue
        a = alpha*(1-fade_others if k != keep else 1)
        if a <= 0: continue
        if wv['kind'] == 'avenir':
            Q, _ = resample(P, 4)
            for q in range(0, len(Q)-6, 14): stroke(c, Q[q:q+6], 2.6*lw, 2*lw, .45*a, prog=clamp(pr*len(Q)/max(1, q+6)), seed=300+k*10+q, passes=1, amp=.8)
            continue
        Q, _ = resample(P, 3); stroke(c, Q, 5*lw, 3.4*lw, .62*a, prog=pr, seed=k, passes=3, amp=1.3)
        if cf is not None and pr > 0:
            n_ = max(2, int(len(Q)*pr)); cf.move_to(*Q[0]); [cf.line_to(*q) for q in Q[1:n_]]; cf.line_to(Q[n_-1, 0], ytr+50); cf.line_to(Q[0, 0], ytr+50); cf.close_path(); cf.set_source_rgba(0, 0, 0, .2*a); cf.fill()
        if pr >= 1 and wv['kind'] == 'passe':                                 # volute de la crête et hachures
            cx_, cy_ = wv['crest']; s_ = wv['h']/200; th = np.linspace(-1.2, 3.4, 24); rad = 26*s_*np.exp(-.25*th)
            stroke(c, np.c_[cx_+8*s_+rad*np.cos(th-1.57)*1.1, cy_+rad+rad*np.sin(th-1.57)], 3.6*lw, 1.8*lw, .65*a, seed=k+50, passes=2, amp=.6)
            for xx in np.arange(P[0, 0]+4, P[-1, 0]-2, 7*lw):
                yy = np.interp(xx, P[:, 0], P[:, 1]); stroke(c, [(xx, yy+4), (xx-6*lw, yy+min(60, (ytr-yy)*.6+10))], 1.1*lw, 1, .22*a, seed=int(xx)+k, passes=1, amp=.4)
        if wv['kind'] == 'actuelle' and pr > .2:
            Q2 = offset(Q[:max(2, int(len(Q)*pr))], -6*lw); stroke(gold_c, Q2, 3.6*lw, 2.4*lw, .85*a, seed=77, passes=2, amp=1)
    return waves

# ======================= 4. la vague type (monde : x en px, y écran) =======================
YT, YC = 1690, 1150                                                  # creux et crête : il monte vraiment dans l'écran
XC, XT2 = 1650, 2700                                                 # crête, creux suivant
SWELL = {'v': 0.0}                                                   # la crête gonfle pendant la surchauffe
def model_y(x):
    x = np.asarray(x, float); A = YT-YC
    y = np.where(x < 0, YC+A*(1-np.cos(np.pi*np.clip((x+1050)/1050, 0, 1)**.8))/2, 0)
    y = np.where((x >= 0) & (x < XC), YT-A*(1-np.cos(np.pi*x/XC))/2, y)
    y = np.where((x >= XC) & (x < XT2), YC+A*(1-np.cos(np.pi*np.clip((x-XC)/(XT2-XC), 0, 1)**.8))/2, y)
    y = np.where(x >= XT2, YT-A*(1-np.cos(np.pi*np.clip((x-XT2)/XC, 0, 1)))/2, y)
    return y-SWELL['v']*60*np.exp(-((x-XC)/300)**2)
def catmull(K, n=14):
    P = np.array(K, float); P = np.vstack([P[0], P, P[-1]]); out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for u in np.linspace(0, 1, n, endpoint=False): out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    out.append(P[-2]); return np.array(out)
def lip_pts(L, brk=0.0):
    """lèvre qui se dresse à la crête puis s'enroule vers l'avant en volute ouverte (L : 0..1) ; brk : elle se brise et retombe"""
    b0 = XC+40; y0 = float(model_y(XC+40))-4
    rise = catmull([(b0-80, y0+6), (b0+60, y0-20*L), (b0+170*L, y0-150*L)], 10)
    cx_, cy_ = b0+330*L, y0-40*L; th = np.linspace(-2.5, 2.3+.8*brk, 70); r = 200*L*(1-.62*(th+2.5)/(4.8+.8*brk))
    sp = np.c_[cx_+r*np.cos(th)*1.1, cy_+r*np.sin(th)]
    sp[:, 1] += brk*170*np.clip((th+.5)/2.8, 0, 1)**2; sp[:, 0] += brk*60*np.clip((th+1)/3, 0, 1)
    return np.r_[rise, sp]
# position de Mister Coin (x monde) : la phase se lit à sa place sur la vague
KX = [(7.5, -10), (7.9, 0), (15.1, 150), (21.3, 1480), (28.8, 1680), (33.9, 1860), (40.8, 2640), (42.8, 2700)]
COINX = PchipInterpolator([a for a, _ in KX], [b for _, b in KX])
def coin_x(t): return float(COINX(clamp(t, KX[0][0], KX[-1][0])))
AX, AY = 380, None                                                    # Mister Coin à x = 380 à l'écran pendant la démonstration

# ======================= 5. aujourd'hui : la mer cadrée sur la vague actuelle =======================
SX_F = 5.6; X_NOW = 640; YTR_F = 1700
def hsea_final(wpx): return min(560, 140+.75*wpx)
X0_F = X_NOW-(NOW-M0)*SX_F

# ======================= Mister Coin (deux clips de surf, planche resserrée et verrouillée) =======================
CX_, DECK, BOT = 643, 561, 637; x0c, x1c, y0c, y1c = CX_-450, CX_+450, 0, 690; CW = x1c-x0c
S_COIN = 193/182; SQ, KEEP = .42, 115
_mx = np.arange(CW, dtype=np.float32)-CW/2; _srcx = np.where(np.abs(_mx) <= KEEP, _mx, np.sign(_mx)*(KEEP+(np.abs(_mx)-KEEP)/SQ))+CW/2
_gy, _gx = np.mgrid[0:y1c-y0c, 0:CW].astype(np.float32); _MX = np.where(_gy >= DECK-8, np.tile(_srcx.astype(np.float32), (y1c-y0c, 1)), _gx).astype(np.float32)
class Clip:
    def __init__(self, name): self.name = name; self.raw = None; self.cache = {}
    def __len__(self): return 240
    def get(self, i):
        if i in self.cache: return self.cache[i]
        if self.raw is None: self.raw = read_all(f'{R}/mister_coin/veo/{self.name}.mp4')
        f = cv2.cvtColor(self.raw[min(i, len(self.raw)-1)], cv2.COLOR_BGR2RGB)[y0c:y1c, x0c:x1c]
        cc, aa = VC._key(np.ascontiguousarray(f)); cc = np.clip(cc, 0, 255).astype(np.float32); aa = aa.astype(np.float32)
        band = aa[:, CW//2-150:CW//2+150] > .5; rws = np.nonzero(band.any(1))[0]; sh = BOT-rws.max() if len(rws) else 0
        Mv = np.float32([[1, 0, 0], [0, 1, sh]]); cc = cv2.warpAffine(cc, Mv, (CW, y1c-y0c)); aa = cv2.warpAffine(aa, Mv, (CW, y1c-y0c))
        cc = cv2.remap(cc, _MX, _gy, cv2.INTER_LINEAR); aa = cv2.remap(aa, _MX, _gy, cv2.INTER_LINEAR)
        if self.name.endswith('reactions'):
            bc, ba = CLP.get(0); y_ = DECK-2
            cc[y_:] = bc[y_:].astype(np.float32); aa[y_:] = ba[y_:].astype(np.float32)/255
            # la longue planche du clip « réactions » dépasse au-dessus de la planche remplacée (bande claire en travers de l'écran) :
            # entre DECK-28 et DECK-2, on ne garde que les chaussures (pixels sombres, sous les jambes) et on efface le bois
            yl = DECK-32; xs = np.nonzero(aa[yl] > .5)[0]
            xa, xb = (xs.min()-80, xs.max()+80) if len(xs) else (CW//2-130, CW//2+130)
            band = slice(DECK-28, y_); keep = (cc[band].max(2) < 150).astype(np.float32)
            keep[:, :max(0, xa)] = 0; keep[:, xb:] = 0
            keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, np.ones((7, 1), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=0)       # le liseré fin du bois part, les chaussures restent
            keep = cv2.GaussianBlur(keep, (0, 0), .8); aa[band] *= keep
            legs = cv2.dilate((aa[DECK-42] > .3).astype(np.uint8)[None], np.ones((1, 13), np.uint8))[0].astype(np.float32)   # au-dessus : seulement les jambes
            aa[DECK-38:DECK-28] *= legs[None]
            # pied levé : les semelles de la planche de remplacement restent sur le bois ; on les repeint couleur bois, rangée par rangée
            foot = aa[y_-6:y_].max(0) > .5; foot = cv2.dilate(foot.astype(np.uint8)[None], np.ones((1, 15), np.uint8))[0] > 0
            for yy in range(y_, min(y_+34, cc.shape[0])):
                dk = (cc[yy].max(1) < 165) & (aa[yy] > .5); wood = (~dk) & (aa[yy] > .9)
                fix = dk & ~foot; fix[:CW//2-260] = False; fix[CW//2+260:] = False
                if fix.any() and wood.sum() > 20: cc[yy, fix] = np.median(cc[yy, wood], axis=0)
        out = (cc.astype(np.uint8), (aa*255).astype(np.uint8))
        if len(self.cache) > 40: self.cache.clear()
        self.cache[i] = out; return out
class View:
    def __init__(self, clip, a, b, k): self.clip, self.a, self.b, self.k = clip, a, b, k
    def __len__(self): return self.b-self.a
    def __getitem__(self, i): return self.clip.get(self.a+i)[self.k]
CLP, CLR = Clip('classique_surf_parle'), Clip('classique_surf_reactions')
SCHED = [(7.5, 7.9, CLR, 0, 10), (7.9, 11.0, CLP, 0, 58), (11.0, 13.3, CLP, 60, 110), (13.3, 15.1, CLP, 0, 40),
         (15.1, 17.4, CLP, 60, 110), (17.4, 19.6, CLP, 160, 212), (19.6, 21.3, CLP, 60, 100), (21.3, 23.0, CLP, 160, 200),
         (23.0, 26.0, CLP, 110, 160), (26.0, 28.8, CLP, 0, 58), (28.8, 31.0, CLP, 110, 155), (31.0, 33.9, CLR, 56, 120),
         (33.9, 36.5, CLP, 110, 160), (36.5, 38.8, CLP, 0, 55), (38.8, 40.8, CLP, 160, 205), (40.8, 42.8, CLR, 58, 122),
         (42.8, 44.8, CLR, 122, 168), (44.8, 47.4, CLP, 0, 58), (47.4, 49.6, CLP, 60, 110), (49.6, 51.5, CLP, 110, 150),
         (51.5, 53.0, CLR, 140, 190), (53.0, 55.3, CLP, 0, 50), (55.3, 60.0, CLP, 160, 240)]
def coin_rgba(t):
    for a, b, clip, s0, s1 in SCHED:
        if a <= t < b or (b == SCHED[-1][1] and t >= a):
            sp = (s1-s0-1)/24/(b-a); k = (t-a)*FPS
            c, (al,) = fluidite60(View(clip, s0, s1, 0), k, (View(clip, s0, s1, 1),), sp=sp)
            return c.astype(np.float32), al.astype(np.float32)/255
    return None
def place_coin(img, t, fx, fy, ang, sol=1.0):
    r = coin_rgba(t)
    if r is None: return img
    c, a = r; ax, ay = CW/2, BOT-4
    M = cv2.getRotationMatrix2D((ax, ay), -math.degrees(ang), S_COIN); M[0, 2] += fx-ax; M[1, 2] += fy-ay
    C = cv2.warpAffine(c, M, (W, H)); A = cv2.warpAffine(a, M, (W, H))
    return integrer(img, C, A, (fx, fy), 1.0, reflet=False, lueur=.85, sol=sol)

# ======================= annotations par phase =======================
X1, X2 = 70, 430; YT1, YL1, YL2, YL3 = 450, 535, 605, 675
def N(txt, x, y, t0, t1, size=60, dur=None, **kw):
    return Note(txt, x, y, size, t0, dur or max(.45, len(txt)*.055), t1, **kw)
NOTES = []
def phase_notes():
    tR, tE, tS, tG, tC = vt(7.95), vt(15.15), vt(21.36), vt(28.8), vt(33.5)
    NOTES.extend([
        N('REPRISE', X1, YT1, tR, tE-.5, 96, 1.0, fam='Permanent Marker', gold_under=True),
        N('activité', X1, YL1, word_t('repart'), tE-.5, arrow_='↑'), N('prix calmes, taux bas', X1, YL2, word_t('calmes')-.2, tE-.5),
        N('crédit bon marché', X1, YL3, word_t('emprunter'), tE-.5),
        N('EXPANSION', X1, YT1, tE, tS-.5, 96, 1.0, fam='Permanent Marker', gold_under=True),
        N('croissance', X1, YL1, word_t('croissance', tE), tS-.5, arrow_='↑'), N('embauches', X1, YL2, word_t('embauchent'), tS-.5, arrow_='↑'),
        N('investissement', X2, YL2, word_t('investissent'), tS-.5, arrow_='↑'), N('chômage', X1, YL3, word_t('chômage', tE), tS-.5, arrow_='↓'),
        N('SURCHAUFFE', X1, YT1, tS, tG-.5, 96, 1.1, fam='Permanent Marker', gold_under=True),
        N('demande  >  production', X1, YL1, word_t('achète'), tG-.5, dur=1.3), N('prix', X1, YL2, word_t('prix', tS), tG-.5, arrow_='↑'),
        N('taux', X2, YL2, word_t('taux', tS), tG-.5, arrow_='↑'),
        N('STAGFLATION', X1, YT1, tG, tC-.5, 96, 1.1, fam='Permanent Marker', gold_under=True),
        N('croissance qui stagne', X1, YL1, word_t('stagne'), tC-.5, dur=1.1), N('prix', X1, YL2, word_t('continuent'), tC-.5, arrow_='↑'),
        N('RÉCESSION', X1, YT1, tC, vt(40.3), 96, 1.0, fam='Permanent Marker', gold_under=True),
        N('activité', X1, YL1, word_t('recule'), vt(39.0), arrow_='↓'), N('chômage', X2, YL1, word_t('monte', tC), vt(39.0), arrow_='↑'),
        N('taux', X1, YL2, word_t('baissent'), vt(39.0), arrow_='↓'), N('pour relancer', X1+190, YL2, word_t('relancer'), vt(39.0), 52),
        # vague type : noms des phases le long du trait (carte), écrits pendant « On la lit en cinq phases »
    ])
    # mer : titre et compteur
    NOTES.extend([N('12 vagues depuis 1948', 120, 600, 4.9, 6.35, 76, 1.0, gold_under=True),
                  N('largeur = vraie durée de chaque cycle (NBER)', 80, 1500, 5.6, 6.35, 36, .9),
                  N('une vague type', 300, 600, 6.8, 7.85, 72, .8)])
    return NOTES
ANN_DONE = False

# ======================= image =======================
def dive_z(t): return 1+.75*ease((t-3.75)/.55)             # plongée dans la mer au fusain à la fin du livre (ancien temps)
def dive_M(z, cx=540, cy=1330): return np.float32([[z, 0, cx*(1-z)], [0, z, cy*(1-z)]])
T_REEL = [0.0]
def frame(k):
    T_REEL[0] = k/FPS; return frame_t(warp(k/FPS))
def frame_t(t):
    global TITLE, ANN_DONE
    if not ANN_DONE: phase_notes(); ANN_DONE = True
    set_boil(T_REEL[0])
    SWELL['v'] = ease((t-vt(21.36))/(vt(28.8)-vt(21.36)))*(1-ease((t-vt(33.5))/2.0))
    sline, cl = mask_surface(); shatch, ch = mask_surface(); sfill, cf = mask_surface(); sgold, cg = mask_surface(); sann, ca = mask_surface()
    img = None; coin = None
    # ---------- livre ----------
    if t < T_PL1:
        if t < T_OPEN0: f = veo('livre_fermeture')[200]
        elif t < T_OPEN1: u = ease((t-T_OPEN0)/(T_OPEN1-T_OPEN0)); f = veo('livre_fermeture')[int(OPEN_A+(OPEN_B-OPEN_A)*u)]
        else:
            u = ein(.35*clamp((t-T_PL0)/(T_PL1-T_PL0)))/ein(.35) if False else clamp((t-T_PL0)/(T_PL1-T_PL0))**1.5
            fi = int(PL_A+(PL_B-PL_A)*u); f = veo('livre_plongee')[fi]
        bk = up(f)
        if t < T_OPEN0+.15:
            if TITLE is None: TITLE = title_layer()
            ta = clamp(t/.4)*(1-clamp((t-T_OPEN0+.15)/.15)); tc, tA = TITLE
            bk = bk*(1-tA[..., None]*ta)+tc*tA[..., None]*ta
        if t >= T_PL0:                                       # la mer dessinée sur la page, en perspective (suivi de la page)
            fi = int(PL_A+(PL_B-PL_A)*clamp((t-T_PL0)/(T_PL1-T_PL0))**1.5)
            s2, c2 = mask_surface(); s3, c3 = mask_surface(); rough_sea(c2, t, prog=ease(clamp((t-T_PL0)/.9)), cf=c3); m = np.clip(charcoal(to_np(s2), 1.1)+charcoal(cv2.GaussianBlur(to_np(s3), (0, 0), 8), .9)*.8*ease(clamp((t-T_PL0-.3)/.8)), 0, 1)
            Hrel = HS[fi]@np.linalg.inv(HS[PL_B]); S1 = np.diag([720/W, 1280/H, 1]); Sv = np.diag([W/720, H/1280, 1])
            Mw = Sv@Hrel@S1; mw = cv2.warpPerspective(m, Mw, (W, H))
            bk = bk*(1-mw[..., None]*.85)+COAL*mw[..., None]*.85
            if t > T_PL1-.4:                                  # fondu vers notre kraft, posé dans la même perspective que la page
                v = ease((t-(T_PL1-.4))/.4); kp = paper*(1-m[..., None]*.9)+COAL*m[..., None]*.9
                kw = cv2.warpPerspective(kp, Mw, (W, H)); km = cv2.warpPerspective(FEATHER, Mw, (W, H))[..., None]*v
                bk = bk*(1-km)+kw*km
        zd = dive_z(t)
        if zd > 1.001: bk = cv2.warpAffine(bk, dive_M(zd), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return finish(bk, t, None, None)
    # ---------- papier ----------
    img = paper.copy()
    if t < 7.9:                                               # la mer agitée s'efface, les cycles se dessinent
        er = clamp((t-4.3)/.6)
        if er < 1:
            s2, c2 = mask_surface(); s3, c3 = mask_surface(); rough_sea(c2, t, cf=c3); m = np.clip(to_np(s2)*1.1+cv2.GaussianBlur(to_np(s3), (0, 0), 8)*.8, 0, 1); xe = -150+(W+300)*ease(er)
            m = cv2.warpAffine(m, dive_M(dive_z(t)), (W, H), flags=cv2.INTER_LINEAR)          # on reste plongé dans la mer pendant la gomme
            m = m*np.clip((XS-xe)/150, 0, 1); cl_m = m
            img = img*(1-charcoal(cl_m)[..., None]*.9)+COAL*charcoal(cl_m)[..., None]*.9
            if 0 < er < 1:                                    # traînée d'estompe derrière la gomme
                smear = cv2.GaussianBlur(m, (0, 0), 14)*np.clip(1-np.abs(XS-xe)/160, 0, 1)*.4; img = img*(1-smear[..., None]*.5)+COAL*smear[..., None]*.5
        prog = clamp((t-4.45)/1.7); fo = clamp((t-6.3)/.45); camx = sea_cam(t)
        if t < 6.6:
            waves = sea_scene(cl, cg, t, prog, fade_others=fo, cf=cf, x0=X0_I-camx)
            for kk, wv in enumerate(waves[:12]):                 # numéros 1 à 12 au-dessus des crêtes
                tn = 4.45+1.7*(wv['crest'][0]+camx-X0_I)/(SEA_W-X0_I)+.05
                if t > tn:
                    ca.set_source_rgba(0, 0, 0, .8*(1-fo)); ca.select_font_face('Caveat Brush'); ca.set_font_size(34); ca.move_to(wv['crest'][0]-9, wv['crest'][1]-30); ca.show_text(str(kk+1))
                    ca.set_font_size(28); ca.move_to(wv['P'][-1, 0]-26, YTR_I+80+(kk % 2)*36); ca.set_source_rgba(0, 0, 0, .7*(1-fo)); ca.show_text(wv['year'])
            if t > 5.9:
                xn = waves[12]['crest'][0]; ca.set_source_rgba(0, 0, 0, .8*(1-fo)); ca.select_font_face('Caveat Brush'); ca.set_font_size(32)
                ya_ = waves[12]['crest'][1]; ca.move_to(min(xn-70, W-185), ya_-130); ca.show_text("aujourd'hui")
                arrow(ca, min(xn, W-30), ya_-25, '↓', 90, clamp((t-6.0)/.4), 31, .75*(1-fo)); ca.set_font_size(54); ca.move_to(min(waves[-1]['P'][0, 0]+10, W-70), YTR_I-170); ca.show_text('?')
        else:                                                 # une vague se détache et devient la vague type (vue entière puis zoom)
            sea_scene(cl, cg, t, 1.0, fade_others=fo, keep=-1, cf=cf, x0=X0_I-sea_cam(t))
            u = ease((t-6.6)/.5); zt = ease((t-7.1)/.8); z = .34+(1-.34)*zt; shf = -300*(1-zt)
            if t < 7.1:
                waves = sea_waves(SX_I, X0_I-sea_cam(t), YTR_I, hsea_intro); P9 = resample(waves[10]['P'], 1)[0]; P9 = P9[np.linspace(0, len(P9)-1, 200).astype(int)]
                xw = np.linspace(0, XT2, 200); Ps = model_screen(xw, 7.1, .34, -300)
                stroke(cl, P9*(1-u)+Ps*u, 4.5, 3.4, .6, seed=9, passes=3, amp=1.3)
            else:
                draw_model(t, cl, ch, cf, cg, ca, z=z, pivot=np.array([AX, YT]), shift=shf)
            if t > 7.5: coin = ('model', t)
    elif t < 42.8:
        coin = ('model', t); draw_model(t, cl, ch, cf, cg, ca)
    if t >= 42.8:
        coin = ('today', t); draw_today(t, cl, ch, cf, cg, ca)
    # ---------- annotations ----------
    anno = to_np(sann) if False else None
    for nt in NOTES:
        m = nt.draw(t, ca, cg)
        if m is not None: anno = m if anno is None else np.maximum(anno, m*.95)
    annm = to_np(sann)
    if anno is not None: annm = np.maximum(annm, anno)
    rb = np.random.default_rng(8000+BOIL['k']); annm = cv2.warpAffine(annm, np.float32([[1, 0, rb.uniform(-.7, .7)], [0, 1, rb.uniform(-.7, .7)]]), (W, H))
    fill = to_np(sfill); line = to_np(sline); hatch = to_np(shatch)
    fill = cv2.GaussianBlur(fill, (0, 0), 10)
    dark = np.clip(charcoal(fill, .9)*.85+charcoal(hatch)+charcoal(line, 1.15)+charcoal(annm, 1.2), 0, 1)
    img = img*(1-dark[..., None])+COAL*dark[..., None]
    gm = np.clip(to_np(sgold)*(.6+.6*G), 0, 1)
    sh = .5+.5*np.cos((XS-(-300+(t*260) % 1700))/90); goldc = GOLD_LO[None, None]+(GOLD_HI-GOLD_LO)[None, None]*np.clip(sh, 0, 1)[..., None]**3
    glow = cv2.GaussianBlur(gm, (0, 0), 9)*.35
    img = img*(1-gm[..., None])+goldc*gm[..., None]+glow[..., None]*np.array([255, 190, 80], np.float32)*.5
    # plaques de verre
    img = plates(img, t)
    # Mister Coin
    if coin: img = draw_coin(img, t)
    return finish(img, t, None, None)

def model_cam(t):
    return coin_x(t)-AX
def model_screen(xw, t, z=1.0, shift=0.0, pivot=None):
    cx = model_cam(t); P = np.c_[np.asarray(xw, float)-cx, model_y(xw)]
    pv = np.array([AX, YT]) if pivot is None else pivot
    return (P-pv)*z+pv+[shift, 0]
def draw_model(t, cl, ch, cf, cg, ca, alpha=1.0, z=1.0, pivot=None, shift=0.0):
    cx = model_cam(t); xw = np.arange(cx-260-(W/z if z < 1 else 0), cx+(W+260)/z+300, 6.0/max(z, .3)); P = np.c_[xw-cx, model_y(xw)]
    sidx = np.arange(len(P)); P[:, 1] += 4.5*np.sin(2*np.pi*(xw/700-t*.35))          # houle
    if pivot is not None: P = (P-pivot)*z+pivot+[shift, 0]
    # corps : estompe et bande sombre sous le trait
    cf.move_to(*P[0]); [cf.line_to(*p) for p in P[1:]]; cf.line_to(P[-1, 0], H+60); cf.line_to(P[0, 0], H+60); cf.close_path(); cf.set_source_rgba(0, 0, 0, .18*alpha); cf.fill()
    stroke(cf, offset(P, 40), 90, 90, .22*alpha, seed=3, passes=1, amp=0, tip=False)
    stroke(cl, P, 6.5, 5, .62*alpha, seed=1, passes=4)
    # lèvre : s'enroule pendant la surchauffe, se brise pendant la stagflation, disparaît dans l'écume pendant la récession
    tS, tG, tC = vt(21.36), vt(28.8), vt(33.5)
    L = ease((t-tS)/(tG-tS))*(1 if t < tC else 1-ease((t-tC)/1.5)); brk = ease((t-tG)/(tC-tG))
    if L > .02:
        Lp = lip_pts(L, brk); Lp[:, 0] -= cx
        if pivot is not None: Lp = (Lp-pivot)*z+pivot+[shift, 0]
        stroke(cl, Lp, 6, 3, .7*alpha, seed=11, passes=3, amp=1.2)
        for h_ in range(14):                                                           # rouleau en hachures fines qui suivent la courbure
            j0 = 10+h_*3
            if j0+7 < len(Lp): stroke(ch, offset(Lp[j0:j0+7], 10+(h_ % 4)*7), 1.8, .9, .32*alpha, seed=60+h_, passes=1, amp=.5)
        stroke(cg, offset(Lp[:40], -7), 7, 3, .85*alpha*min(1, L*1.5), seed=12, passes=2, amp=1)
        for f_ in range(9):                                                            # griffes d'écume
            r_ = np.random.default_rng(900+f_); base = Lp[min(len(Lp)-1, 16+f_*3)]
            grow = clamp((t-tS-1-f_*.3)/1.5)*(.75+.25*math.sin(t*2.1+f_))*(1+brk)
            if grow <= 0: continue
            Lf_ = (30+40*r_.uniform(.5, 1))*grow; ang0 = -r_.uniform(.3, 1.0); ss = np.linspace(0, 1, 18); curl = 2.2*ss**1.6
            Q = np.c_[base[0]+np.cumsum(np.cos(ang0+curl))*Lf_/18, base[1]-4+np.cumsum(np.sin(ang0+curl))*Lf_/18]
            stroke(cl, Q, 3.2, 1.0, .5*alpha, seed=900+f_, passes=2, amp=.8)
        if brk > 0:                                                                     # embruns
            r_ = np.random.default_rng(42)
            for i in range(int((t-tG)/.02)):
                tb = tG+i*.02; age = t-tb
                if age > 1.1: continue
                src = Lp[int(r_.uniform(10, len(Lp)-1))]; vx, vy = r_.uniform(40, 260), r_.uniform(-260, -60)
                ca.set_source_rgba(0, 0, 0, .6*(1-age/1.1)*alpha); ca.arc(src[0]+vx*age, src[1]+vy*age+320*age*age, r_.uniform(1.2, 3.4)*(1+age*.6), 0, 2*math.pi); ca.fill()
    if t > tC:                                                                          # écume du déferlement autour de lui
        for e in range(16):
            r_ = np.random.default_rng(1500+e); xe_ = coin_x(t)-140+r_.uniform(0, 260); ye = model_y(xe_)-r_.uniform(0, 26)
            rad = r_.uniform(8, 18)*(1-ease((t-vt(40.3))/1.5)); A_ = np.linspace(0, 2*math.pi*1.6, 34)+t*r_.choice([-3, 3])
            if rad <= 1: continue
            rr_ = rad*(1-.35*np.linspace(0, 1, 34)); stroke(cl, np.c_[xe_-cx+rr_*np.cos(A_), ye+rr_*.7*np.sin(A_)], 2.4, 1.3, .45*alpha, seed=1500+e, passes=1, amp=.6)
    # lignes de courant sur le dos, hachures, mer du creux
    Pb, _ = resample(P[(P[:, 0] > -200) & (P[:, 0] < XC-cx-60)], 5) if ((P[:, 0] > -200) & (P[:, 0] < XC-cx-60)).sum() > 3 else (None, 0)
    if Pb is not None and len(Pb) > 10:
        for li, dd in enumerate((40, 90, 150, 220)):
            Ql = offset(Pb, dd); n_ = len(Ql); per = 76+li*14; ph = (t*(70-li*8)+li*37) % per; st = -per+ph
            while st < n_:
                a0, a1 = int(max(0, st)), int(min(n_-1, st+46+li*6))
                if a1-a0 > 4: stroke(ch, Ql[a0:a1], 3.4-li*.3, 1.6, .42*alpha, seed=700+li*50+int(st), passes=2, amp=1.2)
                st += per
    for h in range(30):
        r_ = np.random.default_rng(h); ph = (r_.uniform(0, 1)+t*r_.uniform(.06, .12)) % 1
        xh = cx-200+ph*(W+400); yh = model_y(xh)+r_.uniform(30, 160)
        Q = np.c_[np.linspace(xh, xh+r_.uniform(30, 70), 12), model_y(np.linspace(xh, xh+r_.uniform(30, 70), 12))+(yh-model_y(xh))]
        Q[:, 0] -= cx
        if pivot is not None: Q = (Q-pivot)*z+pivot+[shift, 0]
        stroke(ch, Q, 3, 1.4, .36*math.sin(math.pi*ph)**.4*alpha, seed=100+h, passes=2, amp=1.2)
    for e in range(int(t*3)):                                                           # éclats dorés
        r_ = np.random.default_rng(1200+e); age = t-e/3
        if age > .55: continue
        xx = cx+r_.uniform(60, W-60); yy = model_y(xx)+r_.uniform(8, 70); sz = 11*math.sin(math.pi*age/.55); px = xx-cx
        cg.set_source_rgba(0, 0, 0, .95*alpha); cg.set_line_width(2.2); cg.move_to(px-sz, yy); cg.line_to(px+sz, yy); cg.stroke(); cg.move_to(px, yy-sz*1.3); cg.line_to(px, yy+sz*1.3); cg.stroke()
    # noms des phases (carte) le long du trait, discrets
    for name, xx in (('reprise', 40), ('expansion', 820), ('surchauffe', XC), ('stagflation', 1880), ('récession', 2330)):
        px = xx-cx
        if -100 < px < W+100:
            py = model_y(xx); ca.set_source_rgba(0, 0, 0, .45*alpha); ca.select_font_face('Caveat Brush'); ca.set_font_size(48)
            e = ca.text_extents(name); ca.move_to(px-e.x_advance/2, py+120); ca.show_text(name)

def draw_today(t, cl, ch, cf, cg, ca):
    v = ease((t-42.8)/1.2)                                                              # la mer revient (le zoom arrière)
    if t < 44.2: draw_model(t, cl, ch, cf, cg, ca, alpha=1-v, z=1-.5*v, pivot=np.array([AX, YT]))
    zz = 1.6-.6*v; piv = np.array([X_NOW, YTR_F])
    waves = sea_waves(SX_F, X0_F, YTR_F, hsea_final)
    for k, wv in enumerate(waves):
        P = (wv['P']-piv)*zz+piv
        if P[-1, 0] < -50 or P[0, 0] > W+50: continue
        if wv['kind'] == 'avenir':
            Q, _ = resample(P, 4); br = .7+.3*math.sin(t*2.4+k) if t > vt(51.0) else 1
            for q in range(0, len(Q)-8, 18): stroke(cl, Q[q:q+8], 5, 4, .6*v*br, seed=300+k*10+q, passes=2, amp=1)
            continue
        Q, _ = resample(P, 4); stroke(cl, Q, 6.5, 5, .62*v, seed=k, passes=4)
        cf.move_to(*Q[0]); [cf.line_to(*p) for p in Q[1:]]; cf.line_to(Q[-1, 0], H+60); cf.line_to(Q[0, 0], H+60); cf.close_path()
        if wv['kind'] == 'actuelle':                                                   # pas de bord vertical net sous la crête : le lavis s'estompe
            gr = cairo.LinearGradient(Q[-1, 0]-260, 0, Q[-1, 0], 0); gr.add_color_stop_rgba(0, 0, 0, 0, .17*v); gr.add_color_stop_rgba(1, 0, 0, 0, 0); cf.set_source(gr)
        else: cf.set_source_rgba(0, 0, 0, .17*v)
        cf.fill()
        for xx in np.arange(max(Q[0, 0], -20), min(Q[-1, 0], W+20), 16):
            yy = np.interp(xx, Q[:, 0], Q[:, 1]); stroke(ch, [(xx, yy+8), (xx-12, yy+60)], 1.8, 1, .25*v, seed=int(xx)+k, passes=1, amp=.5)
        if wv['kind'] == 'actuelle': stroke(cg, offset(Q, -8), 7, 4, .85*v, seed=77, passes=2, amp=1)
        if wv['kind'] == 'passe' and wv['year'] in ('2020',):
            ca.set_source_rgba(0, 0, 0, .6*v); ca.select_font_face('Caveat Brush'); ca.set_font_size(40); ca.move_to(max(20, P[-1, 0]-230), YTR_F+90); ca.show_text('2009-2020')
    ca.set_source_rgba(0, 0, 0, .75*v); ca.select_font_face('Caveat Brush'); ca.set_font_size(44); ca.move_to(X_NOW-330, YTR_F+90); ca.show_text("depuis 2020")
    if t > 45.0:                                                                        # repère doré « on est ici »
        u = clamp((t-45.0)/.8); cr = waves[12]['crest']
        A0, A1 = np.array((cr[0]-330, cr[1]-115)), np.array((cr[0]-205, cr[1]-60))      # au-dessus de la vague précédente, pointée vers Mister Coin
        stroke(cg, np.linspace(A0, A1, 20), 6, 5, .9, prog=u*1.4, seed=5, passes=2)
        if u > .7:
            dd = (A1-A0)/np.hypot(*(A1-A0)); nr = np.array([-dd[1], dd[0]]); vv = clamp((u-.7)/.3)
            for sg in (-1, 1): stroke(cg, np.linspace(A1, A1-dd*34+nr*sg*26, 10), 6, 5, .9, prog=vv, seed=6+sg, passes=2)
        if u > .3:
            ca.set_source_rgba(.35, .22, .03, clamp((u-.3)*2)); ca.select_font_face('Caveat Brush'); ca.set_font_size(72); ca.move_to(cr[0]-600, cr[1]-130); ca.show_text('on est ici')
    if t > 46.0:
        ca.set_source_rgba(0, 0, 0, .8); ca.select_font_face('Caveat Brush'); ca.set_font_size(110); ca.move_to(W-190, YTR_F-330); ca.show_text('?')

def coin_pos_today(t):
    cr = sea_waves(SX_F, X0_F, YTR_F, hsea_final)[12]['crest']; return cr[0], cr[1]+6
def draw_coin(img, t):
    if t < 7.9:                                                                         # il se pose dans le creux
        zt = ease((t-7.1)/.8); fx, fy = AX-300*(1-zt), YT+6-(1-ease((t-7.5)/.4))*160
        return place_coin(img, t, fx, fy, 0, sol=ease((t-7.6)/.3))
    if t < 43.4:
        x = coin_x(t); y = float(model_y(x)); d = float(model_y(x+30)-model_y(x-30))/60
        ang = clamp(math.atan(d), -.56, .56)
        return place_coin(img, t, AX, y+6, ang)
    x0, y0 = AX, float(model_y(coin_x(42.8)))+6; x1, y1 = coin_pos_today(t)
    u = ease((t-43.4)/1.0); fx = x0+(x1-x0)*u; fy = y0+(y1-y0)*u-math.sin(math.pi*u)*260
    return place_coin(img, t, fx, fy, 0, sol=1-math.sin(math.pi*clamp(u)))

# ======================= plaques de verre =======================
def _txt(c, s, x, y, size, colr='FFFFFF', w='b', al='l'): ntext(c, s, x, y, w, size, colr, al)
def plates(img, t):
    def fa(t0, t1): return clamp((t-t0)/.35)*(1-clamp((t-t1)/.35))
    a = fa(vt(39.2), vt(40.6)+1.6)
    if a > 0:
        img = glass_plate(img, 540, 600, 860, 230, lambda c, w, h: (_txt(c, '≈ 10 mois en moyenne', w/2, 105, 66, 'FFC24A', 'b', 'c'),
                                                                      _txt(c, 'durée d\'une récession américaine (NBER, 1945-2020)', w/2, 170, 30, 'FFFFFF', 'm', 'c')), a)
    a = fa(45.3, 53.0)
    if a > 0:
        def d(c, w, h):
            _txt(c, 'États-Unis · lecture au 15/12/2026', 40, 56, 34, 'FFC24A')
            for i, (l, v) in enumerate((('Croissance T3 (rythme annuel)', '+4,3 %'), ('Inflation de fond (oct.)', '3,3 %'), ('Taux de la Fed (relevé le 09/12)', '4-4,25 %'), ('Emplois créés en novembre', '−6 000'))):
                _txt(c, l, 40, 102+i*42, 30, 'FFFFFF', 'm'); _txt(c, v, w-40, 102+i*42, 34, 'FFFFFF', 'b', 'r')
            _txt(c, 'Sources : BEA, BLS, Fed · lecture datée, pas un conseil', 40, h-36, 22, 'C9C2B4', 'm')
        img = glass_plate(img, 540, 497, 900, 300, d, a)
    a = fa(vt(53.3), vt(55.3))
    if a > 0:
        img = glass_plate(img, 540, 520, 860, 170, lambda c, w, h: (_txt(c, 'Prochaines données : 23/12', w/2, 72, 50, 'FFC24A', 'b', 'c'),
                                                                      _txt(c, 'PIB américain du T3 et inflation de novembre (BEA)', w/2, 128, 28, 'FFFFFF', 'm', 'c')), a)
    a = fa(vt(55.4), 99)
    if a > 0:
        img = glass_plate(img, 540, 520, 820, 150, lambda c, w, h: _txt(c, 'Et toi, retombée en douceur ?', w/2, 92, 54, 'FFC24A', 'b', 'c'), a)
    return img

def finish(img, t, *_):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    for a, b, txt in CHUNKS:
        if a <= T_REEL[0] < b: caption(c, txt)
    s.flush(); ov = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)/255
    img = img*(1-ov[..., 3:])+ov[..., [2, 1, 0]]*255
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    os.chdir(D); os.makedirs('essais', exist_ok=True)
    if sys.argv[1] == 'png':
        for ts in sys.argv[2:]:
            cv2.imwrite(f'essais/maq_{ts}.jpg', cv2.cvtColor(frame(int(round(float(ts)*FPS))), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
