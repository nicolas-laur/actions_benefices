"""Déroulé de l'épisode : temps de chaque plan, placement de chaque phrase, sous-titres. Tout se règle ici."""
FPS=60
# plan, début, fin, clip, départ dans le clip, vitesse
PLANS=[('p01',0.0,5.0,'plans/p01.mp4',.8,1.36),('p02',5.0,9.6,'montage/p02_ok.mp4',.35,1.0),('p03',9.6,17.6,'plans/p03.mp4',0,1.0),
('p04',17.6,20.4,None,0,1),('p05',20.4,27.9,'plans/p05.mp4',.4,1.0),('p06',27.9,33.6,'plans/p06.mp4',2.3,1.0),
('p07',33.6,40.9,'montage/p07_ok.mp4',0,.63),('p08',40.9,47.3,None,0,1),('p09',47.3,53.7,'plans/p09.mp4',0,1.0),
('p10',53.7,63.5,'plans/p10.mp4',0,.81),('p11',63.5,68.6,'plans/p11.mp4',3.8,.82),('p12',68.6,73.1,'plans/p12.mp4',3.5,1.0),('p13',73.1,82.9,'plans/p13.mp4',0,.81)]
DUR=82.9
# source, début et fin dans la source, instant dans le film, texte (mot clé entre crochets, | = coupe de sous-titre)
VOIX=[(1,.0,1.45,.5,"Noël [2012]."),(1,1.95,4.45,2.4,"Dans une petite maison|pleine de lumière,"),
(1,4.53,6.45,5.2,"Bébé Coin n'attendait|qu'une chose :"),(1,6.52,8.1,7.2,"une [console de jeux]."),
(1,8.3,10.15,13.2,"Mais son père lui avait offert…"),(1,10.3,12.2,17.9,"[cent actions] Nvidia."),
(3,0,1.5,20.95,"Ne t'en fais pas, fils."),(3,1.6,3.08,23.45,"Tu me remercieras [plus tard]."),
(1,12.3,16.5,28.1,"À l'époque, Nvidia fabriquait|surtout des cartes graphiques|pour les [jeux vidéo]."),(1,16.7,18.1,32.3,"Son père [y croyait]."),
(1,18.42,20.0,33.8,"Il y a eu des [hivers rudes] :"),(1,20.2,23.85,35.5,"deux fois, l'action a perdu|[plus de la moitié] de sa valeur."),(1,24.1,25.4,39.5,"Il n'a [rien vendu]."),
(1,25.88,27.3,41.1,"Les années ont passé."),(1,27.45,28.9,42.95,"Le petit a [grandi]."),(1,29.1,31.9,44.7,"Aujourd'hui, on l'appelle|[Mister Coin]."),
(1,32.1,34.25,47.5,"L'action a été divisée|[deux fois] :"),(1,34.3,36.6,49.7,"les cent sont devenues [4\u00a0000]."),(1,36.85,40.1,52.2,"Cet automne encore,|elle a perdu|[la moitié] de sa valeur."),
(1,40.45,46.75,55.8,"Et pourtant,|ce cadeau d'un peu plus|de [mille dollars]|vaut aujourd'hui environ|[un demi-million d'euros]."),
(1,47.18,48.95,63.8,"Noël [2026]."),(1,49.25,52.65,65.8,"Le plus beau cadeau de son père,|ce n'était pas l'argent."),(1,52.68,53.85,69.35,"C'était [le temps]…"),(1,54.0,55.6,70.6,"et l'envie de le [transmettre]."),
(1,55.95,56.8,73.6,"Et toi,"),(1,56.85,58.51,74.6,"qu'est-ce que tu aimerais|[transmettre] ?"),(2,0,1.95,77.5,None)]
# valeurs du jour : clôture du 24/12/2026 141,83 $ ; BCE du 24/12/2026 1 € = 1,0695 $
USD=4000*141.83; EUR=USD/1.0695
fr=lambda v:f"{round(v):,}".replace(',','\u202f')
# hauteur des sous-titres par plan : on évite l'enveloppe, la boîte et les visages
YSUB=dict(p03=290,p07=480,p11=290,p12=290,p13=290)
