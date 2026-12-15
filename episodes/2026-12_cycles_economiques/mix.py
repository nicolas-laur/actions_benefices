"""Bande son des cycles économiques : voix montée (silence de réaction de 2 s après « 10 mois en moyenne »), musique douce
(Rhodes et cloches, sans batterie), ambiance de mer en souffle, bruitages discrets de fusain, de gomme, de livre et de plaques. → mix.wav"""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__))
SR, DUR = 48000, 62.5; SIL0, SIL = 40.8, 2.0
INS = [(2.45, 1.6), (6.2, 0.9), (SIL0, SIL)]               # v2 : pauses de l'intro (livre plus lent) + silence de réaction
N = int((DUR+1.0)*SR); rng = np.random.default_rng(7)
def tt(n): return np.arange(n)/SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def mtof(m): return 440*2**((m-69)/12)
def add(b, x, t0, g=1.0):
    i = int(round(t0*SR))
    if i < 0: x = x[-i:]; i = 0
    if i >= len(b): return
    j = min(len(b), i+len(x)); b[i:j] += g*x[:j-i]
def vt(tv): return tv+sum(d for s0, d in INS if tv >= s0)
# ---------- voix ----------
sr_v, vo = wavfile.read(f'{D}/voix/voice_full.wav'); assert sr_v == SR
vo = vo.astype(np.float32)/32768; vo = vo.mean(1) if vo.ndim > 1 else vo
v = np.zeros(N); cuts = [0.0]+[s0 for s0, _ in INS]+[len(vo)/SR]
for a_, b_ in zip(cuts[:-1], cuts[1:]):                      # chaque morceau de voix posé à son temps de montage
    seg = vo[int(a_*SR):int(b_*SR)]; i0 = int(round(vt(a_)*SR)); v[i0:i0+len(seg)] = seg[:N-i0]
v *= .9/abs(v).max()
# ---------- musique : Rhodes doux, 80 bpm, accords ouverts ----------
BPM = 80; BEAT = 60/BPM; BAR = 4*BEAT
def rhodes(m, d, vv=.1):
    n = int(d*SR); t = tt(n); f = mtof(m); trem = 1+.1*np.sin(2*np.pi*4*t)
    x = np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*f*t)*np.exp(-t*3))+.22*np.sin(2*np.pi*2*f*t)*np.exp(-t*2)
    return lp(x*np.exp(-t*.8)*np.minimum(1, t/.01)*np.clip((d-t)/.3, 0, 1)*trem, 2000)*vv
def bell(m, vv=.04):
    n = int(1.8*SR); t = tt(n); f = mtof(m)
    return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4))*np.exp(-t*2.4)*np.minimum(1, t/.004)*vv
def bassn(m, d):
    n = int(d*SR); t = tt(n); return lp(np.sin(2*np.pi*mtof(m)*t)*np.minimum(1, t/.03)*np.clip((d-t)/.1, 0, 1), 260)*.26
PROG = [(45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 67])]      # Lam7 Fa Do Sol : calme, un peu marin
MEL = [[76, 72, 69], [77, 72, 69], [79, 76, 72], [74, 71, 67]]
keys, bass, bells = np.zeros(N), np.zeros(N), np.zeros(N)
for b in range(int(DUR/BAR)+1):
    t0 = b*BAR; root, ch = PROG[b % 4]
    for j, m in enumerate(ch): add(keys, rhodes(m, BAR+.5), t0+j*.02)
    add(bass, bassn(root, BEAT*2.5), t0); add(bass, bassn(root+7, BEAT*1.2), t0+2.5*BEAT)
    if b % 2: [add(bells, bell(m), t0+BEAT+j*BEAT*.8) for j, m in enumerate(MEL[b % 4])]
tl = tt(N)
# la musique se voile pendant la récession et le silence (on garde la musique, on l'assombrit)
dark = np.clip(np.minimum((tl-vt(34.0))/1.0, (vt(42.6)+.4-tl)/1.0), 0, 1)
keys = keys*(1-dark)+lp(keys, 650)*dark*1.1
def verb(x, taps):
    y = x.copy()
    for d, g in taps: kk = int(d*SR); y[kk:] += g*x[:-kk]
    return y
