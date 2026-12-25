"""Réparations des clips Flow : p02 (lunettes rondes de Papa Coin), p07 (flamme au-dessus de la lampe). Sorties en 1080x1920."""
import cv2,numpy as np,subprocess,sys
def lire(p):
    c=cv2.VideoCapture(p);F=[]
    while 1:
        o,x=c.read()
        if not o:return F
        F.append(x)
def ecrire(F,p,d=''):
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{F[0].shape[1]}x{F[0].shape[0]}','-r','24','-i','-','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.5','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for f in F:e.stdin.write(f.tobytes())
    e.stdin.close();e.wait()
def masque(x0,y0,x1,y1,f=7):
    m=np.zeros((1280,720),np.float32);cv2.rectangle(m,(x0,y0),(x1,y1),1,-1);return cv2.GaussianBlur(m,(0,0),f)[...,None]
G=lambda a:cv2.cvtColor(a,6).astype(np.float32)
if __name__=='__main__':
    F=lire('p02.mp4');N=len(F);k0=int(5.45*24);S=F[k0:];seq=S+S[::-1];M=masque(72,468,316,612);out=[]
    R=slice(640,860),slice(60,330)
    for i,f in enumerate(F):
        if i<k0:
            s=seq[(k0-i)%len(seq)]                      # rejoué à l'envers : raccord exact en k0
            (dx,dy),_=cv2.phaseCorrelate(G(s)[R],G(f)[R])
            s=cv2.warpAffine(s,np.float32([[1,0,dx],[0,1,dy]]),(720,1280),borderMode=cv2.BORDER_REPLICATE)
            f=(f*(1-M)+s*M).astype(np.uint8)
        out.append(f)
    ecrire(out[int(1.3*24):],'../montage/p02_ok.mp4')
    F=lire('p07.mp4')[int(3.35*24):];m=np.zeros((1280,720),np.uint8);cv2.rectangle(m,(30,190),(110,306),255,-1);out=[]
    fix=cv2.inpaint(F[len(F)//2],m,9,cv2.INPAINT_TELEA);A=masque(34,196,106,300,5)
    for f in F: out.append((f*(1-A)+fix*A).astype(np.uint8))
    ecrire(out,'../montage/p07_ok.mp4')
