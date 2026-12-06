"""Suivi (images agrandies et recadrées de decors/sr) des surfaces où Mister Coin se tient (lib/coin_integration.suivi_surface) sur les plages utilisées de chaque décor :
decors/sol_<nom>.json = {'p': [[x, y] par image source à partir de i0], 's': [échelle], 'i0': i0}"""
import sys, os, json, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../../lib'); import coin_integration as CI
JOBS = {'porte': (0, 41, (560, 1640), (150, 1450, 1080, 1920)),            # parquet ciré devant le seuil
        'agence': (0, 101, (440, 1600), (0, 1300, 720, 1920)),            # comptoir verni, partie gauche
        'bureau': (0, 81, (300, 1660), (0, 1450, 760, 1920)),            # bureau verni du conseiller, partie gauche
        'salon': (0, 131, (400, 1560), (0, 1300, 720, 1920)),             # table basse vernie, partie gauche
        'salon_soir': (0, 141, (420, 1560), (0, 1350, 720, 1920))}        # même table, le soir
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
