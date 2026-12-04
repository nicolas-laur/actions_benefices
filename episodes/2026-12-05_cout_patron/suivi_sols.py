"""Suivi des surfaces où Mister Coin se tient (lib/coin_integration.suivi_surface) sur les plages utilisées de chaque décor :
decors/sol_<nom>.json = {'p': [[x, y] par image source à partir de i0], 's': [échelle], 'i0': i0}"""
import sys, os, json, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../../lib'); import coin_integration as CI
JOBS = {'paie': (90, 131, (470, 1600), (0, 1300, 900, 1920)),               # bureau verni, devant la feuille (travelling lent)
        'trieuse_haut': (150, 201, (300, 1650), (0, 1350, 640, 1920)),     # dôme de laiton poli sous l'entonnoir
        'tubes': (60, 96, (300, 1690), (0, 1500, 620, 1920)),              # socle de laiton sous les tubes
        'trappe': (30, 131, (470, 1690), (0, 1550, 900, 1920)),            # plateau de laiton
        'tirelire': (40, 181, (430, 1620), (0, 1450, 760, 1920)),          # table vernie devant la tirelire
        'salle_machines': (0, 81, (330, 1810), (0, 1550, 800, 1920)),     # rampe vernie au premier plan
        'paie_b': (150, 240, (300, 1680), (0, 1400, 760, 1920))}           # bureau, le soir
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
