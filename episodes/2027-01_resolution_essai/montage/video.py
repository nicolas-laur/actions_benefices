"""python3 montage/video.py png dossier t1 t2 … | python3 montage/video.py rendu sortie.mp4 [échelle] | python3 montage/video.py apercu_cles | hd
RES_CA : dossier des images clés (/tmp/hd_res agrandies, /tmp/ap_res aperçu rapide). Outils partagés : montage de Papa Coin (hd.py, rife.py)."""
import sys,os,re,subprocess,cv2,json,numpy as np
sys.path[:0]=['../2026-12_papa_coin_noel/montage','../../lib']; sys.path.insert(0,'montage')
from plan import *; from transition_eclat import Eclat; import hd
from PIL import Image,ImageDraw,ImageFont
hd.CA=os.environ.get('RES_CA','/tmp/hd_res'); W,H=1080,1920; FD='../../fonts/'; NB='\u00a0'
P={'b':'InterDisplay-Bold.otf','x':'InterDisplay-ExtraBold.otf','m':'InterDisplay-Medium.otf','l':'Limelight-Regular.ttf'}; _F={}
def F(f,z): return _F.setdefault((f,z),ImageFont.truetype(FD+P[f],z))
def poser(fr,im,a=1.0):
    b=im.getbbox()
    if not b or a<=0: return fr
    x0,y0,x1,y1=b; p=np.asarray(im.crop(b)).astype(np.float32); al=p[...,3:]/255*a
    fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-al)+p[...,2::-1]*al+.5).astype(np.uint8); return fr
lis=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0.),1.))
IV,BR,RO,OR=(252,243,220),(60,34,18),(122,31,31),(255,203,92)
def plaque(x0,y0,x1,y1):
    s=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle((x0,y0+12,x1,y1+14),34,fill=(20,10,4,130)); im=Image.fromarray(cv2.GaussianBlur(np.asarray(s),(0,0),12)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,y0,x1,y1),34,fill=IV+(255,),outline=BR+(255,),width=6); d.rounded_rectangle((x0+15,y0+15,x1-15,y1-15),22,outline=(190,140,70,255),width=3); return im,d
_PL={}
def pl(k):
    if k not in _PL:
        if k=='titre':
            im,d=plaque(150,210,930,420); d.text((540,276),"Ma résolution",font=F('l',74),fill=BR,anchor='mm'); d.text((540,358),"2027",font=F('l',86),fill=RO,anchor='mm')
        else:
            im,d=plaque(150,210,930,500 if k=='c2' else 340); d.text((540,276),"50 € × 12 mois",font=F('b',66),fill=BR,anchor='mm')
            if k=='c2': d.text((540,378),"600 €",font=F('x',124),fill=RO,anchor='mm'); d.text((540,460),"mis de côté, sans compter d'intérêts",font=F('m',34),fill=BR,anchor='mm')
        _PL[k]=im
    return _PL[k]
PLAQ=[('titre',-1,3.6),('c1',7.35,9.3),('c2',8.94,99)]
def decoupe():
    L=[]
    for a,b,t,x in VOIX:
        cs=[]
        for p in x.split('|'):
            t1=None
            if p[0]=='@': q,p=p.split(' ',1); t1=float(q[1:])
            cs.append((t1,p))
        nu=lambda p:re.sub(r'[\[\]]','',p); po=lambda w:len(w)+1.5+(6 if '€' in w else 0); fin=t+b-a-.3
        A=[i for i,(q,_) in enumerate(cs) if q is not None or i==0]; T0=[None]*len(cs)                   # groupes entre deux repères
        for z,i in enumerate(A):
            j=A[z+1] if z+1<len(A) else len(cs); d=cs[i][0] or t+.1; e=(cs[j][0]-.05) if j<len(cs) else fin; tot=sum(po(w) for _,p in cs[i:j] for w in nu(p).split(' ')); cur=d
            for k in range(i,j):
                ws=[];cle=False
                for w in cs[k][1].split(' '):
                    cle=cle or w.startswith('['); f=']' in w; n=nu(w)
                    if n in(':','?') and ws: ws[-1][0]+=NB+n; continue
                    ws.append([n,cle,cur]); cur+=(e-d)*po(n)/tot
                    if f: cle=False
                T0[k]=ws
        for i,ws in enumerate(T0): L.append((ws,ws[0][2]-.06,(T0[i+1][0][2]-.06) if i+1<len(T0) else t+b-a+.05))
    return L
