"""Haute définition et fluidité. 1) garde seulement les images réellement différentes (Flow anime souvent à 12 i/s), 2) les agrandit (Real-ESRGAN,
par tuiles : une zone immobile n'est pas recalculée), 3) image(p, s) fabrique l'image à n'importe quel instant s par interpolation RIFE.
Étape 2 : python3 montage/hd.py  (reprend où elle s'est arrêtée)"""
import os,sys,json,time,cv2,numpy as np
sys.path.insert(0,'montage'); from plan import *
CA='/tmp/hd'; W,H=1080,1920
def nom(p): return os.path.basename(p)[:-4]
def lire(p):
    c=cv2.VideoCapture(p);L=[]
    while 1:
        o,x=c.read()
        if not o:return L
        L.append(x)
def plages():
    R=[]
    for k,a,b,p,s0,v in PLANS:
        if not p: continue
        m=.2*v; R.append((p,[(max(0,s0-m),s0+2.3),(3.9,8)] if k=='p09' else [(max(0,s0-m),s0+(b-a)*v+m)]))
    return R
def cles(L,pl,pas=1):
    G=[cv2.GaussianBlur(cv2.resize(cv2.cvtColor(x,6),(270,480),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),.8) for x in L]
    e=lambda a,b:np.percentile(abs(a-b),99.7)
    d=np.array([e(a,b) for a,b in zip(G,G[1:])]); th=min(max(.22*np.percentile(d,75),1.2),6.); K=[]
    for a,b in pl:
        i0,i1=max(0,int(a*24)-1),min(len(L)-1,int(b*24)+2); u=[i0]
        for i in range(i0+1,i1+1):
            if e(G[i],G[u[-1]])>th: u.append(i)
        k=[]
        for i,j in zip(u,u[1:]+[None]):
            k.append((i,i))
            if j is None: k.append((i1,i)) if i1>i else None
            elif j-i>3: k.append((j-2,i))                          # pose tenue : on la garde, puis on glisse vers la suivante
        if pas>1: k=[q for z,q in enumerate(k) if z%pas==0 or z==len(k)-1]
        K.append(k)
    return K,th
def prepare():
    import onnxruntime as ort; so=ort.SessionOptions(); so.intra_op_num_threads=2; so.enable_mem_pattern=False
    S=ort.InferenceSession('../../lib/sr/realesr_animevideov3.onnx',so); os.makedirs(CA,exist_ok=True); T0=time.time()
    TW,TH,PD=240,256,16
    for p,pl in plages():
        n=nom(p); L=lire(p); f=f'{CA}/{n}.json'
        K,th=cles(L,pl,2 if n=='p10' else 1); json.dump(K,open(f,'w')); U=sorted({i for k in K for _,i in k}); prev=out=None; calc=tot=0
        for q,i in enumerate(U):
            o=f'{CA}/{n}_{i:03d}.png'; x=L[i]
            if x.shape[0]==H:
                if not os.path.exists(o): cv2.imwrite(o,x,[16,1])
                continue
            if os.path.exists(o): prev=None; continue
            h,w=x.shape[:2]; xb=cv2.GaussianBlur(x,(3,3),0).astype(np.int16); xp=cv2.copyMakeBorder(x,PD,PD,PD,PD,cv2.BORDER_REPLICATE)
            if prev is None: prev=np.full_like(xb,-999); out=np.zeros((H,W,3),np.uint8)
            for y0 in range(0,h,TH):
                for x0 in range(0,w,TW):
                    s=np.s_[y0:y0+TH,x0:x0+TW]; tot+=1
                    if np.percentile(abs(xb[s]-prev[s]).max(2),99.8)<7: continue
                    calc+=1; t=xp[y0:y0+TH+2*PD,x0:x0+TW+2*PD]; q4=4
                    if n in('p09','p10','p11','p12','p13'): t=cv2.resize(t,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); q4=3       # entrée en 540p : 1,7 fois plus rapide, rendu équivalent
                    y=S.run(None,{'input':(t[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[PD*q4:-PD*q4,PD*q4:-PD*q4]
                    out[y0*3//2:(y0+TH)*3//2,x0*3//2:(x0+TW)*3//2]=(np.clip(cv2.resize(y,(TW*3//2,TH*3//2),interpolation=cv2.INTER_AREA),0,1)[...,::-1]*255+.5).astype(np.uint8); prev[s]=xb[s]
            cv2.imwrite(o+'.t.png',cv2.addWeighted(out,.85,cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4),.15,0),[16,1]); os.replace(o+'.t.png',o)
        print(f'{n}: {len(U)} images utiles, seuil {th:.1f}, tuiles {calc}/{tot}, {time.time()-T0:.0f} s',flush=True)
# ---------- étape 3 ----------
_K={};_I={};_P={}
def _im(n,i):
    k=(n,i)
    if k not in _I:
        if len(_I)>8: [_I.pop(q) for q in list(_I)[:4]]
        _I[k]=cv2.imread(f'{CA}/{n}_{i:03d}.png')
    return _I[k]
def _prep(n,i):
    import rife
    k=(n,i)
    if k not in _P:
        if len(_P)>8: [_P.pop(q) for q in list(_P)[:4]]
        _P[k]=rife.prep(_im(n,i))
    return _P[k]
_M={}
def image(p,s):
    n=nom(p); key=(n,round(s,4))
    if key in _M: return _M[key]
    if n not in _K: _K[n]=json.load(open(f'{CA}/{n}.json'))
    x=s*24; seg=min(_K[n],key=lambda k:0 if k[0][0]<=x<=k[-1][0] else min(abs(x-k[0][0]),abs(x-k[-1][0])))
    if x<=seg[0][0]: r=_im(n,seg[0][1])
    elif x>=seg[-1][0]: r=_im(n,seg[-1][1])
    else:
        j=max(q for q in range(len(seg)) if seg[q][0]<=x); (ta,a),(tb,b)=seg[j],seg[j+1]; t=(x-ta)/(tb-ta)
        if a==b or t<.02: r=_im(n,a)
        elif t>.98: r=_im(n,b)
        else:
            import rife; r=rife.entre(_im(n,a),_im(n,b),_prep(n,a),_prep(n,b),t,(n,a,b))
    if len(_M)>4: _M.clear()
    _M[key]=r; return r
if __name__=='__main__': prepare()
