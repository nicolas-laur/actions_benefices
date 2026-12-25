"""Couverture 1080×1920, titre lisible aussi dans la grille Instagram (3:4, y de 240 à 1680). python3 couverture.py image.png sortie.png"""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
f=cv2.imread(sys.argv[1]).astype(np.float32); y=np.arange(1920)[:,None,None]; f*=np.interp(y,[0,560,760],[.5,.62,1]).astype(np.float32)
im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); F=lambda z:ImageFont.truetype('../../fonts/Limelight-Regular.ttf',z)
T=[("Ma résolution",330,112,(255,240,205)),("2027",490,210,(255,203,92))]
g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
for s,yy,z,c in T: d.text((540,yy+8),s,font=F(z),fill=(20,8,2,255),anchor='mm',stroke_width=10,stroke_fill=(20,8,2,255))
im.alpha_composite(Image.fromarray(cv2.GaussianBlur(np.asarray(g),(0,0),9))); d=ImageDraw.Draw(im)
for s,yy,z,c in T: d.text((540,yy),s,font=F(z),fill=c+(255,),anchor='mm',stroke_width=5,stroke_fill=(70,32,10,255)); assert F(z).getlength(s)<900
im.convert('RGB').save(sys.argv[2])
