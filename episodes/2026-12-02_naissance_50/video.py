"""Vidéo « Et si tes parents avaient placé 50 € par mois depuis ta naissance ? » (02/12/2026), cartoon 1930 en Technicolor, fil rouge : le bocal.
Calage de la voix (segments transcrits dans voix/segments.json), trois silences de réaction ajoutés au montage, sous-titres, plan des clips
de Mister Coin, découpage en scènes. Le rendu est dans video_col.py. Voix d'origine : voice_full.wav (48 kHz mono) ; voix montée : voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voice_full.wav'; VOICE = f'{D}/voice_montage.wav'
# silences de réaction (temps de la voix d'origine, durée) : sueur après « Il fallait tenir », joie après « si tu retires tout », pouce après « un sacré départ »
INS = [(25.30, 1.3), (42.95, 2.0), (59.37, 1.5)]
def sh(t): return t+sum(d for (a, d) in INS if t >= a)                     # temps voix d'origine -> temps vidéo
def _montage():
    if os.path.exists(VOICE) and os.path.getmtime(VOICE) > os.path.getmtime(SRC): return
    with wave.open(SRC) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    parts, a = [], 0
    for (t, d) in INS: i = int(t*sr); parts += [x[a:i], np.zeros(int(d*sr), np.int16)]; a = i
    parts.append(x[a:]); y = np.concatenate(parts)
    with wave.open(VOICE, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
_montage()
with wave.open(VOICE) as w: DUR_VOIX = w.getnframes()/w.getframerate()
DUR = round(min(80.0, DUR_VOIX+1.2), 2)
E = f'{NB}€'
def _split(a, b, parts):
    """découpe un segment de voix [a, b] en morceaux de sous-titre, au prorata du nombre de lettres"""
    n = [len(p.replace('[', '').replace(']', '')) for p in parts]; tot = sum(n); out = []; x = a
    for p, k in zip(parts, n): y = x+(b-a)*k/tot; out.append((x, y-.05, p)); x = y
    return out
# sous-titres (voix d'origine) ; la question d'accroche est écrite en grand sur la plaque : pas de sous-titre doublé
_C = ([(3.71, 6.14, f"[Enregistre] cette vidéo, et envoie-la à tes parents.")]
      + _split(6.67, 13.45, ["On a fait le calcul avec les vrais cours", f"de l'indice mondial [MSCI World],", f"dividendes réinvestis, dans un [PEA], frais déduits."])
      + [(13.59, 15.90, f"Disons que tu es né en [janvier 2001]."),
         (16.36, 18.92, f"À [8 ans], en 2009, c'est la douche froide{NB}:"),
         (19.20, 23.00, f"4{NB}900{E} versés, il n'en reste que [3{NB}281{E}]."),
         (23.42, 25.11, "Il fallait [tenir]."),
         (25.56, 27.27, f"À [10 ans], le bocal est remonté{NB}:"),
         (27.49, 29.13, f"[6{NB}865{E}]."),
         (29.54, 30.27, f"À [18 ans]{NB}:"),
         (30.52, 32.46, f"[20{NB}459{E}]."),
         (32.84, 34.16, f"Et aujourd'hui, à [25 ans]{NB}?"),
         (34.68, 36.52, f"15{NB}550{E} versés."),
         (36.83, 39.47, f"[67{NB}960{E}] dans le bocal."),
         (39.76, 42.74, f"[58{NB}212{E}] nets, si tu retires tout."),
         (43.15, 43.76, f"Le plus fou{NB}:")]
      + _split(44.02, 50.73, [f"depuis début [2024], le bocal a pris", f"[25{NB}739{E}],", f"pour seulement 1{NB}750{E} versés."])
      + [(51.09, 52.33, "Les gains font [des gains]."),
         (52.72, 53.30, f"Et en rente{NB}?"),
         (53.64, 56.28, f"Les dividendes donneraient près de [75{E}] par mois."),
         (56.63, 57.80, "Pas de quoi arrêter de travailler,"),
         (57.85, 59.20, "mais un [sacré départ]."),
         (59.53, 60.41, f"Tes parents ne l'ont pas fait{NB}?"),
         (60.78, 61.61, "Ce n'est pas trop tard."),
         (62.00, 63.79, "Le temps compte plus que [le montant]."),
         (64.10, 64.74, "[Commence tôt],"),
         (64.99, 66.35, "pour toi ou pour un enfant."),
         (66.76, 68.30, f"Et toi, tu es né en [quelle année]{NB}?")])
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(enfant=16.15, appart=sh(29.40), soir=sh(43.00), robinet=sh(52.50), fin=sh(59.45))
JUMPS = {}
FEET = 1650
P = 'classique_parle_'
QU, EX, IQ, EN, CO, CD = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence', P+'compte_doigts'
DC, DP = 'classique_danse_parle_compte', 'classique_danse_parle_prudent'
PLAN = [(0.0, [QU], 'voix'), (6.5, [EX], 'voix'),
        (T['enfant'], [IQ], 'voix'), (sh(25.45), [DC], 'voix'),
        (T['appart'], [EN], 'voix'),
        (T['soir'], [EX], 'voix'),                                   # debout (compte_doigts est assis : il flottait au-dessus de la table)
        (T['robinet'], [CO], 'voix'),
        (T['fin'], [DP], 'voix')]
class ParScene:
    """une banque VeoCoin par scène : le clip change net au changement de décor (pendant le saut), au lieu d'attendre un silence"""
    def __init__(self, bornes, **kw):
        self.parts = []; base = None
        for a, b in zip(bornes, bornes[1:]+[DUR+1]):
            pl = [p for p in PLAN if a-.01 <= p[0] < b-.01]; m = VeoCoin(pl, **kw)
            if base is None: base = m
            else: m._frames, m._feat = base._frames, base._feat
            self.parts.append((a, b, m))
        import pickle, hashlib
        key = hashlib.md5(repr((PLAN, DUR, os.path.getmtime(VOICE))).encode()).hexdigest()[:10]; cp = f'{D}/tmp/mc_seq_{key}.pkl'
        if os.path.exists(cp):
            for (a, b, m), (sq, hp) in zip(self.parts, pickle.load(open(cp, 'rb'))): m.seq, m.hops = sq, hp
        else:
            for (a, b, m) in self.parts: m._global_sequence()
            os.makedirs(f'{D}/tmp', exist_ok=True); pickle.dump([(m.seq, m.hops) for (a, b, m) in self.parts], open(cp, 'wb'))
            base._frames.cache_clear(); import gc; gc.collect()
        self.hops = [h for (a, b, m) in self.parts for h in m.hops if a*24 <= h < b*24]
    def at(self, t): return next(m for (a, b, m) in self.parts[::-1] if t >= a-1e-6)
    def layer(self, t, X=None, Y=None): return self.at(t).layer(t, X, Y)
    def hop_dy(self, t): return self.at(t).hop_dy(t)
    def feet_x(self, al, Y=None): return self.parts[0][2].feet_x(al, Y)
    def clip(self, t):
        m = self.at(t); s0, seq = m._global_sequence(); i = min(len(seq)-1, max(0, int(t*24)-s0)); return seq[i][0]
    def _global_sequence(self): return True
BORNES = [0.0, T['enfant'], T['appart'], T['soir'], T['robinet'], T['fin']]
MC = ParScene(BORNES, voix=VOICE, duree=DUR, x=540, pieds=FEET, largeur_piece=170, lisse=True, variete=1.5, silence_min=7, coupe_silence=True)
# réactions muettes dans les silences ajoutés : (début, clip ou pose fixe, image de départ, image de fin) ; fins dans RX_FIN
RX = [(25.30, 'pose:sueur', 0, 0), (sh(42.95)-2.0, 'classique_joie', 88, 184), (sh(59.37)-1.5, 'classique_pouce', 88, 158)]
RX_FIN = [25.30+1.3, sh(42.95), sh(59.37)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
