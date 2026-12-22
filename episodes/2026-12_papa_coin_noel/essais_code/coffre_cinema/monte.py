"""Assemblage du plan : vues de reference reprojetees par la 3D, bloc recalcule, compteur, Mister Coin compose image par image."""
import cv2,numpy as np,json,sys,os,math,subprocess,OpenEXR
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; W,H,NF=1080,1920,120; tw=math.tan(math.radians(21)); th=tw*W/H
cams={int(k):np.array(v,np.float64) for k,v in json.load(open(D+'/cams.json')).items()}
def proj(M,P): c=P@M[:3,:3].T+M[:3,3]; z=-c[...,2]; z=np.where(np.abs(z)<1e-4,1e-4,z); return (c[...,0]/z/th*.5+.5)*W-.5,(.5-c[...,1]/z/tw*.5)*H-.5
rd=lambda p:(lambda f:cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC) if f.shape[1]!=W else f)(cv2.imread(p)).astype(np.float32)
def pos(f):
    c=OpenEXR.File(f'{D}/p{f:03d}.exr').channels(); a=c['RGB'].pixels if 'RGB' in c else c['RGBA'].pixels[...,:3] if 'RGBA' in c else np.dstack([c[k].pixels for k in 'RGB']); a=a.astype(np.float32)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_NEAREST) if a.shape[1]!=W else a
K=[rd(f'{D}/k0.png'),rd(f'{D}/k1.png')]; KP=[pos(0),pos(NF-1)]; KF=[0,NF-1]
def prof(M,P): return -(P@M[:3,:3].T.astype(np.float32)+M[:3,3].astype(np.float32))[...,2]
SALE=[]   # pixels de fond souilles par le bord d'un objet plus proche dans les vues de reference
for i in (0,1): z=prof(cams[KF[i]],KP[i]); SALE.append((cv2.erode(z,np.ones((9,9)))<z-.25).astype(np.float32))
def plaque(f):
    P=pos(f); Mt=cams[f]; num=np.zeros((H,W,3),np.float32); den=np.zeros((H,W,1),np.float32); fb=np.zeros_like(num); fw=np.zeros_like(den); u=f/(NF-1)
    blk=((P[...,2]>2.12)&(P[...,2]<4.95)&(np.abs(P[...,0]-1.45)<1.75)&(np.abs(P[...,1]-2.7)<1.75)).astype(np.float32)
    for i in (0,1):
        x,y=proj(cams[KF[i]],P); mx,my=x.astype(np.float32),y.astype(np.float32); c=cv2.remap(K[i],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=cv2.remap(KP[i],mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
        sl=cv2.remap(SALE[i],mx,my,cv2.INTER_LINEAR); dist=np.linalg.norm(q-P,axis=2); vis=np.clip(1.6-dist/.12,0,1); ins=((mx>0)&(mx<W-1)&(my>0)&(my<H-1)); vis*=ins; vis=cv2.GaussianBlur(cv2.erode(vis,np.ones((3,3))),(0,0),1.2)
        vis*=1-.985*sl; w=(1-u if i==0 else u); w=np.where(blk>0,1. if (f<60)==(i==0) else 0.,w); w=cv2.GaussianBlur(w.astype(np.float32),(0,0),1.0)
        a=(vis*w)[...,None]; num+=c*a; den+=a; b=(ins*.999+.001)[...,None]*(1-u if i==0 else u)+1e-4; fb+=c*b; fw+=b
    a=np.clip(den*400,0,1); o=num/np.maximum(den,1e-5)*a+fb/fw*(1-a)
    hole=cv2.dilate((den[...,0]<.03).astype(np.uint8),np.ones((3,3))); hole[:3]=hole[-3:]=0; hole[:,:3]=hole[:,-3:]=0; o=cv2.inpaint(o.clip(0,255).astype(np.uint8),hole,4,cv2.INPAINT_TELEA).astype(np.float32)*hole[...,None]+o*(1-hole[...,None])
    z=prof(Mt,P); ar=cv2.GaussianBlur(((cv2.dilate(z,np.ones((3,3)))-cv2.erode(z,np.ones((3,3))))>.2).astype(np.float32),(0,0),.7)[...,None].clip(0,1); return (o*(1-ar)+cv2.GaussianBlur(o,(0,0),.85)*ar).clip(0,255)
bx=(470,1010,690,1130); fm=np.zeros((H,W),np.float32); fm[bx[2]+14:bx[3]-14,bx[0]+14:bx[1]-14]=1; fm=cv2.GaussianBlur(fm,(0,0),5)[...,None]; DIS=cv2.DISOpticalFlow_create(1)
def crop(f):
    if f%2==0: return rd(f'{D}/b{f:03d}.png')[bx[2]:bx[3],bx[0]:bx[1]]
    a,b=crop(f-1),crop(f+1); g=lambda x:cv2.cvtColor(x.clip(0,255).astype(np.uint8),6); h,w=a.shape[:2]; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); F,B=DIS.calc(g(a),g(b),None),DIS.calc(g(b),g(a),None)
    return (cv2.remap(a,gx-.5*F[...,0],gy-.5*F[...,1],1,borderMode=1)+cv2.remap(b,gx-.5*B[...,0],gy-.5*B[...,1],1,borderMode=1))/2
F1,F2=[ImageFont.truetype('/home/claude/actions_benefices/fonts/InterDisplay-Black.otf',n) for n in (300,142)]
e=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def lettres(bg,f):
    n=round(400*10**e((f/60-.3)/1.0)); s=f'{n:,}'.replace(',','\u2009'); w,h=1130,500; m=Image.new('L',(w,h)); d=ImageDraw.Draw(m); d.text((w/2,205),s,font=F1,fill=255,anchor='mm'); x=w/2-sum(d.textlength(c,font=F2)+7 for c in 'actions')/2
    for c in 'actions': d.text((x,408),c,font=F2,fill=255,anchor='ls' if False else 'lm'); x+=d.textlength(c,font=F2)+7
    m=np.array(m).astype(np.float32)/255; fy=2.7-1.475-.10; q=[(1.45-1.13,fy,1.63),(1.45+1.13,fy,1.63),(1.45+1.13,fy,.63),(1.45-1.13,fy,.63)]; X,Y=proj(cams[f],np.array(q))
    T=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(np.stack([X,Y],1))); A=cv2.warpPerspective(m,T,(W,H),flags=cv2.INTER_AREA); S=np.roll(np.roll(A,2,0),1,1); yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
    ed=np.clip(A-np.roll(A,2,0),0,1); bg=bg*(1-.55*cv2.GaussianBlur(S,(0,0),1.5)[...,None]*(1-A[...,None])); col=np.array([112,178,232],np.float32)*(1.0-.10*((yy*H-1190)/140).clip(0,1))[...,None]; return bg*(1-A[...,None])+(col*(1+.22*ed[...,None]))*A[...,None]
