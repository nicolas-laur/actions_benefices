# Dessin animé avec Flow piloté dans Chrome : méthode et bilan

Essai du 25/12/2026, « La résolution 2027 » : 12,8 s, 2 images, 2 clips, 36 crédits, environ une heure de la demande à la vidéo finale. Dossier : `episodes/2027-01_resolution_essai/`.

## Qui fait quoi

Nicolas donne le sujet, le plafond de crédits et l'accord de téléchargement, choisit les images, génère la voix (ElevenLabs), valide l'aperçu, publie. Claude fait le reste. Le Mac et Chrome restent allumés pendant la partie Flow seulement ; le montage et le rendu se font dans le cloud.

## Déroulé

1. Script court, puis compte des mots : la voix de Thomas dit environ 3,8 mots par seconde (38 mots en 10 s). Finir par une question au spectateur.
2. Images dans Flow : nouveau projet, agent coupé, Image, 9:16, Nano Banana 3, 2K, x4, 0 crédit affiché. La référence de Mister Coin se prend dans le projet « Dessin animé AB » (« + », menu du projet, Importations, `classique_reference_m…`), sans rien importer du Mac.
3. Planche-contact numérotée envoyée à Nicolas, avec un avis. Capture par zoom de la zone de l'image.
4. Image suivante par « Modifier » sur l'image choisie : le décor reste au pixel près. L'ancienne version passe dans l'historique ; pour la réutiliser, menu ⋮ de sa vignette, « Enregistrer dans les projets ».
5. Voix reçue : la transcrire, mesurer sa durée, et seulement ensuite fixer la longueur des clips.
6. Clips : Vidéo, Images (pas Ingrédients), 9:16, Omni 1.2 Flash, 720p, x1, durée au plus juste (3 crédits par seconde). Lire la ligne « La génération utilisera N crédits » avant chaque lancement.
7. Télécharger en 720p, récupérer dans Téléchargements (accès en lecture seule), contrôler image par image.
8. Montage : copier `montage/` et `couverture.py` de cet épisode, régler `plan.py`. Aperçu 720p à 60 i/s (4 à 6 min), validation, puis agrandissement (environ 6 s par image, 28 min ici) et rendu 1080p (5 min).
9. Contrôles : nombre d'images, images identiques, sauts, volume, images clés, comparaison avec l'aperçu.

## Critique de l'essai

Ce qui a marché : décor identique d'un plan à l'autre, clips bons du premier coup, aucun import à la main, coût lu avant chaque lancement, sous le plafond.

Ce qui aurait dû être mieux :

- La voix ne finit pas par une question au spectateur, alors que `docs/retours.md` le demande. La question n'est que dans les légendes. C'est l'oubli le plus important : relire les retours avant d'écrire le script.
- Le premier plan dure 7 s et il ne se passe presque plus rien après la chute de la pièce (vers 2 s). Le hochement de tête demandé se voit à peine. Il fallait un plan de plus, par exemple un calendrier sur « le jour de la paie », ou un geste au milieu du clip.
- Durée de voix annoncée : 14 à 16 s. Réelle : 10 s. Le devis en crédits était donc faux (48 au lieu de 36).
- Sous-titres calés au nombre de lettres : jusqu'à 0,4 s d'avance sur la voix, d'où un aperçu refait. Mesurer d'abord les instants des mots clés en transcrivant des débuts de phrase de plus en plus longs.
- Le passage en mode Vidéo avait gardé x4 : Flow affichait 96 crédits. Vu à temps, mais le nombre de clips doit être remis à x1 avant toute autre chose.
- L'image 3 a servi de base avant que Nicolas l'ait choisie. Sans conséquence, car gratuit et validé ensuite, mais il aurait fallu reposer la question tout de suite.
- L'agrandissement a pris 28 minutes. La variante plus rapide de `hd.py` (entrée réduite à 75 %, 1,7 fois plus vite) existe et n'a pas été utilisée.

## Reste à prouver

Un seul épisode de deux plans ne suffit pas à valider la méthode : à tester sur 5 ou 6 plans, avec un personnage de plus et au moins un clip raté à refaire.
