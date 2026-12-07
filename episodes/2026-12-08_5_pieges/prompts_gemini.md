# Prompts Gemini : les 5 pièges qui visent ta génération (vidéo du 08/12/2026)

Fil rouge : un ponton de pêche au crépuscule. Cinq appâts dorés pendent au-dessus de l'eau, un par piège ; chacun pivote et laisse voir son hameçon. Au bout du ponton, un phare éteint qui s'allume pour les réflexes de vérification. Même rendu de film Technicolor réaliste que « coût patron » et « parents vs moi », Mister Coin cartoon intégré dedans.

Une image de référence et sept décors vidéo. Aucun texte, aucun chiffre, aucun logo dans les décors (ni sur le coffret, ni sur le parchemin) : nos plaques de verre portent toutes les informations. Rien qui évoque les jeux d'argent (pas de levier de machine, pas de jetons, pas de cartes, pas de dés, pas de roue). Le nom entre crochets est le nom de fichier à me renvoyer. L'affinage (agrandissement puis 60 i/s) prend environ 3 h pour sept décors : dépose-les dès qu'ils sont prêts.

Mise en page imposée dans chaque décor : les planches vernies et mouillées du ponton, brillantes comme un miroir, occupent le bas de l'image entre 78 % et 92 % de la hauteur, avec une partie centrale libre et bien éclairée pour Mister Coin ; l'appât pend dans le tiers gauche, à mi-hauteur (entre 40 % et 65 % de la hauteur) ; le haut et le centre restent calmes pour les plaques ; rien d'important sur le quart droit entre 52 % et 88 % de la hauteur.

## Étape 0 : image de référence du ponton (Gemini image, 9:16)

Elle fixe le lieu, la lumière et le phare pour tous les décors : sers-t'en comme image de départ de decor_ponton et comme image de référence des autres.

[ref_ponton] « Cinematic photorealistic film still, shot on 35 mm film with a rich Technicolor look: warm saturated colors, golden highlights, deep warm shadows, gentle film grain, crisp detail. A long old wooden fishing pier stretching away from the camera over a calm sea at dusk: the sky glows orange, pink and deep blue, the water is smooth and reflects the sunset. Weathered wooden posts with coiled ropes, an old brass lantern hanging from a post, softly lit. Far away at the end of the pier, on a small rocky point on the right of the horizon, a tall white and red lighthouse, its lamp still dark. Along the left side of the pier, five old wooden fishing rods lean against the railing, and from each one a fishing line hangs down with a small shiny golden lure catching the last sunlight. LOWER PART OF THE FRAME: the closest planks of the pier, wet and freshly varnished, mirror-glossy, run across the whole width of the image (from about 78 % to 92 % of the image height), clearly reflecting the sunset sky and the golden lures; their middle part is empty and well lit, ready for a small character to stand on. Native vertical 9:16. No people, no characters, no boats with names, no text, no letters, no numbers, no logos, no signs, not an illustration, not a cartoon, not a 3D toy render. »

## Décors (vidéo Veo, verticale 9:16 native, 8 s)

Bloc commun, à coller à la fin de chaque prompt :

```
Style: cinematic photorealistic live-action film, shot on 35 mm film with a rich Technicolor look: warm saturated colors, deep warm shadows, golden highlights, gentle film grain, crisp detail, shallow depth of field on the background. Real materials and real light. Not a cartoon, no ink outlines, not an illustration, not a 3D toy render. Native vertical 9:16 video. No characters, no people, no hands, no text, no letters, no numbers, no logos, no signs, no screens. Nothing that looks like gambling: no slot machine, no lever handle, no chips, no cards, no dice, no wheel. Very slow, smooth, continuous camera movement, no cuts, no flicker, no blinking lights, no shaking. Keep the upper middle of the frame fairly calm (information panels will be added there). The mirror-glossy wet varnished planks at the bottom of the frame stay free and well lit in the middle: a character will stand there. The lure hangs in the left third of the frame, at mid-height.
```

