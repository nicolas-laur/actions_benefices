"""Suivi (images agrandies et recadrées de decors/sr) des surfaces où Mister Coin se tient (lib/coin_integration.suivi_surface) sur les plages utilisées de chaque décor :
decors/sol_<nom>.json = {'p': [[x, y] par image source à partir de i0], 's': [échelle], 'i0': i0}. Pour les décors où il est assis (mécanisme, dossiers), le point suivi est le bord avant."""
import sys, os, json, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../../lib'); import coin_integration as CI
JOBS = {'porte': (0, 71, (540, 1590), (200, 1500, 880, 1800)), 'mecanisme': (158, 208, (540, 1555), (100, 1450, 980, 1700)),
        'cles': (0, 98, (820, 1690), (100, 1580, 1060, 1790)), 'dossiers': (0, 62, (540, 1495), (150, 1380, 950, 1650)),
        'serrurier': (0, 131, (820, 1720), (150, 1620, 1060, 1880)), 'telescripteur': (0, 101, (760, 1630), (550, 1580, 1000, 1880)),
        'porte_large': (239, 105, (540, 1510), (200, 1480, 880, 1880))}             # lu à l'envers : la porte se referme
for n, (i0, i1, p, z) in JOBS.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    cap = cv2.VideoCapture(f'{D}/decors/sr/decor_{n}.mp4'); a, b = min(i0, i1), max(i0, i1); cap.set(cv2.CAP_PROP_POS_FRAMES, a); fr = []
    for i in range(a, b+1):
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    if i1 < i0: fr = fr[::-1]                                                      # piste lue à l'envers : P[k] = image i0-k
    P, S = CI.suivi_surface(fr, p, z, lissage=9)
    json.dump({'p': P.round(1).tolist(), 's': S.round(4).tolist(), 'i0': i0, 'sens': 1 if i1 > i0 else -1}, open(f'{D}/decors/sol_{n}.json', 'w'))
    print(n, 'x:', ' '.join(f'{int(x)}' for x in P[::10, 0]), '| y:', ' '.join(f'{int(y)}' for y in P[::10, 1]), '| échelle fin', S[-1].round(2), flush=True)
