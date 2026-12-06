Épisode : vidéo « Combien les Français dépensent pour Noël ? », TikTok et Instagram Reels, publication prévue le lundi 07/12/2026 au matin (délai serré : à confirmer avec moi selon l'avancement). Sujet décidé au point d'étape du 06/12 pour ouvrir la semaine. Une version courte de 15 s, tirée de ses décors et de ses clips, est envisagée pour le jeudi 10/12 : penser le découpage pour qu'on puisse l'en extraire.

PREMIÈRE RÉPONSE, avant tout le reste :
1. Clone le dépôt nicolas-laur/actions_benefices.
2. Lis CLAUDE.md, docs/retours.md, docs/formats/video_1930.md et mister_coin/README.md, puis la section « Point d'étape du 06/12 » de MEMOIRE_PROJET.md. Regarde deux épisodes : episodes/2026-12-02_naissance_50 (calcul sur l'indice MSCI World net en euros, données dans donnees/ et calcul.py, à réutiliser pour la partie « si c'était placé ») et episodes/2026-12-05_cout_patron, la dernière vidéo, dont le pipeline est à reprendre (décors réalistes Technicolor, plaques de verre recalculées à chaque image, interp_flow.py, hd_lance.py, scenes.py, mix.py, rendu.py, couverture.py avec lib/gros_plan.py).
3. Fais une recherche rapide et sourcée : budget moyen de Noël des Français en 2026 (études annuelles publiées en novembre ou décembre 2026, en citant l'organisme, l'échantillon et ce que le budget comprend : cadeaux, repas, décoration) ; sa répartition par poste ; son évolution sur plusieurs années si la même étude la donne. Si deux études divergent, montre-moi les deux et propose celle à retenir.
4. Calcule ce que ce budget deviendrait s'il était placé chaque année (MSCI World net en euros, dividendes réinvestis, mêmes hypothèses et même prudence que naissance_50 : vrais cours passés, pas de rendement supposé, enveloppe PEA si on parle du net).
5. Propose-moi l'angle en 5 lignes : l'accroche (« question »), le fil rouge visuel, le repère choc, ce qu'on garde pour la version 15 s, et la chute.
6. Pose tes questions à la fin de cette première réponse, en particulier : depuis quel âge ou quelle année on fait le calcul, budget total ou seulement les cadeaux, et l'heure de publication.

Le fond du sujet :
- Sujet miroir : chacun compare son propre budget à la moyenne. Le « toi » dès la première phrase.
- Ton bienveillant, jamais culpabilisant : Noël n'est pas une dépense « inutile ». La vidéo montre un ordre de grandeur, pas une leçon de morale. Pas de blague sur la question finale.
- Leçon du point d'étape du 06/12 : les sujets où chacun fait son propre calcul décollent sur Instagram (« 50 € depuis ta naissance » : 27 partages). Incitation à enregistrer ou à envoyer la vidéo (« envoie-la à celui qui fait toujours trop de cadeaux ») dès le début ; chiffre clé assez longtemps à l'écran.
- La chute : une question au spectateur (« Et toi, tu dépenses combien pour Noël ? » ou mieux).

Leçons des dernières vidéos :
- Accroche « question », un fil rouge visuel fort. Mon idée de départ : une hotte ou un sapin dont les cadeaux se transforment en pièces qui remplissent un bocal. Propose mieux si tu as mieux.
- Décors réalistes de film d'époque en Technicolor (validés sur le coût patron), Mister Coin cartoon intégré dedans.
- Texte posé sur un objet du décor : trajectoire suivie sur toutes les images puis lissée, jamais une détection par image.
- Durée cible 60 à 75 s, sans dépasser 80 s.
- Mister Coin intégré « partout et tout le temps » (lib/coin_integration.py : clips en 60 i/s, pieds accrochés à une surface, ombre, reflet, lueur, light wrap) ; jamais collé à plat ni flottant. Prévoir dans les prompts de décor une surface brillante là où il se tient.

Règles :
- Format 9:16 natif 1080×1920, export CRF 15 / 16 Mb/s, sous-titres mot à mot, zone sûre respectée.
- Informations dans nos plaques de verre 3D, police Inter Display ; jamais de texte sur du texte.
- Aucun logo (les organismes des études sont des sources, pas des logos à afficher).
- Chiffres exacts, datés et sourcés dans sources.md ; montants en euros, arrondis à l'euro à l'écran.
- Performances passées précisées, contenu pédagogique, pas de conseil en investissement.
- Script pour la voix avec les nombres en toutes lettres et sans balise de silence ; je génère la voix moi-même (voice_full.wav en 48 kHz mono). Environ 200 mots.

Ordre de travail :
1. Angle et questions (première réponse).
2. Script à valider (texte affiché et texte voix), avec deux accroches si tu hésites.
3. Prompts Gemini des décors dans un fichier MD (bloc commun et un bloc par décor, vidéo verticale 9:16 native, mouvements de caméra lents, décors jamais utilisés), plus les clips ou poses de Mister Coin qui manqueraient.
4. Je génère la voix et les décors, tu les intègres.
5. Maquettes (images clés de chaque scène et transitions) à valider avant tout rendu.
6. Rendu complet et vérification (images clés, fluidité des décors, transitions, son).
7. Couverture (gros plan de Mister Coin via lib/gros_plan.py, mains vérifiées en taille réelle), description TikTok, légende Instagram et sources pour le premier commentaire.
8. Commit et push (boucle de 5 essais), puis roadmap (artefact EaRZLV81jk3EdfSYcU4t42, collection videos, document s-budget-noel) : statut mis à jour, « publié » une fois que j'aurai publié.
