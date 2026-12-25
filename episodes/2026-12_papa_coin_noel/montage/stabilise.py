"""Ôte le tremblement vertical ajouté par l'agrandissement 1080p de Flow (p01) : écart entre la position mesurée et sa trajectoire lissée."""
import cv2,numpy as np,json
from scipy.signal import savgol_filter
K=json.load(open('/tmp/hd/p01.json'))[0]; U=sorted({i for _,i in K}); I=[cv2.imread(f'/tmp/hd/p01_{i:03d}.png') for i in U]; g=[cv2.cvtColor(x,6).astype(np.float32) for x in I]
R=np.s_[900:1500,240:840]; win=cv2.createHanningWindow((600,600),cv2.CV_32F)
def traj(g):
    p=[(0,0)]
    for a,b in zip(g,g[1:]): d,_=cv2.phaseCorrelate(a[R],b[R],win); p.append((p[-1][0]+d[0],p[-1][1]+d[1]))
    return np.array(p)
p=traj(g); r=p-np.stack([savgol_filter(p[:,k],15,2) for k in(0,1)],1); print('tremblement avant',abs(r).max(0).round(2),r.std(0).round(2))
J=[cv2.warpAffine(x,np.float32([[1.004,0,-2.2-e[0]],[0,1.004,-3.9-e[1]]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for x,e in zip(I,r)]
q=traj([cv2.cvtColor(x,6).astype(np.float32) for x in J]); r2=q-np.stack([savgol_filter(q[:,k],15,2) for k in(0,1)],1); print('après',abs(r2).max(0).round(2),r2.std(0).round(2))
for i,x in zip(U,J): cv2.imwrite(f'/tmp/hd/p01_{i:03d}.png',x,[16,1])
