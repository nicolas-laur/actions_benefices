# Prompts Gemini et Veo : Papa Coin, le cadeau de Noël (planches et plan test)

Version du 22/12/2026. Chaque bloc est complet : un copier-coller par génération. Contexte et découpage : decoupage.md.

Ordre de travail :
1. Les planches de personnages (A1 à A4), images. A1 et A3 suffisent pour le plan test ; A2 et A4 peuvent attendre.
2. Le plan test (plan 3 : Bébé Coin ouvre son cadeau) : image de début B1, image de fin B2 tirée de B1, puis la vidéo B3.
3. Tu m'envoies les planches, B1, B2 et la vidéo : je les vérifie image par image avant qu'on lance les autres plans.

Où générer : de préférence dans Flow (labs.google/flow), qui utilise Nano Banana Pro pour les images, Omni Flash 1.2 ou Veo 3.1 Lite pour les vidéos, et permet de fixer l'image de début et l'image de fin d'un plan (« Frames »). Tout marche aussi dans l'application Gemini, avec les mêmes textes.

Nommage à me renvoyer : `planche_papa_2012.png`, `planche_bebe_coin.png`, `planche_papa_2026.png`, `planche_enfant.png`, `p03_debut.png`, `p03_fin.png`, `p03.mp4`.

## A. Planches de personnages (images, 16:9)

Image à joindre pour A1, A3 et A4 : `mister_coin/veo/classique_reference_marges_16x9.jpg` (Mister Coin), pour que le dessin soit exactement le même. Pour A2 : la planche A1 validée.

À vérifier : aucun texte ni étiquette sur la planche (Gemini aime ajouter des noms), même trait que Mister Coin, mains gantées de blanc comme Mister Coin, personnage entier sur les trois vues.

### A1. Papa Coin en 2012

```
Character model sheet, landscape 16:9, plain warm cream background (#F3E9D2), evenly lit, a small soft contact shadow under each figure and nothing else. Draw a new character in exactly the same drawing style as the attached character (Mister Coin): same 1930s rubber-hose cartoon style, same thick dark brown outlines, same flat golden colors with soft simple shading, same cartoon eyes and face design, same white cartoon gloves. The new character is Papa Coin, Mister Coin's father, about 45 years old: a slightly larger and thicker coin than the attached character (about 1.2 times his diameter), warm antique bronze-gold with a soft patina and a few tiny scratches on the rim, the same little stars engraved around the rim; round thin wire-rimmed spectacles, short grey-brown eyebrows and a bushy grey-brown walrus moustache, a gentle, kind smile; no hat, no bow tie; a forest-green knitted wool scarf loosely wrapped around the top of the coin; rubber-hose arms and legs in the same bronze-gold, white cartoon gloves, brown leather slippers instead of shoes. Layout: the same character three times in a row, full body, same size, standing: front view, three-quarter view, side view. Below them, a row of four small head-and-shoulders expressions: warm smile, tender smile with eyes half closed, amused chuckle, gentle reassuring look while talking. No text, no letters, no numbers, no names, no labels, no arrows, no color swatches anywhere on the sheet.
```

### A2. Papa Coin en 2026 (grand-père), à partir de la planche A1 validée

```
Edit the attached character sheet. Keep exactly the same character, the same layout, the same poses, the same drawing style and the same cream background. Change only his age: he is now a grandfather, fourteen years older. His moustache and eyebrows are now white, the patina on his bronze-gold coin body is a little deeper, with a few more tiny scratches on the rim. Same round wire-rimmed spectacles, same forest-green knitted wool scarf, same white gloves and brown leather slippers. In the three full-body views he now leans lightly on a simple wooden walking cane held in his right hand. Expressions row: proud smile, moved smile with a small tear, laughing softly, tender look. No text, no letters, no numbers, no names, no labels anywhere on the sheet.
```

### A3. Bébé Coin (Mister Coin à sept ou huit ans)

