"""Vidéo « Les 5 pièges qui visent ta génération » (08/12/2026), décors réalistes en Technicolor, fil rouge : le ponton de pêche au crépuscule,
cinq appâts dorés qui cachent un hameçon, puis le phare qui s'allume. Calage de la voix (segments transcrits, voix accélérée de 7 % : 73,88 s),
silences de réaction ajoutés au montage, sous-titres, plan des clips de Mister Coin, découpage en scènes. Le rendu est dans video_col.py.
Voix d'origine : voix/voice_full.wav (48 kHz mono) ; voix montée : voix/voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voix/voice_full.wav'; VOICE = f'{D}/voix/voice_montage.wav'
# silences ajoutés (temps de la voix d'origine, durée) : choc après « trente-cinq ans », doigt levé après « Ça n'existe pas »
# (pose neutre fixe qui respire : clip classique_non_tete impossible, doigt_leve refusé le 07/12), pouce après « perdre son argent »
INS = [(13.50, 1.3), (43.15, 0.9), (71.30, 1.1)]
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
_C = [(0.07, 2.62, "Dans notre vidéo d'hier, on disait"),
      (2.66, 4.31, "qu'aujourd'hui, c'est simple de [s'informer],"),
      (4.35, 6.11, "de [comparer] et de [choisir son risque]."),
      (6.64, 7.76, f"Le [revers]{NB}?"),
      (8.20, 9.58, "Les [arnaqueurs] l'ont compris aussi."),
      (9.91, 11.98, f"[57{P_}] des victimes d'arnaques crypto"),
      (12.02, 13.39, "ont [moins de 35 ans]."),
      (13.69, 15.45, "[Envoie ça] à ton pote qui suit des traders."),
      (16.14, 18.22, f"Piège n°1{NB}: le [faux conseiller]."),
      (18.64, 20.52, "Il t'écrit [en premier], en privé,"),
      (20.56, 21.79, "t'emmène sur une [messagerie],"),
      (21.83, 23.22, "et te [presse de décider vite]."),
      (23.64, 25.60, f"Deux{NB}: la [formation au trading]."),
      (25.91, 27.70, "Sur le Forex qu'on y enseigne,"),
      (27.74, 29.51, "[9 particuliers sur 10] perdaient de l'argent."),
      (29.86, 31.58, "Et si on te demande de [recruter tes amis],"),
      (31.62, 32.52, f"c'est une [pyramide]{NB}:"),
      (32.82, 34.07, "comme un [système de Ponzi],"),
      (34.11, 35.75, "l'argent des nouveaux [paie les anciens]."),
      (36.13, 37.98, f"Trois{NB}: le [rendement garanti]."),
      (38.23, 40.67, "Gagner en un mois [plus qu'un livret en un an],"),
      (40.71, 41.41, f"[sans risque]{NB}?"),
      (41.60, 42.98, "Ça [n'existe pas]."),
      (43.38, 45.71, f"Quatre{NB}: la crypto avec [effet de levier]."),
      (46.07, 46.79, "À [×100],"),
      (46.83, 48.97, f"une baisse de 1{P_} suffit à [tout perdre]."),
      (49.27, 51.22, "Et c'est souvent sur une plateforme [non autorisée]."),
      (51.57, 53.05, f"Cinq{NB}: l'[usurpation]."),
      (53.37, 54.77, "Un site [à une lettre près],"),
      (54.96, 56.73, "une [fausse vidéo] d'une personnalité,"),
      (56.77, 58.14, "un [faux agent de l'AMF]."),
      (58.45, 60.64, f"L'AMF en a relevé [plus de 2{NB}000] l'an dernier."),
      (61.05, 62.92, f"Avant d'envoyer un euro, [vérifie]{NB}:"),
      (63.21, 64.50, "les [registres officiels],"),
      (64.54, 66.05, "la [liste noire de l'AMF],"),
      (66.09, 68.55, "ou un appel à [AMF Épargne Info Service]."),
      (68.87, 71.12, "Car il n'est jamais urgent de [perdre son argent]."),
      (71.60, 73.75, f"Et toi, on t'a déjà fait [une de ces propositions]{NB}?")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(enveloppe=sh(15.80), parchemin=sh(23.43), coffret=sh(35.94), balance=sh(43.20), masque=sh(51.40), phare=sh(60.85), fin=sh(71.45))
P = 'classique_parle_'
QU, EX, IQ, EN, CO, CD = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence', P+'compte_doigts'
DP = 'classique_danse_parle_prudent'                                  # loupe_parle et parle_compte_doigts écartés (07/12) : poses assises, il flottait dans le vide
PLAN = [(0.0, [QU], 'voix'), (T['enveloppe'], [DP], 'voix'), (T['parchemin'], ['classique_danse_parle_compte'], 'voix'), (T['coffret'], [EX], 'voix'),
        (T['balance'], [IQ], 'voix'), (T['masque'], [EX], 'voix'), (T['phare'], [CO], 'voix'), (T['fin'], [QU], 'voix')]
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
RX = [(sh(13.50)-1.3, 'classique_choc', 62, 138), (sh(43.15)-0.9, 'pose:neutre', 0, 0), (sh(71.30)-1.1, 'classique_pouce', 75, 150)]
RX_FIN = [sh(13.50), sh(43.15), sh(71.30)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
