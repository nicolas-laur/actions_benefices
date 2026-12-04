"""Vidéo « Combien tu coûtes vraiment à ton patron ? » (05/12/2026), décors réalistes en Technicolor, fil rouge : la trieuse de pièces.
Calage de la voix (segments transcrits dans voix/segments.json, phrase « deux cent soixante-dix » recollée le 04/12), deux silences de réaction
ajoutés au montage, sous-titres, plan des clips de Mister Coin, découpage en scènes. Le rendu est dans video_col.py.
Voix d'origine : voice_full.wav (48 kHz mono) ; voix montée : voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voice_full.wav'; VOICE = f'{D}/voice_montage.wav'
# silences de réaction (temps de la voix d'origine, durée) : il réfléchit après « en efface 339 », choc après « en paie 166 » (chiffre tenu)
INS = [(39.55, 1.3), (44.22, 2.0)]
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
# sous-titres (voix d'origine)
_C = [(0.10, 2.71, f"Tu touches [2{NB}238{E}] net par mois{NB}?"),
      (3.37, 6.11, f"Ton patron, lui, en paie [3{NB}714{E}]."),
      (6.64, 9.06, f"Où passent les [1{NB}476{E}] d'écart{NB}?"),
      (9.54, 11.96, "[Enregistre] cette vidéo et envoie-la à un collègue."),
      (12.33, 14.39, "Sur ta fiche de paie, il y a [trois montants]{NB}:".replace('{NB}', NB)),
      (14.70, 15.58, "ce que tu [coûtes],"),
      (15.75, 16.35, "le [brut],"),
      (16.58, 18.52, "et le [net], avant l'impôt sur le revenu."),
      (18.83, 20.15, "On verse tout dans [la machine]."),
      (20.61, 23.10, f"[791{E}] partent pour la retraite."),
      (23.44, 25.25, f"[376{E}] pour la santé."),
      (25.59, 29.06, f"[270{E}] de CSG et de CRDS."),
      (29.37, 30.91, f"[151{E}] pour la famille."),
      (31.18, 32.50, f"[120{E}] pour le chômage."),
      (32.80, 35.61, f"Et [107{E}] pour les accidents du travail et la formation."),
      (36.00, 39.37, f"Mais une réduction de cotisations en efface [339{E}]."),
      (39.72, 40.18, "Bilan{NB}:".replace('{NB}', NB)),
      (40.51, 44.00, f"pour [100{E}] sur ton compte, ton patron en paie [166{E}]."),
      (44.42, 45.08, f"Pourquoi autant{NB}?"),
      (45.44, 48.84, "En France, la protection sociale repose [surtout sur les salaires]."),
      (49.27, 50.71, "Et l'écart dépend de [ta paie]{NB}:".replace('{NB}', NB)),
      (51.03, 54.77, f"au Smic, la réduction est la plus forte{NB}: [136{E}] pour 100{E} versés."),
      (55.18, 57.27, f"À 3{NB}000{E} net, [175{E}]."),
      (57.73, 59.88, f"Et toi, tu savais combien tu [coûtais] à ton patron{NB}?")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(fiche=12.25, trieuse=18.72, tubes=20.50, trappe=35.85, tirelire=sh(39.62), salle=sh(44.32), fin=sh(57.60))
P = 'classique_parle_'
QU, EX, IQ, EN, CO = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence'
DC, DP = 'classique_danse_parle_compte', 'classique_danse_parle_prudent'
PLAN = [(0.0, [QU], 'voix'), (T['fiche'], [EX], 'voix'),
        (T['trieuse'], [DC], 'voix'),
        (T['tubes'], [EN], 'voix'),
        (T['trappe'], [EX], 'voix'),
        (T['tirelire'], [QU], 'voix'),
        (T['salle'], [CO], 'voix'),
        (T['fin'], [DP], 'voix')]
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
BORNES = [0.0, T['fiche'], T['trieuse'], T['tubes'], T['trappe'], T['tirelire'], T['salle'], T['fin']]
MC = ParScene(BORNES, voix=VOICE, duree=DUR, x=540, pieds=FEET, largeur_piece=170, lisse=True, variete=1.5, silence_min=7, coupe_silence=True)
# réactions muettes dans les silences ajoutés : (début, clip ou pose fixe, image de départ, image de fin) ; fins dans RX_FIN
RX = [(39.55, 'pose:reflechit', 0, 0), (sh(44.22)-2.0, 'classique_choc', 60, 175)]
RX_FIN = [39.55+1.3, sh(44.22)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
