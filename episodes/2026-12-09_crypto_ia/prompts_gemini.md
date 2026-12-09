# Prompts Gemini : L'IA a cassé le chiffrement d'Internet ? (script v1 validé le 09/12 à 19 h 16)

Fil rouge : une salle des coffres de banque des années 1930 et sa grande porte ronde de coffre-fort ; la serrure, c'est le chiffrement. Décors réalistes de film d'époque Technicolor (comme « Combien tu coûtes à ton patron ? »), Mister Coin cartoon intégré dedans.

Ordre conseillé : génère d'abord [decor_porte] ; sa première image devient la référence (`references/ref_salle_coffres.jpg`) à joindre à tous les autres prompts, pour que les huit plans aient l'air tournés dans la même salle, à la même heure.

Aucun texte, aucun chiffre, aucun logo dans les décors (journaux et dossiers aux colonnes illisibles, cadrans sans graduations chiffrées) : nos plaques de verre portent toutes les informations. Aucun personnage (le serrurier de la scène 5 est suggéré par ses outils). Rien qui évoque les jeux d'argent : pas de jetons, de cartes, de dés, de roue ni de roulette ; la serrure à molette du coffre reste un mécanisme de banque, pas une roue de fortune. Le nom entre crochets est le nom de fichier à me renvoyer.

Mise en page imposée dans chaque plan : une surface brillante (marbre ciré, bois verni ou laiton poli) court sur toute la largeur entre 78 % et 92 % de la hauteur de l'image, avec une partie centrale libre et bien éclairée (Mister Coin s'y tient debout, ou assis au bord, jambes pendantes, quand c'est indiqué) ; le haut et le centre de l'image restent calmes (plaques de verre) ; rien d'important sur le quart droit entre 52 % et 88 % de la hauteur. Caméra quasi fixe, sans montée ni descente. Vérifie chaque plan sur toute sa durée : Veo fait parfois disparaître un objet en cours de travelling.

L'affinage (agrandissement Lanczos puis 60 i/s) prend environ 30 min par décor : dépose-les au fur et à mesure.

## Bloc commun (vidéo Veo, verticale 9:16 native, 8 s), à coller à la fin de chaque prompt

```
Style: cinematic photorealistic live-action film, shot on 35 mm film with a 1930s Technicolor look: rich warm saturated colors (polished brass with subtle patina, honey and dark varnished wood, cream marble, deep teal, burgundy velvet), deep warm shadows, golden highlights, gentle film grain, crisp detail, shallow depth of field on the background. Real materials and real light, Art Deco bank vault set, same place and same lighting as the reference image. Not a cartoon, no ink outlines, not an illustration, not a 3D toy render. Native vertical 9:16 video. No characters, no people, no hands, no text, no letters, no numbers, no labels, no logos, no signs, no readable writing on any paper, no screens. Very slow, smooth, continuous camera movement, almost static, no vertical tilt, no cuts, no flicker, no blinking lights, no shaking. Keep the upper and middle part of the frame calm and uncluttered (information panels will be added there). The glossy surface at the bottom of the frame stays free and well lit in its middle part: a small character will stand there.
```

## 1. [decor_porte] : la porte du coffre et la rumeur (accroche, rumeur)

v2 du 09/12 à 19 h 25 : le premier essai montrait une porte posée seule au milieu d'un hall, entre deux colonnes. Le prompt impose désormais un mur blindé qui remplit tout le fond, avec la porte encastrée dedans.


« The back wall of a 1930s bank vault room fills the whole background from floor to ceiling and from edge to edge: a massive armored wall of riveted polished steel plates framed by cream marble and brass Art Deco moldings. Set flush into the middle of this wall, as its only opening, a huge round vault door of polished steel and brass, closed and sealed into a thick circular steel frame built into the masonry; its giant hinge arm is bolted into the wall on the left. On the door, a large central brass handwheel with spokes, a small combination dial without any numbers, and a ring of massive shiny bolts locked into the frame. The door clearly belongs to the wall: there is no space around it, behind it or beside it, and nothing can be seen through or around it. A few old newspapers with blurred, unreadable columns and no photos drift slowly through the air and glide across the floor, as if pushed by a draft. In the foreground, a wide threshold of polished cream marble, glossy like a mirror, runs across the whole width of the image and reflects the brass and the warm ceiling lamps; its middle part is free and well lit. The camera very slowly pushes in toward the door, at a constant height. »

## 2. [decor_mecanisme] : la serrure de près (définition du chiffrement)

« Extreme close-up of the inside of the same vault door lock, seen through an open brass inspection panel: interlocking brass gears, levers, springs and thick steel bolts, beautifully machined and polished, moving very slowly and smoothly as if the lock were closing, with soft reflections on the metal. At the bottom of the frame, the lower lip of the brass panel forms a wide, flat, polished brass ledge running across the whole width of the image, glossy like a mirror; its middle part is free and well lit, ready for a small character to sit on its front edge with legs hanging down. The camera is almost static. »

## 3. [decor_cles] : deux clés sur du velours (896 contre 2 048 bits)

