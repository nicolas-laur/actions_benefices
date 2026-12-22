"""Mister Coin compose dans le fond Cycles : lueur, light wrap, lisere, halo, grain."""
import cv2,numpy as np,json,sys
bg=cv2.imread('fond.png')[:,:,::-1].astype(np.float32); bg=cv2.resize(bg,(1080,1920),interpolation=cv2.INTER_LANCZOS4 if bg.shape[1]<1080 else cv2.INTER_AREA).clip(0,255); H,W=1920,1080
J=json.load(open('coin.json')); im=cv2.imread('coin.png',-1); h,w=im.shape[:2]
M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([J['hg'],J['hd'],J['bd'],J['bg']]))
a0=im[:,:,3].astype(np.float32)/255; a0=cv2.GaussianBlur(a0,(0,0),4.0); c0=im[:,:,:3][:,:,::-1].astype(np.float32); c0=np.clip(c0*1.7-cv2.GaussianBlur(c0,(0,0),2.2)*.7,0,255)
a0=np.clip((a0-.47)/.20,0,1); C=cv2.warpPerspective(c0,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); A=cv2.warpPerspective(a0,M,(W,H),flags=cv2.INTER_AREA)
fx,fy=J['pieds']; G=np.array([255,190,84],np.float32); B=lambda x,s:cv2.GaussianBlur(x,(0,0),s); scr=lambda a,b:255-(255-a)*(255-np.clip(b,0,255))/255
def big(x,s): k=8; return cv2.resize(cv2.GaussianBlur(cv2.resize(x,(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),s/k),(W,H),interpolation=cv2.INTER_CUBIC)
# ombre de contact sous chaque semelle, puis bloom general des sources
sh=np.zeros((H,W),np.float32); rows=np.nonzero(A.max(1)>.5)[0].max()
for x in np.nonzero(A[rows-60:rows+1].max(0)>.5)[0]:
    y=np.nonzero(A[:,x]>.5)[0].max()
    if y>rows-34: sh[y-10:y+5,x]=1
sh=np.maximum(B(sh,4)*1.3,B(np.roll(sh,6,0),17)*1.7).clip(0,.9); bg*=1-sh[...,None]
hi=np.clip(bg-205,0,50)*5; bg=scr(bg,big(hi,26)*.35+big(hi,90)*.30)
# lueur doree : trois echelles, comme une vraie source dans un air un peu charge
body=A*(C.mean(2)/255*.6+.4); gl=big(body,20)*.62+big(body,62)*.80+big(body,170)*.80; bg=scr(bg,gl[...,None]*G*1.05)
# matiere du personnage : volume, teinte de scene, light wrap, lisere
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); top=np.nonzero(A.max(1)>.5)[0].min(); v=np.clip((yy-top)/(rows-top),0,1)
C=C*(1.07-.17*v)[...,None]*np.array([1.03,.985,.93],np.float32)
dk=np.clip(1-C.max(2)/120,0,1)[...,None]; C=C*(1-.45*dk)
goldm=((C[...,0]>170)&(C[...,2]<150)).astype(np.float32); C=scr(C,B(goldm,3)[...,None]*A[...,None]*G*.13)
e=np.clip(A-B(A,9),0,1)*2; pass
rim=np.clip(A-np.roll(np.roll(A,7,0),-4,1),0,1); C=scr(C,B(rim,2.0)[...,None]*A[...,None]*np.array([255,226,160])*.62)
out=bg*(1-A[...,None])+C*A[...,None]
out=scr(out,big(body,30)[...,None]*G*.05)
r2=((xx-540)/900)**2+((yy-960)/1500)**2; out*=(1-.30*np.clip(r2,0,1.4)**1.4)[...,None]
rn=np.random.default_rng(1).normal(0,2.0,(H,W,1)); out=np.clip(out+rn,0,255).astype(np.uint8); cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else 'maq.png',out[:,:,::-1])
