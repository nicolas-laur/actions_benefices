# 01/12 : McDonald's, un empire immobilier

1930 Technicolor, Mister Coin tout du long, cible 60 à 75 s (80 s maximum). Publication le mardi 01/12, avant la fiche entreprise McDonald's (la vidéo l'annonce à l'écran, pas à la voix). Chiffres et statuts : `sources.md`. Deux accroches à départager (test « question » contre « chiffre choc à l'image 0 »).

Fil rouge : un burger géant de dessin animé, sans aucune marque, posé sur un comptoir verni. Il s'ouvre, puis on le voit en coupe : sous le pain, la marque et la recette ; dessous, à la place de la viande, un petit terrain avec ses fondations et un restaurant miniature. Ce qu'on croit être le produit cache les murs. Le burger revient à la fin, à côté d'un gros registre ouvert (le rapport annuel).

## Chiffres dits et affichés

| Repère | Valeur | Voix | Écran |
|---|---|---|---|
| Restaurants fin 2025 | 45 356, ≈ 95 % franchisés | plus de quarante-cinq mille, quatre-vingt-quinze pour cent | 45 356 restaurants · 95 % franchisés |
| Exemple du Royaume-Uni, 2025 | redevance 5 %, loyer 8 à 18 % des ventes nettes | cinq livres, huit à dix-huit livres | 5 £ · 8 à 18 £ sur 100 £ de ventes |
| Loyers 2025 | 9,53 Md€ | neuf milliards et demi d'euros | 9,5 Md€ |
| Ventes des restaurants en propre 2025 | 8,84 Md€ | (non dit, « plus que ») | 8,8 Md€ |
| Gardé sur 100 encaissés | franchisés 84, en propre 15 | quatre-vingt-quatre, à peine quinze | 84 € · 15 € |
| Part des franchisés dans la marge | 90,7 % | non dit | plus de 90 % |
| Parc | 80 % des bâtiments, 56 % des terrains | quatre-vingts pour cent, plus de la moitié | 80 % · 56 % |
| Valeur dans les comptes | 25,8 Md€ | vingt-six milliards d'euros | 25,8 Md€ |

## Texte pour la voix, version A « question », validée par Nicolas le 30/11 (à coller tel quel)

Tu pensais que McDonald's gagnait son argent avec les burgers ? Eh bien pas vraiment, et ça va t'étonner ! Enregistre cette vidéo, tu vas tout comprendre.
Sur plus de quarante-cinq mille restaurants, quatre-vingt-quinze pour cent sont tenus par des franchisés. McDonald's leur fournit la marque, la recette… et souvent les murs.
Au Royaume-Uni, par exemple, sur cent livres de ventes, le franchisé lui reverse cinq livres de redevance, et huit à dix-huit livres de loyer.
Résultat, en deux mille vingt-cinq : neuf milliards et demi d'euros de loyers. Plus que toutes les ventes de ses propres restaurants !
Et sur cent euros reçus des franchisés, McDonald's en garde quatre-vingt-quatre. Sur cent euros vendus dans ses propres restaurants, à peine quinze.
Son premier président, Harry Sonneborn, l'aurait résumé ainsi : nous ne sommes pas vraiment dans la restauration, nous sommes dans l'immobilier.
Aujourd'hui, McDonald's possède quatre-vingts pour cent des bâtiments de ses restaurants, et plus de la moitié des terrains : vingt-six milliards d'euros dans ses comptes.
La leçon ? Le produit que tu vois n'est pas forcément celui qui rapporte. Pour le savoir, ouvre le rapport annuel. On analyse bientôt ensemble les comptes !
Et toi, tu connais une entreprise qui gagne son argent là où on ne l'attend pas ?

## Version B « chiffre choc à l'image 0 » (seules les lignes 1 et 4 changent)

Ligne 1 : Neuf milliards et demi d'euros de loyers en un an. C'est McDonald's. Tu pensais qu'il gagnait son argent avec les burgers ? C'est surtout un empire immobilier. Enregistre, tu vas comprendre.
Ligne 4 : Résultat : ces fameux neuf milliards et demi de loyers, en deux mille vingt-cinq. Plus que toutes les ventes de ses propres restaurants !

À l'image 0 de la version B : plaque « 9,5 Md€ de loyers en 2025 », en petit « McDonald's, rapport annuel », Mister Coin déjà en place sur le comptoir.

