import sys,cv2,numpy as np
R='/home/claude/actions_benefices/'; sys.path[:0]=[R+'mister_coin',R+'lib',R]
from coin_integration import fluidite60
from veo_coin import _key
v=cv2.VideoCapture(R+'mister_coin/veo/classique_montre_haut_droite.mp4'); C=[];A=[]
while 1:
    ok,f=v.read()
    if not ok: break
    f=cv2.resize(f[130:586,366:966],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)[:,:,::-1]
    c,a=_key(f.copy()); g=f.astype(int)
    # l'ombre verte au sol du clip est retiree (la 3D fait la sienne)
    ks=g[:,:,1]-np.maximum(g[:,:,0],g[:,:,2]); a=np.where(ks>22,np.minimum(a,1-np.clip((ks-22)/30,0,1)),a)
    m=(a>.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    for j in range(1,n):
        if st[j][4]<900: a[cv2.dilate((lab==j).astype(np.uint8),np.ones((7,7)))>0]=0
    C.append(np.clip(c,0,255).astype(np.uint8)); A.append((np.clip(a,0,1)*255).astype(np.uint8))
b=[np.nonzero(a[:, :].max(1)>128)[0].max() for a in A]; print('semelles',min(b),max(b),len(C))
K=int(sys.argv[1]); S0=24
for k in range(K):
    c,(a,)=fluidite60(C[S0:],k,(A[S0:],))
    y=np.nonzero((a>128).sum(1)>8)[0].max(); d=900-y   # semelles verrouillees
    M=np.float32([[1,0,0],[0,1,d]]); a=cv2.warpAffine(a,M,(1200,912)); c=cv2.warpAffine(c,M,(1200,912),borderMode=1)
    cv2.imwrite(f'coin/{k:03d}.webp',np.dstack([c[:,:,::-1],a]),[cv2.IMWRITE_WEBP_QUALITY,95])
