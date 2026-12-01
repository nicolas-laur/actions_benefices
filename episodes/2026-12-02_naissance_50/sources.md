# Sources : et si tes parents avaient placé 50 € par mois depuis ta naissance ? (vidéo du 02/12/2026)

Vérifiées le 01/12/2026. Statut de chaque chiffre entre crochets : [vérifié] = lu à la source primaire et recoupé ; [calculé] = obtenu par `calcul.py` à partir des données vérifiées ; [hypothèse] = choix de méthode, à afficher.

## Indice : MSCI World, dividendes nets réinvestis, en euros

Fournisseur : MSCI. Série mensuelle (fin de mois) « MSCI World Net Return EUR », code 990100, variante NETR, devise EUR, téléchargée le 01/12/2026 depuis l'outil de données d'indices de MSCI :
https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph?currency_symbol=EUR&index_variant=NETR&start_date=19970101&end_date=20261130&data_frequency=END_OF_MONTH&index_codes=990100
Copie dans `donnees/msci_world_netr_eur.csv` (312 fins de mois, du 29/12/2000 au 30/11/2026, sans trou). [vérifié]

- Premier point disponible : 29/12/2000 (niveau 135,6676). MSCI ne publie pas la série nette mensuelle avant cette date dans cet outil, en euros comme en dollars ; c'est pourquoi les naissances commencent en 2001. [vérifié]
- Dernier point : 30/11/2026, niveau 718,2131. [vérifié]
- Contrôle contre la fiche officielle MSCI World Index (EUR), rendements annuels nets publiés : 2008 −37,6 %, 2021 +31,07 %, 2022 −12,78 %, 2023 +19,60 %, 2024 +26,60 %, 2025 +6,77 %, et 1 an au 30/10/2026 +15,91 % ; tous retrouvés à partir de la série téléchargée. [vérifié]
  Fiche : https://www.msci.com/documents/10199/255599/msci-world-index-eur-net.pdf (fiche au 30/10/2026)
- Conversion en euros : faite par MSCI (série calculée directement en euros, taux WM/Reuters de 16 h à Londres). Contrôle par le taux de référence BCE : de fin 2000 à fin 2002, la variation du rapport série USD / série EUR (+11,8 %) suit celle du taux BCE EUR/USD (0,9305 le 29/12/2000, 1,0487 le 31/12/2002, soit +12,7 %) ; l'écart vient de l'heure de fixation des taux (16 h Londres contre 14 h 15 Francfort). [vérifié]
  Taux BCE : https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/usd.xml
- « Net » : dividendes réinvestis après retenue à la source maximale applicable à un investisseur non résident, selon la méthode MSCI. C'est la variante que suivent les ETF « Monde ».

## Rendement en dividendes de l'indice

1,54 %, rendement en dividendes du MSCI World sur la fiche officielle au 30/10/2026 (dernière fiche publiée au 01/12/2026). [vérifié]
https://www.msci.com/documents/10199/255599/msci-world-index-eur-net.pdf

## Frais

0,20 % par an : frais courants des deux ETF MSCI World éligibles au PEA les moins chers en 2026 (justETF et comparatifs, août 2026). Prélevés en douzièmes, chaque mois. Frais de courtage et de tenue de compte non comptés (ils varient selon le courtier). [hypothèse, ordre de grandeur sourcé]
https://www.justetf.com/fr/how-to/msci-world-etfs.html

## Fiscalité : PEA, retrait après 5 ans

- Gains exonérés d'impôt sur le revenu après 5 ans ; prélèvements sociaux de 18,6 % sur la plus-value depuis le 1er janvier 2026 (17,2 % avant), loi de financement de la Sécurité sociale pour 2026, article 12. [vérifié]
  https://www.service-public.gouv.fr/particuliers/vosdroits/F2385
- Un PEA ne peut être ouvert que par une personne majeure domiciliée fiscalement en France (code monétaire et financier, art. L. 221-30) : le scénario est donc un PEA au nom d'un parent. [vérifié]
  https://bofip.impots.gouv.fr/doctrine/pgp/1415-PGP
- Simplification : 18,6 % appliqué à toute la plus-value. Pour un plan ouvert avant 2018, une partie des gains relève des taux historiques, plus bas : notre chiffre net est donc légèrement prudent. [hypothèse]
- Limite historique : il n'existait pas d'ETF MSCI World éligible au PEA en 2001. Le calcul suppose que l'indice était accessible dès le départ au même coût qu'aujourd'hui. Phrase à garder : « calculé sur l'historique de l'indice ». [hypothèse]

