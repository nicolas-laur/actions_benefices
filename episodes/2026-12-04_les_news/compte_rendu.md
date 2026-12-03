# Compte rendu de veille : Les News du vendredi 04/12/2026

Préparé le jeudi 03/12 au soir par la tâche programmée. Semaine couverte : lundi 30 novembre au jeudi 3 décembre 2026.

Point important avant tout : le carrousel du 04/12 existe déjà dans ce dossier (version provisoire sur les clôtures du 02/12, 9 sujets, 10 fonds générés). Ce compte rendu ne le remplace pas. Il apporte les chiffres que `carrousel.py` attend encore (clôture du CAC 40 du 27/11 et du 3/12), recoupe les faits déjà montés, signale deux écarts, et ajoute deux faits nouveaux de jeudi qui ne sont pas dans le carrousel : le krach du bitcoin après l'alerte de la NSA sur le chiffrement, et le gazole sous les 2,04 €/L. Pour ne pas écraser tes prompts déjà utilisés, les décors de ces nouveaux sujets sont dans `prompts_gemini_veille.md`, pas dans `prompts_gemini.md`.

Cadre des chiffres :
- Paris : clôtures du jeudi 3/12 (publiées vers 17 h 50).
- Wall Street : ce soir, la séance de jeudi n'est pas terminée au moment de la recherche. Tous les cours américains de jeudi ci-dessous sont des cours en séance (heure indiquée) ; les clôtures fiables sont celles du mercredi 2/12.
- Conversion : taux de référence BCE du 02/12 déjà retenu dans `carrousel.py` (1 € = 1,0856 $). Je n'ai pas pu lire le taux du 03/12 (page Banque de France refusée) : à remplacer vendredi matin.
- Indices hors dividendes.

## 1. Les faits marquants, classés pour notre public

### 1. Warren Buffett est mort, à 96 ans (déjà dans le carrousel)
Berkshire Hathaway a annoncé mardi 1er décembre que Warren Buffett, né le 30 août 1930 à Omaha, « est mort paisiblement le 1er décembre ». Il avait quitté la direction générale fin 2025, puis la présidence du conseil en septembre 2026 (son fils Howard lui a succédé). Cause du décès non communiquée. C'est le sujet qui parle le plus à des débutants : intérêts composés, patience, fonds indiciel.
Écart à trancher : le carrousel affiche une fortune de 160 Md$ (Bloomberg) ; l'article LiveNow Fox parle de « près de 170 Md$ ». Les deux sont des estimations : garder une seule source et la nommer.
Sources : LiveNow Fox / FOX 4 (1/12) https://www.fox4news.com/news/warren-buffett-billionaire-investor-dies-96 ; Al Jazeera (passage de la présidence, 18/09) https://www.aljazeera.com/amp/economy/2026/9/18/warren-buffett-steps-down-as-berkshire-hathaway-chairman

