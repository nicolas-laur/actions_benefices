"""Test de motion design dans le verre (08/12) : la plaque du PER de Schneider, sur le décor existant du bureau d'enquêteur.
Pas de Mister Coin ni de sous-titres : on juge seulement l'animation des plaques.
usage : python3 test_motion_per.py png t1 t2 …  |  python3 test_motion_per.py video sortie.mp4"""
import os, sys, math, subprocess
import numpy as np, cv2, cairo
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, f'{ROOT}/lib'); sys.path.insert(0, f'{ROOT}/archives/btc'); sys.path.insert(0, f'{ROOT}/archives/msft'); sys.path.insert(0, f'{ROOT}/mister_coin')
import mty
from mty import text, rr, col, tw, W, H
from verre_epais import tplace
from bglass import tilt_quad

FPS = 60; DUR = 11.0
GD = 'FFC24A'; GD2 = 'FFE3A0'; ICE = 'EEF1F6'; MINT = '7FE3A8'; SKY = '8FD3FF'; NB = ' '
DECOR = f'{ROOT}/episodes/2026-11-25_black_friday/decors/decor_enquete.mp4'

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1-(1-x)**3
def inout(x): x = clamp(x); return x*x*(3-2*x)
def back(x, s=1.7): x = clamp(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def ent(k, d=.4): return ease(k/d)
def fade(t, t0, t1=None, d=.35): return ent(t-t0, d)*(1-ent(t-(t1-d), d) if t1 is not None else 1)
def fr(v, d=1): return f"{v:.{d}f}".replace('.', ',')

# ---------- décor : plan existant ralenti (les 6 premières secondes étirées sur toute la durée), agrandi en 1080×1920 ----------
_cap = cv2.VideoCapture(DECOR); _FR = []
while True:
    ok, f = _cap.read()
    if not ok: break
    _FR.append(f)
def decor(t):
    u = t/DUR*140                                    # images 0 à 140 seulement (le bureau reste sous les sous-titres)
    i = int(u); a = u-i; f0 = _FR[min(i, len(_FR)-1)].astype(np.float32); f1 = _FR[min(i+1, len(_FR)-1)].astype(np.float32)
    f = cv2.resize(f0*(1-a)+f1*a, (W, H), interpolation=cv2.INTER_LANCZOS4)
    f = cv2.GaussianBlur(f, (0, 0), 1.2)*.35+f*.65 if False else f
    return np.clip(f[..., ::-1]/255, 0, 1).astype(np.float32)

# ---------- plaque de verre épaisse, recalculée à chaque image (jamais de cache entre images, retour du 04/12) ----------
def plate(cv, base, w, h, draw, cx, cy, a=1.0, rx=0.0, ry=0.0, mood='or'):
    if a <= .01: return
    P = 20; W2, H2 = w+2*P, h+2*P
    def dd(k, ww, hh):
        k.push_group(); k.translate(P, P); draw(k, w, h); k.pop_group_to_source(); k.paint_with_alpha(clamp(a))
    tplace(cv, base, W2, H2, dd, tilt_quad(cx, cy, W2, H2, ry=ry, rx=rx), clamp(a), mood, bevel=30, r=40, frost=30, dim=.45, cache=False)

# ---------- la scène ----------
# 0,0 titre « Le prix » ; 0,7 formule ; 1,6 division posée ; 3,0 résultat qui tombe ; 4,6 glissement vers 22 (attendu 2026) ;
# 6,4 la plaque se retourne : règle croissance / value ; 10,4 fin
def frame(t):
    base = decor(t)
    cv = Image.fromarray((base*255).astype(np.uint8)).convert('RGBA')
    # 1) plaque titre
    a = fade(t, 0.0)
    def d_title(k, w, h):
        text(k, '4', 70, h/2, 'k', 64, GD, 'c', 1)
        k.set_source_rgba(1, 1, 1, .25); k.rectangle(118, 26, 3, h-52); k.fill()
        text(k, 'Le prix : le PER', 150, h/2, 'k', 54, ICE, 'l', 1)
    plate(cv, base, 620, 110, d_title, 540, 300-40*(1-ent(t, .5)), a)
    # 2) plaque de calcul (0,6 → 6,4)
    t1 = 6.6
    a2 = fade(t, .6, t1)
    flip = clamp((t-(t1-.35))/.35)                                     # bascule de sortie autour de l'axe horizontal
    if a2 > .01:
        def d_calc(k, w, h):
            # formule écrite mot à mot
            words = ['PER', '=', 'cours', '÷', 'bénéfice par action']
            x = w/2-tw(k, ' '.join(words), 'xb', 42)/2
            for i, wd in enumerate(words):
                u = ent(t-(.75+.12*i), .3)
                text(k, wd, x, 60+18*(1-u), 'xb', 42, GD2 if wd in ('PER',) else ICE, 'l', u)
                x += tw(k, wd+' ', 'xb', 42)
            # division posée : numérateur, barre qui se trace, dénominateur
            cx = 250; u1 = ent(t-1.6, .35); u2 = inout((t-1.95)/.4); u3 = ent(t-2.3, .35)
            text(k, f'228,05{NB}€', cx-60*(1-u1), 165, 'k', 78, ICE, 'c', u1)
            text(k, 'cours du 07/12', cx, 218, 'sb', 30, ICE, 'c', .75*u1)
            if u2 > 0: col(k, GD, .95); rr(k, cx-185, 250, 370*u2, 8, 4); k.fill()
            text(k, f'8,59{NB}€', cx+60*(1-u3), 312, 'k', 78, ICE, 'c', u3)
            text(k, 'bénéfice par action 2025', cx, 366, 'sb', 30, ICE, 'c', .75*u3)
            # résultat : « = » puis compteur qui monte jusqu'à 26,5, rebond à l'arrivée ; glisse ensuite vers 22
            ue = ent(t-2.9, .3); text(k, '=', 462, 255, 'k', 80, GD, 'c', ue)
            if t > 3.0:
                v = 26.5*inout((t-3.0)/1.2)
                s_ = 1+.12*(back((t-4.2)/.35)-1) if t > 4.2 else 1
                g = inout((t-4.7)/.9)                                     # passage vers l'attendu 2026
                k.save(); k.translate(690, 258); k.scale(s_, s_)
                text(k, fr(v), 0, -12*g, 'k', 140, GD, 'c', 1-g*.65)
                k.restore()
                text(k, 'fois les bénéfices 2025', 690, 340, 'sb', 30, ICE, 'c', .8*ent(t-3.4, .3)*(1-g*.5))
                if g > 0:                                                 # 22 attendu, qui descend en place sous 26,5
                    gg = ent(t-4.7, .5)
                    col(k, GD2, .9*gg); k.set_line_width(5); k.move_to(690, 368); k.line_to(690, 368+30*gg); k.stroke()
                    text(k, '≈ 22', 690, 440-20*(1-gg), 'k', 96, GD2, 'c', gg)
                    text(k, 'attendu en 2026 (analystes)', 690, 500, 'sb', 30, ICE, 'c', .8*ent(t-5.0, .3))
        plate(cv, base, 940, 540, d_calc, 540, 690, a2, rx=-1.2*inout(flip))
    # 3) plaque croissance / value (règle graduée) : entre en se redressant
    t3 = 6.4
    a3 = fade(t, t3, DUR-.2)
    if a3 > .01:
        def d_rule(k, w, h):
            text(k, 'Croissance ou value ?', w/2, 64, 'k', 54, ICE, 'c', ent(t-t3-.2, .3))
            x0, x1, y = 80, w-80, 300
            u = inout((t-t3-.3)/.6)                                       # la règle se trace de gauche à droite
            col(k, ICE, .85); rr(k, x0, y-3, (x1-x0)*u, 6, 3); k.fill()
            for v in range(0, 41, 5):                                     # graduations 0 à 40
                xx = x0+(x1-x0)*v/40
                if (xx-x0)/(x1-x0) <= u:
                    hh = 22 if v % 10 == 0 else 12; col(k, ICE, .8); k.rectangle(xx-1.5, y-hh, 3, 2*hh); k.fill()
                    if v % 10 == 0: text(k, str(v), xx, y+56, 'sb', 32, ICE, 'c', .7)
            def cursor(val, name, kind, colr, tc):
                uu = ent(t-tc, .5)
                if uu <= 0: return
                xx = x0+(x1-x0)*val/40*inout((t-tc)/.8)
                k.save(); k.translate(xx, y)
                col(k, colr, .98); k.move_to(0, -14); k.line_to(-18, -46); k.line_to(18, -46); k.close_path(); k.fill()
                k.restore()
                text(k, name, xx, y-120, 'xb', 42, colr, 'c', uu)
                text(k, f'PER ≈ {val} · {kind}', xx, y-76, 'sb', 30, ICE, 'c', .85*uu)
            cursor(7, 'TotalEnergies', 'value', SKY, t3+1.1)
            cursor(22, 'Schneider', 'croissance', GD, t3+1.8)
            if t > t3+2.8:
                uu = ent(t-t3-2.8, .4)
                text(k, 'Tu paies les bénéfices de demain', w/2, h-52, 'xb', 40, GD2, 'c', uu)
        e = ent(t-t3, .45)
        plate(cv, base, 940, 500, d_rule, 540, 690, a3, rx=1.2*(1-e))
    return cv.convert('RGB')

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'png':
        for s_ in sys.argv[2:]:
            frame(float(s_)).save(f'{D}/prev_test_{s_}.png')
    elif mode == 'video':
        out = sys.argv[2]; n = int(DUR*FPS); i0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; i1 = int(sys.argv[4]) if len(sys.argv) > 4 else n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-maxrate', '16M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            p.stdin.write(np.asarray(frame(i/FPS)).tobytes())
        p.stdin.close(); p.wait()
