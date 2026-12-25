"""Toise : enlève le bonnet bleu des images à 8 et 13 ans, en reprenant le haut de la pièce de p08_d (même dessin) et le poteau de la même image."""
import cv2,numpy as np
D=cv2.imread('plans/p08_d.jpg').astype(np.float32); cD=(724,927); rD=272.
def faire(src,dst,star,hem):
    A=cv2.imread(src).astype(np.float32); H,W=A.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    s=.905; dy=star-s*727; dx=724-s*724                       # l'étoile du haut sert de repère
    c=(724,s*927+dy); r=s*rD
    P=cv2.warpAffine(D,np.float32([[s,0,dx],[0,s,dy]]),(W,H),flags=cv2.INTER_AREA)
    top=c[1]-r
    # 1. fond sans bonnet : chaque ligne derrière le bonnet reprend une ligne libre au-dessus (poteau et mur verticaux)
    y0=int(star-350); fond=A.copy(); n=int(hem+240-y0)
    for i in range(n):
        ys=y0-6-(i%240 if (i//240)%2==0 else 239-i%240); fond[y0+i]=A[ys]
    g=np.clip((yy-y0)/22,0,1)[...,None]; low=cv2.GaussianBlur(A,(0,0),40); lowf=cv2.GaussianBlur(fond,(0,0),40)
    hemy=hem+.00115*(xx-724)**2+np.clip(abs(xx-724)-190,0,None)*1.05                                # courbe du bas du bonnet
    ax=abs(xx-724); lisse=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
    haut=((yy<hemy+22)&(ax<262)).astype(np.float32); haut=cv2.GaussianBlur(haut,(0,0),3)
    mur=lisse((345-ax)/85)*lisse((hem+235-yy)/110)*(np.hypot(xx-c[0],yy-c[1])>r-4)*(yy>y0)*(yy<c[1])     # mur : fondu large, invisible
    zone=np.maximum(haut*(yy>y0),mur)[...,None]; g=np.where(ax[...,None]<165,g,lisse((yy-y0)/200)[...,None])
    out=A*(1-zone*g)+fond*(zone*g)
    # 2. haut de la pièce
    disque=np.clip(r+3-np.hypot(xx-c[0],yy-c[1]),0,1.5)/1.5
    vis=np.clip((hemy+30-yy)/12,0,1)*disque
    # teinte : même or que le visage
    ref=((abs(xx-724)<150)&(yy>hemy+30)&(yy<hemy+44)); k=A[ref].mean(0)/np.maximum(P[ref].mean(0),1); print(src,'gain',k.round(2),'haut',round(top),'centre',round(c[1]))
    k=np.clip(k,.85,1.2); m=vis[...,None]
    out=out*(1-m)+np.clip(P*k,0,255)*m
    cv2.imwrite(dst,np.clip(out,0,255).astype(np.uint8),[1,95])
faire('plans/p08_a_v1.jpg','plans/p08_a.jpg',1440,1416)
faire('plans/p08_b_v1.jpg','plans/p08_b.jpg',1126,1102)