« Close-up of a polished dark wooden tray lined with deep burgundy velvet, placed on a varnished table in the same vault hall: on the velvet lie two antique brass keys side by side, one short with a few simple teeth, the other very long with a great many intricate teeth along its whole length, both gleaming under a warm lamp. The front edge of the varnished table runs across the whole width of the image at the bottom, deeply glossy like a mirror; its middle part is free and well lit. The background is the softly blurred round vault door. The camera very slowly slides sideways along the keys. »

## 4. [decor_dossiers] : la table des dossiers vérifiés (les faits)

« A large varnished oak table in the same vault hall, seen from the front at table height: neat stacks of cream paper files tied with red ribbon, several files with large round red wax seals and blank rubber-stamp marks without any letters, a brass desk lamp with a green glass shade glowing warmly, a fountain pen and a brass paperweight. The front edge of the table is deeply varnished and glossy like a mirror, running across the whole width of the image; the front part of the tabletop is empty and well lit, ready for a small character to sit on its front edge with legs hanging down. The round vault door is softly blurred in the background. The camera very slowly pushes in, almost static. »

## 5. [decor_serrurier] : on change la serrure (ce que ça implique)

« The same round vault door, now half open, its inner lock mechanism partly dismantled: on a polished wooden workbench in front of it, the old dull brass lock mechanism lies next to a brand-new shining one, with a leather tool roll of fine locksmith tools opened beside them; no person is visible. In the softly blurred background, a row of sealed steel strongboxes with wax seals stands on a wooden hand truck, as if being carried away. In the foreground, a wide strip of polished parquet floor, waxed and glossy like a mirror, runs across the whole width of the image; its middle part is free and well lit. The camera very slowly slides sideways, almost static. »

## 6. [decor_telescripteur] : le téléscripteur (réaction des marchés)

« In the same vault hall, a 1930s brass stock ticker machine under a clear glass dome stands on a round polished black marble pedestal; a thin strip of paper tape with blurred, unreadable marks flows slowly and steadily out of it and curls in soft loops onto the floor. Warm ceiling lamps, the round vault door softly blurred behind. The top of the pedestal base forms a wide, flat, polished black marble ledge running across the whole width of the image at the bottom, glossy like a mirror; its middle part is free and well lit, ready for a small character to stand on. The tape moves at a regular pace, like a real ticker. The camera is almost static, very slow push in. »

## 7. [decor_porte_large] : plan large de la salle (noms cités, prix, chute)

« Wide shot of the same Art Deco vault room: the massive armored back wall of riveted steel plates fills the whole background from floor to ceiling and edge to edge, and the huge round vault door is set flush into the middle of this wall, in its thick circular steel frame, closed, slowly turning its brass handwheel by itself as the bolts slide back into place with a heavy, smooth motion; a brand-new brass lock plate gleams on the door. Warm golden light from Art Deco ceiling lamps, cream marble walls, brass railings. In the foreground, the wide polished cream marble threshold, glossy like a mirror, runs across the whole width of the image; its middle part is free and well lit. The camera is almost static, very slow pull back. »

Ce plan sert aux scènes 7 et 8 (la porte se referme à la fin) : si Veo fait bouger la porte trop tôt, envoie-moi aussi une version où elle reste immobile.

## Voix à générer (ElevenLabs, voix de Thomas)

Texte v1 du script (validé le 09/12 à 19 h 16), à générer d'un seul tenant, sans balise de silence. Les silences de réaction se règlent au montage. À l'écoute, vérifier que NSA, AMF et RSA sont bien épelés.

Un seul point peut encore bouger : « treize pour cent » pour CrowdStrike, que je confirme demain matin avec la clôture officielle du Nasdaq du 03/12. Si tu veux générer la voix ce soir, vas-y : en cas d'écart, on régénérera cette seule phrase.

```
L'IA a cassé le chiffrement d'Internet ? Fin novembre, Elon Musk relaie la rumeur. Alors j'ai vérifié les faits.
Le chiffrement, c'est la serrure de tes données : un calcul facile à faire, presque impossible à défaire sans la clé. Ta banque, tes messages et tes paiements en dépendent.
La serrure la plus connue, RSA, repose sur un nombre de six cent dix-sept chiffres. Le plus gros jamais cassé en public en compte deux cent soixante-dix. Et chaque chiffre en plus rend la tâche bien plus dure.
Les faits, maintenant. Le deux décembre, la NSA demande d'accélérer immédiatement le passage à une cryptographie dite post-quantique. Anthropic et OpenAI confirment avoir trouvé des faiblesses dans les mathématiques elles-mêmes, mais sans menace immédiate. Et d'après le Financial Times, RSA n'est pas cassé.
Ce que ça implique : changer les serrures d'Internet, d'ici deux mille trente pour les systèmes sensibles. Car des données chiffrées sont déjà volées pour être ouvertes plus tard. En France, l'AMF demande aux acteurs financiers d'en faire une priorité.
La Bourse, elle, a réagi en un jour. Le bitcoin, déjà en baisse, tombe au plus bas depuis août deux mille vingt-quatre. CrowdStrike, une valeur de cybersécurité, prend treize pour cent.
Voici les noms que citent les analystes. Mais ces actions étaient déjà chères, et le prix compte autant que l'histoire.
Changer une serrure prend des années, un cours s'emballe en un jour. Qu'est-ce que tu penses de tout ça ? Dis-le-moi en commentaire.
```
