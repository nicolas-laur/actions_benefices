"""Papa Coin : assemblage. python3 montage/video.py png dossier t1 t2 … | python3 montage/video.py rendu sortie.mp4 [échelle] [t0 t1]"""
import sys,os,re,math,subprocess,random,cv2,numpy as np,cairocffi as K
sys.path[:0]=['montage','../../lib']; from plan import *; from transition_eclat import Eclat
W,H=1080,1920; FD='../../fonts/'; NB='\u00a0'
import cairocffi
from cairocffi import ffi
# ---------- texte (cairo + FreeType) ----------
from PIL import Image,ImageDraw,ImageFont
P={'b':'InterDisplay-Bold.otf','x':'InterDisplay-ExtraBold.otf','m':'InterDisplay-Medium.otf','s':'InstrumentSerif-Regular.ttf','i':'InstrumentSerif-Italic.ttf','l':'Limelight-Regular.ttf'}
_F={}
def F(f,z):
    k=(f,int(z)); _F.setdefault(k,ImageFont.truetype(FD+P[f],int(z))); return _F[k]
def larg(s,f,z): return F(f,z).getlength(s)
def calque(): return Image.new('RGBA',(W,H),(0,0,0,0))
def poser(fr,im,a=1.0):
    b=im.getbbox()
    if not b or a<=0: return fr
    x0,y0,x1,y1=b; p=np.asarray(im.crop(b)).astype(np.float32); al=p[...,3:]/255*a
    r=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(r*(1-al)+p[...,2::-1]*al+.5).astype(np.uint8); return fr
