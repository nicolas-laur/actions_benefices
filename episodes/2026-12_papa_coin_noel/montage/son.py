"""Bande son : voix placées selon plan.py, petit « oh » du plan 3, « Douce nuit » (1818, domaine public) en boîte à musique."""
import numpy as np,subprocess,sys; sys.path.insert(0,'montage'); from plan import *
from scipy.io import wavfile; from scipy.signal import butter,sosfilt
SR=48000;N=int((DUR+.5)*SR);tl=np.arange(N)/SR
def lire(p,f='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def add(b,x,t,g=1):
    i=int(t*SR);j=min(N,i+len(x));b[i:j]+=x[:j-i]*g
def rms(x): y=x[abs(x)>.02]; return np.sqrt((y**2).mean())
src={k:lire(f'audio/src_{k}.mp3') for k in(1,2,3)}; src={k:v*(.125/rms(v)) for k,v in src.items()}
v=np.zeros(N)
for k,a,b,t,_ in VOIX:
    x=src[k][int(a*SR):int(b*SR)].copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);add(v,x,t)
fx=np.zeros(N);p=lire('plans/p03.mp4');t=np.arange(len(p))/SR
p*=np.interp(t,[0,.9,1.1,5.1,5.25,5.75,5.95,7.6,8],[0,0,.55,.55,1.5,1.5,.4,.4,0]);add(fx,p,9.6)
# musique
B=60/63;m=lambda k:440*2**((k-69)/12)
def boite(k,d,g):
    n=int(3.2*SR);t=np.arange(n)/SR;f=m(k)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*1.5)+.28*np.sin(2*np.pi*2*f*t)*np.exp(-t*2.6)+.10*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*9))*np.minimum(1,t/.003)*g
def nappe(k,d,g):
    n=int((d+1.2)*SR);t=np.arange(n)/SR;f=m(k);e=np.clip(t/.9,0,1)*np.clip((d+1.2-t)/1.2,0,1)
    return sum(np.sin(2*np.pi*f*(1+q)*t+z) for q,z in((-.0012,0),(0,1),(.0012,2)))*e*g/3
G,A,H,C,D,E_,F=67,69,71,72,74,64,65
MEL=[[(G,1.5),(A,.5),(G,1)],[(E_,3)],[(G,1.5),(A,.5),(G,1)],[(E_,3)],[(D,2),(D,1)],[(H,3)],[(C,2),(C,1)],[(G,3)],[(A,2),(A,1)],[(C,1.5),(H,.5),(A,1)],[(G,1.5),(A,.5),(G,1)],[(E_,3)],[(A,2),(A,1)],[(C,1.5),(H,.5),(A,1)],[(G,1.5),(A,.5),(G,1)],[(E_,3)],[(D,2),(D,1)],[(77,1.5),(D,.5),(H,1)],[(C,3)],[(76,3)],[(C,1),(G,1),(E_,1)],[(G,1.5),(F,.5),(62,1)],[(60,3)],[(60,3)]]
c,g,f=[48,55,64],[43,55,62],[41,57,60]
ACC=[c]*4+[g]*2+[c]*2+[f]*2+[c]*2+[f]*2+[c]*2+[g]*2+[c]*3+[g]+[c]*2
bo,na=np.zeros(N),np.zeros(N);t0=.6
for i in range(28):                                        # 24 mesures puis une reprise calme jusqu'à la fin
    j=i if i<24 else i-24+4*0
    tb=t0+i*3*B
    if tb>DUR-2.5:break
    x=tb
    for k,d in MEL[j]:add(bo,boite(k+12,d,.16),x);x+=d*B
    for q,k in enumerate(ACC[j]):add(na,nappe(k,3*B,.11 if q else .16),tb);add(bo,boite(k+12,1,.045),tb+q*B)
def verb(x,T):
    y=x.copy()
    for d,q in T:n=int(d*SR);y[n:]+=q*x[:-n]
    return y
fin=np.interp(tl,[0,.5,DUR-2,DUR],[0,1,1,0])
env=lp(np.clip(np.convolve(abs(v[::480]),np.ones(30)/30,'same')*14,0,1),20) if 0 else np.interp(tl,tl[::480],np.clip(np.convolve(abs(v[::480]),np.ones(60)/60,'same')*14,0,1))
duck=1-.5*env
L=(lp(verb(bo,((.043,.3),(.097,.24),(.181,.18),(.311,.12))),5200)+lp(na,1500))*fin*duck
R=(lp(verb(bo,((.051,.3),(.109,.23),(.199,.17),(.337,.11))),5200)+lp(na,1500))*fin*duck
k=.032/np.sqrt((L**2).mean());out=np.stack([v+fx+L*k,v+fx+R*k],1)
wavfile.write('/tmp/m/mix_brut.wav',SR,out.astype(np.float32))
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/m/mix_brut.wav','-af','loudnorm=I=-14.5:TP=-1.5:LRA=11','-ar','48000','montage/mix.wav'],check=True)
print('voix rms',rms(v).round(3),'musique',.032)