### 2. Krach du bitcoin : environ −12 % jeudi après une alerte sur le chiffrement (NOUVEAU)
Mercredi 2/12, la NSA a demandé aux administrations les plus sensibles d'accélérer leur passage à un chiffrement résistant à l'informatique quantique, en indiquant que des entreprises d'IA lui avaient signalé des découvertes récentes touchant certains chiffrements en usage. Jeudi, le bitcoin plonge : environ 52 000 $ (environ 47 900 €), de −11 % à −13 % selon l'heure, avec un plus bas sous 51 000 $, son niveau le plus faible depuis plus de deux ans. Le marché des cryptos perd environ 200 Md$ en 24 h (CoinGecko, via Reuters). En face, les valeurs de cybersécurité bondissent : Palo Alto Networks environ +15 % en séance, Zscaler +15 %, et à Francfort Secunet +16 %. Contrepoint à citer : la Maison-Blanche, la NSA et la CISA estiment que ces progrès ne sont pas une menace « immédiate et généralisée », et Binance comme Coinbase disent que le bitcoin n'est pas compromis aujourd'hui.
Pédagogie : un actif sans revenus (ni bénéfices, ni dividendes) ne vaut que la confiance qu'on lui accorde ; quand cette confiance vacille, la chute est brutale. Les vendeurs forcés (1,86 Md$ de positions liquidées en 24 h selon CoinGlass) accélèrent le mouvement.
Attention : chiffres en séance, très variables (51 602 $ à 12 h 22 à New York selon Motley Fool, 52 313 $ selon Wisevoter vers 10 h 49, 53 115 $ selon TradingNEWS). Le bitcoin cote en continu : reprendre le cours vendredi matin.
Sources : MoneyVox (3/12, 18 h 18) https://www.moneyvox.fr/bourse/actualites/111556/crypto-krach-le-cac-40-en-equilibre-journal-de-la-bourse-du-jeudi-3-decembre-2026 ; Yahoo Finance (direct du 3/12) https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-3-dow-sp-500-nasdaq-crypto-encryption-135336408.html ; Revolution Magazine (Reuters, CoinGecko, CoinGlass) https://www.revolutionmagazine.com/bitcoin-chute-quantique-alerte-nsa-cryptos.html ; Motley Fool https://www.fool.com/coverage/stock-market-today/2026/12/03/stock-market-today-dec-3-wall-street-s-ai-trade-takes-a-turn-as-cybersecurity-stocks-surge-and-nvidia-ceo-faces-congress/

### 3. Zone euro : l'inflation recule à 3,7 %, le Livret A reste en dessous (déjà dans le carrousel)
Estimation rapide d'Eurostat, mardi 1/12 : 3,7 % sur un an en novembre, contre 4,0 % en octobre ; inflation sous-jacente 2,4 % (2,6 %) ; énergie +18,1 % (21,0 %), en baisse de 1,5 % sur le seul mois. France : 3,2 % en indice harmonisé (3,7 % en octobre), 2,9 % selon l'indice Insee. Le taux de dépôt de la BCE est à 2,50 % ; une hausse d'un quart de point reste largement attendue le 17 décembre (XTB), sans probabilité chiffrée dans mes sources. Les chiffres du carrousel sont confirmés.
Sources : France Épargne (1/12) https://www.france-epargne.fr/news/zone-euro-linflation-ralentit-en-novembre-avec-lenergie-premier-recul-depuis-juin ; XTB (1/12) https://www.xtb.com/fr/analyses-marches/inflation-zone-euro-novembre-2026 ; communiqué Eurostat (page bloquée ce soir) https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-01122026-ap

### 4. Paris : +2,57 % sur la semaine, l'aéro et la défense en tête (déjà dans le carrousel, chiffres à compléter)
Le CAC 40 finit jeudi à 8 365,59 points (+0,08 %), après +1,72 % mercredi. Clôture du vendredi 27/11 : 8 156,09 points. Sur la semaine, du vendredi 27/11 au jeudi 3/12 : +2,57 % hors dividendes (calcul de notre part). Jeudi, STMicroelectronics +5,50 %, Thales +4,91 %, Legrand +3,53 % ; Stellantis −6,03 % à 3,20 € après qu'UBS est passé à « vendre » (objectif 2,80 €). Hors CAC, Safran +1,95 % (projet de rachat de Theon), Alstom +3,37 % (contrat d'environ 1,9 Md€ au Royaume-Uni).
À reporter dans `carrousel.py` : `CAC_27 = 8156.09` et `CAC_03 = 8365.59`.
Sources : ABC Bourse (3/12) https://www.abcbourse.com/marches/cac-40-la-bourse-de-paris-cloture-en-legere-progression-air-france-klm-change_707113 ; BFM Bourse (3/12) https://www.tradingsat.com/cac-40-FR0003500008/actualites/cac-40-alors-que-la-defense-a-grimpe-a-la-bourse-de-paris-le-cac-40-gagne-encore-un-peu-de-terrain-1174946.html ; Idéal Investisseur (27/11) https://www.ideal-investisseur.fr/en/stocks-cryptocurrencies/defense-and-steel-in-the-spotlight-cac-40-closes-up-at-8-156-points-s-p-expected-to-weigh-in-on-french-debt-34109.html ; MoneyVox (27/11) https://www.moneyvox.fr/bourse/actualites/111472/0-58-pour-le-cac-40-opa-ia-le-journal-de-la-bourse-du-vendredi-27-novembre-2026

