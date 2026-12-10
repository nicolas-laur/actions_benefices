"""Vidéo « L'IA a cassé le chiffrement d'Internet ? » (crypto IA, 10/12/2026), salle des coffres 1930 (7 plans Veo du 09/12).
Calage de la voix (segments transcrits, toux retirée à 29,8 s de la voix brute, voix accélérée de 7 % : 80,90 s), silences de réaction ajoutés au montage,
sous-titres, plan des clips de Mister Coin, découpage en scènes. Le rendu est dans video_col.py.
Voix d'origine : voix_src.mp3 → voix/voice_full.wav (48 kHz mono, toux coupée de 29,80 à 30,42 s, atempo 1,07) ; voix montée : voix/voice_montage.wav."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f'{D}/../../mister_coin')
from scenes import NB, GD
from veo_coin import VeoCoin
FPS = 60; SRC = f'{D}/voix/voice_full.wav'; VOICE = f'{D}/voix/voice_montage.wav'
# silences ajoutés (temps de la voix d'origine, durée) : sceptique après « j'ai vérifié les faits », surpris après « plus de treize pour cent »
INS = [(6.80, 0.8), (67.95, 0.8)]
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
# sous-titres mot à mot (voix d'origine), mot clé entre crochets ; découpes internes estimées au prorata des segments transcrits
_C = [(-0.20, 2.12, f"L'IA a [cassé le chiffrement] d'Internet{NB}?"),
      (2.71, 3.70, "Fin novembre,"),
      (3.72, 4.95, "Elon Musk relaie [la rumeur]."),
      (5.26, 6.62, "Alors j'ai [vérifié les faits]."),
      (7.14, 9.26, "Le chiffrement, c'est [la serrure] de tes données."),
      (9.56, 10.90, "Un calcul [facile à faire],"),
      (10.95, 12.85, "presque [impossible à défaire] sans la clé."),
      (13.44, 14.80, "Ta banque, tes messages"),
      (14.85, 16.38, "et tes paiements [en dépendent]."),
      (16.87, 17.98, "La serrure la plus connue,"),
      (18.12, 19.60, "[RSA], repose sur un nombre"),
      (19.65, 21.07, "de [617 chiffres]."),
      (21.36, 23.40, "Le plus gros jamais cassé en public"),
      (23.45, 24.73, "en compte [270]."),
      (25.00, 26.20, "Et [chaque chiffre en plus]"),
      (26.25, 27.64, "rend la tâche [bien plus dure]."),
      (28.66, 29.54, "[Les faits], maintenant."),
      (29.97, 31.90, "Le [2 décembre], la NSA demande"),
      (31.95, 33.20, "d'[accélérer immédiatement]"),
      (33.25, 34.79, "le passage à une cryptographie dite"),
      (34.95, 35.72, "[post-quantique]."),
      (36.13, 37.70, "[Anthropic et OpenAI] confirment"),
      (37.75, 38.90, "avoir trouvé [des faiblesses]"),
      (38.95, 40.40, "dans les mathématiques elles-mêmes,"),
      (40.45, 41.89, "mais [sans menace immédiate]."),
      (42.11, 43.74, "Et d'après le Financial Times,"),
      (43.91, 45.20, "[RSA n'est pas cassé]."),
      (45.67, 46.68, f"[Ce que ça implique]{NB}:"),
      (46.92, 48.60, "[changer les serrures] d'Internet,"),
      (48.65, 50.64, "d'ici [2030] pour les systèmes sensibles."),
      (50.98, 52.20, "Car des données chiffrées"),
      (52.25, 53.73, "sont [déjà volées] pour être ouvertes plus tard."),
      (54.14, 55.40, "En France, l'[AMF] demande"),
      (55.45, 56.40, "aux acteurs financiers"),
      (56.45, 57.37, "d'en faire [une priorité]."),
      (57.78, 59.99, "La Bourse, elle, a réagi [en un jour]."),
      (60.26, 61.90, "Le [bitcoin], déjà en baisse,"),
      (61.95, 63.98, "tombe [au plus bas depuis août 2024]."),
      (64.34, 66.30, "[CrowdStrike], une valeur de cybersécurité,"),
      (66.35, 67.80, f"prend [plus de 13{P_}]."),
      (68.19, 69.87, "Voici les noms que [citent les analystes]."),
      (70.17, 71.90, "Mais ces actions étaient [déjà chères],"),
      (71.95, 73.80, "et [le prix] compte autant que l'histoire."),
      (74.26, 76.49, "Changer une serrure prend [des années],"),
      (76.75, 78.18, "un cours s'emballe [en un jour]."),
      (78.50, 79.62, f"[Qu'est-ce que tu penses] de tout ça{NB}?"),
      (79.78, 80.79, "[Dis-le-moi] en commentaire.")]
CAPS = [(sh(a), sh(b), s_, GD) for (a, b, s_) in _C]
# scènes (temps de la vidéo)
T = dict(mecanisme=sh(6.98), cles=sh(16.62), dossiers=sh(28.20), serrurier=sh(45.45), telescripteur=sh(57.60), porte_large=sh(68.05))
P = 'classique_parle_'
QU, EX, IQ, EN, CO = P+'question', P+'explique', P+'inquiet', P+'enthousiaste', P+'confidence'
LOUPE, DOIGTS = 'classique_loupe_parle', 'classique_parle_compte_doigts'      # clips assis : au bord du rebord ou de la table, jambes pendantes
PLAN = [(0.0, [QU], 'voix'), (T['mecanisme'], [LOUPE], 'voix'), (T['cles'], [EX], 'voix'), (T['dossiers'], [DOIGTS], 'voix'),
        (T['serrurier'], [IQ], 'voix'), (T['telescripteur'], [EN], 'voix'), (T['porte_large'], [CO], 'voix')]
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
RX = [(sh(6.80)-0.8, 'pose:sceptique', 0, 0), (sh(67.95)-0.8, 'classique_choc', 70, 138)]
RX_FIN = [sh(6.80), sh(67.95)]
def events(): return sorted([(h-.05, 'hop') for h in (MC._global_sequence() and MC.hops)])