lis=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0.),1.))
def fen(t,a,b,d=.35): return lis((t-a)/d)*lis((b-t)/d)
# ---------- clips : images nettes et interpolées (hd.py) ----------
from hd import image
# ---------- plan 6 : les saisons dans les vitres ----------
FX,FY,FW,FH=560,300,260,680
def saison(k,s=0):
    rng=np.random.default_rng(5); im=np.zeros((FH,FW,3),np.float32)
    ciel={'print':((236,214,180),(246,236,226)),'ete':((230,180,92),(244,226,178)),'aut':((150,186,232),(176,216,246))}[k]
    u=np.linspace(0,1,FH)[:,None,None]; im[:]=np.float32(ciel[0])*(1-u)+np.float32(ciel[1])*u
    sol={'print':(120,190,140),'ete':(70,165,105),'aut':(70,130,185)}[k]; cv2.ellipse(im,(FW//2,FH+40),(FW,170),0,0,360,sol,-1,cv2.LINE_AA)
    cv2.line(im,(150,FH-60),(138,250),(52,74,104),26,cv2.LINE_AA); cv2.line(im,(140,330),(60,220),(52,74,104),13,cv2.LINE_AA); cv2.line(im,(140,300),(225,200),(52,74,104),12,cv2.LINE_AA)
    T={'print':[(196,170,246),(214,196,252),(176,140,232)],'ete':[(64,150,84),(84,176,106),(52,124,70)],'aut':[(48,122,226),(56,150,238),(44,86,200)]}[k]
    for _ in range(420):
        a=rng.uniform(0,6.28);r=rng.uniform(0,1)**.5; x=138+a*0+math.cos(a)*r*165;y=215+math.sin(a)*r*205
        c=np.float32(T[rng.integers(3)])*rng.uniform(.9,1.08); cv2.ellipse(im,(int(x),int(y)),(int(rng.uniform(9,18)),int(rng.uniform(7,13))),rng.uniform(0,180),0,360,c.tolist(),-1,cv2.LINE_AA)
    im=cv2.GaussianBlur(im,(0,0),2.2); g=im.mean(2,keepdims=True); im=g+(im-g)*.72; gr=cv2.GaussianBlur(rng.normal(0,1,(FH,FW)).astype(np.float32),(0,0),1.5)[...,None]*14
    return np.clip(im*.93+gr,0,255)
SA={k:saison(k) for k in('print','ete','aut')}
_M=None
def masque_vitre():
    global _M
    if _M is None:
        r=image('plans/p06.mp4',5.2)[FY:FY+FH,FX:FX+FW]; h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); b=r[...,0].astype(int)-r[...,2].astype(int)
        m=((b>2)|((h[...,1]<60)&(h[...,2]>120))).astype(np.uint8)*255
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
        n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
        for i in range(1,n):
            if s[i,4]>2500: k[l==i]=255
        _M=cv2.GaussianBlur(k,(0,0),1.3).astype(np.float32)[...,None]/255
    return _M
def saisons(fr,s):                                        # s : 0 à 5,7 s
    B=[('hiv',0),('print',1.0),('ete',2.35),('aut',3.7),('hiv',5.05)]; r=fr[FY:FY+FH,FX:FX+FW].astype(np.float32); cur=r.copy(); jour=0
    for k,t0 in B[1:]:
        a=lis((s-t0+.3)/.6); neuf=r if k=='hiv' else SA[k].copy()
        if k!='hiv' and a>0:
            rng=np.random.default_rng(9); c={'print':(214,190,250),'ete':(120,235,250),'aut':(40,96,214)}[k]
            for i in range(16):
                x=rng.uniform(0,FW)+18*math.sin(s*2+i);y=(rng.uniform(0,FH)+s*rng.uniform(70,130))%FH; cv2.ellipse(neuf,(int(x),int(y)),(6 if k!='ete' else 2,4 if k!='ete' else 2),s*90+i*40,0,360,c,-1,cv2.LINE_AA)
        cur=cur*(1-a)+neuf*a; jour=jour*(1-a)+(0 if k=='hiv' else 1)*a
    m=masque_vitre(); fr=np.clip(fr.astype(np.float32)*(1+.10*jour),0,255).astype(np.uint8)
    fr[FY:FY+FH,FX:FX+FW]=np.clip(fr[FY:FY+FH,FX:FX+FW]*(1-m)+cur*m,0,255).astype(np.uint8); return fr
# ---------- plan 8 : la toise ----------
_T=None
def toise(t):
    global _T
    if _T is None:
        I=[]
        for k,an in(('a','2012'),('b','2019'),('d','2026')):
            im=Image.open(f'plans/p08_{k}.jpg').convert('RGB').resize((1296,2304),Image.LANCZOS); d=ImageDraw.Draw(im)
            d.text((650,333),an,font=F('s',125),fill='#d9a56c',anchor='mm'); d.text((648,330),an,font=F('s',125),fill='#43240f',anchor='mm'); I.append(np.asarray(im)[...,::-1].copy())
        _T=(I,Eclat(I[0],I[1],morph=False),Eclat(I[1],I[2],morph=False))
    I,e1,e2=_T; c1,c2,d=42.75,44.55,1.1
    if t<c1-d/2: f=I[0]
    elif t<c1+d/2: f=(e1.image((t-c1+d/2)/d)*255).astype(np.uint8)
    elif t<c2-d/2: f=I[1]
    elif t<c2+d/2: f=(e2.image((t-c2+d/2)/d)*255).astype(np.uint8)
    else: f=I[2]
    z=1+.045*(t-40.9)/6.4; return cv2.warpAffine(f,np.float32([[z/1.2,0,540*(1-z)],[0,z/1.2,1100*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
# ---------- plan 4 : l'enveloppe étiquetée ----------
_E=None
def enveloppe(t):
    global _E
    if _E is None:
        im=Image.open('plans/p04_v1.jpg').convert('RGB').resize((1296,2304),Image.LANCZOS); e=Image.new('RGBA',(1300,540),(0,0,0,0)); d=ImageDraw.Draw(e)
        d.rounded_rectangle((26,30,1286,526),20,fill=(60,34,14,90)); d.rounded_rectangle((14,14,1274,510),20,fill=(250,240,214,255),outline=(122,31,31,255),width=9); d.rounded_rectangle((36,36,1252,488),12,outline=(122,31,31,255),width=3)
        d.text((644,190),"100 actions",font=F('s',214),fill=(60,34,18,255),anchor='mm'); d.text((644,382),"Nvidia",font=F('i',168),fill=(122,31,31,255),anchor='mm')
        e=e.rotate(4.1,expand=True,resample=Image.BICUBIC); e=e.resize((int(e.width*.552),int(e.height*.552)),Image.LANCZOS); im.paste(e,(int(643-e.width/2),int(1122-e.height/2)),e); _E=np.asarray(im)[...,::-1].copy()
    z=1+.07*lis((t-17.6)/2.8); return cv2.warpAffine(_E,np.float32([[z/1.2,0,536*(1-z)],[0,z/1.2,935*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
# ---------- étiquettes et plaques, dans le ton du dessin animé ----------
IV,BR,RO,OR=(252,243,220),(60,34,18),(122,31,31),(255,203,92)
def plaque(y0,y1,x0=110,x1=970):
    im=calque(); s=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(s).rounded_rectangle((x0,y0+12,x1,y1+14),34,fill=(20,10,4,130))
    s=Image.fromarray(cv2.GaussianBlur(np.asarray(s),(0,0),12)); im.alpha_composite(s); d=ImageDraw.Draw(im)
    d.rounded_rectangle((x0,y0,x1,y1),34,fill=IV+(246,),outline=BR+(255,),width=6); d.rounded_rectangle((x0+15,y0+15,x1-15,y1-15),22,outline=(190,140,70,255),width=3); return im,d
_PL={}
def pl(k):
    if k in _PL: return _PL[k]
    if k=='chute1' or k=='chute2':
        an,v=(("2018","−56 %") if k=='chute1' else ("2022","−66 %")); x=(130,520) if k=='chute1' else (560,950); im,d=plaque(225,395,*x); c=sum(x)/2
        d.text((c,268),an,font=F('m',38),fill=BR,anchor='mm'); d.text((c,338),v,font=F('x',78),fill=RO,anchor='mm')
    elif k=='chute3':
        im,d=plaque(225,395,300,780); d.text((540,268),"Automne 2026",font=F('m',38),fill=BR,anchor='mm'); d.text((540,338),"−50 %",font=F('x',78),fill=RO,anchor='mm')
    elif k=='act1' or k=='act2':
        im,d=plaque(215,430,110,970 if k=='act2' else 490)
        d.text((300,285),"100",font=F('x',104),fill=BR,anchor='mm'); d.text((300,368),"actions en 2012",font=F('m',34),fill=BR,anchor='mm')
        if k=='act2':
            d.line((440,300,548,300),fill=RO,width=11); d.polygon([(544,272),(592,300),(544,328)],fill=RO)
            d.text((772,285),"4 000",font=F('x',104),fill=RO,anchor='mm'); d.text((772,368),"actions aujourd'hui",font=F('m',34),fill=BR,anchor='mm')
    elif k=='val1' or k=='val2':
        im,d=plaque(205,505 if k=='val2' else 350)
        d.text((540,258),"Noël 2012 : ≈ 930 €",font=F('b',48),fill=BR,anchor='mm'); d.text((540,306),"(1 225 $)",font=F('m',30),fill=BR,anchor='mm')
        if k=='val2':
            d.text((540,392),fr(EUR)+" €",font=F('x',110),fill=RO,anchor='mm'); d.text((540,464),f"aujourd'hui ({fr(USD)} $), hors dividendes",font=F('m',32),fill=BR,anchor='mm')
    elif k=='noel':
        im=calque(); g=calque(); dg=ImageDraw.Draw(g); d=ImageDraw.Draw(im)
        for y,s,z in((330,"Joyeux Noël",132),(465,"à vous tous !",92)):
            dg.text((540,y),s,font=F('l',z),fill=(255,190,80,255),anchor='mm')
        a=np.asarray(g).copy(); a=cv2.GaussianBlur(a,(0,0),16); a[...,3]=np.clip(a[...,3]*1.3,0,255); a[...,:3]=(255,180,70); im.alpha_composite(Image.fromarray(a))
        for y,s,z in((330,"Joyeux Noël",132),(465,"à vous tous !",92)): d.text((540,y),s,font=F('l',z),fill=(255,236,190,255),anchor='mm',stroke_width=3,stroke_fill=(110,54,14,255))
    elif k=='mention':
        im=calque(); d=ImageDraw.Draw(im); d.rounded_rectangle((120,1330,960,1482),22,fill=(16,20,40,170))
        for i,s in enumerate(("Montants hors dividendes. Les performances passées","ne préjugent pas des performances futures.","Contenu pédagogique, pas un conseil en investissement.")): d.text((540,1366+i*40),s,font=F('m',29),fill=(244,241,234,255),anchor='mm')
    _PL[k]=im; return im
PLAQ=[('chute1',36.6,40.8),('chute2',37.6,40.8),('act1',47.9,50.15),('act2',49.75,52.1),('chute3',53.95,55.9),('val1',56.2,60.0),('val2',59.6,63.5),('mention',78.6,82.9)]
# ---------- sous-titres mot à mot ----------
def decoupe():
    L=[]
    for s,a,b,t,x in VOIX:
        if not x: continue
        D=max(.4,b-a-.28); nu=re.sub(r'[\[\]|]',lambda m:' ' if m[0]=='|' else '',x); tot=sum(len(w)+1.5 for w in nu.split()); cur=t+.08; parts=x.split('|'); cs=[]
        for p in parts:
            ws=[];cle=False
            for w in p.split():
                o=w.startswith('['); cle=cle or o; f=']' in w; n=w.replace('[','').replace(']',''); 
                if n in(':','?') and ws: ws[-1][0]+=NB+n; ws[-1][3]=True; continue
                ws.append([n,cle,cur,False]); cur+=D*(len(n)+1.5)/tot
                if f: cle=False
            cs.append(ws)
        for i,ws in enumerate(cs): L.append((ws,ws[0][2]-.06,(cs[i+1][0][2]-.06) if i+1<len(cs) else t+b-a+.12))
    for i in range(len(L)-1): L[i]=(L[i][0],L[i][1],min(L[i][2],L[i+1][1]))
    return L
ST=decoupe(); Z=48; YS0=1452
def sous_titre(fr_,t):
    for ws,a,b in ST:
        if a<=t<b:
            YS=YSUB.get(next((k[0] for k in PLANS if k[1]<=a+.1<k[2]),''),YS0); sp=larg(' ','b',Z)+7; w=[larg(x[0],'b',Z) for x in ws]; T=sum(w)+sp*(len(w)-1); assert T<800,(ws,T)
            im=calque(); d=ImageDraw.Draw(im); d.rounded_rectangle((540-T/2-34,YS-46,540+T/2+34,YS+46),26,fill=(24,14,8,192)); x=540-T/2
            i=0
            while i<len(ws):                                   # fond doré continu sous le groupe clé
                if ws[i][1]:
                    j=i
                    while j+1<len(ws) and ws[j+1][1]: j+=1
                    if t>=ws[i][2]-.04:
                        x0=540-T/2+sum(w[:i])+sp*i; j2=max(q for q in range(i,j+1) if t>=ws[q][2]-.04); x1=x0+sum(w[i:j2+1])+sp*(j2-i); d.rounded_rectangle((x0-9,YS-34,x1+9,YS+34),13,fill=OR+(255,))
                    i=j+1
                else:i+=1
            for q,(s,c,t0,_) in enumerate(ws):
                if t>=t0-.04: d.text((x,YS),s,font=F('b',Z),fill=((44,24,10) if c else (255,255,255))+(255,),anchor='lm')
                x+=w[q]+sp
            return poser(fr_,im,lis((t-a)/.1+.35))
    return fr_
# ---------- titre de fin en 3D (titre3d.py) : lettres d'or enneigées, halo, étincelles, neige qui passe devant ----------
T3,DN,OY=77.0,'/tmp/noel3d',140
_N=[int(f[:3]) for f in sorted(os.listdir(DN)) if f.endswith('.png')] if os.path.isdir(DN) else []; _NC={}
def _n3(n):
    if n not in _NC:
        import rife
        if len(_NC)>6: [_NC.pop(q) for q in list(_NC)[:3]]
        x=cv2.imread(f'{DN}/{n:03d}.png',-1).astype(np.float32)/255; c=np.zeros((H,W,4),np.float32); x[...,:3]*=x[...,3:]; c[OY:OY+x.shape[0]]=x
        _NC[n]=(c,rife.prep((np.clip(c[...,:3]+.22*(1-c[...,3:]),0,1)*255).astype(np.uint8)))
    return _NC[n]
rng3=random.Random(12); ETI=[(rng3.uniform(110,970),rng3.choice([rng3.uniform(215,345),rng3.uniform(460,545)]),1.7+rng3.uniform(0,3.6)) for _ in range(26)]
FLO=[(rng3.uniform(0,1080),rng3.uniform(0,900),rng3.uniform(40,85),rng3.uniform(3,8),rng3.uniform(0,6)) for _ in range(46)]
def titre(f,t):
    u=t-T3; n=u*60
    if n<_N[0]: return f
    j=max(q for q in range(len(_N)) if _N[q]<=n); a=_N[j]; b=_N[min(j+1,len(_N)-1)]; k=(n-a)/(b-a) if b>a else 0; A,pa=_n3(a)
    if k<.03: c=A
    else:
        import rife; B,pb=_n3(b); c=rife.entre_couches(A,B,pa,pb,k,('titre',a,b))
    c=c[:820]; al=c[...,3:]; g=f[:820].astype(np.float32)/255; yy=np.arange(820)[:,None,None]; v=lis(u/1.2); pet=cv2.resize(al[...,0],(270,205),interpolation=cv2.INTER_AREA)
    g*=1-.30*v*np.interp(yy,[0,200,560,820],[.6,1,1,0]).astype(np.float32)                              # ciel un peu assombri derrière l'or
    om=cv2.resize(cv2.GaussianBlur(np.roll(pet,3,0),(0,0),3.2),(W,820))[...,None]; g*=1-.55*om
    ha=cv2.resize(cv2.GaussianBlur(pet,(0,0),11),(W,820))[...,None]; g+=ha*(1-al)*np.float32([.10,.32,.60])*(.44+.06*math.sin(u*2.2))
    col=np.clip(c[...,:3]*1.14,0,1); hl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(col-.82,0,1),(270,205),interpolation=cv2.INTER_AREA),(0,0),4),(W,820))
    g=g*(1-al)+col+hl*.55; g=np.clip(g,0,1); out=f.copy(); out[:820]=(g*255+.5).astype(np.uint8)
    s=K.ImageSurface(K.FORMAT_ARGB32,W,820); x=K.Context(s)
    from transition_eclat import etincelles
    etincelles(x,u,ETI,taille=40,duree=.7)
    for X,Y,vy,r,ph in FLO:                                                                              # quelques flocons passent devant les lettres
        yv=(Y+vy*u)%900-40; xv=X+22*math.sin(u*.9+ph); G=K.RadialGradient(xv,yv,0,xv,yv,r); G.add_color_stop_rgba(0,1,1,1,.85*v); G.add_color_stop_rgba(.55,1,1,1,.5*v); G.add_color_stop_rgba(1,1,1,1,0); x.set_source(G); x.arc(xv,yv,r,0,6.3); x.fill()
    q=np.frombuffer(s.get_data(),np.uint8).reshape(820,W,4).astype(np.float32); out[:820]=np.clip(out[:820]*(1-q[...,3:]/255)+q[...,:3],0,255).astype(np.uint8); return out
# ---------- image à l'instant t ----------
def brut(i,t):
    k,a,b,p,s0,v=PLANS[i]
    if k=='p04': return enveloppe(t)
    if k=='p08': return toise(t)
    s=s0+(t-a)*v
    if k=='p09':                                              # la valise de la première moitié du clip est sautée, sous un éclat de lumière
        c,d=2.05,.5; u=(t-a-c)/d
        if u<=0: return image(p,s)
        s2=3.98+(t-a-c)*.93
        if u<1: return (Eclat(image(p,min(s,2.2)),image(p,s2),morph=False,intensite=.7).image(u)*255).astype(np.uint8)
        return image(p,s2)
    f=image(p,s)
    return saisons(f,t-a) if k=='p06' else f
FO=.36                                                        # fondu entre deux plans
def frame(t):
    i=next((j for j,x in enumerate(PLANS) if x[1]<=t<x[2]),len(PLANS)-1); f=brut(i,t)
    if i+1<len(PLANS) and t>PLANS[i][2]-FO/2: f=cv2.addWeighted(f,1-lis((t-PLANS[i][2]+FO/2)/FO),brut(i+1,t),lis((t-PLANS[i][2]+FO/2)/FO),0)
    elif i and t<PLANS[i][1]+FO/2: u=lis((t-PLANS[i][1]+FO/2)/FO); f=cv2.addWeighted(f,u,brut(i-1,t),1-u,0)
    f=f.copy()
    for k,a,b in PLAQ:
        if a<t<b:
            bb=1e9 if (k in('act1','val1') or b>=DUR) else b                   # la plaque complétée prend le relais sans clignoter
            f=poser(f,pl(k),(1.0 if (k in('act1','val1') and t>a+.35) else fen(t,a,bb)))
    if t>=T3 and _N: f=titre(f,t)
    f=sous_titre(f,t)
    if t>DUR-.7: f=(f*lis((DUR-t)/.7)).astype(np.uint8)
    return f
if __name__=='__main__':
    if sys.argv[1]=='png':
        os.makedirs(sys.argv[2],exist_ok=True)
        for t in map(float,sys.argv[3:]): cv2.imwrite(f'{sys.argv[2]}/{t:05.2f}.jpg',frame(t),[1,93])
    else:
        out=sys.argv[2]; e=float(sys.argv[3]) if len(sys.argv)>3 else 1; t0,t1=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (0,DUR)
        w,h=int(W*e)//2*2,int(H*e)//2*2; q=['-crf','15','-maxrate','16M','-bufsize','32M','-preset','medium'] if e==1 else ['-crf','21','-preset','veryfast']
        r=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-c:v','libx264',*q,'-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for n in range(round(t0*FPS),round(t1*FPS)):
            f=frame(n/FPS); f=f if e==1 else cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); r.stdin.write(f[...,::-1].tobytes())
        r.stdin.close(); sys.exit(r.wait())
