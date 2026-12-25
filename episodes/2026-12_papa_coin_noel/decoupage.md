# Découpage et personnages : Papa Coin, le cadeau de Noël

Version du 22/12/2026, à valider. Script : script.md. Prompts : prompts_gemini.md.

## Exceptions décidées pour cet épisode (19/12)
Vrai dessin animé : chaque plan est une scène animée par Veo avec les personnages dedans (image clé Gemini, puis clip Veo). Pas de Mister Coin incrusté par `coin_integration.py`, pas de taille constante (il grandit, et la caméra se rapproche quand l'histoire le demande). Tout le reste des règles tient : 9:16 natif, sous-titres mot à mot toujours lisibles, aucun texte généré par Veo, aucun logo, maquettes validées avant tout rendu.

## Méthode de fabrication proposée : Flow
Flow (labs.google/flow) est l'atelier de cinéma de Google, compris dans ton abonnement : il utilise les mêmes modèles (Nano Banana Pro pour les images, Veo 3.1 pour les vidéos) que l'application Gemini, mais range tout par projet et donne trois outils qui comptent ici :
- « Frames » : on fournit l'image de début et l'image de fin d'un plan, Veo anime entre les deux. C'est ce qui tient le mieux la cohérence (le plan arrive exactement où on veut) et ce qui évite que Veo invente un objet, comme l'enveloppe.
- « Ingredients » : jusqu'à trois images de référence (nos planches de personnages) pour garder les mêmes visages d'un plan à l'autre.
- « Extend » : prolonger un plan en gardant la continuité, utile pour la scène 2.
Les vidéos se font en 9:16. Si Flow te gêne, tout reste faisable dans l'application Gemini (image jointe comme point de départ), avec un peu moins de contrôle sur la fin des plans.

Ordre : 1) planches des personnages (Gemini ou Flow, images) ; 2) images clés de début et de fin de chaque plan, avec les planches jointes ; 3) Veo en « Frames ». On commence par le plan test (plan 3), on juge, puis on lance le reste.

