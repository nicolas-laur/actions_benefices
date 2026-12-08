# Prompts Gemini : comment savoir si une action est intéressante ? (vidéo du 09/12/2026)

Fil rouge : le bureau d'enquêteur du Black Friday (25/11), repris tel quel. Le plan existant `decor_enquete` sert à l'accroche et à la question finale ; trois nouveaux plans du même bureau accueillent les démonstrations (calculs et graphique du cours). Mister Coin cartoon intégré dedans, comme d'habitude.

Image de référence à joindre à chaque prompt : `references/ref_bureau_enqueteur.jpg` (première image du plan existant). Elle fixe le lieu, les couleurs (murs bleu-vert, lampe de banquier verte, laiton, bois verni, ciel rose du soir dans la fenêtre cintrée) et le rendu peint. Les nouveaux plans doivent avoir l'air tournés dans la même pièce, à la même heure.

Aucun texte, aucun chiffre, aucun logo dans les décors (fiches, registre, tableau noir restent vierges) : nos plaques de verre portent toutes les informations. Rien qui évoque les jeux d'argent (pas de jetons, de cartes, de dés, de roue). Le nom entre crochets est le nom de fichier à me renvoyer. L'affinage (agrandissement puis 60 i/s) prend environ 1 h 30 pour trois décors : dépose-les dès qu'ils sont prêts.

Mise en page imposée dans chaque nouveau plan : une surface en bois verni ou en laiton poli, brillante, court sur toute la largeur entre 78 % et 92 % de la hauteur de l'image, avec une partie centrale libre et bien éclairée (Mister Coin s'y tient debout ou assis au bord, jambes pendantes) ; le haut et le centre de l'image restent calmes et peu chargés (plaques de verre) ; rien d'important sur le quart droit entre 52 % et 88 % de la hauteur. Caméra quasi fixe : pas de montée ni de descente, sinon la surface sous Mister Coin sort du cadre.

## Bloc commun (vidéo Veo, verticale 9:16 native, 8 s), à coller à la fin de chaque prompt

```
Style: exactly the same room, colors, lighting and painted look as the reference image: a cozy 1930s detective office painted in soft gouache with Technicolor warmth (teal-green walls, cream paper, polished brass, warm varnished wood, green banker's lamp glow, pink and orange evening sky through an arched window), soft film grain, crisp detail. Native vertical 9:16 video. No characters, no people, no hands, no text, no letters, no numbers, no logos, no writing on any paper. Very slow, smooth, continuous camera movement, almost static, no vertical tilt, no cuts, no shaking, no flicker. Keep the upper and middle part of the frame calm and uncluttered (information panels will be added there).
```

## 1. [decor_liege] : le tableau d'enquête (calculs 1, 2 et 4)

« Close-up of the large cork board from the reference image, hanging on the teal-green wall of the 1930s detective office, filling most of the frame: five blank cream paper cards pinned with brass pins, spread out with wide empty spaces between them, linked by thin red strings, a small brass magnifying glass hanging from a nail at the edge. Directly under the cork board, a long polished dark wooden wall shelf with a thin brass edge runs across the whole width of the image, glossy like a mirror, reflecting the warm lamp light; its middle part is completely empty and well lit, ready for a small character to stand on. Warm glow of the green banker's lamp from the right, soft evening light from the window on the left. The camera very slowly slides sideways from left to right along the board. »

## 2. [decor_registre] : le bureau de près (calculs 3 et 5)

« Close-up of the polished wooden detective desk from the reference image, seen from the front at desk height: on the back of the desk, a large open ledger with blank cream pages, a 1930s brass mechanical adding machine with plain round keys without any markings, a fountain pen, a brass pocket watch lying open, a small stack of blank paper receipts tied with a red string, the green banker's lamp glowing on the right. The front edge of the desk is deeply varnished and glossy like a mirror, running across the whole width of the image; the front part of the desktop is empty and well lit, ready for a small character to sit on its front edge with legs hanging down. The camera very slowly pushes in, almost static. »

## 3. [decor_tableau_noir] : le graphique du cours (scène du prix payé)

« In the same 1930s detective office as the reference image, a large blank dark green school chalkboard in a wooden frame hangs on the teal wall, filling the upper two thirds of the frame, perfectly clean with only faint smudges of old chalk dust, completely empty: no drawings, no lines, no writing. Under it, the wooden chalk ledge of the board, wide, polished and glossy, runs across the whole width of the image, holding only two small pieces of white chalk at the far left; its middle part is empty and well lit, ready for a small character to stand on. The cork board with red strings is partly visible at the left edge, the green banker's lamp glows warmly at the right edge. The camera very slowly pushes in toward the chalkboard, almost static. »

Le graphique du cours (courbe, points d'achat, flèches) sera dessiné par-dessus en motion design, à la taille réelle : le tableau doit rester vierge.

## Voix à générer (ElevenLabs, voix de Thomas)

Texte v2 du script (PER validé le 08/12), à générer d'un seul tenant, sans balise de silence. Les silences de réaction se règlent au montage.

```
Pour cent euros d'actions Schneider Electric, l'entreprise gagne trois euros soixante-dix-sept par an. L'État te verse quatre euros quarante-sept pour cent euros prêtés. Alors, trop chère ? Enquête en cinq calculs, à enregistrer.
Un : la croissance. Les ventes passent de vingt-neuf à quarante milliards en quatre ans : plus huit virgule six pour cent par an.
Deux : le cash. Sur cent euros de ventes, il reste onze euros cinquante de flux de trésorerie libre.
Trois : la dette. Quinze milliards, un peu plus de trois ans de ce cash. Et pour racheter PTC, Schneider émet environ quinze milliards d'obligations nouvelles.
Quatre : le P.E.R., le cours divisé par le bénéfice par action. Vingt-six fois les bénéfices de l'an dernier, vingt-deux fois ceux attendus cette année. Pour une entreprise de croissance, c'est courant : tu paies les bénéfices de demain. Une entreprise dite value, comme TotalEnergies, tourne autour de sept, mais grandit peu.
Cinq : le dividende. Un virgule huit pour cent du cours, la moitié du bénéfice.
Pourquoi le prix compte ? Acheté le trente et un décembre, tu es à moins trois pour cent. Acheté au plus haut d'août, à trente-six fois les bénéfices, tu perds vingt-sept pour cent. Pourtant, l'entreprise n'a jamais autant vendu. Repérer le point bas, même les pros n'y arrivent pas : ces calculs servent à ne pas payer n'importe quel prix.
Transparence : je n'en ai pas, mais j'envisage d'en acheter. Et toi, tu regardes lequel de ces chiffres avant d'acheter ?
```

Attendre ma confirmation du taux de l'OAT (Banque de France) avant de générer : si le TEC 10 du 07/12 diffère de 4,47 %, je corrige « quatre euros quarante-sept » avant.
