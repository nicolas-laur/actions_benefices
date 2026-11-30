import numpy as np, scipy.io.wavfile as w, sys
sr=48000
def bip(f,d,amp):
    t=np.arange(int(sr*d))/sr
    s=np.sign(np.sin(2*np.pi*f*t))*0.35+np.sin(2*np.pi*f*t)*0.65   # buzzer: sinus + un peu de carré
    env=np.minimum(1,np.minimum(t/0.004,(d-t)/0.006))
    return s*env*amp
def poser(buf,s,t0):
    i=int(t0*sr); buf[i:i+len(s)]+=s[:len(buf)-i]
def sequence(duree=4.0):
    b=np.zeros(int(sr*duree))
    # machine 1 (friteuse, 1500 Hz) : bip bip bip
    for k in range(3): poser(b,bip(1500,0.12,0.5),0.30+k*0.21)
    # machine 2 (1000 Hz), décalée, répond
    for k in range(2): poser(b,bip(1000,0.15,0.30),1.10+k*0.25)
    # machine 1 recommence
    for k in range(3): poser(b,bip(1500,0.12,0.45),2.10+k*0.21)
    # machine 3 lointaine (700 Hz)
    poser(b,bip(700,0.12,0.18),1.80); poser(b,bip(900,0.10,0.15),3.20)
    # petite salle : quelques échos
    out=b.copy()
    for dt,g in [(0.023,0.35),(0.047,0.22),(0.081,0.12),(0.13,0.06)]:
        i=int(dt*sr); out[i:]+=b[:-i]*g
    return out/np.abs(out).max()*0.7
if __name__=='__main__':
    w.write(sys.argv[1],sr,(sequence()*32767).astype(np.int16))
