"""Agrandissement des décors réalistes (Gemini Veo, 720×1280 → 1080×1920) : Lanczos puis accentuation légère.
Real-ESRGAN (modèle animevideov3, fait pour le dessin animé) lissait le grain du bois et du laiton de ces décors photoréalistes (essai du 04/12) :
on garde la texture et on gagne environ 2 h d'affinage. Toutes les images de chaque décor ; sortie decors/sr/decor_<nom>.mp4 + index.json."""
import os, sys, json, subprocess, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{D}/decors/sr', exist_ok=True)
NOMS = ['porte', 'mecanisme', 'cles', 'dossiers', 'serrurier', 'telescripteur', 'porte_large']
IDX = {}
ZOOM_BAS = {'porte_large': 1.1}                                                # recadrage par le bas : le plafonnier, qui change de forme pendant le plan, sort du cadre
ZOOM = {'mecanisme': 1.12, 'cles': 1.15, 'dossiers': 1.15}                                    # recadrage par le haut : le rebord et la table passent sous les sous-titres
for n in NOMS:
    out = f'{D}/decors/sr/decor_{n}.mp4'; cap = cv2.VideoCapture(f'{D}/decors/decor_{n}.mp4'); nf = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); IDX[n] = list(range(nf))
    if os.path.exists(out): continue
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '24', '-i', '-',
                           '-c:v', 'libx264', '-crf', '8', '-preset', 'medium', '-pix_fmt', 'yuv420p', out+'.part.mp4'], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok: break
        z = ZOOM.get(n, 1.0)
        if z > 1: h0, w0 = f.shape[:2]; ch, cw = int(h0/z), int(w0/z); x0 = (w0-cw)//2; f = f[:ch, x0:x0+cw]
        zb = ZOOM_BAS.get(n, 1.0)
        if zb > 1: h0, w0 = f.shape[:2]; ch, cw = int(h0/zb), int(w0/zb); x0 = (w0-cw)//2; f = f[h0-ch:, x0:x0+cw]
        g = cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        g = g+.45*(g-cv2.GaussianBlur(g, (0, 0), 1.2))
        ff.stdin.write(np.clip(g, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); os.replace(out+'.part.mp4', out); print('ok', n, nf, flush=True)
json.dump(IDX, open(f'{D}/decors/sr/index.json', 'w'))