### 5. Nvidia : Jensen Huang admet en public la contrebande de ses puces (déjà dans le carrousel, à actualiser)
Après près de 12 heures à huis clos mardi à la Chambre, Jensen Huang a témoigné jeudi en audition publique devant la commission bancaire du Sénat, sous serment. Il y reconnaît pour la première fois publiquement que des ordinateurs contenant des puces Nvidia passent en contrebande vers la Chine. L'action réagit peu : 151,38 $ (−0,2 %) en début d'après-midi selon le Boston Globe, 149,34 $ (−1,57 %) à 13 h 37 à New York selon Yahoo Finance, après −3 % plus tôt dans la séance. Elle reste en baisse d'environ 19 % depuis janvier.
Écart à corriger : la diapo indique « Nvidia, mercredi 2/12 : −3 % ». D'après mes sources, ce −3 % est la baisse de jeudi matin, avant l'audition. La clôture de mercredi se déduit à environ 151,7 $ (environ 139,8 €), mais aucune source lue ne la donne directement. Formulation sûre pour la diapo : « jeudi, l'action a perdu jusqu'à 3 % avant de se reprendre ».
Sources : Boston Globe (direct du 3/12) https://www.bostonglobe.com/2026/12/03/nation/nvidia-jensen-huang-senate-hearing-live-updates/ ; Yahoo Finance (direct du 3/12, lien ci-dessus) ; 24/7 Wall St. https://247wallst.com/investing/2026/12/03/nvidia-falls-3-ahead-of-jensen-huangs-senate-hearing-as-cathie-wood-trims-stake-broadcom-holds-steady-amd-little-changed/

### 6. Salesforce : bon trimestre, mauvaise prévision, environ −7 à −10 % (déjà dans le carrousel)
Communiqué du 2/12 (trimestre clos le 31 octobre) : chiffre d'affaires 11,63 Md$ (environ 10,7 Md€), +13 % sur un an, au-dessus des 11,47 Md$ attendus. Mais la prévision du trimestre en cours, 12,14 à 12,29 Md$, reste sous le consensus de 12,34 Md$. Clôture de mercredi 192,37 $ (177,20 €) ; −10,6 % après la séance (171,92 $). Jeudi en séance : −7 % à −9 % selon les relevés (Motley Fool écrit −9,19 % dans son texte, son bandeau affiche −7,00 %). Leçon toujours valable : une action regarde devant.
Sources : communiqué Salesforce (SEC, 8-K) https://www.sec.gov/Archives/edgar/data/0001108524/000110852426000258/crm-q3fy27xexhibit991.htm ; 24/7 Wall St. https://247wallst.com/investing/2026/12/03/sam-altman-showed-up-on-salesforces-earnings-call-crm-stock-still-sank-10/ ; Motley Fool (lien ci-dessus)

