"""Rendu par tranches de 120 images (tmp/chunks/c%06d.mp4), reprise automatique ; puis assemblage avec mix.wav.
usage : python3 rendu.py <indice_travailleur> <nb_travailleurs>   puis   python3 rendu.py assemble"""
import os, sys, subprocess
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.argv_ = sys.argv[:]
import video as V
CH = 120; NF = int(V.DUR*V.FPS); os.makedirs('tmp/chunks', exist_ok=True)
if sys.argv_[1] == 'assemble':
    ch = sorted(f for f in os.listdir('tmp/chunks') if f.endswith('.mp4') and not f.endswith('.part.mp4'))
    assert len(ch) == (NF+CH-1)//CH, f'{len(ch)} tranches sur {(NF+CH-1)//CH}'
    open('tmp/liste.txt', 'w').write(''.join(f"file 'chunks/{f}'\n" for f in ch))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'tmp/liste.txt', '-i', 'mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'cycles_economiques.mp4'], check=True)
    print('ok'); sys.exit()
wi, wn = int(sys.argv_[1]), int(sys.argv_[2])
for c in range(wi, (NF+CH-1)//CH, wn):
    out = f'tmp/chunks/c{c:06d}.mp4'
    if os.path.exists(out): continue
    tmp = out.replace('.mp4', '.part.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '60', '-i', '-',
                           '-c:v', 'libx264', '-crf', '15', '-maxrate', '16M', '-bufsize', '32M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(c*CH, min(NF, (c+1)*CH)): ff.stdin.write(V.frame(k).tobytes())
    ff.stdin.close(); ff.wait(); os.replace(tmp, out); print('tranche', c, flush=True)
    if (c+1)*CH/V.FPS > 4.5: V._V.clear()                                          # les décors du livre ne servent plus : mémoire libérée
