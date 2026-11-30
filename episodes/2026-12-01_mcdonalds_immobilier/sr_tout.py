"""Agrandissement des décors en 1080×1920 (Lanczos, 24 i/s) des seules images utilisées : décors réalistes, Real-ESRGAN « dessin animé »
y dessinait des vermicelles (30/11). bureau_cles recadré (ZOOM). Sortie : decors/sr/decor_<nom>.mp4 et decors/sr/index.json {nom: [indices]}."""
import os, sys, json, subprocess, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x', 'info']; sys.path.insert(0, D)
import video_col as VC
os.makedirs(f'{D}/decors/sr', exist_ok=True); idx = {}
for (a, b, d) in VC.BLOCS:
    n = int(max(v for _, v in VC.KN[(d, a)]))+2; idx[d] = list(range(n))
    out = f'{D}/decors/sr/decor_{d}.mp4'
    if os.path.exists(out): continue
    cap = cv2.VideoCapture(f'{D}/decors/decor_{d}.mp4'); z = VC.ZOOM.get(d, 1.0)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '24', '-i', '-',
                           '-c:v', 'libx264', '-crf', '8', '-preset', 'medium', '-pix_fmt', 'yuv420p', out+'.part.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        ok, f = cap.read()
        if not ok: break
        g = VC._zoom(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4), z)
        ff.stdin.write(np.ascontiguousarray(g).tobytes())
    ff.stdin.close(); ff.wait(); os.replace(out+'.part.mp4', out); print('ok', d, n, flush=True)
json.dump(idx, open(f'{D}/decors/sr/index.json', 'w'))
