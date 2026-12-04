"""Message « Bon week-end ! » (04/12/2026) : Mister Coin danse (clip Veo fond vert fourni par Nicolas, apercu_boucle_x4.mp4)
sur l'image fixe de la salle des machines de l'épisode, posé sur la rampe vernie du premier plan, intégré comme dans les vidéos
(60 i/s, ombre, reflet, lueur, light wrap). Plaque de verre calculée sur le décor fixe : rien ne bouge derrière elle.
usage : python3 bon_weekend.py png t… | video   (sortie bon_weekend.mp4, 1080×1920, 60 i/s, musique douce de l'épisode)"""
import os, sys, math, subprocess, re
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); ARGS = sys.argv[1:]; sys.argv = ['x', 'info']
sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin'); sys.path.insert(0, f'{D}/../../lib')
import video_col as VCOL, veo_coin as VC, coin_integration as CI
from PIL import Image
S = VCOL.S; NB = VCOL.NB
CLIP = '/mnt/user-data/uploads/64d59611-apercu_boucle_x4.mp4' if os.path.exists('/mnt/user-data/uploads/64d59611-apercu_boucle_x4.mp4') else f'{D}/../../mister_coin/veo/classique_danse_boucle_x4.mp4'
W, H, FPS = 1080, 1920, 60
cap = cv2.VideoCapture(CLIP); RAW = []
while True:
    ok, f = cap.read()
    if not ok: break
    RAW.append(f)
NF = len(RAW); DUR = NF/24
K = 416/425                                   # même taille que dans les vidéos (pièce de 170 px)
X0, FEET, GC, CX = 330, 1650, 587, 635        # pieds sur la rampe vernie ; ligne de sol et centre du clip
_KC = {}
def keyed(i):
    i = min(NF-1, max(0, i))
    if i not in _KC:
        if len(_KC) > 8: _KC.clear()
        a, al = VC._key(cv2.cvtColor(RAW[i], cv2.COLOR_BGR2RGB)); _KC[i] = (np.clip(a, 0, 255).astype(np.uint8), (al*255).astype(np.uint8))
    return _KC[i]
M = np.float32([[K, 0, X0-CX*K], [0, K, FEET-GC*K]])
def coin(t):
    s = t*24; i = int(s); u = s-i
    c0, a0 = keyed(i)
    if u > .05 and i+1 < NF:
        c1, a1 = keyed(i+1); m = (a0 > 3) | (a1 > 3); ys, xs = np.nonzero(m)
        y0, y1, x0, x1 = max(0, ys.min()-24), min(720, ys.max()+25), max(0, xs.min()-24), min(1280, xs.max()+25)
        c, (a,) = CI.fluidite60([c0[y0:y1, x0:x1], c1[y0:y1, x0:x1]], u, ([a0[y0:y1, x0:x1], a1[y0:y1, x0:x1]],), fps=1, src_fps=1)
        c0 = c0.copy(); a0 = a0.copy(); c0[y0:y1, x0:x1] = c; a0[y0:y1, x0:x1] = a
    C = cv2.warpAffine(c0.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    A = cv2.warpAffine(a0.astype(np.float32)/255, M, (W, H), flags=cv2.INTER_LINEAR)
    rows = np.nonzero((A > .5).any(1))[0]; yb = rows.max() if len(rows) else FEET
    xs = np.nonzero(A[max(0, yb-40):yb+1] > .5)[1]; xf = xs.mean() if len(xs) else X0
    return C, A, xf
# décor : salle des machines, première image (agrandie), étalonnage de l'épisode
cap = cv2.VideoCapture(f'{D}/decors/sr/decor_salle_machines.mp4'); ok, f = cap.read()
BG = np.clip((cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32)-128)*1.04+129, 0, 255)
_PL = {}
def plaque(t):
    """décor + plaque de verre ; le décor étant fixe, le verre est calculé une fois par position (pendant l'entrée, à chaque image)"""
    k = t-.35; key = round(min(k, .5), 3) if k > 0 else -1
    if key not in _PL:
        cv = Image.fromarray(BG.astype(np.uint8)).convert('RGBA'); VCOL._T = 0.0; VCOL._CV = cv
        def d(kk, ww, hh):
            S.text(kk, "MERCI D'ÊTRE DE PLUS EN PLUS NOMBREUX", ww/2, 58, 'xb', 30, 'EEF1F6', 'c', .95, 3)
            S.text(kk, f"BON WEEK-END{NB}!", ww/2, 168, 'k', 104, 'FFE27A', 'c', 1)
            S.text(kk, "Profite bien, on se retrouve très vite", ww/2, 262, 'sb', 32, 'FFFFFF', 'c', .9)
        VCOL.glass_card(cv, .35+max(0, min(k, .5)), .35, d, cy=520, w=940, h=320) if k > 0 else None
        _PL[key] = np.asarray(cv.convert('RGB')).astype(np.float32)
    return _PL[key]
def frame(t):
    arr = plaque(t).copy()
    if t > .9:                                                                            # confettis : émoji en rebond au coin de la plaque
        e = S.emoji('🎉', int(84*VCOL.back((t-.9)/.35))) if t < 1.25 else S.emoji('🎉', 84)
        bob = 8*math.sin((t-1.25)*3) if t > 1.25 else 0
        im = Image.fromarray(arr.astype(np.uint8)).convert('RGBA'); im.alpha_composite(e, (int(950-e.width/2), int(322+bob-e.height/2))); arr = np.asarray(im.convert('RGB')).astype(np.float32)
    C, A, xf = coin(t)
    C, A = CI.poser_au_sol(C, A, xf, FEET)
    arr = CI.integrer(arr, C, A, (xf, FEET), 1.0, reflet=True)
    fl = VCOL.film(arr.copy(), t); arr = arr*.80+fl*.20
    return np.clip(arr, 0, 255).astype(np.uint8)
def musique():
    src = open(f'{D}/mix.py').read(); a = src.index('SR = 48000'); b = src.index('pk = max(abs(musL).max()')
    code = src[a:b].replace('DUR = V.DUR', f'DUR = {DUR}')
    g = {'np': np, '__name__': 'musique'}; exec('from scipy.io import wavfile\nfrom scipy.signal import butter, sosfilt\n'+code, g)
    L, R = g['musL'], g['musR']; n = int(DUR*48000); L, R = L[:n], R[:n]
    t = np.arange(n)/48000; env = np.interp(t, [0, .4, DUR-1.2, DUR], [0, 1, 1, 0]); L, R = L*env, R*env
    pk = max(abs(L).max(), abs(R).max()); st = (np.stack([L, R], 1)/pk*.45*32767).astype(np.int16)
    from scipy.io import wavfile; wavfile.write(f'{D}/tmp/bon_weekend.wav', 48000, st)
if __name__ == '__main__':
    os.makedirs(f'{D}/prev', exist_ok=True); os.makedirs(f'{D}/tmp', exist_ok=True)
    if ARGS[0] == 'png':
        for ts in ARGS[1:]: Image.fromarray(frame(float(ts))).save(f'{D}/prev/bw_{ts}.png')
    else:
        musique(); out = f'{D}/bon_weekend.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-i', f'{D}/tmp/bon_weekend.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-maxrate', '16M', '-bufsize', '32M',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for k in range(int(DUR*FPS)): ff.stdin.write(frame(k/FPS).tobytes())
        ff.stdin.close(); ff.wait(); print('ok', out, round(DUR, 2))
