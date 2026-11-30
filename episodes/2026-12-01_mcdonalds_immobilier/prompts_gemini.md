# Prompts Gemini : McDonald's, un empire immobilier (vidéo du 01/12/2026)

Sept décors autour d'un burger géant de dessin animé, sans aucune marque. Le nom entre crochets est le nom de fichier à me renvoyer. Dépose les décors dès qu'ils sont prêts : l'affinage (Real-ESRGAN puis 60 i/s) prend environ 2 h 20 pour sept décors, à lancer au plus tard ce soir pour une sortie mardi.

## Étape 0 : l'image de référence du burger (Gemini image, 9:16)

Pour que le même burger apparaisse dans les quatre décors qui le montrent, génère d'abord une image fixe, puis donne-la comme image de départ à Veo pour decor_comptoir, decor_burger_ouvre, decor_burger_coupe et decor_registre.

[ref_burger] « A giant cartoon hamburger, as tall as a small cabinet, sitting on a large white porcelain plate on a long, mirror-glossy varnished honey-wood diner counter in a 1930s diner. Plump golden sesame bun, wavy green lettuce, a melted yellow cheese slice, a thick patty, bottom bun. The counter top in front of the plate is wide, empty and very glossy, reflecting the warm light. Background: cream and coral tiles, a polished brass coffee urn, a round wall clock without numbers, warm pendant lamps. 1930s rubber hose cartoon background, hand-painted gouache, Fleischer and early Disney Technicolor palette, soft film grain. Native vertical 9:16. No characters, no people, no text, no letters, no numbers, no logos, no arches, no brand colors combination of red and yellow on signs. »

## Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt de décor :

```
Style: 1930s rubber hose cartoon background, hand-painted gouache, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral, cream, honey wood, polished brass), soft film grain. Native vertical 9:16 video. No characters, no people, no text, no letters, no numbers, no logos, no signs, no arches. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly plain (information panels will be added there). Keep the lower third calm and glossy: a small character will stand there.
```

1. [decor_comptoir] (accroche), avec ref_burger en image de départ : « The 1930s diner counter with the giant closed hamburger on its porcelain plate, slightly left of center. Steam rises gently from the brass coffee urn. The camera very slowly pushes in toward the burger along the mirror-glossy varnished counter, which stays wide and empty on the right side of the plate. »

2. [decor_burger_ouvre] (le réseau), avec ref_burger en image de départ : « Close view of the giant hamburger on its plate. The top sesame bun slowly lifts up by itself, like a lid rising on a gentle spring, and stays floating above. Under it, instead of the patty, a small square of green lawn with a tiny 1930s roadside restaurant building, a white picket fence and a little brass key planted in the lawn, all lit by a warm glow coming out of the burger. The camera very slowly tilts down toward it. The glossy counter stays visible at the bottom. »

3. [decor_burger_coupe] (exemple du Royaume-Uni, puis les loyers), avec ref_burger en image de départ : « The same giant hamburger cut cleanly in half, seen from the side as a perfect cross-section, like a geology diagram: top sesame bun, wavy lettuce, a melted cheese layer, then instead of meat a thick layer of brown soil with stones, a concrete foundation and the cellar of a tiny restaurant building sitting on top, then the bottom bun. Each layer is clearly separated, with a flat face. The plate is glossy white porcelain with a wide rim. The camera very slowly tilts down from the top bun to the soil layer. Warm diner light. »

4. [decor_balance] (la marge) : « On the same 1930s diner counter, a large antique balance scale in mirror-polished brass, with two shallow pans: the left pan sits low, piled high with shiny gold coins, the right pan sits high with only a few coins. The scale moves very slightly and stays tilted to the left. The wide wooden base of the scale is flat and varnished. Cream and coral tiles behind, warm pendant lamps. The camera very slowly pushes in. »

5. [decor_bureau_cles] (Sonneborn) : « A 1930s real-estate office: a large mahogany desk with a mirror-glossy varnished top, a green banker's lamp, rolled blueprints, a brass stamp, and on the wall behind a big wooden key board with dozens of brass keys hanging on little hooks, next to a framed street map pinned with tiny round brass pins. Late-afternoon light through venetian blinds draws soft stripes. The camera very slowly pushes in toward the desk, which stays wide and empty in the lower third. »

6. [decor_maquette] (le parc) : « A large architect's model table seen from slightly above, with a glossy dark lacquered surface: a miniature town of dozens of tiny identical 1930s roadside restaurant buildings, each on its own small square of green lawn with a white fence, laid out along little streets. A clear, glossy, empty avenue runs straight through the middle toward the camera. Warm spotlights from above. The camera very slowly travels backward along the empty avenue, revealing more and more tiny buildings. »

7. [decor_registre] (leçon et question), avec ref_burger en image de départ : « The same 1930s diner counter in warm evening light: the giant closed hamburger on its plate on the left, and on the right a huge open leather-bound ledger with thick cream pages covered in neat columns of pencil lines and little bar sketches, no readable writing. A brass desk lamp lights the ledger. The camera very slowly pushes in toward the ledger. The glossy counter in front stays wide and empty. »

## Mister Coin

Banque existante, sans répéter le même geste deux fois de suite : parle_confidence (accroche), parle_explique (réseau), parle_compte_doigts (assis au bord de l'assiette), danse_parle_billets (loyers), choc (silence), loupe_parle (assis au bord du socle de la balance), pouce (silence), danse_parle_prudent (Sonneborn), danse_parle_swing (marche dans la maquette, joué vers l'avant), parle_question (fin). Aucun nouveau clip indispensable.

Clip facultatif, si tu as le temps (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_cles] « He pulls a big ring of brass keys out from behind his back, jingles it proudly next to his face with a smug little smile, then hides it behind his back again and ends in the neutral pose. He does not talk. » (pendant le silence après « vingt-six milliards d'euros dans ses comptes », à la place d'un geste déjà vu)
