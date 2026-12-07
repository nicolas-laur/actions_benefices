"""Suivi (images agrandies et recadrées de decors/sr) des surfaces où Mister Coin se tient (lib/coin_integration.suivi_surface) sur les plages utilisées de chaque décor :
decors/sol_<nom>.json = {'p': [[x, y] par image source à partir de i0], 's': [échelle], 'i0': i0}"""
import sys, os, json, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../../lib'); import coin_integration as CI
Z = (250, 1450, 830, 1900)                                                  # planches vernies et mouillées sous Mister Coin
JOBS = {'ponton': (0, 240, (540, 1650), Z), 'appat_enveloppe': (0, 171, (540, 1650), Z), 'appat_parchemin': (0, 240, (540, 1520), (250, 1430, 830, 1760)),
        'appat_coffret': (0, 151, (540, 1650), Z), 'appat_balance': (0, 240, (540, 1650), Z), 'appat_masque': (0, 240, (540, 1650), Z),
        'phare': (0, 73, (540, 1650), Z)}
for n, (i0, i1, p, z) in JOBS.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    cap = cv2.VideoCapture(f'{D}/decors/sr/decor_{n}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, i0); fr = []
    for i in range(i0, i1):
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    P, S = CI.suivi_surface(fr, p, z, lissage=9)
    json.dump({'p': P.round(1).tolist(), 's': S.round(4).tolist(), 'i0': i0}, open(f'{D}/decors/sol_{n}.json', 'w'))
    print(n, 'x:', ' '.join(f'{int(x)}' for x in P[::10, 0]), '| y:', ' '.join(f'{int(y)}' for y in P[::10, 1]), '| échelle fin', S[-1].round(2), flush=True)
