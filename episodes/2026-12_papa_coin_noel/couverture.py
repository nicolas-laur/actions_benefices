"""Couverture : la maison dans la forêt enneigée (dernière partie du clip p13, agrandie) et le titre 3D « Une histoire de Noël » (montage/titre3d.py couv)."""
import cv2,numpy as np,onnxruntime as ort
W,H=1080,1920
c=cv2.VideoCapture('plans/p13.mp4'); c.set(1,150); _,x=c.read()
S=ort.InferenceSession('../../lib/sr/realesr_animevideov3.onnx'); g=lambda f:(S.run(None,{'input':(f[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1])
y=np.clip(cv2.resize(g(x),(W,H),interpolation=cv2.INTER_AREA),0,1)
yy=np.arange(H)[:,None,None]; y=y*(1-np.interp(yy,[0,250,620,900],[.25,.38,.30,0]))
t=cv2.imread('montage/couverture_titre.png',-1).astype(np.float32)/255; a=np.zeros((H,W,1),np.float32); C=np.zeros((H,W,3),np.float32); o=150
a[o:o+t.shape[0]]=t[...,3:]; C[o:o+t.shape[0]]=t[...,:3]*t[...,3:]
om=cv2.GaussianBlur(np.roll(a,14,0),(0,0),14)[...,None]*.6; y=y*(1-om)
ha=cv2.GaussianBlur(a,(0,0),34)[...,None]; y=y+ha*np.float32([.10,.30,.55])*.55
y=y*(1-a)+np.clip(C*1.13,0,1); cv2.imwrite('couverture.png',(np.clip(y,0,1)*255+.5).astype(np.uint8)); cv2.imwrite('/tmp/v/cv.jpg',cv2.resize((np.clip(y,0,1)*255).astype(np.uint8),(720,1280),interpolation=cv2.INTER_AREA))