## Méthode de calcul (noir sur blanc)

- Versement : 50 € le premier jour de bourse de chaque mois, de janvier de l'année de naissance jusqu'à novembre 2026 inclus. Par convention, naissance en janvier.
- Prix d'achat : niveau de clôture du dernier jour de bourse du mois précédent (seules les fins de mois sont publiées).
- Dividendes : réinvestis, via l'indice net.
- Frais : 0,20 % par an, prélevés chaque mois sur l'encours.
- Date d'arrêt : clôture du 30/11/2026.
- Valeur nette : valeur frais déduits, moins 18,6 % de la plus-value (retrait total).
- Rente mensuelle : valeur nette × 1,54 % ÷ 12. C'est aussi la rente nette d'un retrait des seuls dividendes dans le PEA, puisque la part de plus-value de chaque retrait est taxée à 18,6 %.
- Performances passées : elles ne préjugent pas des performances futures. Pas de conseil en investissement.

## Résultats utilisés dans la vidéo [calculé]

| Naissance | Âge | Versements | Total versé | Valeur frais déduits | Valeur nette | Rente nette / mois | Multiple net |
|---|---|---|---|---|---|---|---|
| 2001 | 25 ans | 311 | 15 550 € | 67 960 € | 58 212 € | 74,71 € | × 3,74 |
| 2006 | 20 ans | 251 | 12 550 € | 47 239 € | 40 787 € | 52,34 € | × 3,25 |
| 2011 | 15 ans | 191 | 9 550 € | 27 916 € | 24 500 € | 31,44 € | × 2,57 |
| 2016 | 10 ans | 131 | 6 550 € | 13 672 € | 12 347 € | 15,85 € | × 1,89 |

Valeurs exactes au centime et toutes les années de 2001 à 2021 : `donnees/resultats_par_annee.csv`.

- Le temps contre le montant : 100 € par mois depuis janvier 2011 = 19 100 € versés, 55 831 € frais déduits, 48 999 € nets ; contre 58 212 € nets pour 50 € par mois depuis 2001 (15 550 € versés). [calculé]
- Le creux : naissance en 2001, fin février 2009, 4 900 € versés valaient 3 281 € frais déduits, soit 33 % de moins. [calculé]
- Sans frais ni impôts (pour mémoire) : 2001 → 70 253 €. [calculé]

## Parcours d'une personne née en janvier 2001 (v2 du script) [calculé]

`parcours.py` → `donnees/parcours_2001.csv`. Même méthode ; « dans le bocal » = valeur frais d'ETF déduits, avant impôts.

| Repère | Versé | Dans le bocal | Net si retrait total |
|---|---|---|---|
| 8 ans, 27/02/2009 (le creux) | 4 900 € | 3 281,47 € | 3 281,47 € (moins-value, pas de prélèvement) |
| 10 ans, 31/12/2010 | 6 000 € | 6 865,20 € | 6 704,27 € |
| 18 ans, 31/12/2018 | 10 800 € | 20 459,42 € | 18 662,77 € |
| 23 ans, 29/12/2023 | 13 800 € | 42 221,31 € | 36 934,95 € |
| 25 ans, 30/11/2026 | 15 550 € | 67 960,16 € | 58 211,87 € |

- Depuis début 2024 : 67 960,16 − 42 221,31 = 25 738,85 € de hausse, dont 1 750 € de versements (35 mois × 50 €). [calculé]
- Âges : naissance en janvier 2001, valeur prise à la dernière clôture avant l'anniversaire (fin décembre).
- Né en 2000 : non calculable exactement, la série mensuelle MSCI nette commence au 29/12/2000. [vérifié]

## Premier commentaire (tableau « moi je suis né en… »)

Valeur nette au 30/11/2026, 50 €/mois dès janvier de l'année de naissance : 2001 58 212 € · 2002 55 448 € · 2003 52 021 € · 2004 47 813 € · 2005 44 116 € · 2006 40 787 € · 2007 37 921 € · 2008 35 274 € · 2009 31 966 € · 2010 27 799 € · 2011 24 500 € · 2012 21 430 € · 2013 18 630 € · 2014 16 193 € · 2015 14 082 € · 2016 12 347 € · 2017 10 606 € · 2018 9 076 € · 2019 7 637 € · 2020 6 296 € · 2021 5 024 €.
