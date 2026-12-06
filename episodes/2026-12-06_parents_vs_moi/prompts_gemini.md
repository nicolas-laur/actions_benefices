# Prompts Gemini : comment mes parents investissaient (vidéo du 06/12/2026)

Fil rouge : une porte entre deux époques. D'un côté, l'agence bancaire et le bureau du conseiller des années 1990 ; de l'autre, un salon d'aujourd'hui. Les deux époques sont filmées dans le même rendu de film Technicolor que la vidéo « coût patron » (décors réalistes, Mister Coin cartoon intégré dedans), pour que l'écart vienne des objets et pas du style.

Une image de référence et six décors vidéo. Aucun texte, aucun chiffre, aucun logo dans les décors (ni sur le Minitel, ni sur le journal, ni sur le téléphone) : nos plaques de verre portent toutes les informations. Le nom entre crochets est le nom de fichier à me renvoyer. L'affinage (agrandissement puis 60 i/s) prend environ 2 h 30 pour six décors : dépose-les dès qu'ils sont prêts.

Mise en page imposée dans chaque décor : une surface brillante et profonde (bois verni, comptoir laqué, parquet ciré) en bas de l'image, entre 78 % et 92 % de la hauteur, avec une partie libre et bien éclairée pour Mister Coin ; le haut et le milieu assez calmes pour les plaques ; rien d'important sur le quart droit entre 52 % et 88 % de la hauteur.

## Étape 0 : image de référence de la porte (Gemini image, 9:16)

Elle fixe les deux pièces pour tous les décors suivants : sers-t'en comme image de départ de decor_porte et decor_passage, et comme image de référence des autres.

[ref_porte] « Cinematic photorealistic film still, shot on 35 mm film with a rich Technicolor look: warm saturated colors, golden highlights, deep warm shadows, gentle film grain, crisp detail. Inside a 1990s French bank branch office: dark varnished wood paneling, a beige carpeted floor, a heavy dark wooden desk on the left with a corded beige telephone and a small beige boxy computer terminal with a fold-down keyboard and a dark, blank screen. In the center of the back wall, a tall wooden door stands wide open. Through the doorway we see a completely different room, clearly from today: a bright, modern living room in soft natural daylight, light oak floor, a low walnut coffee table with a smartphone lying face down, a green plant, a large window with a city view. The contrast between the warm amber 1990s office and the bright fresh modern room is the heart of the image. LOWER PART OF THE FRAME: a deep, mirror-glossy varnished wooden floor strip runs across the whole width of the image (from about 78 % to 92 % of the image height) in front of the door, clearly reflecting the door frame and the light coming through it; its middle part, right in front of the threshold, is empty and well lit, ready for a small character to stand on. Native vertical 9:16. No people, no characters, no text, no letters, no numbers, no logos, no posters with writing, no readable screens, not an illustration, not a cartoon, not a 3D toy render. »

## Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt :

```
Style: cinematic photorealistic live-action film, shot on 35 mm film with a rich Technicolor look: warm saturated colors, deep warm shadows, golden highlights, gentle film grain, crisp detail, shallow depth of field on the background. Real materials and real light. Not a cartoon, no ink outlines, not an illustration, not a 3D toy render. Native vertical 9:16 video. No characters, no people, no hands, no text, no letters, no numbers, no logos, no signs, no posters with writing, no readable screens: every screen is dark or shows only a soft blurred glow. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly calm (information panels will be added there). The glossy surface at the bottom of the frame stays free and well lit on one side: a character will stand there.
```

1. [decor_porte] (accroche, et retour pour la question finale), avec ref_porte en image de départ : « The 1990s bank office with the tall wooden door wide open on the bright modern living room, exactly as in the reference image. Warm amber light on this side, fresh daylight pouring through the doorway and drawing a long bright patch on the glossy varnished floor. Dust motes float slowly in the light. The camera very slowly pushes in toward the doorway, staying on this side of the door. »

