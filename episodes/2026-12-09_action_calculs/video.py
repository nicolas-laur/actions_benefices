"""Vidéo « Comment savoir si une action est intéressante ? » (09/12/2026), bureau d'enquêteur (décor du Black Friday + trois plans Gemini du 08/12),
exemple Schneider Electric. Calage de la voix (segments transcrits, voix accélérée de 4 % : 75,99 s), silences de réaction ajoutés au montage,
sous-titres, plan des clips de Mister Coin, découpage en scènes. Le rendu est dans video_col.py.
Voix d'origine : voix_src.mp3 → voix/voice_full.wav (48 kHz mono, atempo 1,04) ; voix montée : voix/voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voix/voice_full.wav'; VOICE = f'{D}/voix/voice_montage.wav'
# silences ajoutés (temps de la voix d'origine, durée) : après « pas à n'importe quel prix ! » et « quinze milliards de plus » (assis, le clip continue),
# choc après « perd vingt-sept pour cent »
INS = [(4.30, 0.6), (33.05, 0.6), (64.75, 0.9)]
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
DUR = round(DUR_VOIX+1.0, 2)
E = f'{NB}€'; P_ = f'{NB}%'
# sous-titres mot à mot (voix d'origine), mot clé entre crochets
_C = [(0.09, 2.05, "On a tous une action qui nous [fait envie]."),
      (2.30, 4.21, f"Mais [pas à n'importe quel prix]{NB}!"),
      (4.68, 6.14, "Moi, c'est [Schneider Electric]."),
      (6.43, 8.20, "Je n'en ai [pas encore],"),
      (8.24, 10.56, "voici les [5 calculs] que je fais avant d'acheter."),
      (11.02, 12.27, "[Enregistre-les] pour tes actions."),
      (12.81, 14.49, f"D'abord{NB}: est-ce qu'elle [grandit]{NB}?"),
      (14.84, 17.10, "Ses ventes passent de [29 à 40 milliards]"),
      (17.14, 19.21, f"en 4 ans{NB}: [+8,6{P_} par an]."),
      (19.75, 21.77, f"Ensuite{NB}: est-ce qu'il lui reste du [cash]{NB}?"),
      (22.07, 25.11, f"Sur 100{E} de ventes, [11,50{E}] de trésorerie libre."),
      (25.53, 27.55, f"Combien elle doit{NB}? [15 milliards],"),
      (27.73, 29.23, "un peu plus de [3 ans] de ce cash."),
      (29.54, 31.10, "Mais pour racheter PTC,"),
      (31.14, 32.89, "elle emprunte [15 milliards de plus]."),
      (33.36, 34.63, "Et surtout, [le prix]."),
      (34.95, 37.02, "Je divise le [cours] par le [bénéfice par action]"),
      (37.20, 38.27, f"{NB}: c'est le [PER]."),
      (38.52, 40.30, "[26 fois] les bénéfices de l'an dernier,"),
      (40.34, 42.23, "[22 fois] ceux attendus cette année."),
      (42.55, 44.30, "Pour une valeur de [croissance],"),
      (44.34, 45.58, "dont les bénéfices montent vite, c'est courant"),
      (45.79, 46.65, f"{NB}: tu paies [ceux de demain]."),
      (46.97, 48.17, "Une valeur dite [value],"),
      (48.31, 50.90, "plus mûre, qui grandit peu mais verse de [gros dividendes],"),
      (50.94, 53.31, "comme TotalEnergies, tourne [autour de 7]."),
      (53.66, 54.97, f"Enfin, le [dividende]{NB}:"),
      (55.25, 58.04, f"[1,8{P_}] du cours, [la moitié] du bénéfice."),
      (58.35, 60.28, "Le prix [change tout]{NB}:".replace('{NB}', NB)),
      (60.52, 62.60, "celui qui a acheté [au plus haut d'août],"),
      (62.64, 64.65, f"à 36 fois les bénéfices, perd [27{P_}]."),
      (64.93, 66.88, "Même entreprise, mêmes [ventes record]."),
      (67.15, 69.47, "Et le [point bas], même les pros ne le voient pas venir."),
      (69.89, 72.59, "Moi, ces calculs me disent [à quel prix] j'accepte d'acheter."),
      (72.95, 74.56, f"Et toi, quelle action te [fait envie]{NB}?"),
      (74.86, 75.90, "[Dis-le-moi] en commentaire.")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(liege_a=sh(12.70), registre_a=sh(25.40), liege_b=sh(33.20), registre_b=sh(53.50), tableau=sh(58.20), fin=sh(69.70))
P = 'classique_parle_'
QU, EX, IQ, EN, CO = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence'
LOUPE, DOIGTS = 'classique_loupe_parle', 'classique_parle_compte_doigts'      # clips assis (retour du 08/12) : au bord du bureau, jambes pendantes
PLAN = [(0.0, [LOUPE], 'voix'), (T['liege_a'], [EX], 'voix'), (T['registre_a'], [DOIGTS], 'voix'), (T['liege_b'], [EX], 'voix'),
        (T['registre_b'], [LOUPE], 'voix'), (T['tableau'], [EN], 'voix'), (T['fin'], [DOIGTS], 'voix')]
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
BORNES = [p[0] for p in PLAN]
MC = ParScene(BORNES, voix=VOICE, duree=DUR, x=540, pieds=FEET, largeur_piece=170, lisse=True, variete=1.5, silence_min=7, coupe_silence=True)
# réactions muettes dans les silences ajoutés : (début, clip ou pose fixe, image de départ, image de fin) ; fins dans RX_FIN
RX = [(sh(64.75)-0.9, 'classique_choc', 70, 138)]                       # assis sur le bureau aux deux premiers silences : le clip assis continue
RX_FIN = [sh(64.75)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
