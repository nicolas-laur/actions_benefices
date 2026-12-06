"""Vidéo « Comment mes parents investissaient, et comment je peux le faire aujourd'hui » (06/12/2026), décors réalistes en Technicolor,
fil rouge : la porte entre deux époques. Calage de la voix (segments transcrits, voix d'origine 68,44 s), silences de réaction ajoutés
au montage, sous-titres, plan des clips de Mister Coin, découpage en scènes. Le rendu est dans video_col.py.
Voix d'origine : voix/voice_full.wav (48 kHz mono) ; voix montée : voix/voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voix/voice_full.wav'; VOICE = f'{D}/voix/voice_montage.wav'
# silences ajoutés (temps de la voix d'origine, durée) : pouce après « un bon choix », haussement après « deux mille un »,
# passage de la porte avant « Aujourd'hui », inquiétude après « deux virgule neuf »
INS = [(13.50, 1.5), (29.10, 1.1), (29.25, 1.0), (59.70, 1.0)]
def sh(t): return t+sum(d for (a, d) in INS if t >= a)                     # temps voix d'origine -> temps vidéo
def _montage():
    if os.path.exists(VOICE) and os.path.getmtime(VOICE) > os.path.getmtime(SRC) and os.path.getmtime(VOICE) > os.path.getmtime(__file__): return
    with wave.open(SRC) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    parts, a = [], 0
    for (t, d) in INS: i = int(t*sr); parts += [x[a:i], np.zeros(int(d*sr), np.int16)]; a = i
    parts.append(x[a:]); y = np.concatenate(parts)
    with wave.open(VOICE, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
_montage()
with wave.open(VOICE) as w: DUR_VOIX = w.getnframes()/w.getframerate()
DUR = round(min(80.0, DUR_VOIX+1.2), 2)
E = f'{NB}€'; P_ = f'{NB}%'
# sous-titres mot à mot (voix d'origine), mot clé entre crochets
_C = [(0.13, 2.87, f"Tes parents investissaient comment, dans les [années 90]{NB}?"),
      (3.23, 5.49, "[Envoie-leur] cette vidéo, ils vont se reconnaître."),
      (6.02, 7.72, "À l'époque, on épargnait [à la banque]."),
      (8.06, 9.88, "Le conseiller proposait le [Livret A],"),
      (10.14, 12.52, f"à [4,5{P_}], bien au-dessus de l'inflation{NB}:"),
      (12.75, 13.30, "un [bon choix]."),
      (13.88, 15.49, f"Pour la bourse, tout passait [par lui]{NB}:"),
      (15.69, 17.01, "[rendez-vous] ou coup de fil."),
      (17.48, 19.60, "Les cours, on les lisait dans le [journal du lendemain],"),
      (19.78, 21.61, "ou sur [Minitel], payé à la minute."),
      (21.80, 24.11, f"Chaque ordre coûtait [plus de 1{P_}],"),
      (24.27, 26.49, f"au moins [20{E}], plus un impôt de bourse."),
      (26.93, 29.04, "Et les [ETF] n'arrivent à Paris qu'en [2001]."),
      (29.37, 29.96, "[Aujourd'hui],"),
      (30.05, 31.53, "tout tient dans [ton téléphone]."),
      (31.71, 33.21, "Tu ouvres un [PEA en ligne],"),
      (33.25, 34.33, "tu [compares] les offres,"),
      (34.36, 36.24, "les cours sont [en direct et gratuits]."),
      (36.62, 38.39, f"Un ordre de [1{NB}000{E}] coûte en moyenne"),
      (38.45, 40.15, f"[1,50{E}] chez un néo-courtier."),
      (40.34, 42.17, "Avec un [ETF Monde], tu achètes"),
      (42.21, 43.79, f"[plus de 1{NB}000 entreprises] d'un coup,"),
      (43.98, 45.81, f"pour [0,20{P_}] par an."),
      (46.05, 47.80, "Avec un [ETC], de l'or."),
      (47.95, 50.98, "Mais là, tu dépends aussi de la [solidité] de celui qui l'émet."),
      (51.26, 53.27, "Simple ne veut pas dire [sans risque]."),
      (53.61, 55.15, f"Mais ne rien faire [en est un aussi]{NB}:"),
      (55.35, 57.68, f"ton Livret A rapporte [1,7{P_}],"),
      (57.84, 59.57, "quand les prix montent de [2,9]."),
      (59.82, 62.03, "Ta chance, c'est de pouvoir [t'informer],"),
      (62.25, 62.93, "[comparer],"),
      (63.10, 65.26, "et [choisir ton risque] plutôt que le subir."),
      (65.69, 68.02, f"Et toi, tes parents t'ont appris à [épargner] comment{NB}?")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(agence=5.75, bureau=sh(13.62), passage=sh(29.22), salon=sh(30.00), soir=sh(40.30), fin=sh(65.50))
P = 'classique_parle_'
QU, EX, IQ, EN, CO = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence'
DP = 'classique_danse_parle_prudent'
PLAN = [(0.0, [QU], 'voix'), (T['agence'], [EX], 'voix'), (T['bureau'], [CO], 'voix'), (T['passage'], [EX], 'voix'),
        (T['salon'], [EN], 'voix'), (T['soir'], [EX], 'voix'), (sh(59.80), [DP], 'voix'), (T['fin'], [QU], 'voix')]
FEET = 1650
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
BORNES = [0.0, T['agence'], T['bureau'], T['passage'], T['salon'], T['soir'], sh(59.80), T['fin']]
MC = ParScene(BORNES, voix=VOICE, duree=DUR, x=540, pieds=FEET, largeur_piece=170, lisse=True, variete=1.5, silence_min=7, coupe_silence=True)
# réactions muettes dans les silences ajoutés : (début, clip ou pose fixe, image de départ, image de fin) ; fins dans RX_FIN
RX = [(sh(13.50)-1.5, 'classique_pouce', 75, 150), (sh(29.10)-1.1, 'pose:haussement', 0, 0), (sh(59.70)-1.0, 'pose:sueur', 0, 0)]
RX_FIN = [sh(13.50), sh(29.10), sh(59.70)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
