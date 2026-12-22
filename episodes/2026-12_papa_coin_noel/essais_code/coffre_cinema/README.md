# Décor 3D cinéma animé (Blender Cycles), méthode testée le 22/12
1. `pip install bpy OpenEXR` ; `coffre_3d_mister_coin.py` extrait Mister Coin de son clip Veo en 60 i/s (dossier /tmp/demo/coin).
2. `anim.py 4000 300 100 34` (reprend où il s'est arrêté) : deux vues de référence complètes (environ 12 min chacune), le bloc d'or seul une image sur deux (1 min chacune), la position 3D de chaque pixel (3 s par image). Environ 1 h 15 pour 2 s. Essai rapide : `anim.py 4000 300 30 10` (moins de 10 min).
3. `monte.py an100 sortie.mp4` : reconstruit le mouvement de caméra, pose le compteur et compose Mister Coin (3 min).
Limites : mouvement de caméra court, lumière et reflet de Mister Coin calculés sur une seule pose.