KL = verb(keys+bells, ((.043, .3), (.089, .24), (.137, .18), (.211, .12), (.307, .07)))
KR = verb(keys+bells, ((.051, .28), (.097, .22), (.151, .16), (.233, .1), (.331, .06)))
fade = np.interp(tl, [0, .6, DUR-1.2, DUR, DUR+1], [0, 1, 1, 0, 0])
musL, musR = (KL+bass)*fade, (KR+bass)*fade
# ---------- ambiance : souffle de mer (ressac lent), à partir de la mer dessinée ----------
sea = lp(rng.standard_normal(N), 900)*(.55+.45*np.sin(2*np.pi*tl/6.5)**2)+lp(rng.standard_normal(N), 300)*.5
amb = sea*np.interp(tl, [0, 2.4, 3.4, 42.6, 44.0, DUR-1, DUR], [0, 0, 1, 1, .7, .7, 0])
room = lp(rng.standard_normal(N), 500)*.25*np.interp(tl, [0, 2.6, 3.4], [1, 1, 0])          # le bureau, au début
# ---------- bruitages ----------
fx = np.zeros(N)
def scratch(d, g=1.0):        # fusain sur le kraft : grain doux, sans sifflement
    n = int(d*SR); t = tt(n); x = bp(rng.standard_normal(n), 900, 3800)*(.6+.4*np.abs(np.sin(2*np.pi*7*t+rng.uniform(0, 6))))
    return x*np.minimum(1, t/.03)*np.clip((d-t)/.05, 0, 1)*.035*g
def rub(d):                   # gomme : frottement sourd
    n = int(d*SR); t = tt(n); return lp(rng.standard_normal(n), 700)*(.6+.4*np.sin(2*np.pi*9*t)**2)*np.sin(np.pi*t/d)*.08
def whoosh(d, g=1.0):
    n = int(d*SR); u = tt(n)/d; return lp(rng.standard_normal(n), 1300)*np.sin(np.pi*u)**2*.05*g
def thud():
    n = int(.4*SR); t = tt(n); return lp(np.sin(2*np.pi*np.cumsum(90+60*np.exp(-t*40))/SR)*np.exp(-t*14)+bp(rng.standard_normal(n), 200, 900)*np.exp(-t*40)*.3, 1200)*.12
def page():                   # couverture qui s'ouvre : cuir et papier
    n = int(1.2*SR); t = tt(n); return (lp(rng.standard_normal(n), 2500)*np.sin(np.pi*t/1.2)**3*.05+lp(np.sin(2*np.pi*70*t), 200)*np.exp(-np.clip(t-1.0, 0, None)*30)*(t > 1.0)*.1)
def glass():                  # plaque de verre : petit carillon rond
    n = int(1.2*SR); t = tt(n); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*dd) for f, a, dd in ((1318.5, 1, 5), (1975.5, .5, 7), (2637, .2, 10)))*.03
def splash():                 # embruns : souffle aéré, sans aigu
    n = int(1.4*SR); t = tt(n); return lp(hp(rng.standard_normal(n), 300), 2200)*np.exp(-t*2.2)*np.minimum(1, t/.05)*.07
add(fx, page(), 1.1); add(fx, whoosh(1.8, 1.2), 2.5); add(fx, rub(.6), 4.3)
add(fx, scratch(1.7, 1.2), 4.45)                                   # la mer des cycles se dessine
add(fx, whoosh(1.0, .8), 6.6); add(fx, thud(), 7.85)               # la vague se détache, Mister Coin se pose
import video as V                                                   # annotations : un trait de fusain par mot écrit
V.phase_notes()
for nt in V.NOTES: add(fx, scratch(min(1.2, nt.dur), .8), nt.t0)
add(fx, splash(), vt(28.8)); add(fx, splash(), vt(30.6))
add(fx, glass(), vt(39.2)); add(fx, whoosh(1.0), 43.4); add(fx, thud(), 44.4)
add(fx, scratch(.8, .9), 45.0); add(fx, glass(), 45.3); add(fx, glass(), vt(53.3)); add(fx, glass(), vt(55.4))
# ---------- mixage ----------
def rms(x): return np.sqrt(np.mean(x[np.abs(x) > 1e-4]**2))
env = np.abs(v); kk = int(.05*SR); env = np.convolve(env, np.ones(kk)/kk, 'same'); env = np.clip(env/(np.percentile(env, 95)+1e-6), 0, 1)
sm = np.zeros_like(env); a_, r_ = 1-np.exp(-1/(.03*SR)), 1-np.exp(-1/(.35*SR)); acc = 0.0
for i in range(0, N, 64):
    e = env[i]; acc += (a_ if e > acc else r_)*64*(e-acc); acc = min(max(acc, 0), 1); sm[i:i+64] = acc
mg = 1-.45*sm
mscale = .22*rms(v)/rms((musL+musR)/2); fscale = .45*rms(v)/rms(fx); ascale = .10*rms(v)/rms(amb+room)
L = v+musL*mg*mscale; R_ = v+musR*mg*mscale                  # v2 : bruitages et ressac retirés (« pénibles à écouter »)
st = np.stack([L, R_], 1)[:int(DUR*SR)]; st = np.tanh(st*1.05)/np.tanh(1.05); st *= .9/abs(st).max()
wavfile.write(f'{D}/mix.wav', SR, (st*32767).astype(np.int16)); print('ok', round(mscale, 3), round(fscale, 3), round(ascale, 3))
