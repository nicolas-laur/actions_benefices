# Comment savoir si une action est intéressante ? (v2, script à valider, 08/12)

Exemple réel : Schneider Electric, chiffres arrêtés à la clôture du lundi 07/12/2026. 1930 Technicolor, Mister Coin tout du long, cible 70 à 75 s.
Ajout de Nicolas (08/12, 8 h 23) : graphique animé du cours pour montrer qu'un achat trop cher écrase la performance, en rappelant que personne, même les professionnels, ne sait repérer le point bas.
Choix de Nicolas (08/12, 8 h 20) : PER passé et attendu, avec la différence entre croissance et value ; dividende comme 5e indicateur (pas de PEG) ; dette avec les obligations nouvelles de PTC ; décor du bureau d'enquêteur (Black Friday, 25/11) ; logo Schneider autorisé ; transparence : Nicolas ne détient pas l'action mais envisage d'en acheter, et le dit.
Ton : pédagogique, on montre comment lire les chiffres, aucune conclusion « achète » ou « n'achète pas ».

## Texte pour la voix (sans balise de silence)

Pour cent euros d'actions Schneider Electric, l'entreprise gagne trois euros soixante-dix-sept par an. L'État te verse quatre euros quarante-sept pour cent euros prêtés. Alors, trop chère ? Enquête en cinq calculs, à enregistrer.
Un : la croissance. Les ventes passent de vingt-neuf à quarante milliards en quatre ans : plus huit virgule six pour cent par an.
Deux : le cash. Sur cent euros de ventes, il reste onze euros cinquante de flux de trésorerie libre.
Trois : la dette. Quinze milliards, un peu plus de trois ans de ce cash. Et pour racheter PTC, Schneider émet environ quinze milliards d'obligations nouvelles.
Quatre : le P.E.R., le cours divisé par le bénéfice par action. Vingt-six fois les bénéfices de l'an dernier, vingt-deux fois ceux attendus cette année. Pour une entreprise de croissance, c'est courant : tu paies les bénéfices de demain. Une entreprise dite value, comme TotalEnergies, tourne autour de sept, mais grandit peu.
Cinq : le dividende. Un virgule huit pour cent du cours, la moitié du bénéfice.
Pourquoi le prix compte ? Acheté le trente et un décembre, tu es à moins trois pour cent. Acheté au plus haut d'août, à trente-six fois les bénéfices, tu perds vingt-sept pour cent. Pourtant, l'entreprise n'a jamais autant vendu. Repérer le point bas, même les pros n'y arrivent pas : ces calculs servent à ne pas payer n'importe quel prix.
Transparence : je n'en ai pas, mais j'envisage d'en acheter. Et toi, tu regardes lequel de ces chiffres avant d'acheter ?

Environ 235 mots : 72 à 74 s de voix, 77 à 79 s avec les silences (sous le plafond de 80 s ; à resserrer si la voix dépasse).
Silences de réaction au montage : après « trop chère ? » (Mister Coin sceptique, loupe), après « obligations nouvelles » (sourcils inquiets), après « vingt-sept pour cent » (choc, sobre).
« P.E.R. » doit être épelé (pé, eu, erre) : à vérifier à l'écoute de la voix.

## Découpage