1. [decor_ponton] (accroche), avec ref_ponton en image de départ : « The fishing pier at dusk exactly as in the reference image: the five golden lures sway very gently on their lines along the left side, glinting in the last sunlight; small calm waves; the lighthouse at the far end stays dark. The camera very slowly pushes forward along the pier. »

2. [decor_appat_enveloppe] (faux conseiller) : « Close view on the same pier at dusk. Hanging from a fishing line in the left third of the frame, at mid-height: a small sealed golden envelope with a red wax seal, shiny and inviting, slowly spinning on the line. As it turns, we discover a sharp steel fishing hook fixed to its back, glinting coldly. Behind, out of focus: the sunset sea, the railing, the other lures. The camera very slowly pushes in toward the envelope. »

3. [decor_appat_parchemin] (formation au trading) : « Close view on the same pier at dusk. Hanging from a fishing line in the left third of the frame, at mid-height: a small rolled golden parchment tied with a red ribbon, like a fancy diploma with no writing on it, slowly spinning. As it turns, a sharp steel fishing hook appears through the ribbon. On the wet glossy planks below, in the background, a small neat pyramid of old gold coins stacked in layers, catching the light. The camera very slowly pushes in toward the parchment. »

4. [decor_appat_coffret] (rendement garanti) : « Close view on the same pier at dusk. Hanging from a fishing line in the left third of the frame, at mid-height: a small polished golden treasure chest with its lid slightly open and a warm golden glow coming out, no engraving, no writing, slowly spinning. As it turns, we see that the glow is empty and a sharp steel fishing hook is fixed under the chest. The camera very slowly pushes in toward the chest. »

5. [decor_appat_balance] (crypto à effet de levier) : « Close view on the same pier at dusk. Hanging from a fishing line in the left third of the frame, at mid-height: a small antique brass balance scale with two pans; one pan holds a single small gold coin, the other a big pile of gold coins. The scale slowly tips over more and more, then the big pile slides off the pan and the coins fall in slow motion toward the water. A sharp steel fishing hook hangs under the scale. The camera very slowly pushes in. »

6. [decor_appat_masque] (usurpation) : « Close view on the same pier at dusk. Hanging from a fishing line in the left third of the frame, at mid-height: an elegant golden theatre mask with a calm, trustworthy face, slowly turning on the line. When it turns, its back is hollow and dark, with a sharp steel fishing hook inside. The camera very slowly pushes in toward the mask. »

7. [decor_phare] (réflexes et question finale) : « The same pier at nightfall, seen from its middle toward the far end: the lighthouse lamp slowly comes on and its warm white beam begins to sweep slowly across the sea and over the pier, lighting the wet glossy planks in long golden strokes. The five lures now hang still, dull and harmless, their lines cut. Stars appear in the deep blue sky. The beam moves slowly and smoothly, never blinking. The camera very slowly pulls back. »

## Mister Coin

Banque existante, sans répéter le même geste deux fois de suite :
- accroche (ponton) : parle_question, debout sur les planches, puis classique_choc dans le silence après le 57 % ;
- faux conseiller : danse_parle_prudent (marche de face le long du ponton) ;
- formation au trading : parle_compte_doigts, assis au bord du ponton, jambes pendantes au-dessus de l'eau ;
- rendement garanti : parle_explique, sans silence de réaction (clip classique_non_tete abandonné le 07/12) ;
- levier : parle_inquiet ;
- usurpation : loupe_parle ;
- réflexes (phare) : parle_confidence, puis classique_pouce dans le silence ;
- question finale (phare) : parle_question, sans blague.

Un clip à générer (bloc commun renforcé de `mister_coin/veo/PROMPTS_GEMINI.md`, image `classique_reference_marges_16x9.jpg`, format 16:9) :

[classique_non_tete] « Action: he slowly shakes his head left and right two or three times with a kind, knowing half-smile, one hand raised at chest height with the index finger gently wagging "no", as if saying "that doesn't exist", then lowers his hand back to the neutral pose. Both hands stay inside the frame. His feet stay planted on the ground. He does not talk. »
