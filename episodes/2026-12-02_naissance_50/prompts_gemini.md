# Prompts Gemini : et si tes parents avaient placé 50 € par mois à ta naissance ? (vidéo du 02/12/2026, v2)

Le bocal qui grandit avec l'enfant né en 2001 : chambre de bébé, chambre d'enfant (pluie puis soleil), chambre d'ado, premier appartement. Six décors vidéo plus une image de référence. Aucun objet de jeu d'argent : pas de jetons, de roulette, de cartes, de dés ni de machine. Le nom entre crochets est le nom de fichier à me renvoyer. Dépose les décors dès qu'ils sont prêts : l'affinage (Real-ESRGAN puis 60 i/s) prend environ 2 h 30 pour six décors.

## Étape 0 : image de référence du bocal (Gemini image, 9:16)

Pour que le bocal soit le même d'un décor à l'autre, génère d'abord une image fixe, puis donne-la comme image de départ (ou de référence) à Veo pour chaque décor.

[ref_bocal] « A single large clear glass kitchen jar with a wide, flat, mirror-polished brass screw lid, half filled with shiny gold coins, standing on a deep glossy varnished honey-wood surface, seen straight on at eye level, centered in the frame. Golden reflections of the coins on the varnish. Plain warm cream background. 1930s rubber hose cartoon style, hand-painted gouache, Fleischer and early Disney Technicolor palette, soft film grain. Native vertical 9:16. No characters, no people, no text, no letters, no numbers, no labels on the jar, no logos. »

## Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt de décor :

```
Style: 1930s rubber hose cartoon background, hand-painted gouache, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral, cream, honey wood, polished brass, shiny gold coins), soft film grain. The glass jar with the flat polished brass lid is the same as in the reference image. Native vertical 9:16 video. No characters, no people, no text, no letters, no numbers, no labels, no logos, no signs, no posters with writing, no playing cards, no dice, no gambling chips, no slot machines. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly plain (information panels will be added there).
```

1. [decor_bebe] (accroche, méthode) : « A cozy 1930s nursery in warm late-afternoon light: a white wooden cradle with a soft blanket on the left, teal and cream floral wallpaper, a window with lace curtains and a slow sunbeam with floating dust motes. On the right, a low chest of drawers with a deep, mirror-glossy lacquered top, and on it a small version of the glass jar holding only a few gold coins. The camera very slowly pushes in toward the jar. Keep the free part of the chest top, next to the jar, calm and well lit: a character will stand there. »

2. [decor_enfant_pluie] (8 ans, le creux de 2009) : « A 1930s child's bedroom on a rainy evening: a small bed with a patchwork quilt, a wooden toy train on the floor, a rocking horse, a school satchel hanging on a chair. Rain streaks slowly down the window, cool blue light from outside mixed with a warm bedside lamp. On a glossy varnished wooden desk in the middle ground, the glass jar, bigger than in the nursery but only a quarter full of gold coins, raindrop reflections sliding on its glass. The camera stays almost still, with a very slow push in toward the jar. No lightning. Keep the desk top next to the jar calm: a character will stand there. »

3. [decor_enfant] (10 ans, le bocal est remonté) : « The same 1930s child's bedroom on a bright sunny morning: the same bed, toy train and rocking horse, sunlight pouring through the window, dust motes floating. On the same glossy varnished wooden desk, the same glass jar, now half full of gold coins that sparkle softly in the sun. The camera very slowly pushes in toward the jar. Keep the desk top next to the jar calm and well lit. »

4. [decor_ado] (18 ans) : « A 1930s teenager's bedroom in warm afternoon light: a bookshelf full of books, a wooden radio, a tennis racket and a school pennant without any writing on the wall, a globe on a big glossy varnished study desk. On the desk, a taller glass jar with a polished brass lid, two thirds full of gold coins. The camera very slowly tracks sideways and pushes in toward the jar. Keep the desk top next to the jar calm and well lit: a character will stand there. »

5. [decor_appart] (25 ans, le grand bocal, la courbe) : « A young adult's first apartment in the 1930s style, warm golden evening light: a small sofa, a potted plant, a record player, big window with a city skyline of rooftops at sunset. In the foreground, a round dining table with a deep, mirror-glossy varnished top, and on it a huge glass jar with a polished brass lid filled to the brim with shiny gold coins, glowing in the light. The camera very slowly pushes in toward the jar. Keep the table top in front of the jar calm and well lit: a character will stand and sit there. »
   Pour la chute (scène 9), une seconde prise avec la même consigne mais « at dusk, deep blue sky with the first stars over the rooftops, a warm table lamp switched on next to the jar » : [decor_appart_soir].

6. [decor_robinet] (la rente), avec decor_appart ou ref_bocal en référence : « Close view of the huge glass jar filled with gold coins on the glossy varnished round table of the apartment. Near its base, a small polished brass tap has been fitted to the jar; one by one, slowly and regularly, a single gold coin drops from the tap into a small white porcelain teacup on a saucer, with a soft glint of light. The camera very slowly pushes in. The level in the big jar does not change. »

## Mister Coin

Banque existante, sans répéter le même geste deux fois de suite : parle_question (accroche), parle_explique (méthode), parle_inquiet (2009), danse_parle_compte (10 ans), parle_enthousiaste (18 et 25 ans), joie (silence après « si tu retires tout »), parle_compte_doigts (depuis 2024, assis au bord de la table), parle_confidence puis pouce (rente), danse_parle_prudent (chute). Le saut sur le couvercle est fait en code (classique_saut_place).

Clip facultatif, s'il te reste du temps (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_sueur] « He looks at something in front of him, his eyes go wide, a drop of sweat appears on his forehead, he pulls out a handkerchief and wipes his forehead, then puts it away with a relieved sigh, ending in the neutral pose. He does not talk. » (silence après « Il fallait tenir » ; sinon j'utilise choc)
