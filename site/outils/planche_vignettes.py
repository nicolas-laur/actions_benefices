"""Planche de contrôle des vignettes de la page Vidéos : chaque vignette avec sa date et son titre, pour vérifier à l'œil
qu'elle correspond à sa publication (retour de Nicolas du 19/12/2026 : couverture de Buy, borrow, die sur la fiche Nvidia).
python3 site/outils/planche_vignettes.py <dossier de sortie> [nombre de lignes, 24 par défaut] -> planche_vignettes.png"""
import ast, os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src = open(f'{R}/contenu/donnees.py').read(); i = src.index('VIDEOS = ') + 9; d = 0
for j, c in enumerate(src[i:], i):
    d += (c == '[') - (c == ']')
    if d == 0: break
n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
rows = [r for r in ast.literal_eval(src[i:j+1])[:n]]
W, H, cols = 180, 320, 8; lig = (len(rows) + cols - 1) // cols
fp = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; f = ImageFont.truetype(fp, 13) if os.path.exists(fp) else ImageFont.load_default()
sheet = Image.new('RGB', (cols*W, lig*(H+50)), 'white'); dr = ImageDraw.Draw(sheet)
for k, r in enumerate(rows):
    x, y = (k % cols)*W, (k // cols)*(H+50)
    if r[5] and os.path.exists(f'{R}/assets/videos/{r[5]}'):
        sheet.paste(Image.open(f'{R}/assets/videos/{r[5]}').convert('RGB').resize((W-6, H-6)), (x+3, y+3))
    else: dr.text((x+10, y+H//2), 'SANS VIGNETTE' if not r[5] else 'FICHIER ABSENT', fill='red', font=f)
    dr.text((x+3, y+H), r[0], fill='red', font=f); dr.text((x+3, y+H+16), r[1][:24], fill='black', font=f); dr.text((x+3, y+H+31), r[1][24:48], fill='black', font=f)
out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'planche_vignettes.png'); sheet.save(out); print(out, len(rows), 'vignettes')
