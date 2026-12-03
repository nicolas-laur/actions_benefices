# Prompts Gemini complémentaires : Les News du 04/12/2026 (veille du jeudi soir)

Ce fichier complète `prompts_gemini.md` (qui reste la référence et dont les 10 décors sont déjà générés). Il ne contient que les décors des sujets proposés dans `compte_rendu.md` qui n'ont pas encore de fond : le krach du bitcoin et le gazole, plus une variante de couverture si tu choisis l'angle bitcoin.

Même règle que d'habitude : image fixe verticale 9:16, recadrée ensuite en 4:5 pour Instagram, donc l'essentiel au centre ; centre calme pour les panneaux de verre, bas calme avec une surface brillante en bas à gauche pour Mister Coin (il y est posé, intégré, jamais flottant), haut calme aussi. Chaque prompt inclut déjà le bloc de style commun : il suffit de le copier tel quel. Fichiers à déposer dans `fonds/src/` sous le nom indiqué. Aucun décor ne reprend un lieu des News du 13/11, du 20/11, du 27/11 (station-service comprise) ni des 10 fonds déjà faits pour le 04/12.

## Bloc de style commun (déjà inclus dans chaque prompt)

```
Style: 1930s rubber hose cartoon background, hand-painted gouache, Art Deco details, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral red, cream), soft film grain. Native vertical 9:16 image. No characters, no people, no text, no letters, no numbers, no logos, no brand names. Keep the center of the image soft and uncluttered (glass panels with text will be placed there) and the lower fifth calm, with an empty glossy surface in the lower left (a character will stand there), with calm space at the top as well. Main details on the sides.
```

## 1. fond_crypto.jpg : le bitcoin chute, la serrure qui inquiète

Idée : une chambre forte futuriste façon 1930, des pièces dorées gravées de circuits qui dégringolent un escalier, et une étrange machine à cristaux qui « écoute » la grande serrure à combinaison. Inquiétant mais pas violent : rien n'est cassé, tout vacille.

```
A mysterious 1930s Art Deco strongroom at night, lit in cold teal and warm gold: a gigantic round vault door with an ornate brass combination dial on the right, a strange retro-futuristic machine made of glowing violet crystals, copper coils and glass tubes standing in front of it as if listening to the lock, faint sparks of blue light floating in the air; on the left a grand marble staircase where a cascade of shiny golden coins engraved only with abstract circuit patterns tumbles down step after step, some coins rolling and spinning, a few landing on the polished floor; tall slim windows with a stormy moonlit sky. Style: 1930s rubber hose cartoon background, hand-painted gouache, Art Deco details, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral red, cream), soft film grain. Native vertical 9:16 image. No characters, no people, no text, no letters, no numbers, no symbols, no logos, no brand names, coins without any letter or currency sign, no explosions, no fire. Keep the center of the image soft and uncluttered (glass panels with text will be placed there) and the lower fifth calm, with an empty stretch of glossy black marble floor in the lower left (a character will stand there), with calm space at the top as well. Main details on the sides.
```

## 2. fond_gazole.jpg : le gazole qui redescend, le garage du village

Idée : un garage de mécanicien de 1930 au petit matin d'hiver, une voiture ronde qu'on fait le plein au bidon, et une route qui descend la colline vers la vallée (la baisse, sans aucun chiffre).

```
A cozy 1930s village car garage at a frosty winter dawn: a small brick workshop with a big arched wooden door wide open, inside warm lamplight, a workbench with tools, stacked red and teal fuel cans and a wall-mounted hand pump; in front, a rounded vintage cream car parked on wet cobblestones reflecting the light; on the right a long country road gently going downhill toward a misty valley with a church steeple and rooftops, a blank round road sign with an arrow pointing down the slope, bare trees with frost, a pale pink and blue sky. Style: 1930s rubber hose cartoon background, hand-painted gouache, Art Deco details, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral red, cream), soft film grain. Native vertical 9:16 image. No characters, no people, no text, no letters, no numbers, no logos, no brand names, all cans, signs and gauges blank. Keep the center of the image soft and uncluttered (glass panels with text will be placed there) and the lower fifth calm, with an empty stretch of wet shiny cobblestones in the lower left (a character will stand there), with calm space at the top as well. Main details on the sides.
```

## 3. fond_couverture_crypto.jpg : variante de couverture (angle bitcoin)

À utiliser seulement si tu choisis le titre « Le bitcoin s'effondre 😱 » ; sinon la rue d'Omaha déjà générée (`fond_couverture.jpg`) reste la bonne couverture pour une semaine d'hommage à Buffett. Pas de kiosque (déjà utilisé les semaines précédentes) : une terrasse de café Art déco au petit matin, où Mister Coin lit le journal en bas à gauche (pose `lit_journal_v2_titre`).

```
An elegant 1930s Art Deco café terrace on a city square at early morning: round marble tables with steaming coffee cups, folded blank newspapers stacked on a wicker chair, a striped teal and cream awning, wrought-iron lamps still glowing, a tall clock tower without numbers in the background, and above the rooftops a dramatic sky where a cloud of shiny golden coins engraved with abstract circuit patterns falls slowly like autumn leaves, glinting in the first sun rays; wet pavement reflecting the gold. Style: 1930s rubber hose cartoon background, hand-painted gouache, Art Deco details, Fleischer and early Disney Technicolor palette (warm yellows, teal, coral red, cream), soft film grain. Native vertical 9:16 image. No characters, no people, no text, no letters, no numbers, no symbols, no logos, no brand names, newspapers blank, coins without any letter or currency sign. Keep the upper center calm for a big title, the center soft and uncluttered, and an empty stretch of shiny wet pavement in the lower left (a character reading a newspaper will stand there). Main details on the sides.
```

La diapo de fin reprend le fond de couverture retenu : rien à générer.
Si Gemini dessine malgré tout un symbole monétaire ou des chiffres sur les pièces, je les efface à l'affinage (aucun symbole de marque ou de cryptomonnaie ne doit rester).
