"""Suivi des surfaces où Mister Coin se tient (lib/coin_integration.suivi_surface) sur les plages utilisées de chaque décor :
decors/sol_<nom>.json = {'p': [[x, y] par image source à partir de i0], 's': [échelle], 'i0': i0}"""
import sys, os, json, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../../lib'); import coin_integration as CI
JOBS = {'bebe': (160, 240, (770, 1600), (420, 1150, 1080, 1920)),          # dessus verni de la commode
        'enfant_pluie': (140, 240, (560, 1580), (250, 1250, 1000, 1920)),  # bureau verni
        'appart': (0, 151, (300, 1500), (0, 1250, 700, 1920)),              # table ronde vernie, à gauche du bocal
        'appart_soir': (0, 151, (300, 1500), (0, 1250, 700, 1920)),
        'robinet': (0, 121, (330, 1600), (60, 1400, 760, 1920))}            # devant le grand bocal
for n, (i0, i1, p, z) in JOBS.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    cap = cv2.VideoCapture(f'{D}/decors/decor_{n}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES, i0); fr = []
    for i in range(i0, i1):
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB))
    P, S = CI.suivi_surface(fr, p, z, lissage=9)
    json.dump({'p': P.round(1).tolist(), 's': S.round(4).tolist(), 'i0': i0}, open(f'{D}/decors/sol_{n}.json', 'w'))
    print(n, 'x:', ' '.join(f'{int(x)}' for x in P[::10, 0]), '| y:', ' '.join(f'{int(y)}' for y in P[::10, 1]), '| échelle fin', S[-1].round(2), flush=True)