### 7. Wall Street : la série du Dow s'arrête à 7 (déjà dans le carrousel, à actualiser)
Mercredi 2/12, clôtures : Dow Jones 51 257,32 (+0,63 %, 7e hausse d'affilée), S&P 500 7 401,26 (−0,04 %), Nasdaq 24 689,01 (−0,45 %). Jeudi en séance, le Dow recule (51 100,20, −0,31 % à 13 h 37 à New York selon Yahoo Finance ; jusqu'à −0,76 % plus tôt) : TradingNEWS écrit que sa plus longue série de hausses depuis plus d'un an prend fin. S&P 500 et Nasdaq hésitent autour de zéro. Taux à 10 ans américain vers 5,07 %. Une hausse d'un quart de point de la Fed le 9 décembre est « largement intégrée » (Motley Fool, Zacks) ; je n'ai pas trouvé ce soir de probabilité chiffrée qui confirme le 96 % de la diapo.
Sources : Zacks via Yahoo Finance (clôtures du 2/12) https://finance.yahoo.com/markets/stocks/articles/stock-market-news-dec-3-081400488.html ; TradingNEWS (3/12) https://www.tradingnews.com/news/wall-street-slips-as-bitcoin-crashes-on-quantum-warning-and-salesforce-sinks-10-sp-500-eyes-7500-usd ; FinanceFeeds (série de 7) https://financefeeds.com/dow-jones-51257-thursday-futures-fall-after-seventh-straight-gain-bull-51770-bear-50019/

### 8. Gazole : sous 2,04 €/L, le plein de 50 L à environ 102 € (NOUVEAU)
Moyenne nationale hors autoroutes, données officielles du 2/12 vers 16 h : gazole 2,039 €/L (2,048 €/L le 30/11), SP95-E10 1,903 €/L. Plus de la moitié des stations (4 616 sur 9 077) affichent le gazole sous 2 €, contre 701 le 24/11. Selon la série hebdomadaire du ministère, le gazole est passé de 2,3706 €/L le 30 octobre à 2,0193 €/L le 27 novembre, soit −35,1 centimes. Les ventes de gazole des stocks stratégiques de l'État ont pris fin le 30 novembre ; les distributeurs qui en ont acheté doivent en répercuter l'avantage jusqu'au 31 mars 2027, et la fin de ces ventes n'a pas fait remonter les prix à ce stade. Sur autoroute, 2,195 €/L.
Sources : Selectra (3/12, 8 h 16) https://selectra.info/energie/actualites/marche/gazole-fin-ventes-stocks-etat-prix-pompe ; Bourse Inside (3/12) https://bourseinside.fr/economie/prix-du-gazole-apres-la-fin-des-stocks-strategiques-de-letat-voici-ce-que-coute-vraiment-un-plein-de-50-litres/

### 9. Pétrole : le Brent reflue après la flambée de mardi (déjà dans le carrousel)
Jeudi vers 17 h 45, le Brent (échéance février) cède 1,3 % à 94,05 $ (environ 86,6 €), le WTI 1,5 % à 85,69 $. Le +4,81 % à 94,79 $ de mardi n'a pas été recoupé ce soir (je n'ai pas relu la source du carrousel).
Source : BFM Bourse (3/12, lien ci-dessus)

### 10. Cyber Monday : 15,6 Md$ (déjà dans le carrousel)
Non revérifié ce soir : chiffres d'Adobe repris tels quels dans le carrousel. À garder seulement si la place le permet.

