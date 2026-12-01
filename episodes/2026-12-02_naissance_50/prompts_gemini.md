# Prompts Gemini : et si tes parents avaient placé 50 € par mois à ta naissance ? (vidéo du 02/12/2026)

Cinq décors autour d'un bocal de pièces qui grandit, dans une maison 1930. Aucun objet de jeu d'argent : pas de jetons, de roulette, de cartes, de dés ni de machine. Le nom entre crochets est le nom de fichier à me renvoyer. Dépose les décors dès qu'ils sont prêts : l'affinage (Real-ESRGAN puis 60 i/s) prend environ 2 h pour cinq décors.

## Étape 0 : image de référence des bocaux (Gemini image, 9:16)

Pour que les décors montrent les mêmes bocaux, génère d'abord une image fixe, puis donne-la comme image de départ à Veo pour decor_etagere, decor_etagere_pluie et decor_robinet.

[ref_bocaux] « A long, deep, glossy varnished honey-wood shelf in a cozy 1930s family room, seen slightly from the side in perspective, running from the lower left toward the right. On it, four large clear glass kitchen jars with mirror-polished brass screw lids stand in a row, each one taller and fuller than the previous one: the first is small and holds only a thin layer of shiny gold coins, the second is a quarter full, the third is half full, the last one is huge and filled to the brim with gold coins. The brass lids are flat and wide, like small round stages. Warm lamp light, soft teal and cream floral wallpaper behind, golden reflections of the coins on the varnished shelf. 1930s rubber hose cartoon background, hand-painted gouache, Fleischer and early Disney Technicolor palette, soft film grain. Native vertical 9:16. No characters, no people, no text, no letters, no numbers, no labels on the jars, no logos. »

## Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt de décor :

```
Style: 1930s rubber hose cartoon background, hand-painted gouache, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral, cream, honey wood, polished brass, shiny gold coins), soft film grain. Native vertical 9:16 video. No characters, no people, no text, no letters, no numbers, no labels, no logos, no signs, no playing cards, no dice, no gambling chips, no slot machines. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly plain (information panels will be added there).
```

1. [decor_chambre] (accroche, méthode, chute) : « A cozy 1930s nursery in warm late-afternoon light: a white wooden cradle with a soft blanket on the left, teal and cream floral wallpaper, a window with lace curtains and a slow sunbeam with floating dust motes. On the right, a low chest of drawers with a deep, mirror-glossy lacquered top that reflects the light, and on it a small clear glass jar with a polished brass lid holding a few shiny gold coins. The camera very slowly pushes in toward the jar on the chest of drawers. Keep the free part of the chest top, next to the jar, calm and well lit: a character will stand there. »
   Pour la chute (scène 8), une seconde prise avec la même consigne mais « at dusk, a small warm table lamp switched on next to the jar, deep blue sky in the window » : [decor_chambre_soir].

2. [decor_etagere] (les années 2016 à 2001), avec ref_bocaux en image de départ : « The same long glossy varnished shelf with the four glass jars of gold coins, from the smallest to the huge one filled to the brim. The camera very slowly tracks sideways along the shelf, from the smallest jar to the largest, keeping the brass lids in the middle of the frame, and ends on the huge full jar. A few gold coins catch the light and sparkle softly. »

3. [decor_etagere_pluie] (le creux de 2009), avec ref_bocaux en image de départ : « The same shelf and jars on a rainy evening: rain streaks slowly down a window behind the shelf, cool blue light from outside mixed with a warm lamp, gentle reflections of raindrops on the glass jars and on the varnished wood. The camera stays almost still, with a very slow push in toward the huge jar. No lightning. »

4. [decor_robinet] (la rente), avec ref_bocaux en image de départ : « Close view of the huge glass jar filled with gold coins on the glossy varnished shelf. Near its base, a small polished brass tap has been fitted to the jar; one by one, slowly and regularly, a single gold coin drops from the tap into a small white porcelain teacup on a saucer, with a soft splash of light. The camera very slowly pushes in. The level in the big jar does not change. »

5. [decor_deux_bocaux] (le temps contre le montant) : « A 1930s dining table with a deep, glossy varnished wooden top under a warm hanging lamp. On the table, two clear glass jars with polished brass lids stand side by side with a gap between them: the one on the left is taller and fuller of gold coins than the one on the right. Teal and cream floral wallpaper, a window with lace curtains behind. The camera very slowly pushes in, keeping both jars centered. Keep the table front edge calm and well lit: a character will sit on it. »

## Mister Coin

Banque existante, sans répéter le même geste deux fois de suite : parle_question (accroche), parle_explique (méthode), danse_parle_compte (2016 à 2006, sur les couvercles), parle_enthousiaste puis joie (2001), parle_inquiet puis choc (2009), parle_confidence puis pouce (rente), parle_compte_doigts assis au bord de la table (deux bocaux), danse_parle_prudent (chute). Les sauts de couvercle en couvercle sont faits en code (classique_saut_place) : pas de clip à générer.

Clip facultatif, s'il te reste du temps (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_soupir] « He looks down, worried, his shoulders drop, he lets out a long sigh, then straightens up with a determined little nod and a brave smile, ending in the neutral pose. He does not talk. » (silence après « Il fallait tenir » ; sinon j'utilise choc)