Silences de réaction réglés au montage (pas de balise dans le texte) : après « ses propres restaurants ! » (choc, environ 3 s) et après « à peine quinze » (pouce, environ 2 s).

## Découpage

Plaques : verre épais (`lib/verre_epais.py`), Inter Display, apparition et disparition en fondu, rien sous y = 1500 ni au-dessus de y = 200. Chaque plaque chiffrée porte sa source en petit.

| # | Décor | Voix | Plaques | Mister Coin |
|---|---|---|---|---|
| 1 | decor_comptoir | accroche (A ou B) | A : « McDonald's : l'argent vient des burgers ? » (sans dévoiler l'immobilier, gardé pour la suite) puis « 🔖 Enregistre » en grand avec aime, enregistre, partage. B : « 9,5 Md€ de loyers en 2025 » dès l'image 0 | debout sur le comptoir verni à côté du burger fermé, parle_confidence |
| 2 | decor_burger_ouvre | le réseau | « 45 356 restaurants · 95 % franchisés », en petit « fin 2025 » | parle_explique, le pain du haut se soulève derrière lui |
| 3 | decor_burger_coupe (début) | exemple du Royaume-Uni | étiquettes accrochées aux couches du burger : couche fromage « Redevance : 5 £ », couche terrain « Loyer : 8 à 18 £ », titre « Sur 100 £ de ventes », en petit « Royaume-Uni, 2025, ventes hors taxes · bail de 20 ans » | assis au bord de l'assiette, jambes pendantes, parle_compte_doigts |
| 4 | decor_burger_coupe (fin) | les loyers | deux barres en verre à même échelle : « Loyers 9,5 Md€ » contre « Ventes de ses restaurants 8,8 Md€ », compteur 1,2 s puis valeur tenue | danse_parle_billets, puis choc dans le silence, bulle « Ah ouais, quand même ! » |
| 5 | decor_balance | la marge | balance en laiton : « Il garde 84 € sur 100 € des franchisés » contre « 15 € sur 100 € de ses restaurants », puis « Plus de 90 % de sa marge vient des franchisés » | loupe_parle assis au bord du socle, puis pouce dans le silence |
| 6 | decor_bureau_cles | Sonneborn | citation sur plaque : « Nous ne sommes pas vraiment dans la restauration, nous sommes dans l'immobilier. » ; dessous « Harry Sonneborn, premier président de McDonald's · propos rapportés » | danse_parle_prudent sur le bureau verni |
| 7 | decor_maquette | le parc | « 80 % des bâtiments · 56 % des terrains », en petit « restaurants des marchés gérés en direct », puis « 25,8 Md€ dans les comptes », en petit « prix d'achat, après amortissement » | marche entre les maquettes, danse_parle_swing (toujours vers l'avant), bulle « Le roi du loyer ! » |
| 8 | decor_registre | leçon et question | « Le produit qu'on voit n'est pas forcément ce qui rapporte », puis « Fiche complète McDonald's : bientôt sur le profil » pendant « on analyse bientôt ensemble les comptes », puis « Et toi, tu connais une entreprise qui gagne son argent ailleurs ? », en petit « Contenu pédagogique, pas un conseil en investissement » | parle_question, aucune grimace sur la question |

Logo McDonald's (validé le 30/11) : `logos/MCD.png`, repris de la fiche, dans la plaque de verre à gauche du montant pour les loyers (scène 4) et la marge (scène 5), jamais en tuile flottante.

Son : « bip bip bip » de cuisine de fast-food en fond à deux endroits (demande du 30/11) : sous l'accroche (vers 0,3 s) et sous la question finale, assez bas pour ne couvrir aucun mot clé. Fichier `sons/bips_trois.mp3` (0,5 s ; convertir en wav 48 kHz mono pour le mixage, les .wav sont ignorés par git) : une seule séquence de trois bips (aigu, grave, aigu) isolée de l'enregistrement fourni par Nicolas (vidéo « McDonalds famous beeps », 6,17 à 6,67 s), passe-haut 450 Hz, volume normalisé. Choix de Nicolas, la version synthétique a été refusée.

Durée estimée : environ 195 mots à 2,9 mots par seconde, soit 67 s, plus 5 s de silences : 72 s.
