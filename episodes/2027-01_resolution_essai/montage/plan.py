"""Déroulé : temps des plans, voix, sous-titres. Tout se règle ici."""
FPS=60
PLANS=[('p01',0.0,6.95,'plans/p01.mp4',.12,.835),('p02',6.95,12.8,'plans/p02.mp4',0,.98)]
DUR=12.8
# début et fin dans la source, instant dans le film, texte (mot clé entre crochets, | = coupe, @x = instant mesuré du premier mot)
VOIX=[(0,3.45,.2,"Et si ta résolution [2027]|@2.12 tenait en [un seul geste] ?"),
(3.5,6.7,3.75,"Mettre un peu de côté,|[chaque mois],|dès le [jour de la paie]."),
(6.7,10.03,7.25,"[50\u00a0€ par mois],|@8.82 c'est [600\u00a0€]|@9.52 à la fin de l'année.")]
