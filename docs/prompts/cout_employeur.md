Épisode : vidéo « Combien tu coûtes vraiment à ton patron ? », TikTok et Instagram Reels, publication prévue le samedi 05/12/2026 (à confirmer avec moi selon l'avancement). Sujet choisi le 04/12 dans la discussion des News du 04/12.

PREMIÈRE RÉPONSE, avant tout le reste :
1. Clone le dépôt nicolas-laur/actions_benefices.
2. Lis CLAUDE.md, docs/retours.md, docs/formats/video_1930.md et mister_coin/README.md. Regarde ensuite deux épisodes : episodes/2026-11-24_top10_riches, l'épisode jumeau sur les salaires (sources Insee, plaques, couverture : réutiliser ses chiffres de salaire si toujours valables, sans répéter la vidéo), et episodes/2026-12-02_naissance_50, la dernière vidéo, dont le pipeline est à reprendre (interp_flow.py, hd_lance.py, scenes.py, mix.py, rendu.py, couverture.py avec lib/gros_plan.py).
3. Fais une recherche rapide et sourcée, sur les barèmes en vigueur en décembre 2026 : SMIC mensuel et horaire (brut et net) ; salaire médian net du privé (dernière publication Insee) ; taux de cotisations salariales et patronales du privé (Urssaf : maladie, vieillesse, allocations familiales, chômage, retraite complémentaire Agirc-Arrco, CSG-CRDS, etc.) ; réductions générales de cotisations patronales sur les bas salaires (allègements, avec leur barème 2026). Si le calcul doit simplifier (taille d'entreprise, taux AT/MP, mutuelle, prévoyance, transport), dis-le et chiffre l'hypothèse retenue. Vérifie chaque calcul avec le simulateur officiel de l'Urssaf (mon-entreprise.urssaf.fr) et note l'écart s'il y en a un.
4. Propose-moi l'angle en 5 lignes : l'accroche (« question »), le fil rouge visuel, les trois profils montrés, le repère choc et la chute.
5. Pose tes questions à la fin de cette première réponse, en particulier : quels trois profils (ma proposition : SMIC, salaire médian, 3 000 € net par mois), salarié non cadre ou cadre, montants mensuels ou annuels, faut-il montrer où va l'argent (retraite, santé, chômage, famille), et l'heure de publication.

Le fond du sujet :
- Trois niveaux pour chaque profil : net versé sur le compte, brut sur la fiche de paie, coût total pour l'employeur (« super brut »). Le repère qui fait réagir : l'écart entre ce que tu touches et ce que tu coûtes, en euros et en « pour 100 € versés ».
- Montrer à quoi servent les cotisations (retraite, santé, chômage, famille), en grandes familles, sans jugement : ni « trop de charges », ni « c'est normal ». Ton strictement factuel et pédagogique, aucune prise de position politique.
- Expliquer pourquoi l'écart n'est pas le même au SMIC (allègements de cotisations patronales) et plus haut.
- Mentionner que le net affiché est avant impôt sur le revenu (prélèvement à la source), sans entrer dans le calcul de l'impôt.
- Leçon du bilan Metricool du 25/11 : les vidéos qui décollent sur Instagram sont celles qu'on enregistre et qu'on partage. Incitation à enregistrer ou à envoyer la vidéo (« envoie-la à ton patron » ou « à un collègue ») dès le début ; chiffre clé assez longtemps à l'écran.
- La chute : une question au spectateur (« Et toi, tu savais combien tu coûtais ? » ou mieux), sans blague sur la question finale.

Leçons des dernières vidéos (28/11 patrimoine par âge, 02/12 naissance) :
- Le « toi » dès la première phrase, l'accroche « question », sujet miroir où chacun se situe.
- Un fil rouge visuel fort. Mon idée de départ : une fiche de paie géante qui se déroule comme un parchemin, chaque ligne de cotisation s'en détachant comme un ticket. Propose mieux si tu as mieux.
- Texte posé sur un objet du décor : trajectoire suivie sur toutes les images puis lissée, jamais une détection par image.
- Durée cible 60 à 75 s, sans dépasser 80 s.
- Mister Coin intégré au décor « partout et tout le temps » (lib/coin_integration.py : clips en 60 i/s, pieds accrochés à une surface, ombre, reflet, lueur, light wrap) ; jamais collé à plat ni flottant. Prévoir dans les prompts de décor une surface brillante là où il se tient.

Règles :
- Format 1930 Technicolor habituel : décors Gemini, Mister Coin présent tout du long (banque mister_coin/veo/ et poses mister_coin/poses/), sous-titres mot à mot, zone sûre respectée, 9:16 natif 1080×1920, export CRF 15 / 16 Mb/s.
- Informations dans nos plaques de verre 3D, bien espacées, police Inter Display ; jamais de texte sur du texte.
- Logos : seulement si une marque est citée (ici, a priori aucune ; l'Urssaf et l'Insee sont des sources, pas des logos à afficher).
- Chiffres exacts, datés et sourcés dans sources.md ; montants en euros, arrondis à l'euro à l'écran.
- Pas de conseil fiscal ni juridique, pas de prise de position politique ; mention pédagogique à la fin.
- Script pour la voix avec les nombres en toutes lettres et sans balise de silence ; je génère la voix moi-même (voice_full.wav en 48 kHz mono). Environ 200 mots : la voix lit environ 3 mots par seconde.

Ordre de travail :
1. Angle et questions (première réponse).
2. Script à valider (texte affiché et texte voix), avec deux accroches si tu hésites.
3. Prompts Gemini des décors dans un fichier MD (bloc commun et un bloc par décor, vidéo verticale 9:16 native, mouvements de caméra lents, décors jamais utilisés), plus les clips ou poses de Mister Coin qui manqueraient.
4. Je génère la voix et les décors, tu les intègres.
5. Maquettes (images clés de chaque scène et transitions) à valider avant tout rendu.
6. Rendu complet et vérification (images clés, fluidité des décors, transitions, son).
7. Couverture (gros plan de Mister Coin via lib/gros_plan.py, mains vérifiées en taille réelle), description TikTok, légende Instagram et sources pour le premier commentaire.
8. Commit et push (boucle de 5 essais), puis roadmap (artefact EaRZLV81jk3EdfSYcU4t42, collection videos) : nouveau document pour ce sujet, date et statut mis à jour, « publié » une fois que j'aurai publié.