G=np.array([255,190,84],np.float32); B=lambda x,s:cv2.GaussianBlur(x,(0,0),s); scr=lambda a,b:255-(255-a)*(255-np.clip(b,0,255))/255
def big(x,s): k=8; return cv2.resize(cv2.GaussianBlur(cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),s/k),(W,H),interpolation=cv2.INTER_CUBIC)
U=3.2/806; CX,CY,cw,ch=-1.12,-2.0,1200*U,912*U; YY,XX=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.30*np.clip(((XX-540)/900)**2+((YY-960)/1500)**2,0,1.4)**1.4)[...,None]
def coin(bg,f):
    im=cv2.imread(f'/tmp/demo/coin/{f+180:03d}.webp',-1); h,w=im.shape[:2]; X,Y=proj(cams[f],np.array([(CX+20*U-cw/2,CY,ch-12*U),(CX+20*U+cw/2,CY,ch-12*U),(CX+20*U+cw/2,CY,-12*U),(CX+20*U-cw/2,CY,-12*U)])); M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(np.stack([X,Y],1)))
    a0=np.clip((B(im[:,:,3].astype(np.float32)/255,4.0)-.47)/.20,0,1); c0=im[:,:,:3][:,:,::-1].astype(np.float32); c0=np.clip(c0*1.7-B(c0,2.2)*.7,0,255); C=cv2.warpPerspective(c0,M,(W,H),flags=cv2.INTER_AREA,borderMode=1); A=cv2.warpPerspective(a0,M,(W,H),flags=cv2.INTER_AREA)
    sh=np.zeros((H,W),np.float32); rows=np.nonzero(A.max(1)>.5)[0].max()
    for x in np.nonzero(A[rows-60:rows+1].max(0)>.5)[0]:
        y=np.nonzero(A[:,x]>.5)[0].max()
        if y>rows-34: sh[y-10:y+5,x]=1
    bg=bg*(1-np.maximum(B(sh,4)*1.3,B(np.roll(sh,6,0),17)*1.7).clip(0,.9))[...,None]
    hi=np.clip(bg-205,0,50)*5; bg=scr(bg,big(hi,26)*.35+big(hi,90)*.30); body=A*(C.mean(2)/255*.6+.4); gl=big(body,20)*.62+big(body,62)*.80+big(body,170)*.80; bg=scr(bg,gl[...,None]*G*1.05)
    top=np.nonzero(A.max(1)>.5)[0].min(); v=np.clip((YY-top)/(rows-top),0,1); C=C*(1.07-.17*v)[...,None]*np.array([1.03,.985,.93],np.float32); dk=np.clip(1-C.max(2)/120,0,1)[...,None]; C=C*(1-.45*dk)
    gm=((C[...,0]>170)&(C[...,2]<150)).astype(np.float32); C=scr(C,B(gm,3)[...,None]*A[...,None]*G*.13); rim=np.clip(A-np.roll(np.roll(A,7,0),-4,1),0,1); C=scr(C,B(rim,2.0)[...,None]*A[...,None]*np.array([255,226,160])*.62)
    return scr(bg*(1-A[...,None])+C*A[...,None],big(body,30)[...,None]*G*.05)*VG
def image(f):
    b=plaque(f)
    if 12<=f<=90: c=b.copy(); c[bx[2]:bx[3],bx[0]:bx[1]]=crop(f); k=min(1,(f-11)/3,(91-f)/3); b=b*(1-fm*k)+c*fm*k
    b=lettres(b,f); o=coin(b[:,:,::-1],f); return np.clip(o+np.random.default_rng(f).normal(0,1.8,(H,W,1)),0,255).astype(np.uint8)[:,:,::-1]
if len(sys.argv)>3:
    for f in map(int,sys.argv[3:]): cv2.imwrite(f'{D}/m{f:03d}.jpg',image(f),[1,93])
else:
    ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 60 -i - -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -movflags +faststart {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
    for f in range(NF): ff.stdin.write(image(f).tobytes())
    ff.stdin.close(); ff.wait()
