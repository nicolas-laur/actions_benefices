"""Voix, « ding » de la pièce (son du clip Flow), « Ce n'est qu'un au revoir » (air traditionnel, domaine public) en boîte à musique."""
import numpy as np,subprocess,sys; sys.path.insert(0,'montage'); from plan import *
from scipy.io import wavfile; from scipy.signal import butter,sosfilt
SR=48000;N=int(DUR*SR);tl=np.arange(N)/SR
def lire(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def add(b,x,t,g=1):
    i=int(t*SR);j=min(N,i+len(x));b[i:j]+=x[:j-i]*g
src=lire('voice_full.wav');y=src[abs(src)>.02];src*=.125/np.sqrt((y**2).mean());v=np.zeros(N)
for a,b,t,_ in VOIX:
    x=src[int(a*SR):int(b*SR)].copy();n=int(.02*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);add(v,x,t)
fx=np.zeros(N);p=lire('plans/p01.mp4')[int(1.2*SR):int(2.3*SR)];p*=np.interp(np.arange(len(p))/SR,[0,.02,.7,1.1],[0,1,.8,0]);p*=.22/abs(p).max()
_,_,_,_,s0,vit=PLANS[0];add(fx,p,(1.2-s0)/vit)
B=.62;t0=.35;m=lambda k:440*2**((k-69)/12)
def boite(k,g):
    n=int(3.6*SR);t=np.arange(n)/SR;f=m(k)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*1.4)+.28*np.sin(2*np.pi*2*f*t)*np.exp(-t*2.6)+.10*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*9))*np.minimum(1,t/.003)*g
def nappe(k,d,g):
    n=int((d+1.2)*SR);t=np.arange(n)/SR;f=m(k);e=np.clip(t/.7,0,1)*np.clip((d+1.2-t)/1.2,0,1)
    return sum(np.sin(2*np.pi*f*(1+q)*t+z) for q,z in((-.0012,0),(0,1),(.0012,2)))*e*g/3
# dernière phrase de l'air, en do : la | sol mi mi do | ré do ré mi | do la la sol | do
MEL=[(69,1),(67,1.5),(64,.5),(64,1),(60,1),(62,1.5),(60,.5),(62,1),(64,1),(60,1.5),(57,.5),(57,1),(55,1),(60,4)]
ACC=[(1,4,(48,55,64)),(5,4,(43,55,59)),(9,2,(41,57,60)),(11,2,(43,55,59)),(13,5.5,(48,55,64))]
bo,na=np.zeros(N),np.zeros(N);x=t0
for k,d in MEL: add(bo,boite(k+12,.17),x);x+=d*B
for i,k in enumerate((72,76,79,84)): add(bo,boite(k+12,.08),t0+(14.5+i*.5)*B)
for b,d,A in ACC:
    for q,k in enumerate(A): add(na,nappe(k,d*B,.16 if not q else .11),t0+b*B)
def verb(x,T):
    y=x.copy()
    for d,q in T:n=int(d*SR);y[n:]+=q*x[:-n]
    return y
fin=np.interp(tl,[0,.15,DUR-1.3,DUR],[0,1,1,0]);env=np.interp(tl,tl[::480],np.clip(np.convolve(abs(v[::480]),np.ones(60)/60,'same')*14,0,1));du=1-.45*env
L=(lp(verb(bo,((.043,.3),(.097,.24),(.181,.18),(.311,.12))),5200)+lp(na,1500))*fin*du;R=(lp(verb(bo,((.051,.3),(.109,.23),(.199,.17),(.337,.11))),5200)+lp(na,1500))*fin*du
k=.034/np.sqrt((L**2).mean());wavfile.write('/tmp/r/mix_brut.wav',SR,np.stack([v+fx+L*k,v+fx+R*k],1).astype(np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/r/mix_brut.wav','-af','loudnorm=I=-14.5:TP=-1.5:LRA=11','-ar','48000','montage/mix.wav'],check=True)
