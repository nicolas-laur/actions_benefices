"""Suivi de la page de droite dans la plongée (decors/livre_plongee.mp4) : homographie cumulée image par image (ECC),
pour coller la mer au fusain sur la page en respectant la perspective. Sortie : decors/page_quads.json (4 coins par image, en 720×1280)."""
import cv2, numpy as np, json
Q0 = np.float32([[435, 475], [710, 550], [575, 905], [240, 820]])      # coins de la page de droite sur la première image
cap = cv2.VideoCapture('decors/livre_plongee.mp4'); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(cv2.cvtColor(cv2.resize(f, (360, 640)), cv2.COLOR_BGR2GRAY).astype(np.float32))
Hc = np.eye(3, dtype=np.float32); quads = [Q0.tolist()]; Hs = [Hc.tolist()]; S = np.diag([.5, .5, 1]).astype(np.float32); Si = np.linalg.inv(S)
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5)
for i in range(1, len(fr)):
    w = np.eye(3, dtype=np.float32)
    try: _, w = cv2.findTransformECC(fr[i-1], fr[i], w, cv2.MOTION_HOMOGRAPHY, crit, None, 5)
    except cv2.error: pass
    # w envoie les points de i-1 vers i (convention ECC), à l échelle pleine
    Hstep = Si @ w @ S; Hc = Hstep @ Hc
    q = cv2.perspectiveTransform(Q0[None], Hc)[0]; quads.append(q.tolist()); Hs.append(Hc.tolist())
json.dump({'quads': quads, 'H': Hs}, open('decors/page_quads.json', 'w'))
print(len(quads), quads[0], quads[-1])
