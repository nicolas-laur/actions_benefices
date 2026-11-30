"""Suivi des surfaces où se tient Mister Coin (comptoir verni, bureau) : decors/sol_<nom>.json = {'p': [[x, y] par image source], 's': [échelle], 'i0': 0}
en coordonnées 1080×1920 du décor d'origine (avant le recadrage ZOOM de video_col). La maquette n'est pas suivie (avenue fixe au centre)."""
import sys, json, cv2, numpy as np
sys.path.insert(0, '../../lib'); import coin_integration as CI
JOBS = {'comptoir': ((790, 1590), (420, 1350, 1080, 1920)),
        'burger_ouvre': ((790, 1600), (420, 1350, 1080, 1920)),
        'burger_coupe': ((790, 1580), (420, 1350, 1080, 1920)),
        'balance': ((760, 1600), (380, 1400, 1080, 1920)),
        'bureau_cles': ((700, 1470), (250, 1250, 1050, 1540)),
        'registre': ((780, 1560), (380, 1400, 1080, 1920)),
        'burger_coupe_bord': ((700, 1225), (150, 1150, 1000, 1320)),       # bord de l'assiette : il s'y assoit (30/11)
        'balance_bord': ((350, 1125), (60, 1050, 700, 1260))}              # bord du socle de la balance
for n, (p, z) in JOBS.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    cap = cv2.VideoCapture(f"decors/decor_{n.replace('_bord', '')}.mp4"); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB))
    P, S = CI.suivi_surface(fr, p, z, lissage=9)
    json.dump({'p': P.round(1).tolist(), 's': S.round(4).tolist(), 'i0': 0}, open(f'decors/sol_{n}.json', 'w'))
    print(n, 'x:', ' '.join(f'{int(x)}' for x in P[::24, 0]), '| y:', ' '.join(f'{int(y)}' for y in P[::24, 1]), '| s:', ' '.join(f'{v:.2f}' for v in S[::24]), '| échelle fin', S[-1].round(2), flush=True)
