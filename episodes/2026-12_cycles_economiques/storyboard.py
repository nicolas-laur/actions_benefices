"""Storyboard des cycles économiques (15/12) : planches dessinées au fusain, quatre cases par planche, légendes dessous.
usage : python3 storyboard.py  → essais/storyboard_1.jpg … storyboard_4.jpg"""
import os, sys, math, json
import numpy as np, cv2, cairo
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, f'{R}/mister_coin'); import veo_coin as VC
PW, PH, CAP = 540, 960, 300
rng = np.random.default_rng(1)

# NBER : creux et pics des cycles américains (mois), du creux d'octobre 1945 au creux d'avril 2020, puis le cycle en cours
CYCLES = [('1945-10', '1948-11', '1949-10'), ('1949-10', '1953-07', '1954-05'), ('1954-05', '1957-08', '1958-04'),
          ('1958-04', '1960-04', '1961-02'), ('1961-02', '1969-12', '1970-11'), ('1970-11', '1973-11', '1975-03'),
          ('1975-03', '1980-01', '1980-07'), ('1980-07', '1981-07', '1982-11'), ('1982-11', '1990-07', '1991-03'),
          ('1991-03', '2001-03', '2001-11'), ('2001-11', '2007-12', '2009-06'), ('2009-06', '2020-02', '2020-04')]
def mo(s): y, m = map(int, s.split('-')); return y*12+m-1

