"""Affinage Real-ESRGAN (lib/sr/realesr_animevideov3.onnx) des seules images utilisées, 720×1280 → 1080×1920.
bebe 160-239 (accroche puis chute en marche arrière), enfant_pluie 140-239, appart et appart_soir 0-150 une image sur deux, robinet 0-120 une sur deux.
Sortie : decors/sr/decor_<nom>.mp4 + decors/sr/index.json {nom: [indices source]}. usage : python3 sr_tout.py (reprend décor par décor)"""
import os, sys, json, subprocess, cv2, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{D}/../2026-11-26_histoires_incroyables')
import sr_decors as S
IDX = {'bebe': list(range(160, 240)), 'enfant_pluie': list(range(140, 240)), 'appart': list(range(0, 151, 2)),
       'appart_soir': list(range(0, 151, 2)), 'robinet': list(range(0, 121, 2))}
os.makedirs(f'{D}/decors/sr', exist_ok=True); json.dump(IDX, open(f'{D}/decors/sr/index.json', 'w'))
for n, keep in IDX.items():
    out = f'{D}/decors/sr/decor_{n}.mp4'
    if os.path.exists(out): continue
    cap = cv2.VideoCapture(f'{D}/decors/decor_{n}.mp4'); ks = set(keep)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '24', '-i', '-',
                           '-c:v', 'libx264', '-crf', '8', '-preset', 'medium', '-pix_fmt', 'yuv420p', out+'.part.mp4'], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(max(keep)+1):
        ok, f = cap.read()
        if not ok: break
        if i in ks: ff.stdin.write(S.sr(f).tobytes())
        if i % 20 == 0: print(n, i, '/', max(keep), round(time.time()-t0), 's', flush=True)
    ff.stdin.close(); ff.wait(); os.replace(out+'.part.mp4', out); print('ok', n, len(keep), flush=True)
