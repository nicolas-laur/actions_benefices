import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/actions_benefices/fonts/'; B=lambda n:ImageFont.truetype(F+'InterDisplay-Black.otf',n); M=lambda n:ImageFont.truetype(F+'InterDisplay-SemiBold.otf',n)
W,H=1080,1920; e=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def fmt(n): return f'{n:,}'.replace(',','\u202f')
def fr(i):
    t=i/30; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    n=round(100*4**e((t-1.8)/1.1)*10**e((t-3.7)/1.3))
    a=int(255*e(t/.4)); d.text((540,275),fmt(n),font=B(190),fill=(255,201,92,a),anchor='mm'); d.text((540,405),'actions',font=B(64),fill=(255,255,255,a),anchor='mm')
    for t0,t1,s in ((0.1,1.7,'Noël 2012'),(1.9,3.6,'2021 : chaque action devient 4'),(3.8,5.9,'2024 : chaque action devient 10'),(6.2,99,'Le même bloc d’or, plus de morceaux')):
        k=min(e((t-t0)/.3),1-e((t-t1+.3)/.3)); 
        if k>0: d.text((540,1440+(1-k)*14),s,font=M(50),fill=(255,255,255,int(255*k)),anchor='mm')
    k=e((t-6.7)/.4)
    if k: d.text((540,1498),'Une division ne crée aucune valeur',font=M(38),fill=(200,212,232,int(255*k)),anchor='mm')
    return im
if __name__=='__main__':
    N=240; 
    f=subprocess.Popen(f'ffmpeg -y -v error -i /tmp/demo/ab.mp4 -f rawvideo -pix_fmt rgba -s {W}x{H} -r 30 -i - -filter_complex [0]crop=1080:1850:0:70,pad=1080:1920:0:0,fillborders=bottom=72:mode=smear[z];[z][1]overlay,format=yuv420p -c:v libx264 -crf 17 -preset medium -movflags +faststart scene3d.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(N): f.stdin.write(fr(i).tobytes())
    f.stdin.close(); f.wait()