```
Character model sheet, landscape 16:9, plain warm cream background (#F3E9D2), evenly lit, a small soft contact shadow under each figure and nothing else. Draw the attached character (Mister Coin) as a seven-year-old child, in exactly the same drawing style: same 1930s rubber-hose cartoon style, same thick dark brown outlines, same flat golden colors with soft simple shading, same face design, same white cartoon gloves. The child is Bébé Coin: a small, brand-new, very shiny golden coin, about 0.6 times the diameter of the attached character, exactly the same golden color and the same little stars engraved around the rim; the same face but younger: bigger eyes, round rosy cheeks, a small eager smile; no hat, no bow tie; a red knitted wool scarf; short golden rubber-hose arms and legs, white cartoon gloves, small brown shoes. Layout: the same character three times in a row, full body, same size, standing: front view, three-quarter view, side view. Below them, a row of four small head-and-shoulders expressions: excited and impatient with sparkling eyes, very disappointed pout with an open "oh" mouth, sulking with crossed arms, shy little smile. No text, no letters, no numbers, no names, no labels, no arrows, no color swatches anywhere on the sheet.
```

### A4. L'enfant de Mister Coin (tout-petit, 2026)

```
Character model sheet, landscape 16:9, plain warm cream background (#F3E9D2), evenly lit, a small soft contact shadow under each figure and nothing else. Draw a new baby character in exactly the same drawing style as the attached character (Mister Coin): same 1930s rubber-hose cartoon style, same thick dark brown outlines, same flat colors with soft simple shading, same face design. The baby is Mister Coin's toddler, about one and a half years old: a tiny round coin, about 0.4 times the diameter of the attached character, in a paler, slightly rosy gold so that it clearly differs from the attached character, the same little stars engraved around the rim; very big curious eyes, round cheeks, a tiny happy mouth; a sky-blue knitted beanie with a white pompom and sky-blue knitted mittens instead of gloves; very short chubby golden rubber-hose arms and legs, little white socks. Layout: the same character three times in a row, full body, same size: standing a little wobbly seen from the front, sitting on the floor seen from three-quarter, side view toddling. Below them, a row of four small head expressions: delighted laugh, curious wide eyes, yawning, babbling. No text, no letters, no numbers, no names, no labels, no arrows, no color swatches anywhere on the sheet.
```

## B. Plan test : plan 3, Bébé Coin ouvre son cadeau (Noël 2012)

Ce que doit montrer le plan (7 s gardées sur 8) : dans le salon, Bébé Coin à genoux sur le tapis déchire le papier rouge d'un gros paquet, découvre une simple enveloppe kraft, son sourire s'efface et il fait la moue ; Papa Coin, assis dans son fauteuil derrière lui, sourit tendrement. Pas de texte : l'étiquette de l'enveloppe arrive au montage.

