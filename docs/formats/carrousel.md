# Carrousels (News du vendredi, lexique, thématiques)
- Gabarit : `lib/carrousel.py`. Un épisode = un `carrousel.py` court qui fait `from carrousel import *`, décrit ses diapos et appelle `sortie(render, NS)`. Exemple : `episodes/2026-11-17_lexique/carrousel.py` ; News : `episodes/2026-11-13_les_news/` (ancien script autonome, encore valable).
- Dossier de l'épisode : `fonds/fond_<nom>.jpg` (repris des décors affinés des vidéos), `coin/<pose>.png` (choc, facepalm, inquiet, joie, montre, pouce, question, rire, triste), `logos/PROFIL.png` et logos autorisés. Poses supplémentaires communes dans `mister_coin/poses/` (applaudit, assis, doigt_leve, etoiles, haussement, lit_journal_v2_titre pour les couvertures des News, reflechit, salut_chapeau, sceptique, sueur) : les copier dans `coin/`.
- Sorties : un seul format depuis le 26/11, `out/instagram_N.png` (4:5, 1080×1350, recadrage y = 175…1525), publié tel quel sur Instagram et sur TikTok (mode photo) ; plus de `tiktok_N.png` en 9:16. Planche de contrôle `prev/planche.png` (`python3 carrousel.py planche`). La toile reste en 1080×1920 : tout le contenu doit tenir entre y = 200 et 1500.
- Mise en page : contenu entre y = 200 et 1500 ; rien à droite de x = 950 entre y = 1000 et 1700 (la bulle de Mister Coin passe sur deux lignes avec « | » si besoin) ; cadres de verre espacés de GAP = 58 ; pas de points de pagination (les réseaux les affichent) ; jamais de texte sur du texte ; logos en bulle ronde. `tp(..., frost=, dim=)` règle le verre (dim = luminosité gardée, 0,42 par défaut ; 0,62 et frost 14 sur la couverture du 20/11 pour laisser voir le décor).
- Dernière diapo : question d'engagement, « enregistre-le », `bloc_abonne`, `mention_pedago`.
- Vérifier la planche puis au moins une diapo en pleine taille avant d'envoyer.

## Améliorations à appliquer aux prochaines News (notées le 18/12, à faire dès les News du 25/12)
Proposées après les News du 18/12, retenues par Nicolas pour la semaine suivante :
- Un calcul personnel à enregistrer sur la diapo qui touche le porte-monnaie (ex. Livret A plein à l'ancien et au nouveau taux, en deux barres qui montent), chiffres revérifiés avec le plafond en vigueur.
- Un petit graphique sur la diapo des marchés (barres jour par jour du CAC 40, vertes ou rouges) à la place d'une partie des lignes de cotations.
- Un chiffre choc dans la pastille de couverture (test « chiffre choc à l'image 0 ») plutôt qu'une formule.
- Laisser respirer les décors Gemini : verre plus transparent (dim ≈ 0,6, frost ≈ 14) ou textes plus courts.
- Varier Mister Coin : une pose qui interagit avec le décor (assis sur un meuble, accoudé à un parapet), pas toujours debout en bas à gauche.
- Proposer à Nicolas une tâche programmée le vendredi vers 7 h : reprise des clôtures de Wall Street, du taux BCE et des décisions de la nuit, puis mise à jour du carrousel.
- Banque de logos commune dans le dépôt pour les logos introuvables depuis la session (Aubay manquait le 18/12).
- Si une news dépend d'un vote ou d'une décision du jour (budget du 18/12), préparer d'avance la phrase au passé.