| # | Décor (bureau d'enquêteur, fin d'après-midi) | Voix | Plaques | Mister Coin |
|---|---|---|---|---|
| 1 | Plan existant `decor_enquete` (travelling avant vers le bureau, tableau de liège au mur) | accroche | Image 0 : « 100 € d'actions Schneider = 3,77 € de bénéfice par an » face à « 100 € prêtés à l'État (OAT 10 ans) = 4,47 € », logo SU dans la plaque ; puis « 🔍 L'enquête en 5 calculs » et « 🔖 Enregistre pour les refaire » ; en petit, dans la plaque : « Je n'ai pas d'actions Schneider, j'envisage d'en acheter · pas un conseil » | assis au bord avant du bureau (bord déjà suivi : `enquete_bord.json`), loupe_parle, sceptique dans le silence |
| 2 | Gros plan du tableau de liège : une fiche épinglée par calcul, reliées par un fil rouge (nouveau plan Gemini) | croissance | « 1 · Croissance des ventes », « 28,9 → 40,2 Md€ (2021 → 2025) », formule « (40,2 ÷ 28,9)^(1/4) − 1 = +8,6 %/an » | sur la tablette ou le rebord sous le tableau (à prévoir dans le prompt), parle_explique |
| 3 | Même tableau, deuxième fiche | cash | « 2 · Flux de trésorerie libre », « 4,6 Md€ ÷ 40,2 Md€ = 11,5 % », « Sur 100 € de ventes : 11,50 € en caisse » | idem, clip différent |
| 4 | Bureau : registre ouvert, montre à gousset (nouveau plan Gemini ou fin du plan existant) | dette | « 3 · Dette nette ÷ flux libre », « 14,9 Md€ ÷ 4,6 Md€ = 3,2 ans », puis « + ≈ 15 Md€ d'obligations nouvelles pour racheter PTC » (logo PTC dans la plaque) | assis au bord du bureau, compte_doigts, inquiet dans le silence |
| 5 | Tableau de liège, fiche centrale | PER | « 4 · PER = cours ÷ bénéfice par action », « 228,05 € ÷ 8,59 € = 26,5 (2025) » puis « ≈ 22 attendu en 2026 (analystes) », puis « Inverse : 3,8 % < OAT 10 ans 4,47 % » ; enfin deux colonnes « Croissance · Schneider ≈ 22 » et « Value · TotalEnergies ≈ 7 » | debout sur le rebord, parle_explique puis loupe_parle |
| 6 bis | Graphique en motion design posé sur le bureau ou le tableau (courbe du cours de SU, 31/12/2025 → 07/12/2026, tracée en continu à la taille réelle) | prix payé | Deux points d'achat épinglés sur la courbe : « 31/12/2025 · 234,90 € · PER 28 » puis « Plus haut de clôture 12/08/2026 · 311,00 € · PER 36 », flèches vers « 07/12 · 228,05 € » avec « −3 % » et « −27 % » (hors dividende, en rouge dans la barre), puis « Ventes record au 3e trimestre » et « Le point bas ? Personne ne le connaît d'avance » | debout sur le rebord, réaction choc dans le silence après « vingt-sept pour cent » |
| 6 | Bureau, lampe verte | dividende | « 5 · Dividende », « 4,20 € ÷ 228,05 € = 1,8 % », « 4,20 € ÷ 8,59 € = 49 % du bénéfice distribué » | assis au bord, réfléchit dans le silence |
| 7 | Fenêtre et tableau complet, toutes les fiches reliées (dernier plan du travelling) | transparence + question | « Ces calculs servent à ne pas payer n'importe quel prix », puis « Et toi, tu regardes lequel avant d'acheter ? 👇 » ; mentions : « Contenu pédagogique, pas un conseil en investissement · Je ne détiens pas d'actions Schneider, j'envisage d'en acheter » | sobre, pas de blague |

Pas de jetons, de dés, de cartes ni de roulette ; aucun faux écran d'appli ou de courtier. Logos SU et PTC repris de `episodes/2026-11-26_fiche_schneider/logos/`, toujours dans la plaque.

## Points de vigilance
- Bénéfice par action ajusté (8,59 € en 2025, publié par Schneider) retenu partout pour rester sur la même base que le PER attendu par les analystes ; le BPA IFRS (7,41 €) donnerait un PER de 30,8 et un rendement bénéficiaire de 3,25 %. Précisé dans sources.md.
- « Quatre euros quarante-sept » : rendement de l'OAT 10 ans à la clôture du 07/12 (4,4738 %, Reuters) ; à confirmer avec le TEC 10 de la Banque de France avant l'enregistrement de la voix.
- « Quinze milliards » de dette nette : 14,9 Md€ au 30/06/2026 (hors engagements de rachat de minoritaires). Les obligations PTC (6 Md€ + 10 Md$ ≈ 15,1 Md€) ne gonflent la dette nette qu'au paiement de PTC : la voix dit seulement qu'elles sont émises.
- « Autour de sept » pour TotalEnergies : PER estimé 2026 de 6,7 à 6,9 selon les sources (consensus), même base que les 22 de Schneider.
- Comparer le rendement bénéficiaire à l'OAT est un repère, pas un rendement garanti de l'action : la plaque dit « bénéfice », jamais « gain ».
- Graphique du prix : « moins trois pour cent » = 228,05 / 234,90 − 1 = −2,9 % hors dividende (−1,1 % avec les 4,20 € versés en mai) ; « vingt-sept pour cent » = 228,05 / 311,00 − 1 = −26,7 % (plus haut de clôture, 12/08/2026 ; 312,30 € en séance le 13/08). PER à l'achat : 234,90 / 8,32 (BPA ajusté 2024, le seul connu au 31/12/2025) = 28,2 ; 311,00 / 8,59 = 36,2. Série des 240 clôtures du 31/12/2025 au 07/12/2026 dans `cours_su.csv` (fichier Google Sheets fourni par Nicolas le 08/12), recoupée sur quatre points avec Euronext et la presse : 234,90 € (31/12), 303,00 € (02/10), 237,50 € (30/10), 228,05 € (07/12). Plus bas de l'année : 216,65 € le 25/11.
- « Jamais autant vendu » : chiffre d'affaires du 3e trimestre 2026, 11 460 M€, record trimestriel (communiqué du 16/10/2026).