## Cadrage commun à tous les plans
- Les visages restent dans la moitié haute de l'image ; le bas (environ le dernier tiers) reste calme (tapis, plancher, neige) : les sous-titres y vont.
- Exception de mise en page à valider : sans Mister Coin incrusté en bas, je descends les sous-titres vers y ≈ 1380 à 1460 (au-dessus de la limite y = 1500), au lieu de y ≈ 1040, pour ne jamais passer sur un visage.
- Mouvements de caméra lents et uniques par plan (un travelling ou rien), jamais deux mouvements à la fois.
- Son de Veo coupé au montage (on garde éventuellement le froissement du papier s'il est propre).

## Les personnages (planches de référence à générer d'abord)
Tous dans le style exact de Mister Coin : rubber hose 1930, contour épais brun foncé, aplats dorés avec ombrage doux, petites étoiles gravées sur la tranche, gants blancs. Les décors, eux, sont peints à la gouache avec de la profondeur (Technicolor des années 1930), pas en aplats.

1. Papa Coin en 2012 (la quarantaine) : pièce un peu plus grande et plus épaisse que Mister Coin (environ 1,2 fois son diamètre), or bronze patiné, quelques rayures sur la tranche, mêmes étoiles ; lunettes rondes cerclées de métal, sourcils et grosse moustache gris-brun, sourire bienveillant ; pas de chapeau ni de nœud papillon ; écharpe de laine vert sapin ; bras et jambes rubber hose bronze-or, gants blancs, pantoufles en cuir brun.
2. Papa Coin en 2026 (grand-père) : la même planche vieillie : moustache et sourcils blancs, patine plus marquée, une canne en bois, même écharpe. Généré à partir de la planche 1 validée.
3. Bébé Coin (Mister Coin à sept ou huit ans) : petite pièce d'or neuve et très brillante (environ 0,6 fois le diamètre de Mister Coin), même or, mêmes étoiles, même dessin de visage mais plus jeune (yeux plus grands, joues rondes et rosées) ; pas de chapeau ; écharpe de laine rouge ; bras et jambes courts, gants blancs, petites chaussures brunes. Le haut-de-forme n'apparaît qu'à l'âge adulte : c'est le signe qu'il est devenu Mister Coin.
4. L'enfant de Mister Coin (un tout-petit, 2026) : minuscule pièce (environ 0,4 fois), or un peu plus pâle et rosé pour ne pas le confondre avec Bébé Coin, grands yeux curieux ; bonnet à pompon et moufles bleu ciel à la place des gants ; démarche de tout-petit.
5. Mister Coin adulte : notre référence `mister_coin/veo/classique_reference_marges_16x9.jpg`, sans changement.

Décision de Nicolas (24/12) : Papa Coin 2026 garde le haut-de-forme de sa planche (`planche_papa_2026.jpg`). On le distingue de Mister Coin par la moustache blanche, les lunettes, l'écharpe verte et la canne.

Images reçues le 24/12 : p02 est un recadrage de p03_debut (même salon que le plan test). Le salon de 2012 est celui du plan test (p02 à p05) ; le salon en rondins sert ensuite (p06, p07, p11, p12). La toise a trois âges au lieu de quatre : 2012, 2019, 2026 (p08_a, p08_b, p08_d). À retoucher : bonnet bleu sur p08_a et p08_b, salon de p04 et p05.

Décision de Nicolas (25/12) : le plan 8 n'est pas une vidéo. Les trois photos de la toise (2012, 2019, 2026) s'enchaînent avec l'éclat de lumière (`montage/toise.py`).

Contrôle des clips (25/12) : p01, p05, p10, p13 bons ; p02 réparé (lunettes, `montage/p02_ok.mp4`) ; p07 réparé et coupé à 3,35 s (`montage/p07_ok.mp4`) ; p12 à utiliser à partir de 3,5 s ; p06, p09 et p11 à refaire en mode Frames. Les saisons de p06 seront faites au montage, dans les vitres seulement.

Montage (25/12) : `montage/plan.py` règle tout (temps, voix, sous-titres), `son.py` la bande son, `video.py` l'image, `bonnet.py` et `reparer.py` les retouches. Voix de Nicolas dans `audio/`, avec « Joyeux Noël à vous tous » en fin. Aperçu envoyé, rendu final après validation.

Rendu final (25/12) : `hd.py` (images utiles, agrandissement), `rife.py` (interpolation), `titre3d.py` (lettres d'or enneigées), `tranches.sh` (rendu par tranches), puis assemblage avec `mix.wav`. p03 vient du fichier 720p, le 1080p de Flow tremblait.

## Les plans (13 plans de 4 à 8 s, environ 75 à 80 s au total)
Les durées sont indicatives ; je les recale sur la voix réelle. Chaque plan Veo dure 8 s, je n'en garde que la partie propre.

Scène 1 : Noël 2012
- Plan 1 (5 s), extérieur nuit : petite maison sous la neige, fenêtres dorées, sapin derrière la vitre, travelling avant lent vers la fenêtre. Voix : « Noël deux mille douze. Dans une petite maison pleine de lumière, »
- Plan 2 (6 s), le salon : sapin, cheminée, Papa Coin dans son fauteuil, Bébé Coin à genoux sur le tapis devant un gros paquet rouge, il trépigne d'impatience. Voix : « Bébé Coin n'attendait qu'une chose : une console de jeux. »
- Plan 3 (7 s), PLAN TEST : même salon, plan un peu plus serré. Bébé Coin déchire le papier, découvre une enveloppe kraft vierge, son sourire s'efface, moue, « Ohhh… ». Papa Coin sourit derrière lui. Pas de voix du narrateur.
- Plan 4 (4 s), insert : l'enveloppe dans ses petites mains gantées. L'étiquette « 100 actions Nvidia » est posée au montage, en écriture manuscrite lisible. Voix : « Mais son père lui avait offert… cent actions Nvidia. »
- Décision de Nicolas (24/12) : le clip `plans/p03.mp4` est gardé en entier, sans coupe, avec son petit « oh » ; le gros plan de l'enveloppe (plan 4) vient après.
- Plan 5 (5 s), Papa Coin se penche vers son fils, une main sur sa petite épaule, et dit sa réplique. Plan rapproché sur Papa Coin, bouche lisible. « Ne t'en fais pas, fils. Tu me remercieras plus tard. »

Scène 2 : la patience
- Plan 6 (8 s), même salon, le soir : Papa Coin sous la lampe, un journal sans écriture lisible et un carnet ; derrière la fenêtre, les saisons défilent (neige, fleurs, soleil, feuilles mortes). Voix : « À l'époque, Nvidia fabriquait surtout des cartes graphiques pour les jeux vidéo. Son père y croyait. »
- Plan 7 (8 s), tempête de neige dehors, les volets battent, la lampe vacille doucement ; Papa Coin, d'abord soucieux, referme le carnet, sourit et range l'enveloppe dans une vieille boîte à biscuits en fer. Voix : « Il y a eu des hivers rudes : deux fois, l'action a perdu plus de la moitié de sa valeur. Il n'a rien vendu. » À l'écran, discret : « 2018 : moins 56 % », « 2022 : moins 66 % ».

Scène 3 : le temps
- Plan 8 (7 s), la toise : le chambranle d'une porte avec des traits de crayon. Quatre images fixes au même cadrage, Bébé Coin à 8 ans, à 13 ans, à 18 ans, puis Mister Coin adulte qui pose son haut-de-forme, reliées par la transition « éclat de lumière ». Les années (2012, 2017, 2022, 2026) s'écrivent au montage à côté des traits. Voix : « Les années ont passé. Le petit a grandi. Aujourd'hui, on l'appelle Mister Coin. »

Scène 4 : la boîte
- Plan 9 (7 s), le grenier de la maison familiale, matin de Noël 2026, lumière d'une lucarne : Mister Coin ouvre la vieille boîte en fer, souffle la poussière, découvre l'enveloppe jaunie. Voix : « L'action a été divisée deux fois : les cent sont devenues quatre mille. »
- Plan 10 (8 s), Mister Coin tient l'enveloppe, les yeux brillants ; à côté de lui, une plaque de verre (notre signature) : « 100 actions » → « 4 000 actions », puis « 1 225 $ en 2012 » → « 528 402 € aujourd'hui », « hors dividendes » en petit. Voix : « Cet automne encore, elle a perdu la moitié de sa valeur. Et pourtant, ce cadeau d'un peu plus de mille dollars vaut aujourd'hui environ un demi-million d'euros. » Puis 2 à 3 s de silence ému, sourire.

Scène 5 : Noël 2026
- Plan 11 (7 s), le même salon qu'en 2012 (même fauteuil, même cheminée, sapin) : Papa Coin grand-père dans son fauteuil, Mister Coin à genoux tend à son tout-petit une enveloppe (« Pour plus tard », au montage). Voix : « Noël deux mille vingt-six. Le plus beau cadeau de son père, ce n'était pas l'argent. »
- Plan 12 (5 s), le tout-petit attrape l'enveloppe et rit ; Mister Coin et Papa Coin échangent un regard. Voix : « C'était le temps… et l'envie de le transmettre. »
- Plan 13 (5 s), extérieur, la maison sous la neige, travelling arrière lent (le miroir du plan 1). Voix : « Et toi, qu'est-ce que tu aimerais transmettre ? » Mention en bas, discrète.

## Ce qui se fait au montage, jamais dans Veo
Étiquettes « 100 actions Nvidia » et « Pour plus tard », années de la toise, chiffres de la plaque de verre et des hivers, sous-titres, mention finale. Aucun logo Nvidia, aucune marque de console.

## Points de vigilance que je vérifierai image par image
Visages identiques d'un plan à l'autre (en particulier Papa Coin entre 2012 et 2026), même salon en 2012 et en 2026, mains et objets qui ne se déforment pas pendant le déchirement du papier, aucune lettre ni pseudo-écriture (journal, carnet, enveloppe, calendrier), pas de bandes noires en début de plan.
