# Sources : L'IA a cassé le chiffrement d'Internet ? (relevé du 09/12 au 10/12/2026)

Statuts utilisés à l'écran : « confirmé » (source primaire), « affirmé par » (presse citant des sources), « rumeur » (aucune preuve publiée).

## Les faits
- Rumeur : le 29/11/2026, Elon Musk relaie sur X un message de Franz Bruckhoff (26 et 28/11) affirmant qu'un laboratoire d'IA aurait cassé RSA-2048 : « I've heard this from a few people ». Aucune preuve publiée. Statut : rumeur.
- NSA, 02/12/2026 : avis technique « Immediate Actions to Push Toward Post-Quantum » (PP-26-4956), demande aux opérateurs des systèmes de sécurité nationale d'« accélérer immédiatement » la transition post-quantique, en citant des découvertes de développeurs d'IA de pointe. Déclaration commune ONCD, NSA, CISA (whitehouse.gov, « Encryption Statement ») : ces avancées « ne présentent pas une menace immédiate et généralisée ». Statut : confirmé.
- Déclaration de soutien du 02/12 : Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI et Oracle (Meta seulement dans certaines copies). Non citée à l'écran.
- NIST, 03/12 : se dit confiant dans ses normes post-quantiques et annonce un calendrier de retrait plus agressif, pas encore publié. Non cité à la voix.
- Financial Times, 03/12 (deux sources) et NCSC britannique : les découvertes ne cassent pas RSA-2048, elles portent sur d'autres algorithmes en usage, non nommés. Statut : affirmé par.
- Anthropic et OpenAI, déclaration commune du 05/12 (anthropic.com/news/joint-statement-cryptography et openai.com) : faiblesses trouvées séparément en testant des modèles non publiés ; « The weaknesses are in the underlying mathematics and have always existed » ; pas de menace immédiate pour le public ; normes post-quantiques du NIST non touchées ; sans rapport avec les articles d'Anthropic sur les réseaux euclidiens du 01/12. Statut : confirmé.
- ANSSI, avis du 04/12 (cyber.gouv.fr, « Avis de l'ANSSI sur les avancées permises par l'IA et leur impact sur la cryptographie ») : l'attaque des articles du 01/12 est théorique et quantique (plus de 2^100 opérations), sans implication pratique ; d'ici fin 2030, migrer tous les systèmes sensibles vers le post-quantique, puis ne plus déployer de produit sans post-quantique. L'avis ne cite ni AES-256, ni RSA-2048, ni TLS 1.3 (la synthèse de presse du brief était fausse).
- AMF, communiqué du 04/12 : demande aux acteurs financiers qu'elle supervise d'accorder « un haut niveau de priorité » à leur transition post-quantique (relayé par Cryptoast).

## Les ordres de grandeur
- Une clé RSA-2048 est un nombre de 617 chiffres décimaux (2 048 × log10 2 = 616,5). RSA-896 : 270 chiffres (896 × log10 2 = 269,7), plus grand nombre RSA factorisé publiquement, en septembre 2026 (à confirmer à la source académique). Les chiffres affichés à l'écran sont illustratifs.

## Les marchés
- Bitcoin : 77 521 $ le 01/11 → 59 552 $ le 01/12 (−23 % en novembre, huit semaines de baisse) ; 03/12 : environ 50 700 $, plus bas depuis août 2024 ; environ 40 800 $ le week-end des 5 et 6/12 (plus bas depuis janvier 2024) ; environ 45 000 $ le 09/12 avant la décision de la Fed (cryptoticker.io, cointribune). Réunion de la Fed les 8 et 9/12, hausse de 25 points de base largement anticipée. Bitcoin utilise des courbes elliptiques, pas RSA.
- CrowdStrike (Nasdaq, CRWD) : clôture 239,25 $ le 02/12 → 271,62 $ le 03/12 (+13,53 %), 267,31 $ le 04/12 ; 257,23 $ le 08/12 (+4,79 %) ; 246,09 $ le 09/12 (−4,3 %, Unusual Whales). Fin 2025 : 468,76 $, soit 117,19 $ après la division par 4 de 2026 ; +110 % depuis janvier au 09/12. Rachat de Zscaler en actions (43,9 Md$) annoncé.
- Palo Alto Networks (PANW) : environ +14 % le 03/12 (Barchart) ; 471,11 $ le 08/12 (+3,51 %). Michael Burry a pris des positions vendeuses sur CrowdStrike et Palo Alto (Benzinga, 09/12) ; selon lui, Palo Alto vaut 30 fois ses ventes contre moins de 10 un an plus tôt.
- Thales (Euronext Paris, HO) : +6,6 % à 263 € en séance le 03/12 (Boursier.com) ; branche cyber : +0,2 % sur les neuf premiers mois de 2026.
- PER de CrowdStrike à 2 920 (GuruFocus) écarté : bénéfice comptable presque nul, ratio sans signification.

## Noms cités par les analystes et la presse (article Synapse, lecture d'AlphaValue ; presse)
États-Unis : CrowdStrike, Palo Alto Networks, Cloudflare, Okta, IBM. Europe : Thales, Infineon, Orange, Sopra Steria. Retirés : Zscaler (rachat par CrowdStrike en cours), Atos (situation fragile), Capgemini (détenue par Nicolas). Ce n'est pas une recommandation.