2. [decor_agence] (Livret A) : « A 1990s French bank branch counter seen from the customer side: a long, deep, mirror-glossy varnished wooden counter top spans the whole width of the lower part of the frame. On the counter, on the right: a small closed savings passbook with a plain dark blue cover and no writing, a wooden rubber stamp on its ink pad, a fountain pen. Behind the counter, slightly out of focus: wooden pigeonholes with paper files, a beige corded telephone, a beige desk calculator with a paper roll, a frosted glass partition, a potted plant, warm ceiling lights. The left part of the counter top is empty and well lit. The camera very slowly pushes in toward the passbook. »

3. [decor_bureau] (la bourse par le conseiller, puis les frais) : « The bank advisor's private office in the 1990s: a heavy dark wooden desk seen from the front, its deep, mirror-glossy varnished top spans the whole width of the lower part of the frame. On the desk, on the right: a beige corded telephone with a curly cord, a small beige boxy computer terminal with a fold-down keyboard and a softly glowing amber screen with no readable content, a folded broadsheet newspaper whose stock-price columns are blurred and unreadable, a cup of coffee, a desk lamp with a green glass shade. In the middle of the desk, a few printed sheets with blurred, unreadable lines lie under the lamp light. The left part of the desk is empty and well lit. Behind, out of focus: wood paneling, a tall window with half-closed blinds drawing warm stripes of light. The camera very slowly glides from the telephone toward the papers in the middle of the desk. »

4. [decor_passage] (on passe d'une époque à l'autre), avec ref_porte en image de départ : « The camera very slowly and smoothly moves forward through the open wooden door, from the warm amber 1990s office into the bright modern living room: the dark wooden door frame passes past the edges of the frame, the light changes from warm amber to fresh daylight, and the camera ends inside the modern room, facing the low walnut coffee table. One continuous movement, no cut. The glossy floor stays visible at the bottom of the frame all along. »

5. [decor_salon] (accès, frais, ETF et ETC) : « A bright, modern living room today, in soft natural daylight: a low walnut coffee table seen from the front, its deep, mirror-glossy varnished top spans the whole width of the lower part of the frame. On the table, on the right: a modern smartphone lying flat with a dark screen showing only a soft colorful blurred glow, a small stack of shiny gold coins, a small plain polished gold bar with no engraving, a ceramic coffee cup. The left part of the table top is empty and well lit. Behind, out of focus: a light grey sofa with cushions, a green plant, a large window with a soft city view, light oak floor. The camera very slowly pushes in toward the smartphone, the coins and the gold bar. »

6. [decor_salon_soir] (conclusion) : même consigne que decor_salon, avec « at dusk: the sky in the window turns deep blue and orange, a warm floor lamp is switched on, a warm pool of light on the coffee table, the gold bar and coins catch the lamp light; the camera very slowly pulls back ». Mets une image de decor_salon en référence pour garder la même pièce.

## Mister Coin

Banque existante, sans répéter le même geste deux fois de suite :
- accroche (porte) : parle_question, debout sur le parquet devant le seuil ;
- Livret A (agence) : parle_explique, debout sur le comptoir, puis approbation dans le silence ;
- bourse (bureau) : parle_compte_doigts, assis au bord du bureau, jambes pendantes ;
- frais : parle_confidence, puis haussement d'épaules dans le silence ;
- passage : saut sur place au seuil, la transition se fait au sommet du saut (jamais de dos) ;
- salon : parle_enthousiaste puis parle_explique (ETF et ETC) ;
- conclusion (salon le soir) : parle_inquiet sur le Livret A, puis danse_parle_prudent ;
- question finale (porte) : parle_question, sans blague.

Deux clips à générer (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_approuve] « Action: he listens, then nods slowly two or three times with a warm, approving smile, as if saying "good choice", and gives a small thumbs up with one hand at chest height before going back to the neutral pose. His feet stay planted on the ground. He does not talk. »

[classique_haussement] « Action: he raises both shoulders and opens both palms upward at chest height in a gentle, slightly amused shrug, eyebrows raised, as if saying "that's how it was", then lowers his hands back to the neutral pose. Both hands stay inside the frame. His feet stay planted on the ground. He does not talk. »