# ---------- outils de dessin ----------
def kraft(w, h):
    a = np.ones((h, w, 3), np.float32)*np.array([108, 157, 196], np.float32)        # BGR
    n = cv2.resize(rng.normal(0, 1, (h//90+2, w//90+2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    a += n[..., None]*5+rng.normal(0, 4, (h, w, 1)).astype(np.float32)
    for _ in range(500):
        x, y = rng.uniform(0, w), rng.uniform(0, h); t = rng.uniform(0, 3.14); l = rng.uniform(4, 16)
        cv2.line(a, (int(x), int(y)), (int(x+l*math.cos(t)), int(y+l*math.sin(t))), tuple(float(v) for v in (np.array([108, 157, 196])+rng.choice([-12, 12]))), 1, cv2.LINE_AA)
    return np.clip(a, 0, 255).astype(np.uint8)
def surf_from(img):
    h, w = img.shape[:2]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    buf = np.ndarray((h, w, 4), np.uint8, s.get_data()); buf[..., :3] = img; buf[..., 3] = 255; s.mark_dirty(); return s
def to_img(s):
    s.flush(); h, w = s.get_height(), s.get_width(); return np.ndarray((h, w, 4), np.uint8, s.get_data())[..., :3].copy()
def coal(c, pts, w=3.0, a=.55, passes=3, col=(.13, .10, .09), seed=0, amp=1.6):
    pts = np.asarray(pts, float)
    if len(pts) < 2: return
    r = np.random.default_rng(seed)
    for k in range(passes):
        off = r.normal(0, amp, 2); wob = np.cumsum(r.normal(0, .35, (len(pts), 2)), 0)*.4
        q = pts+off+wob
        c.set_source_rgba(*col, a/passes*1.6); c.set_line_width(w*r.uniform(.6, 1.2)); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.stroke()
def gold(c, pts, w=3.5, seed=0): coal(c, pts, w, .9, 2, (1.0, .76, .29), seed, 1.0)
def hand(c, txt, x, y, size, fam='Caveat Brush', col=(.13, .10, .09), a=1.0):
    c.select_font_face(fam); c.set_font_size(size); c.set_source_rgba(*col, a); cx = x
    for part in __import__('re').split('([↑↓→])', txt):
        if part in ('↑', '↓', '→'):
            h = size*.75; ax = cx+size*.3
            if part == '→': pts, head = [(cx, y-h/2), (cx+size*.8, y-h/2)], [((cx+size*.8-9, y-h/2-7)), ((cx+size*.8-9, y-h/2+7))]; tip = (cx+size*.8, y-h/2); cx += size
            else:
                y0, y1 = (y, y-h) if part == '↑' else (y-h, y); pts = [(ax, y0), (ax, y1)]; tip = (ax, y1); d = 8 if part == '↑' else -8
                head = [(ax-7, y1+d), (ax+7, y1+d)]; cx += size*.7
            coal(c, pts, 2.6, .9, 2, seed=int(cx)); [coal(c, [hd, tip], 2.6, .9, 2, seed=int(cx)+k) for k, hd in enumerate(head)]
            c.select_font_face(fam); c.set_font_size(size); c.set_source_rgba(*col, a)
        elif part:
            c.move_to(cx, y); c.show_text(part); cx += c.text_extents(part).x_advance
def hatch_under(c, P, ybot, step=9, a=.25, seed=0):
    r = np.random.default_rng(seed)
    for x in np.arange(P[0][0], P[-1][0], step):
        yt = np.interp(x, P[:, 0], P[:, 1])
        coal(c, [(x+r.uniform(-2, 2), yt+6), (x-14, min(ybot, yt+40+r.uniform(0, 70)))], 1.2, a, 1, seed=abs(int(x)))
def subtitle(c, txt, y=150):
    c.select_font_face('Inter Display', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(21)
    e = c.text_extents(txt); w = min(PW-40, e.x_advance+36)
    c.set_source_rgba(.04, .05, .08, .72); c.rectangle(PW/2-w/2, y-30, w, 44); c.fill()
    c.set_source_rgb(1, 1, 1); c.move_to(PW/2-e.x_advance/2, y); c.show_text(txt)

# Mister Coin : vignettes tirées des clips de surf (planche resserrée comme au rendu)
def coin_thumb(clip, n, h=150, mirror=False):
    cap = cv2.VideoCapture(f'{R}/mister_coin/veo/{clip}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, n); ok, f = cap.read()
    f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)[0:690, 193:1093]
    if mirror: f = np.ascontiguousarray(f[:, ::-1])
    cc, aa = VC._key(f); cw = 900; mx = np.arange(cw, dtype=np.float32)-cw/2
    srcx = np.where(np.abs(mx) <= 115, mx, np.sign(mx)*(115+(np.abs(mx)-115)/.42))+cw/2
    gy, gx = np.mgrid[0:690, 0:cw].astype(np.float32); MX = np.where(gy >= 553, np.tile(srcx.astype(np.float32), (690, 1)), gx)
    cc = cv2.remap(np.clip(cc, 0, 255).astype(np.float32), MX, gy, cv2.INTER_LINEAR); aa = cv2.remap(aa.astype(np.float32), MX, gy, cv2.INTER_LINEAR)
    ys, xs = np.nonzero(aa > .1); cc, aa = cc[ys.min():ys.max()+1, xs.min():xs.max()+1], aa[ys.min():ys.max()+1, xs.min():xs.max()+1]
    k = h/cc.shape[0]; cc = cv2.resize(cc, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); aa = cv2.resize(aa, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    return cc[..., ::-1], aa                                    # BGR
def paste(img, th, x, y, ang=0):
    """vignette posée par le milieu du dessous de la planche en (x, y)"""
    cc, aa = th; h, w = aa.shape
    M = cv2.getRotationMatrix2D((w/2, h-2), -ang, 1.0); M[0, 2] += x-w/2; M[1, 2] += y-(h-2)
    C = cv2.warpAffine(cc, M, (img.shape[1], img.shape[0])); A = cv2.warpAffine(aa, M, (img.shape[1], img.shape[0]))[..., None]
    glow = cv2.GaussianBlur(A, (0, 0), 9)[..., None] if A.ndim == 2 else cv2.GaussianBlur(A[..., 0], (0, 0), 9)[..., None]
    out = img.astype(np.float32)+glow*np.array([60, 150, 230], np.float32)*.35
    return np.clip(out*(1-A)+C*A, 0, 255).astype(np.uint8)

# vague type (schéma) : creux, montée, crête qui s'enroule, déferlement, creux suivant
def model_wave(x0, x1, ytr, ycr, curl=1.0):
    xs = np.linspace(0, 1, 220); y = []
    for u in xs:
        if u < .58: v = .5-.5*math.cos(math.pi*(u/.58))                      # montée longue
        else: v = .5+.5*math.cos(math.pi*((u-.58)/.42)**.8)                  # descente plus raide
        y.append(ytr+(ycr-ytr)*v)
    P = np.c_[x0+(x1-x0)*xs, y]; return P
def lip(c, P, ytr, size=1.0, seed=0):
    i = int(np.argmin(P[:, 1])); cx, cy = P[i]
    th = np.linspace(-1.3, 3.6, 40); rad = 44*size*np.exp(-.22*th)
    pts = np.c_[cx+20*size+rad*np.cos(th-1.57)*1.1, cy+rad+rad*np.sin(th-1.57)]
    coal(c, np.r_[[(cx-20, cy+2)], pts], 3.4, .75, 3, seed=seed)
    for k in range(6):                                                       # griffes d'écume
        a0 = -.3+k*.25; r_ = 16+k*3
        coal(c, [(cx+40*size+k*6, cy-4), (cx+48*size+k*7+r_*math.cos(a0), cy-12-r_*math.sin(a0)*.6)], 1.6, .5, 1, seed=seed+k)

# vagues réelles : largeur = durée du cycle (creux à creux), crête placée au pic
def sea(c, x0, x1, ytr, amp, cur_months=80, futures=2):
    total = sum(mo(b)-mo(a) for a, _, b in CYCLES)+cur_months+futures*70
    sx = (x1-x0)/total; x = x0; tops = []; P_all = []
    for k, (a, p, b) in enumerate(CYCLES):
        e, L = mo(p)-mo(a), mo(b)-mo(a); xs = np.linspace(0, 1, 60)
        p = e/L; ys = [ytr-amp*((1-math.cos(math.pi*u/p))/2 if u <= p else (1+math.cos(math.pi*(u-p)/(1-p)))/2) for u in xs]
        P = np.c_[x+xs*L*sx, ys]; P_all.append(P); tops.append((x+e*sx, ytr-amp, b[:4], x+L*sx)); x += L*sx
    xs = np.linspace(0, 1, 40); Pc = np.c_[x+xs*cur_months*sx, [ytr-amp*(1-math.cos(math.pi*u*.97))/2 for u in xs]]; x_now = Pc[-1]
    x += cur_months*sx
    return P_all, tops, Pc, x_now, sx, x

def panel(i, kind, voice, notes):
    img = kraft(PW, PH); s = surf_from(img); c = cairo.Context(s); c.select_font_face('Caveat Brush')
    ref = {}
    if kind == 'livre_ferme':
        b = cv2.imread(f'{D}/decors/livre_fermeture_fin.jpg'); img = cv2.resize(b, (PW, PH)); s = surf_from(img); c = cairo.Context(s)
        c.select_font_face('Permanent Marker'); c.set_font_size(12); c.set_source_rgb(1, .8, .35)
        for k, l in enumerate(['LE GRAND LIVRE', 'DES CYCLES', 'ÉCONOMIQUES']):
            e = c.text_extents(l); c.move_to(394-e.x_advance/2, 437+k*15); c.show_text(l)
    elif kind == 'livre_ouvert':
        img = cv2.resize(cv2.imread(f'{D}/decors/livre_A1.jpg'), (PW, PH)); s = surf_from(img); c = cairo.Context(s)
    elif kind == 'plongee':
        cap = cv2.VideoCapture(f'{D}/decors/livre_plongee.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, 150); ok, f = cap.read()
        img = cv2.resize(f, (PW, PH)); s = surf_from(img); c = cairo.Context(s)
    elif kind == 'mer':
        P_all, tops, Pc, xn, sx, xe = sea(c, 20, 1500, 660, 120)
        # vue partielle : on montre la mer « vue de loin », réduite dans la case
        k = (PW-30)/1480; c.save(); c.translate(15, 0); c.scale(k, 1)
        for j, P in enumerate(P_all):
            coal(c, P, 2.4/k, .75, 3, seed=j); i_ = int(np.argmin(P[:, 1])); cx_, cy_ = P[i_]
            th_ = np.linspace(-1.2, 3.4, 20); rr_ = 22*np.exp(-.25*th_); coal(c, np.c_[cx_+8+rr_*np.cos(th_-1.57)*1.1, cy_+rr_+rr_*np.sin(th_-1.57)], 2/k, .75, 2, seed=j+20)
            for xx in np.arange(P[0][0], P[-1][0], 9): yt = np.interp(xx, P[:, 0], P[:, 1]); coal(c, [(xx, yt+5), (xx-8, yt+34)], 1/k, .25, 1, seed=abs(int(xx)))
        coal(c, Pc, 2.8/k, .85, 3, seed=40)
        for j in range(2):                                                   # vagues à venir, en pointillés
            x0 = xe+j*70*sx; P = np.c_[np.linspace(x0, x0+70*sx, 20), 640-70*np.sin(np.linspace(0, math.pi, 20))]
            P[:, 1] = 660-120*(1-np.cos(np.linspace(0, 2*math.pi, 20)))/2
            for q in range(0, 19, 3): coal(c, P[q:q+2], 2/k, .35, 1, seed=60+q)
        c.restore()
        for j, (xt, yt, yr, xb) in enumerate(tops):
            hand(c, yr, 15+xb*k-16, 715+(j % 2)*26, 17)
        hand(c, '12 vagues depuis 1948', 120, 430, 34); gold(c, [(118, 440), (390, 440)], 3, 5)
        hand(c, 'aujourd\'hui', 15+xn[0]*k-70, 500, 20); coal(c, [(15+xn[0]*k-20, 506), (15+xn[0]*k-4, 530)], 2, .7, 2)
        hand(c, '?', 15+(xe+40*sx)*k, 560, 34, a=.6)
        hand(c, 'largeur = vraie durée de chaque cycle (NBER)', 30, 810, 17, a=.8)
        subtitle(c, 'Depuis 1948, les États-Unis en ont connu 12.')
    elif kind not in ('aujourdhui', 'rdv', 'question'):                    # vague type ; la caméra la décale pour garder Mister Coin dans le cadre
        U = {'type': .30, 'reprise': .05, 'expansion': .32, 'surchauffe': .575, 'stagflation': .66, 'recession': .84, 'silence': .985}.get(kind, .5)
        P0 = model_wave(0, 900, 825, 500) if kind != 'type' else model_wave(20, 520, 825, 560)
        camx = P0[int(U*219)][0]-270 if kind != 'type' else 0; P = P0-[camx, 0]
        hatch_under(c, P, 960, seed=i); coal(c, P, 4, .8, 4, seed=i)
        if kind in ('surchauffe', 'stagflation', 'recession', 'type'): lip(c, P, 820, 1.0 if kind != 'stagflation' else 1.3, seed=i)
        ref['P'] = P
        if kind == 'type':
            for name, u in (('reprise', .05), ('expansion', .30), ('surchauffe', .55), ('stagflation', .70), ('récession', .86)):
                x, y = P[int(u*219)]; (hand(c, name, x-30, y-62, 22), gold(c, [(x, y-52), (x, y-10)], 2.5, int(u*100))) if 0 < x < PW-60 else None
            hand(c, 'une vague type', 150, 300, 36); subtitle(c, 'On la lit en cinq phases.')
    img = to_img(s)
    # Mister Coin selon la phase
    pos = {'type': (.02, ('classique_surf_reactions', 20)), 'reprise': (.05, ('classique_surf_parle', 20)),
           'expansion': (.32, ('classique_surf_parle', 80)), 'surchauffe': (.575, ('classique_surf_parle', 130)),
           'stagflation': (.66, ('classique_surf_reactions', 70)), 'recession': (.84, ('classique_surf_parle', 125)),
           'silence': (.985, ('classique_surf_reactions', 90))}
    if kind in pos:
        u, (clip, n) = pos[kind]; P = ref['P']; j = min(len(P)-3, int(u*219)); tg = P[j+2]-P[j-2] if j > 2 else P[3]-P[0]
        img = paste(img, coin_thumb(clip, n), int(P[j][0]), int(P[j][1])+4, math.degrees(math.atan2(tg[1], tg[0]))*.6)
    s = surf_from(img); c = cairo.Context(s)
    ann = {'reprise': ['REPRISE', 'activité repart', 'prix calmes', 'taux bas, crédit bon marché'],
           'expansion': ['EXPANSION', 'embauches ↑  investissement ↑', 'chômage ↓'],
           'surchauffe': ['SURCHAUFFE', 'demande > production', 'prix ↑   taux ↑'],
           'stagflation': ['STAGFLATION', 'croissance qui stagne', 'prix ↑ encore'],
           'recession': ['RÉCESSION', 'activité ↓  chômage ↑', 'taux ↓ pour relancer'],
           'silence': ['', '≈ 10 mois en moyenne', '(NBER, 1945-2020)']}
    sub = {'reprise': 'D\'abord, la reprise : après une crise…', 'expansion': 'Puis l\'expansion : la croissance s\'installe.',
           'surchauffe': 'Vient la surchauffe : …', 'stagflation': 'Ensuite, la stagflation : …', 'recession': 'Enfin, la récession : …',
           'silence': '(silence, 2 s)'}
    if kind in ann:
        t0, *rest = ann[kind]
        if t0: c.select_font_face('Permanent Marker'); c.set_font_size(44); c.set_source_rgba(.13, .1, .09, 1); c.move_to(34, 290); c.show_text(t0); gold(c, [(34, 302), (300, 302)], 3, i)
        for k, l in enumerate(rest): hand(c, l, 36, 350+k*40, 27)
        subtitle(c, sub[kind])
    if kind in ('aujourdhui', 'rdv', 'question'):
        P_all, tops, Pc, xn, sx, xe = sea(c, 0, 2600, 860, 330)
        off = -(xn[0]-330)                                                   # caméra sur la vague actuelle
        c.save(); c.translate(off, 0)
        for j, P in enumerate(P_all): coal(c, P, 3, .5, 3, seed=j); hatch_under(c, P, 960, step=14, a=.15, seed=j)
        hatch_under(c, Pc, 960, seed=99); coal(c, Pc, 4, .9, 4, seed=40)
        for j in range(2):
            x0 = xe+j*70*sx; P = np.c_[np.linspace(x0, x0+70*sx, 24), 860-330*(1-np.cos(np.linspace(0, 2*math.pi, 24)))/2]
            for q in range(0, 23, 3): coal(c, P[q:q+2], 3, .45 if kind == 'rdv' else .3, 1, seed=70+q)
        c.restore()
        hand(c, '2009-2020', 20, 930, 20, a=.7); hand(c, '2020 → aujourd\'hui', 210, 930, 22)
        hand(c, '?', 470, 700, 50, a=.6 if kind != 'rdv' else .9)
        img = to_img(s); u = .97; j = int(u*(len(Pc)-1)); xx, yy = Pc[j][0]+off, Pc[j][1]
        img = paste(img, coin_thumb('classique_surf_parle', 30 if kind == 'aujourdhui' else 185), int(xx), int(yy)+4, 0)
        s = surf_from(img); c = cairo.Context(s)
        gold(c, [(xx-150, yy+40), (xx-90, yy+8)], 3, 7); hand(c, 'on est ici', xx-260, yy+62, 32, col=(.55, .36, .05))
        if kind == 'aujourdhui':
            c.set_source_rgba(.04, .05, .08, .55); c.rectangle(30, 200, 480, 190); c.fill()
            for k, l in enumerate(['États-Unis, lecture au 15/12/2026', 'Croissance T3 : +4,3 % (rythme annuel)', 'Inflation de fond : 3,3 % (oct.)',
                                   'Fed : 4-4,25 % (relevé le 09/12)', 'Emplois en nov. : −6 000']):
                c.select_font_face('Inter Display', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if k == 0 else cairo.FONT_WEIGHT_NORMAL)
                c.set_font_size(20); c.set_source_rgb(1, .8, .35) if k == 0 else c.set_source_rgb(1, 1, 1); c.move_to(48, 234+k*34); c.show_text(l)
            subtitle(c, 'Les États-Unis sont plutôt en haut de la crête.')
        elif kind == 'rdv':
            c.set_source_rgba(.04, .05, .08, .55); c.rectangle(40, 230, 460, 80); c.fill()
            c.select_font_face('Inter Display'); c.set_font_size(22); c.set_source_rgb(1, 1, 1); c.move_to(60, 280); c.show_text('Prochaines données : 23/12, PIB et inflation')
            subtitle(c, 'Quand la vague retombera, personne ne le sait.')
        else:
            c.set_source_rgba(.04, .05, .08, .55); c.rectangle(60, 230, 420, 80); c.fill()
            c.select_font_face('Inter Display', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26); c.set_source_rgb(1, .8, .35)
            c.move_to(88, 282); c.show_text('Et toi, retombée en douceur ?')
            subtitle(c, 'Et toi, tu la vois retomber en douceur ?')
    # numéro de case
    c.set_source_rgba(.04, .05, .08, .8); c.arc(36, 36, 22, 0, 2*math.pi); c.fill(); c.select_font_face('Inter Display', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(22); c.set_source_rgb(1, .8, .35); e = c.text_extents(str(i)); c.move_to(36-e.x_advance/2, 44); c.show_text(str(i))
    img = to_img(s)
    # légende
    capm = np.full((CAP, PW, 3), 246, np.uint8); s2 = surf_from(capm); c2 = cairo.Context(s2)
    c2.select_font_face('Inter Display', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c2.set_font_size(19); c2.set_source_rgb(.08, .13, .24)
    c2.move_to(16, 30); c2.show_text(voice)
    c2.select_font_face('Inter Display'); c2.set_font_size(17); c2.set_source_rgb(.15, .15, .17); y = 60
    for para in notes:
        words = para.split(' '); line = ''
        for w in words:
            if c2.text_extents(line+' '+w).x_advance > PW-34: c2.move_to(16, y); c2.show_text(line); y += 23; line = w
            else: line = (line+' '+w).strip()
        c2.move_to(16, y); c2.show_text(line); y += 29
    return np.vstack([img, to_img(s2)])

PANELS = [
 ('livre_ferme', '0 à 1,3 s · « Savais-tu que l\'histoire économique… »', ['Le grand livre fermé sur le bureau (plan A2 lu à l\'envers, image tenue). Titre doré ajouté dans le cadre de la couverture.']),
 ('livre_ouvert', '1,3 à 3,3 s · « …s\'écrit en vagues ? »', ['La couverture s\'ouvre (A2 à l\'envers, accéléré).']),
 ('plongee', '3,3 à 5 s · « Depuis 1948… »', ['Plongée dans la page de droite (A3). Le papier crème devient notre kraft pendant le fondu ; les premiers traits de fusain apparaissent.']),
 ('mer', '5 à 7,9 s · « …en ont connu 12. On la lit en cinq phases. »', ['Une mer se dessine au fusain de gauche à droite : 12 vagues, une par cycle depuis 1945, largeur = vraie durée (dates NBER), année du creux sous chacune. La 13e, celle d\'aujourd\'hui, monte encore ; au-delà, des vagues en pointillés et un « ? ».']),
 ('type', '6,3 à 7,9 s · « On la lit en cinq phases. »', ['Zoom : une vague se détache et grossit, « une vague type » (schéma). Ses cinq phases s\'écrivent le long du trait. Mister Coin se pose dans le creux avec sa planche.']),
 ('reprise', '7,9 à 15 s · reprise', ['Mister Coin au creux, qui se met à glisser. La vague se trace devant lui au rythme de la voix ; annotations écrites à la main.']),
 ('expansion', '15 à 21,3 s · expansion', ['Il monte la pente : il s\'élève vraiment dans l\'écran, la caméra suit en douceur. Lignes de courant qui montent le dos de la vague.']),
 ('surchauffe', '21,3 à 28,8 s · surchauffe', ['Il est sur la crête, au plus haut. La crête gonfle et s\'enroule, griffes d\'écume, rehauts dorés.']),
 ('stagflation', '28,8 à 33,9 s · stagflation', ['La crête se brise sous ses pieds, embruns de fusain. Il vacille (clip de réactions).']),
 ('recession', '33,9 à 40,7 s · récession', ['Le déferlement : il redescend vers le creux suivant, on ressent la chute. Plaque « ≈ 10 mois en moyenne » à la fin.']),
 ('silence', '40,7 à 42,7 s · silence', ['Au creux, il perd l\'équilibre puis se rattrape (clip de réactions). La vague type se referme ; un nouveau creux se forme.']),
 ('aujourdhui', '42,7 à 53 s · « Et aujourd\'hui ? … l\'emploi cale. »', ['Dézoom sur la mer : la vague type retourne à sa place parmi les 12. Mister Coin saute sur la vague actuelle (depuis 2020) et se pose à sa crête : repère doré « on est ici ». Vagues passées à gauche, vagues à venir en pointillés à droite. Plaque de verre avec les quatre chiffres datés.']),
 ('rdv', '53 à 57 s · « Quand la vague retombera… le 23 décembre. »', ['Les vagues à venir respirent en pointillés. Plaque « Prochaines données : 23/12 ».']),
 ('question', '57 à 60 s · « Et toi, tu la vois retomber en douceur ? »', ['Mister Coin, paumes ouvertes, sur la crête. Pas de blague. Option : la caméra recule jusqu\'à la page du livre (à décider sur maquette).']),
]

if __name__ == '__main__':
    os.makedirs(f'{D}/essais', exist_ok=True)
    cap = cv2.VideoCapture(f'{D}/decors/livre_fermeture.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, 239); ok, f = cap.read(); cv2.imwrite(f'{D}/decors/livre_fermeture_fin.jpg', f)
    tiles = [panel(i+1, *p) for i, p in enumerate(PANELS)]
    gap = 12; per = 4
    for sh in range(0, len(tiles), per):
        grp = tiles[sh:sh+per]
        while len(grp) < per: grp.append(np.full_like(tiles[0], 30))
        rows = [np.hstack([grp[0], np.full((grp[0].shape[0], gap, 3), 30, np.uint8), grp[1]]), np.hstack([grp[2], np.full((grp[2].shape[0], gap, 3), 30, np.uint8), grp[3]])]
        sheet = np.vstack([rows[0], np.full((gap, rows[0].shape[1], 3), 30, np.uint8), rows[1]])
        cv2.imwrite(f'{D}/essais/storyboard_{sh//per+1}.jpg', sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
