"""Vidéo « McDonald's, un empire immobilier » (01/12/2026), décors réalistes Gemini (diner 1930), fil rouge : le burger qui cache les murs.
Calage de la voix (voix/segments.json), deux silences de réaction ajoutés au montage, sous-titres, plan des clips de Mister Coin et scènes.
Le rendu est dans video_col.py. Voix d'origine : voix/voice_full.wav (48 kHz mono) ; voix montée : voix/voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voix/voice_full.wav'; VOICE = f'{D}/voix/voice_montage.wav'
# silences de réaction (temps de la voix d'origine, durée) : choc après « ses propres restaurants ! », pouce après « à peine quinze »
INS = [(30.85, 1.6), (38.95, 1.2)]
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
# sous-titres mot à mot (voix d'origine) ; l'accroche et la citation de Sonneborn sont écrites en grand sur leur plaque : pas de sous-titre doublé
_C = [(2.90, 5.04, f"Eh bien, [pas vraiment], et ça va t'étonner{NB}!"),
      (5.28, 7.73, "[Enregistre] cette vidéo, tu vas tout comprendre."),
      (8.10, 10.20, "Sur plus de [45 000 restaurants],"),
      (10.25, 12.43, "[95 %] sont tenus par des franchisés."),
      (12.85, 15.16, "McDonald's leur fournit la marque, la recette…"),
      (15.38, 16.45, "et souvent [les murs]."),
      (16.91, 18.30, "Au Royaume-Uni, par exemple,"),
      (18.35, 19.75, "sur [100 livres] de ventes,"),
      (19.80, 22.25, "le franchisé lui reverse [5 livres] de redevance,"),
      (22.30, 24.29, "et [8 à 18 livres] de loyer."),
      (24.65, 26.00, f"Résultat, en [2025]{NB}:"),
      (26.05, 28.14, "[9 milliards et demi] d'euros de loyers."),
      (28.43, 30.64, f"Plus que toutes les ventes de [ses propres restaurants]{NB}!"),
      (31.06, 33.20, "Et sur [100 €] reçus des franchisés,"),
      (33.25, 35.12, "McDonald's en garde [84]."),
      (35.48, 37.67, "Sur [100 €] vendus dans ses propres restaurants,"),
      (37.86, 38.74, "à peine [15]."),
      (39.17, 42.33, f"Son premier président, [Harry Sonneborn], l'aurait résumé ainsi{NB}:"),
      (46.50, 49.20, "Aujourd'hui, McDonald's possède [80 %] des bâtiments"),
      (49.25, 51.84, f"de ses restaurants, et [plus de la moitié] des terrains{NB}:"),
      (52.07, 53.92, "[26 milliards d'euros] dans ses comptes."),
      (54.34, 54.82, f"La leçon{NB}?"),
      (55.17, 58.04, "Le produit que tu vois n'est pas forcément [celui qui rapporte]."),
      (58.34, 60.30, "Pour le savoir, ouvre [le rapport annuel]."),
      (60.51, 62.21, f"On analyse bientôt [ensemble] les comptes{NB}!"),
      (62.59, 62.98, f"[Et toi]{NB}?"),
      (63.13, 65.92, f"Tu connais une entreprise qui gagne son argent [là où on ne l'attend pas]{NB}?")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(ouvre=7.95, coupe=16.7, balance=sh(30.85), bureau=sh(38.95), maquette=sh(46.3), registre=sh(54.15))
JUMPS = {}
FEET = 1690
CO, EX, CD, BI, LO, PR, SW, EN, QU = ('classique_parle_confidence', 'classique_parle_explique', 'classique_parle_compte_doigts',
                                     'classique_danse_parle_billets', 'classique_loupe_parle', 'classique_danse_parle_prudent',
                                     'classique_danse_parle_swing', 'classique_parle_enthousiaste', 'classique_parle_question')
PLAN = [(0.0, [CO], 'voix'), (T['ouvre'], [EX], 'voix'),
        (T['coupe'], [CD], 'voix'), (sh(24.5), [BI], 'voix'),
        (T['balance'], [LO], 'voix'),
        (T['bureau'], [PR], 'voix'),
        (T['maquette'], [SW], 'voix'),
        (T['registre'], [EN], 'voix'), (sh(62.45), [QU], 'voix')]
class ParScene:
    """une banque VeoCoin par scène : le clip change net au changement de décor, au lieu d'attendre un silence"""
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
    def _global_sequence(self): return True
BORNES = [0.0, T['ouvre'], T['coupe'], sh(24.5), T['balance'], T['bureau'], T['maquette'], T['registre'], sh(62.45)]
MC = ParScene(BORNES, voix=VOICE, duree=DUR, x=540, pieds=FEET, largeur_piece=170, lisse=True, variete=1.5, silence_min=7, coupe_silence=True)
# réactions muettes dans les silences ajoutés : (début, clip ou pose fixe, image de départ, image de fin) ; fins dans RX_FIN
RX = [(30.85, 'classique_choc', 60, 125), (sh(38.95)-1.2, 'classique_pouce', 85, 125)]
RX_FIN = [30.85+1.6, sh(38.95)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
