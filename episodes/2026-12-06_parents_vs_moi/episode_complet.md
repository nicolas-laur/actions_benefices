# Comment mes parents investissaient, et comment je peux le faire aujourd'hui

Dossier complet de l'épisode, version 2 du 06/12/2026 : cadrage, script, découpage, prompts Gemini, clips de Mister Coin, sources et points à vérifier.

## 1. Cadrage

Format : TikTok et Instagram Reels, 9:16 natif 1080×1920, style 1930 Technicolor (décors réalistes de film d'époque, Mister Coin cartoon intégré dedans), Mister Coin tout du long. Durée visée : 60 à 70 s, 80 s maximum. Publication quand la vidéo sera parfaite, sans délai imposé.

Décisions de Nicolas :
- 06/12, 12 h 33 : vidéo travaillée, comme celles qui ont marché dernièrement. Le sujet est la différence de difficulté d'investir entre l'époque des parents (se renseigner soi-même, tout passer par sa banque) et aujourd'hui (information accessible, beaucoup plus d'acteurs, possibilité de comparer, accès direct aux paniers d'actions, les ETF, et aux ETC, en plus des titres vifs). On s'appuie sur trois écarts : les frais, la facilité d'accès et l'accès à l'information. La DA de la porte entre deux époques est validée. France Télécom est retiré.
- 06/12, 12 h 41 : accroche A ; formule « au moins vingt euros » conservée, faute d'avis d'opéré d'époque ; une phrase de plus sur le risque propre aux ETC.
- Décisions du brief : ton bienveillant envers les parents (ils faisaient avec les outils et l'information de leur époque, on ne se moque pas) ; le message « choisir son risque plutôt que le subir » n'arrive qu'en conclusion, sans morale avant ; incitation à envoyer la vidéo à ses parents dès le début ; chute « Et toi, tes parents t'ont appris à épargner comment ? ».

Sujet suivant prévu : « Les 5 pièges qui visent ta génération » (arnaques AMF), dans la continuité.

## 2. Script

### Accroches

A, retenue (question) : « Tes parents investissaient comment, dans les années quatre-vingt-dix ? Envoie-leur cette vidéo, ils vont se reconnaître. »

B, écartée (chiffre choc à l'image 0) : « Dans les années quatre-vingt-dix, acheter mille euros d'actions coûtait au moins vingt euros de frais. Aujourd'hui ? Un euro cinquante en moyenne. Envoie cette vidéo à tes parents. »

### Texte pour la voix (à coller tel quel dans ElevenLabs, sans balise de silence)

Tes parents investissaient comment, dans les années quatre-vingt-dix ? Envoie-leur cette vidéo, ils vont se reconnaître.
À l'époque, on épargnait à la banque. Le conseiller proposait le Livret A, à quatre et demi pour cent, bien au-dessus de l'inflation : un bon choix.
Pour la bourse, tout passait par lui : rendez-vous ou coup de fil. Les cours, on les lisait dans le journal du lendemain, ou sur Minitel, payé à la minute.
Chaque ordre coûtait plus d'un pour cent, au moins vingt euros, plus un impôt de bourse. Et les ETF n'arrivent à Paris qu'en deux mille un.
Aujourd'hui, tout tient dans ton téléphone. Tu ouvres un PEA en ligne, tu compares les offres, les cours sont en direct et gratuits. Un ordre de mille euros coûte en moyenne un euro cinquante chez un néo-courtier.
Avec un ETF Monde, tu achètes plus de mille entreprises d'un coup, pour zéro virgule vingt pour cent par an. Avec un ETC, de l'or. Mais là, tu dépends aussi de la solidité de celui qui l'émet.
Simple ne veut pas dire sans risque. Mais ne rien faire en est un aussi : ton Livret A rapporte un virgule sept pour cent, quand les prix montent de deux virgule neuf.
Ta chance, c'est de pouvoir t'informer, comparer, et choisir ton risque plutôt que le subir.
Et toi, tes parents t'ont appris à épargner comment ?

Longueur : 225 mots, soit 67 à 70 s de voix et 72 à 75 s avec les silences. C'est au-dessus de la cible de 70 s ; coupe possible si besoin : retirer « payé à la minute » et « en moyenne ».

Silences de réaction réglés au montage (Mister Coin ne réagit que dans les silences) :
- après « un bon choix » : il approuve (classique_approuve) ;
- après « deux mille un » : il hausse les épaules (classique_haussement) ;
- après « deux virgule neuf » : il a l'air inquiet.

## 3. Découpage et écrans

Plaques de verre 3D en Inter Display, jamais de texte sur du texte, apparitions et disparitions en fondu, montants arrondis à l'euro.

| # | Décor | Voix | Plaques | Mister Coin |
|---|---|---|---|---|
| 1 | decor_porte : bureau des années 90, porte ouverte sur un salon d'aujourd'hui | accroche | « Tes parents investissaient comment ? », puis « 📤 Envoie à tes parents · 🔖 Enregistre » | debout sur le parquet verni devant le seuil, parle_question |
| 2 | decor_agence : comptoir d'agence, carnet de Livret A, tampon | Livret A | « Livret A en 1994 : 4,5 % » face à « Inflation : 1,6 % » | debout sur le comptoir verni, parle_explique, puis classique_approuve dans le silence |
| 3 | decor_bureau : bureau du conseiller, téléphone à fil, Minitel, journal | la bourse | « Ordre : rendez-vous ou téléphone », puis « Cours : journal du lendemain · Minitel à la minute » | assis au bord du bureau, jambes pendantes, parle_compte_doigts |
| 4 | decor_bureau, fin du plan sur les feuilles du sous-main | les frais | « Frais : plus de 1 % · 20 € minimum », « + impôt de bourse 0,3 % », puis « ETF à Paris : janvier 2001 » | parle_confidence, puis classique_haussement dans le silence |
| 5 | decor_passage : la caméra franchit la porte | transition | aucune | saut sur place au seuil, changement de pièce au sommet du saut ; jamais de dos |
| 6 | decor_salon : table basse vernie, téléphone, pièces, petit lingot | accès et frais | « PEA en ligne · offres comparées · cours en direct, gratuits », puis barres horizontales « Ordre de 1 000 € : années 90 ≥ 20 € · banque, en PEA 4,90 € · néo-courtier 1,50 € » | debout sur la table, parle_enthousiaste |
| 7 | decor_salon, fin du travelling sur le téléphone et le lingot | ETF et ETC | « ETF Monde : plus de 1 000 entreprises · 0,20 % par an », « ETC : de l'or », puis « ⚠️ ETC : risque de l'émetteur » ; en petit : « Titres vifs, ETF, ETC : trois façons d'investir » | parle_explique |
| 8 | decor_salon_soir | conclusion | « Livret A 1,7 % · inflation 2,9 % (nov. 2026) », puis « Choisis ton risque, ne le subis pas » | parle_inquiet, réaction inquiète dans le silence, puis danse_parle_prudent |
| 9 | decor_porte (retour) | chute | « Et toi, tes parents t'ont appris à épargner comment ? 👇 » ; mentions en petit : « Contenu pédagogique, pas un conseil en investissement · Investir comporte un risque de perte en capital » | parle_question, sans blague |

Mise en page : sous-titres vers y ≈ 1035 à 1060 (ligne de 760 px maximum), Mister Coin dessous, pieds vers y ≈ 1650 ; rien d'important sous y = 1500, au-dessus de y = 200, ni à droite de x = 950 entre y = 1000 et 1700.

Intégration de Mister Coin dans chaque scène par `lib/coin_integration.py` : clips en 60 i/s, pieds accrochés à la surface suivie, ombre de contact, reflet sur les surfaces vernies, lueur et flaque dorées, light wrap, teinte de la scène. Un clip par scène (classe ParScene), changement de clip pendant un petit saut. Pipeline repris de `episodes/2026-12-05_cout_patron/` : agrandir.py (Lanczos + accentuation), interp_flow.py, hd_lance.py, suivi_sols.py, scenes.py, mix.py, rendu.py, couverture.py avec lib/gros_plan.py ; plaques de verre recalculées à chaque image et par décor (tp_fast et plate de video_col.py).

## 4. Prompts Gemini des décors

Fil rouge : une porte entre deux époques. D'un côté, l'agence bancaire et le bureau du conseiller des années 1990 ; de l'autre, un salon d'aujourd'hui. Les deux époques sont filmées dans le même rendu de film Technicolor, pour que l'écart vienne des objets et pas du style.

Une image de référence et six décors vidéo. Aucun texte, aucun chiffre, aucun logo dans les décors (ni sur le Minitel, ni sur le journal, ni sur le téléphone) : nos plaques portent toutes les informations. Le nom entre crochets est le nom de fichier à renvoyer. L'affinage (agrandissement puis 60 i/s) prend environ 2 h 30 pour six décors : déposer les décors dès qu'ils sont prêts.

Mise en page imposée dans chaque décor : une surface brillante et profonde (bois verni, comptoir laqué, parquet ciré) en bas de l'image, entre 78 % et 92 % de la hauteur, avec une partie libre et bien éclairée pour Mister Coin ; le haut et le milieu assez calmes pour les plaques ; rien d'important sur le quart droit entre 52 % et 88 % de la hauteur.

### Étape 0 : image de référence de la porte (Gemini image, 9:16)

Elle fixe les deux pièces pour tous les décors suivants : image de départ de decor_porte et decor_passage, image de référence des autres.

[ref_porte] « Cinematic photorealistic film still, shot on 35 mm film with a rich Technicolor look: warm saturated colors, golden highlights, deep warm shadows, gentle film grain, crisp detail. Inside a 1990s French bank branch office: dark varnished wood paneling, a beige carpeted floor, a heavy dark wooden desk on the left with a corded beige telephone and a small beige boxy computer terminal with a fold-down keyboard and a dark, blank screen. In the center of the back wall, a tall wooden door stands wide open. Through the doorway we see a completely different room, clearly from today: a bright, modern living room in soft natural daylight, light oak floor, a low walnut coffee table with a smartphone lying face down, a green plant, a large window with a city view. The contrast between the warm amber 1990s office and the bright fresh modern room is the heart of the image. LOWER PART OF THE FRAME: a deep, mirror-glossy varnished wooden floor strip runs across the whole width of the image (from about 78 % to 92 % of the image height) in front of the door, clearly reflecting the door frame and the light coming through it; its middle part, right in front of the threshold, is empty and well lit, ready for a small character to stand on. Native vertical 9:16. No people, no characters, no text, no letters, no numbers, no logos, no posters with writing, no readable screens, not an illustration, not a cartoon, not a 3D toy render. »

### Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt :

```
Style: cinematic photorealistic live-action film, shot on 35 mm film with a rich Technicolor look: warm saturated colors, deep warm shadows, golden highlights, gentle film grain, crisp detail, shallow depth of field on the background. Real materials and real light. Not a cartoon, no ink outlines, not an illustration, not a 3D toy render. Native vertical 9:16 video. No characters, no people, no hands, no text, no letters, no numbers, no logos, no signs, no posters with writing, no readable screens: every screen is dark or shows only a soft blurred glow. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly calm (information panels will be added there). The glossy surface at the bottom of the frame stays free and well lit on one side: a character will stand there.
```

1. [decor_porte] (accroche, et retour pour la question finale), avec ref_porte en image de départ : « The 1990s bank office with the tall wooden door wide open on the bright modern living room, exactly as in the reference image. Warm amber light on this side, fresh daylight pouring through the doorway and drawing a long bright patch on the glossy varnished floor. Dust motes float slowly in the light. The camera very slowly pushes in toward the doorway, staying on this side of the door. »

2. [decor_agence] (Livret A) : « A 1990s French bank branch counter seen from the customer side: a long, deep, mirror-glossy varnished wooden counter top spans the whole width of the lower part of the frame. On the counter, on the right: a small closed savings passbook with a plain dark blue cover and no writing, a wooden rubber stamp on its ink pad, a fountain pen. Behind the counter, slightly out of focus: wooden pigeonholes with paper files, a beige corded telephone, a beige desk calculator with a paper roll, a frosted glass partition, a potted plant, warm ceiling lights. The left part of the counter top is empty and well lit. The camera very slowly pushes in toward the passbook. »

3. [decor_bureau] (la bourse par le conseiller, puis les frais) : « The bank advisor's private office in the 1990s: a heavy dark wooden desk seen from the front, its deep, mirror-glossy varnished top spans the whole width of the lower part of the frame. On the desk, on the right: a beige corded telephone with a curly cord, a small beige boxy computer terminal with a fold-down keyboard and a softly glowing amber screen with no readable content, a folded broadsheet newspaper whose stock-price columns are blurred and unreadable, a cup of coffee, a desk lamp with a green glass shade. In the middle of the desk, a few printed sheets with blurred, unreadable lines lie under the lamp light. The left part of the desk is empty and well lit. Behind, out of focus: wood paneling, a tall window with half-closed blinds drawing warm stripes of light. The camera very slowly glides from the telephone toward the papers in the middle of the desk. »

4. [decor_passage] (on passe d'une époque à l'autre), avec ref_porte en image de départ : « The camera very slowly and smoothly moves forward through the open wooden door, from the warm amber 1990s office into the bright modern living room: the dark wooden door frame passes past the edges of the frame, the light changes from warm amber to fresh daylight, and the camera ends inside the modern room, facing the low walnut coffee table. One continuous movement, no cut. The glossy floor stays visible at the bottom of the frame all along. »

5. [decor_salon] (accès, frais, ETF et ETC) : « A bright, modern living room today, in soft natural daylight: a low walnut coffee table seen from the front, its deep, mirror-glossy varnished top spans the whole width of the lower part of the frame. On the table, on the right: a modern smartphone lying flat with a dark screen showing only a soft colorful blurred glow, a small stack of shiny gold coins, a small plain polished gold bar with no engraving, a ceramic coffee cup. The left part of the table top is empty and well lit. Behind, out of focus: a light grey sofa with cushions, a green plant, a large window with a soft city view, light oak floor. The camera very slowly pushes in toward the smartphone, the coins and the gold bar. »

6. [decor_salon_soir] (conclusion) : même prompt que decor_salon, en remplaçant la lumière par « at dusk: the sky in the window turns deep blue and orange, a warm floor lamp is switched on, a warm pool of light on the coffee table, the gold bar and coins catch the lamp light; the camera very slowly pulls back ». Mettre une image de decor_salon en référence pour garder la même pièce.

## 5. Mister Coin

Banque existante, sans répéter le même geste deux fois de suite : parle_question (accroche et chute), parle_explique (Livret A), parle_compte_doigts (bourse, assis au bord du bureau), parle_confidence (frais), saut_place (passage de la porte), parle_enthousiaste (salon), parle_explique (ETF et ETC), parle_inquiet puis danse_parle_prudent (conclusion).

Deux clips à générer dans Gemini (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_approuve] « Action: he listens, then nods slowly two or three times with a warm, approving smile, as if saying "good choice", and gives a small thumbs up with one hand at chest height before going back to the neutral pose. His feet stay planted on the ground. He does not talk. »

[classique_haussement] « Action: he raises both shoulders and opens both palms upward at chest height in a gentle, slightly amused shrug, eyebrows raised, as if saying "that's how it was", then lowers his hands back to the neutral pose. Both hands stay inside the frame. His feet stay planted on the ground. He does not talk. »

## 6. Chiffres retenus et sources

### Années 1990
- Livret A à 4,5 % du 16/05/1986 au 28/02/1996, puis 3,5 % au 01/03/1996, 3 % au 16/06/1998, 2,25 % au 01/08/1999 : barèmes IPP (références au JO), https://www.ipp.eu/baremes-ipp/taxation-du-capital/taxation_capital.epargne.livret_a/table
- Inflation annuelle moyenne : 3,4 % en 1990, 1,6 % en 1994, 1,2 % en 1997, 0,5 % en 1999 : Insee, Tableaux de l'économie française 2017, https://insee.fr/fr/statistiques/2569404?sommaire=2587886
- PEL à 6 % depuis 1986, 5,25 % en février 1994 (pour mémoire, non utilisé à l'écran) : https://www.moneyvox.fr/livret-a/taux-interet.php
- Ordre de bourse rémunéré par une commission au guichet bancaire et un courtage de la société de bourse ; courtages libéralisés au 01/07/1989, minimum réglementé de 10 F avant : question écrite AN n° 12898 du 15/05/1989, https://questions.assemblee-nationale.fr/dyn/9/questions/QANR5L9QE12898.pdf
- Plus de 1 % du montant de l'ordre, avec un minimum de 20 € et plus, quand il fallait passer par son agence bancaire : dossier « Comment profiter des meilleurs tarifs des courtiers en ligne », 13/11/2010, https://www.boursedirect.fr/pdf/Comparatif_JDF_2010.pdf (rétrospective, année non précisée).
- Minitel 3615 facturé à la minute (1,23 F HT) ; en 1997, le courtier en ligne se présentant comme le moins cher facturait 0,65 % HT : prospectus Bourse Direct, novembre 1999, https://www.boursedirect.fr/pdf/bd_af_990000.pdf
- Impôt de bourse : 0,3 % des transactions sous 153 000 €, 0,15 % au-delà, supprimé par la loi de finances pour 2008 : https://www.lafinancepourtous.com/2012/01/26/suppression-de-l-impot-de-bourse et question écrite AN n° 12512 (13e législature).
- Premier ETF coté à Paris : Master Share CAC 40 de Lyxor, lancé le 22/01/2001 sur le segment NextTrack : Revue Banque, https://www.revue-banque.fr/binrepository/0000000000000000000_RB03104_MG105106748.pdf ; Euronext, communiqué des 10 ans des ETF, 28/01/2011.

### Aujourd'hui
- Livret A à 1,7 % depuis le 01/08/2026 : https://www.info.gouv.fr/actualite/augmentation-du-taux-du-livret-a-a-compter-du-1er-aout-2026
- Inflation : + 2,9 % sur un an en novembre 2026 (estimation provisoire du 27/11/2026) : Insee, https://insee.fr/fr/statistiques/9161375
- Frais de courtage au 15/01/2026 : ordre de 1 000 € à 4,90 € en moyenne en PEA dans les banques de réseau, 1,50 € chez les néo-brokers ; frais de transaction plafonnés à 0,50 % en PEA ; trois intermédiaires en ligne sur sept gratuits en plan programmé, souvent sur les ETF : AMF, Lettre de l'Observatoire de l'épargne n° 65, avril 2026, https://www.amf-france.org/sites/institutionnel/files/private/2026-04/loe-65_1.pdf
- ETF Monde éligibles au PEA à 0,20 % de frais courants annuels : https://www.francetransactions.com/etf-pour-pea (à confirmer sur les documents d'informations clés des émetteurs).
- ETF, définition : AMF, « Ce qu'il faut savoir sur les ETF avant d'investir ».
- ETC et risque de contrepartie pouvant atteindre 100 % de la valeur du produit pour les ETN et les ETC : Amundi, « La famille des produits négociés en bourse », https://www.amundietf.fr/pdfDocuments/fundamentals_fr_la-famille-des-produits-negocies-en-bourse.pdf

### Écarté
- France Télécom 1997 (182 F pour le public, 219 € en mars 2000, 10,47 € deux ans plus tard) : retiré par Nicolas le 06/12.

## 7. Points à vérifier avant la voix et le rendu
- « Plus de mille entreprises » : contrôler le nombre de composantes sur la fiche MSCI World du mois.
- Inflation de novembre 2026 : chiffre définitif de l'Insee le 11/12 (provisoire 2,9 %) ; régénérer la phrase si le chiffre change.
- Frais des ETF Monde PEA : confirmer 0,20 % sur les documents des deux émetteurs.
- Transcription de la voix vérifiée contre ce script dès réception (chiffres dits à la voix identiques à l'écran).

## 8. Suite du travail
Prompts Gemini des décors (fait) ; décors et voix déposés par Nicolas ; intégration de la voix et des décors ; maquettes à valider avant tout rendu ; rendu complet et vérification ; couverture, description TikTok, légende Instagram, sources du premier commentaire ; commit et push, puis roadmap (artefact EaRZLV81jk3EdfSYcU4t42, collection videos).