ST=decoupe(); Z=52; YS=1448
def sous_titre(fr,t):
    for ws,a,b in ST:
        if a<=t<b:
            f=F('b',Z); sp=f.getlength(' ')+7; w=[f.getlength(x[0]) for x in ws]; T=sum(w)+sp*(len(w)-1); assert T<760; x0=540-T/2
            im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((x0-34,YS-49,x0+T+34,YS+49),26,fill=(24,14,8,205)); X=[x0+sum(w[:i])+sp*i for i in range(len(w))]
            c=[i for i in range(len(ws)) if ws[i][1] and t>=ws[i][2]-.04]
            if c: d.rounded_rectangle((X[c[0]]-9,YS-36,X[c[-1]]+w[c[-1]]+9,YS+36),13,fill=OR+(255,))
            for i,(s,k,t1) in enumerate(ws):
                if t>=t1-.04: d.text((X[i],YS),s,font=f,fill=((44,24,10) if k else (255,255,255))+(255,),anchor='lm')
            return poser(fr,im,lis((t-a)/.1+.35))
    return fr
TR=.7
def frame(t):
    (k1,a1,b1,p1,s1,v1),(k2,a2,b2,p2,s2,v2)=PLANS; c=b1; i1=lambda:hd.image(p1,s1+(t-a1)*v1); i2=lambda:hd.image(p2,s2+max(0,t-a2+TR/2)*v2*.94)
    if t<c-TR/2: f=i1()
    elif t<c+TR/2: f=(np.clip(Eclat(i1(),i2(),morph=False,intensite=.7).image((t-c+TR/2)/TR),0,1)*255).astype(np.uint8)
    else: f=i2()
    f=f.copy()
    for k,a,b in PLAQ:
        if a<t<b: f=poser(f,pl(k),1. if a<0 and t<b-.4 else lis((t-a)/.3)*(1 if k=='c1' else lis((b-t)/.3)))
    return sous_titre(f,t)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='hd': hd.prepare()
    elif m=='apercu_cles':
        os.makedirs(hd.CA,exist_ok=True)
        for p,pg in hd.plages():
            L=hd.lire(p); K,th=hd.cles(L,pg); n=hd.nom(p); json.dump(K,open(f'{hd.CA}/{n}.json','w')); U={i for k in K for _,i in k}; print(n,len(U),'images')
            for i in U: cv2.imwrite(f'{hd.CA}/{n}_{i:03d}.png',cv2.resize(L[i],(W,H),interpolation=cv2.INTER_LANCZOS4),[16,1])
    elif m=='png':
        os.makedirs(sys.argv[2],exist_ok=True)
        for t in map(float,sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}/{t:05.2f}.jpg',frame(t),[1,92])
    else:
        e=float(sys.argv[3]) if len(sys.argv)>3 else 1; w,h=int(W*e)//2*2,int(H*e)//2*2; q=['-crf','15','-maxrate','16M','-bufsize','32M','-preset','medium'] if e==1 else ['-crf','20','-preset','veryfast']
        r=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-i','montage/mix.wav','-map','0:v','-map','1:a','-c:v','libx264',*q,'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(DUR),'-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for n in range(round(DUR*FPS)):
            f=frame(n/FPS); f=f if e==1 else cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); r.stdin.write(f[...,::-1].tobytes())
        r.stdin.close(); sys.exit(r.wait())