### À surveiller, sans en faire une news
- Air France-KLM changerait de nom de groupe : ABC Bourse annonce « Aravel Group » jeudi, action +2,4 % ; les marques Air France et KLM restent (Air Journal, cité par Aviation A2Z). Une seule source pour le nom ce soir : à confirmer par le communiqué du groupe avant d'en parler. https://www.abcbourse.com/marches/cac-40-la-bourse-de-paris-cloture-en-legere-progression-air-france-klm-change_707113
- ETF éligibles au PEA : MoneyVox titre que le gouvernement écarte un changement des règles (article non lu, rien à affirmer pour l'instant).
- Introductions en bourse : aucune introduction notable trouvée cette semaine à Paris ou New York. Rubrique écartée faute de source.
- Livret A : pas de nouveau chiffre cette semaine (la collecte de novembre sera publiée par la Caisse des Dépôts vers la fin décembre).

## 2. Proposition pour le carrousel

Le carrousel monté a 9 diapos de sujets. Le fait le plus spectaculaire de jeudi, le krach du bitcoin, n'y est pas. Si tu veux resserrer à 6 sujets :

1. Warren Buffett (diapos 1 et 2, inchangées, fonds prêts).
2. Krach du bitcoin et alerte sur le chiffrement (nouveau décor `fond_crypto.jpg`, prompt dans `prompts_gemini_veille.md`). Pédagogie : actif sans revenus, confiance, ventes forcées. Bulle possible : « Mon portefeuille|est sous clé ? ».
3. Zone euro : inflation à 3,7 %, Livret A sous l'inflation (`fond_halles.jpg`).
4. Paris : +2,57 % sur la semaine, l'aéro et la défense en tête (`fond_aero.jpg`), avec le gazole sous 2,04 €/L en ligne bonus ou en diapo dédiée (`fond_gazole.jpg`).
5. Nvidia : l'aveu public de Huang au Sénat (`fond_audition.jpg`), action presque stable.
6. Salesforce : bons chiffres, action en chute (`fond_nuages.jpg`).

Si tu gardes 9 sujets, le plus simple est de remplacer Cyber Monday (le moins lié au portefeuille d'un Français) par le bitcoin, et de fusionner Wall Street dans la diapo Nvidia ou Salesforce.

Angle de couverture : garder la rue d'Omaha au crépuscule et l'hommage à Buffett, c'est le sujet de la semaine. Variante seulement si tu fais du bitcoin la une : « Le bitcoin s'effondre 😱 », décor `fond_couverture_crypto.jpg` (prompt fourni), Mister Coin qui lit le journal en bas à gauche.

Question d'engagement : ta question « Et toi, quelle leçon de Buffett te marque le plus ? » colle à la semaine, je la garderais. Variantes liées à l'actualité : « Et toi, tu aurais tenu comme Buffett pendant 61 ans ? 👇 » ou, si le bitcoin est en avant, « Et toi, tu as déjà acheté du bitcoin ? 👇 ».

## 3. Chiffres à revérifier vendredi matin

- Taux BCE du 03/12 (et du 04/12 si tu publies l'après-midi) : remplacer `R = 1.0856` et recalculer tous les montants en euros.
- Wall Street, clôtures du jeudi 3/12 : Dow, S&P 500, Nasdaq (ce soir, cours en séance seulement), et confirmer la fin de la série du Dow.
- Nvidia : clôture exacte de mercredi (≈ 151,7 $ déduit) et de jeudi ; corriger la ligne « mercredi 2/12 : −3 % ».
- Salesforce : clôture de jeudi (entre −7 % et −10 % selon les relevés en séance).
- Bitcoin : cours vendredi matin (cote en continu), et le « plus bas depuis » (deux sources disent août 2024, une septembre 2024 : écrire « plus bas depuis plus de deux ans »).
- Fed du 9 décembre : la probabilité de 96 % de la diapo (CME FedWatch) n'a pas été recoupée ce soir.
- Buffett : fortune 160 ou 170 Md$ selon la source ; garder une seule source nommée.
- Brent : niveau du vendredi matin si la diapo affiche un cours ; le +4,81 % de mardi reste à recouper.
- Gazole : nouvelle moyenne du jour et bulletin hebdomadaire du ministère (publié le vendredi).
- CAC 40 : la variation hebdomadaire passera de +2,57 % (au jeudi) à la valeur de vendredi soir si tu publies après la clôture.

## 4. Ce que je n'ai pas pu vérifier
- Taux de référence BCE des 2 et 3 décembre : page Banque de France refusée ; le 1,0856 du 2/12 vient du carrousel.
- Communiqué Eurostat : page bloquée (redirection), chiffres repris de France Épargne et XTB qui concordent.
- CNBC (direct de l'audition) et Roole (prix du jour) : pages inaccessibles.
- Nom « Aravel Group » d'Air France-KLM : une seule source.

Contenu pédagogique, pas un conseil en investissement.
