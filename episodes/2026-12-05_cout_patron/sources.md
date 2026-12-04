# Sources : combien tu coûtes vraiment à ton patron ? (vidéo du 05/12/2026)

Vérifiées le 04/12/2026. Calcul : `donnees/fam.mjs` et `donnees/calc2.mjs` (moteur `modele-social` 11.1.0, celui du simulateur salarié de mon-entreprise.urssaf.fr, version 07/2026), résultats dans `donnees/resultats_fam.txt`.

## Hypothèses du calcul (montants mensuels, décembre 2026)
- Salarié du privé, CDI, non cadre, temps plein 35 h, métropole hors Alsace-Moselle.
- Entreprise de 20 salariés ; taux AT/MP 2,08 % (taux par défaut du simulateur).
- Sans mutuelle ni prévoyance d'entreprise, sans versement mobilité ni prime de transport : c'est la base qui redonne le Smic net officiel (1 501,94 €). Avec une mutuelle à 40 € partagée à 50/50, le net baisse d'environ 22 € et le coût monte d'environ 20 €.
- Smic de référence de la réduction générale (RGDU) gelé à sa valeur du 1er janvier 2026 (12,02 €/h) pour toute l'année : décret n° 2026-509 du 12/06/2026, communiqué du BOSS du 05/06/2026. Le paquet npm 11.1.0 ne l'intègre pas : correction faite en passant le Smic horaire à 12,02 € dans le calcul de la réduction (le salaire au Smic reste 1 897,35 € brut).
- Net = net à payer avant impôt sur le revenu (prélèvement à la source non compté).

## Résultats
| Profil | Net avant impôt | Brut | Coût employeur | Pour 100 € versés | Réduction RGDU |
|---|---|---|---|---|---|
| Smic | 1 501,94 € | 1 897,35 € | 2 036,54 € | 135,6 € | 683,24 € (coef. 0,3601) |
| Médiane 2025 | 2 238,00 € | 2 827,19 € | 3 713,97 € | 166,0 € | 338,70 € (coef. 0,1198) |
| 3 000 € net | 3 000,00 € | 3 789,75 € | 5 253,95 € | 175,1 € | 178,50 € (coef. 0,0471) |

Médiane, où va l'argent (parts salarié et employeur) : retraite 791,05 € (vieillesse, Agirc-Arrco, CEG) ; santé et autonomie 376,02 € (maladie, CSA) ; CSG-CRDS 269,44 € ; famille et logement 151,25 € (allocations familiales, Fnal) ; chômage 120,16 € (assurance chômage, AGS) ; accidents du travail 58,81 € ; formation, apprentissage, dialogue social 47,95 €. Total 1 814,68 € ; moins la réduction 338,70 € ; écart 1 475,98 €. À l'écran (arrondis par la méthode des plus forts restes pour que le total tombe juste, choix de Nicolas le 04/12) : 791, 376, 270, 151, 120, 107, total 1 815, − 339, écart 1 476.

## Vérification sur le simulateur officiel (04/12/2026, 9 h 50)
mon-entreprise.urssaf.fr, simulateur salarié 07/2026, réglages par défaut (petite entreprise, mutuelle 40 €) : net 2 238 € → brut 2 855 €, coût 3 767 € ; brut 1 897 € → net 1 480 €, coût 2 048 €. Le moteur, avec les mêmes réglages et le Smic gelé, donne 2 854,91 € / 3 767,24 € et 1 480,00 € / 2 048,00 € : écart nul à l'euro. Le site applique donc bien le gel du Smic. Les chiffres de la vidéo diffèrent seulement par nos hypothèses (sans mutuelle, 20 salariés).

## Barèmes
- Smic au 01/12/2026 : 12,51 €/h brut, 1 897,35 € brut et 1 501,94 € net par mois (décret du 25/11/2026). service-public.gouv.fr, actualité A17008 du 26/11/2026 : https://entreprendre.service-public.gouv.fr/actualites/A17008
- Salaire médian : 2 238 € net par mois en équivalent temps plein, secteur privé, 2025. Insee Première n° 2132, octobre 2026 : https://www.insee.fr/fr/statistiques/fichier/9087193/ip2132.pdf. Chiffre 2025 utilisé comme net de décembre 2026, mention « Insee, 2025 » à l'écran.
- RGDU (réduction générale dégressive unique) depuis le 01/01/2026, nulle à partir de 3 Smic : service-public.gouv.fr F24542 https://entreprendre.service-public.gouv.fr/vosdroits/F24542 ; gel du Smic de référence : décret n° 2026-509 du 12/06/2026 (comptableo.com, Lefebvre Dalloz, weblex).
- Taux de cotisations 2026, plafond de la Sécurité sociale 4 005 €/mois : Cleiss https://www.cleiss.fr/docs/cotisations/france.html ; service-public F2302.
- Financement : le régime général est financé à environ 80 % par des cotisations et contributions assises sur les rémunérations (Cleiss, d'après la Commission des comptes de la Sécurité sociale, octobre 2025) : https://www.cleiss.fr/docs/regimes/regime_france0.html

## Premier commentaire (à publier)
Sources 📚
Calcul décembre 2026 avec le moteur du simulateur salarié de l'Urssaf (mon-entreprise.urssaf.fr) : CDI non cadre à temps plein, entreprise de 20 salariés, sans mutuelle, net avant impôt sur le revenu, réduction générale de cotisations au barème 2026.
Salaire médian : Insee Première n° 2132 (octobre 2026), 2 238 € net par mois en équivalent temps plein, secteur privé, 2025.
Smic au 1er décembre 2026 : service-public.gouv.fr (1 501,94 € net, 1 897,35 € brut).
Financement de la Sécurité sociale : Cleiss (régime général financé à environ 80 % par des prélèvements sur les rémunérations).
