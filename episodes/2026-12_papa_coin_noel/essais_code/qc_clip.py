"""Controle qualite d'un clip Veo sur fond vert : python3 qc.py clip.mp4 ..."""
import cv2,numpy as np,sys,os
def run(p):
    v=cv2.VideoCapture(p); F=[]
    while 1:
        ok,f=v.read()
        if not ok: break
        F.append(f)
    n=len(F); h,w=F[0].shape[:2]; M=[]; D=[]; pv=None
    for i,f in enumerate(F):
        b,g,r=[f[:,:,k].astype(int) for k in range(3)]
        m=((g-np.maximum(r,b))<60).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        k,lab,st,_=cv2.connectedComponentsWithStats(m); big=[s for s in st[1:] if s[4]>150]
        ys,xs=np.nonzero(m); 
        gold=((r>190)&(g>120)&(g<215)&(b<120)); gy,gx=np.nonzero(gold)
        M.append((xs.min(),ys.min(),w-1-xs.max(),h-1-ys.max(),m.sum(),len(big),np.percentile(gx,99)-np.percentile(gx,1),np.percentile(gy,99)-np.percentile(gy,1), np.mean([f[gold][:,c].mean() for c in (2,)]) ))
        s=cv2.resize(cv2.cvtColor(f,6),(320,180)).astype(int); D.append(0 if pv is None else np.abs(s-pv).mean()); pv=s
    M=np.array(M,float); D=np.array(D); med=np.median(D[1:]); j=[i for i in range(2,n-1) if D[i]>4*max(med,.4) and D[i]>2.2*max(D[i-1],D[i+1])]
    fr=[i for i in range(1,n) if D[i]<.02]
    a=np.abs(cv2.resize(F[0],(320,180)).astype(int)-cv2.resize(F[-1],(320,180))).mean()
    print(f'\n{os.path.basename(p)} {w}x{h} {n} im.\n marge mini G/H/D/B: {M[:,:4].min(0).astype(int)} (image {M[:,:4].min(1).argmin()})\n morceaux separes max: {int(M[:,5].max())} sur {(M[:,5]>1).sum()} images, ex {np.nonzero(M[:,5]>1)[0][:8]}\n surface max/min: {M[:,4].max()/M[:,4].min():.2f}\n teinte or derive: {M[:24,8].mean():.0f}->{M[-24:,8].mean():.0f}\n sauts: {j}  figees: {len(fr)}\n ecart 1re/derniere: {a:.2f}')
    return F
if __name__=='__main__':
    for p in sys.argv[1:]: run(p)