Pourquoi deux images : en donnant à Veo le début (le paquet fermé) et la fin (l'enveloppe en main, la moue), il n'a rien à inventer ; c'est ce qui limite les déformations d'objets et de mains. B2 est tirée de B1 pour garder exactement le même décor et le même cadrage.

À vérifier sur B1 et B2 : visages conformes aux planches, aucune lettre ni écriture (pas même sur l'enveloppe), le tiers bas de l'image calme (tapis), les deux personnages entiers et loin des bords.

### B1. Image de début (Gemini ou Flow, 9:16), planches A1 et A3 jointes

```
A single still frame, native vertical 9:16, from an early 1930s three-strip Technicolor cartoon short. Christmas Eve 2012 in a small, cosy family living room. Use the two attached character sheets for the characters and copy them exactly (same faces, same proportions, same colors, same scarves, same spectacles, same drawing style): Bébé Coin (first sheet: the shiny golden child coin with rosy cheeks and the red scarf, no hat) and Papa Coin (second sheet: the bronze-gold coin with spectacles, dark brown moustache and green scarf, no hat). Very important, their sizes: Bébé Coin is a small child, his coin is only half the diameter of Papa Coin's coin; even though he is closer to the camera he must clearly read as a little child next to his father. Their anatomy: each character's whole body is one single round coin, with thin rubber-hose arms and legs attached directly to the coin; there is no torso, no neck and no shoulders under the coin. One Bébé Coin and one Papa Coin only, nobody else in the room.
Composition, camera at the child's eye level, medium shot, static: in the center of the frame, slightly below the middle, Bébé Coin kneels on a thick round burgundy rug, facing the camera at three-quarter, holding on his knees a big rectangular present wrapped in glossy red paper with a wide golden ribbon and bow; his eyes sparkle, big excited smile, he is about to tear the paper. Behind him on the left, a little higher in the frame, Papa Coin sits in a deep, worn, green velvet armchair, leaning forward slightly, watching his son with a warm, knowing smile, his gloved hands resting on his knees. Behind them on the right, a red brick fireplace with a crackling fire and two knitted stockings, and next to it a Christmas tree decorated with glass baubles, tinsel and warm little candle lights. A tall window at the back shows falling snow in the blue night.
Keep both characters' faces in the upper half of the frame. The bottom third of the frame is a calm area of rug and honey-colored wooden floorboards with nothing important on it. Both characters fully visible, well inside the frame.
Style: characters in classic 1930s rubber-hose animation, thick dark brown ink outlines, flat cel colors with soft simple shading, exactly like the attached character sheets. Backgrounds hand-painted in gouache and watercolor with real depth (foreground, middle ground and background layers, like a multiplane camera), warm firelight and candlelight, soft golden highlights, deep warm shadows, rich saturated warm palette (honey wood, burgundy, forest green, gold, cream, night blue), subtle paper texture. Not 3D, not CGI, not photorealistic, not anime, not modern flat vector.
No text, no letters, no numbers, no logos, no brand names, no labels, no readable writing anywhere in the image.
```

### B2. Image de fin (édition de B1 validée, 9:16), B1 jointe

```
Edit this image. Keep exactly the same room, the same camera framing, the same light, the same colors, the same painting style, the same window, curtains, Christmas tree, fireplace, stockings, candles, lamp, armchair and rug. Papa Coin stays in the same armchair, at the same place, at the same size, in the same pose, with the same slippers. Bébé Coin stays kneeling at the same place on the rug and at the same size, still one single round coin with no torso, same red scarf, same shoes.
Change only this, a few seconds later in the same scene: the red wrapping paper has been torn off; crumpled pieces of red paper and the loose golden ribbon lie on the rug around the box. The present is now a plain open cardboard box, at the same place in front of Bébé Coin, its flaps open, clearly empty. With both white-gloved hands Bébé Coin holds up, just above the open box and below his face, one single plain brown kraft-paper envelope, flat, closed, seen from the front, about as wide as half of his coin, with absolutely nothing written or drawn on it. It does not cover his face. His big smile is gone: he looks down at the envelope, deeply disappointed like a child who did not get the toy he wanted, big round sad eyes wide open (not sleepy, no bags under the eyes), eyebrows raised in the middle, mouth a small round "oh", cheeks still rosy. Papa Coin looks at his son with a tender, amused smile, mouth closed under his moustache.
The lower third of the image stays an empty area of rug and wooden floor, except for one or two small pieces of red paper. Nobody else appears. No text, no letters, no numbers, no stamp, no logo anywhere, especially not on the envelope or on the box.
```

### B3. Vidéo (8 s, 9:16), image de début B1 et image de fin B2

Dans Flow (web) : Vidéo, Frames, 9:16, 8 s, x1. Veo 3.1 Fast et Quality ont été retirés de Flow le 05/12/2026 ; il reste Omni Flash 1.2 (3 crédits par seconde en 720p, soit 24 pour 8 s) et Veo 3.1 Lite (10 crédits, 720p). Test sur les deux, puis on garde le meilleur.

```
One single continuous shot of 8 seconds, vertical 9:16, from the start image to the end image. Static locked-off camera: no zoom, no pan, no camera movement at all, no cut. An early 1930s Technicolor cartoon short, classic hand-drawn rubber-hose animation, smooth, lively and expressive, exactly in the drawing and painting style of the two images.
Action over time:
0 to 1.5 seconds: Bébé Coin, the small golden child coin kneeling on the rug, wiggles with excitement, eyes sparkling, and grabs the golden ribbon of the red present.
1.5 to 3.5 seconds: he pulls the ribbon off and tears the red wrapping paper away with two or three big joyful gestures; pieces of red paper fall onto the rug around a plain cardboard box.
3.5 to 5 seconds: he opens the flaps of the box, leans over it, looks inside, puts both hands in and lifts out one single plain brown envelope.
5 to 6.5 seconds: he looks at the envelope, puzzled; his big smile slowly fades, his eyebrows rise in the middle, his mouth becomes a small round "oh".
6.5 to 8 seconds: he stays almost still, holding the envelope in both hands, looking down at it, sad and disappointed; his coin sinks a little, like a small sigh.
Meanwhile Papa Coin, the larger bronze coin with spectacles and moustache, stays seated in his green armchair with his hands on his knees and moves very little: he watches his son, blinks once, then his eyes half close and his smile becomes tender and amused. He does not speak and does not stand up.
The fire flickers gently, the candle flames move softly, snow falls slowly behind the window. The room, the furniture, the tree and the rug do not move or change.
Both characters keep exactly the same faces, sizes, proportions and colors during the whole shot; each body is one single rigid round coin with thin arms and legs, it never bends, stretches or melts; each has two arms and two hands in white gloves. There is only one envelope and only one box. The envelope stays completely blank.
Sound: soft rustling and tearing of paper, gentle crackling fire. No music, no voices, no speech.
No text, no letters, no numbers, no logos, no subtitles anywhere.
```

### B4. Plan 4, l'enveloppe en gros plan (image fixe, 9:16), B2 et planche A3 jointes

```
Using the attached images as references for the character, the room and the drawing style, draw a new shot of the same scene: an extreme close-up of one plain brown kraft envelope held by the two small white-gloved hands of Bébé Coin, the little golden child coin.
Vertical 9:16 image. The envelope is large, seen from its smooth front side (the side without the flap), almost facing the camera and tilted very slightly, centered horizontally and placed in the middle of the image; it fills about three quarters of the width. Its front is completely blank and empty: a clean, evenly lit surface, because a label will be added later. One gloved hand holds the left edge, the other holds the right edge, with only the thumbs in front; the thin golden rubber-hose arms go out of frame at the bottom. Exactly two hands, nothing else holding the envelope.
The character's face is not visible at all. The top quarter of the image shows only the blurred warm background of the same living room (glow of the fireplace, small lights of the Christmas tree). The bottom third is calm: a softly blurred dark red patterned rug with a few pieces of torn red wrapping paper and a bit of golden ribbon.
Same early 1930s Technicolor cartoon style as the attached images: thick dark brown outlines on the hands and the envelope, soft painted shading, gouache background, warm firelight.
No text, no letters, no numbers, no stamp, no address, no logo, no wax seal anywhere.
```

## C. Ce que je regarderai sur le plan test
Cohérence des deux visages avec les planches pendant les 8 s, mains et papier (déformations), enveloppe restée vierge, moue lisible, Papa Coin qui ne bouge pas trop, aucune lettre, aucune bande noire au début, et si le style « gouache 1930 » tient la comparaison avec nos décors Technicolor validés. Si le rendu est bon, je t'écris les prompts des 12 autres plans dans la foulée, en reprenant B1 comme image de référence du salon.
