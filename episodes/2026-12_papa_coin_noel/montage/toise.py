"""Plan 8 : trois photos de la toise reliées par un éclat de lumière. Usage : python3 toise.py a.jpg b.jpg d.jpg sortie.mp4"""
import sys,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,F=1080,1920,30
DUR=[1.9,1.9,3.2]; AN=['2012','2019','2026']; FL=9   # demi-durée de l'éclat, en images
pol=subprocess.run(['fc-match','-f','%{file}','DejaVu Serif:bold'],capture_output=True,text=True).stdout
def prep(p,an):
    im=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS); f=ImageFont.truetype(pol,76); d=ImageDraw.Draw(im)
    x,y=542,275                                   # année gravée dans le poteau
    d.text((x+2,y+3),an,font=f,fill='#d9a56c',anchor='mm'); d.text((x,y),an,font=f,fill='#4a2a14',anchor='mm')
    return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
P=[prep(p,a) for p,a in zip(sys.argv[1:4],AN)]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32); r=np.hypot(xx-W/8,(yy-H*.6/4))/(H/4)
halo=cv2.resize(np.clip(1.25-r*1.5,0,1),(W,H)); halo=np.dstack([halo*150,halo*225,halo*255])
N=[round(d*F) for d in DUR]; cuts=np.cumsum(N)[:-1]; T=sum(N)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
for n in range(T):
    i=int(np.searchsorted(cuts,n,side='right')); z=1+.045*n/T
    src=P[i]
    for j,c in enumerate(cuts):                    # fondu entre les deux âges, sous l'éclat
        t=(n+.5-c)/FL
        if abs(t)<1: u=(t+1)/2; u=u*u*(3-2*u); src=cv2.addWeighted(P[j],1-u,P[j+1],u,0)
    fr=cv2.warpAffine(src,np.float32([[z,0,540*(1-z)],[0,z,1150*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    k=max(0,1-min(abs(n+.5-c) for c in cuts)/FL)**1.4
    if k>0:
        fr=cv2.addWeighted(fr,1-.12*k,np.full_like(fr,(205,240,255)),.12*k,0); fr=cv2.add(fr,cv2.convertScaleAbs(halo,alpha=.5*k))
    e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
e.stdin.close(); sys.exit(e.wait())
