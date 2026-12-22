"""Plan 1 de Papa Coin, entierement en code : gouache multiplan (cairo + OpenCV)."""
import cairocffi as C, numpy as np, cv2, math, sys, subprocess
W,H,FPS,N=1080,1920,30,210
FX,FY=446,1010            # centre de la fenetre (point de fuite du travelling)
S=2.0
rng=np.random.default_rng(12)
def surf(w,h): return C.ImageSurface(C.FORMAT_ARGB32,w,h)
def arr(s): return np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data(),strides=(s.get_stride(),4,1))
def hexc(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,c in st: g.add_color_stop_rgb(o,*hexc(c))
    return g
def rad(x,y,r,*st):
    g=C.RadialGradient(x,y,0,x,y,r)
    for o,c,a in st: g.add_color_stop_rgba(o,*hexc(c),a)
    return g
def noise(h,w,sc,seed):
    r=np.random.default_rng(seed); n=r.normal(size=(max(2,int(h/sc)+2),max(2,int(w/sc)+2))).astype(np.float32)
    return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
def paint(s,passes,ang,seed=0,wob=3.0,aj=.35):
    a=arr(s); h,w=a.shape[:2]
    if wob:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
        a[:]=cv2.remap(a.copy(),xx+noise(h,w,26,seed)*wob,yy+noise(h,w,26,seed+1)*wob,cv2.INTER_LINEAR)
    s.mark_dirty(); r=np.random.default_rng(seed)
    for n,L,wd,op in passes:
        src=cv2.blur(a,(5,5)); ys,xs=np.nonzero(a[:,:,3]>120)
        k=r.integers(0,len(ys),n); c=C.Context(s); c.set_operator(C.OPERATOR_ATOP); c.set_line_cap(C.LINE_CAP_ROUND)
        J=r.normal(size=(n,5))
        for i in range(n):
            y,x=int(ys[k[i]]),int(xs[k[i]]); p=src[y,x]; al=max(p[3],1)/255
            v=1+J[i,0]*.075; t=J[i,1]*.02
            t0=(ang(x/w,y/h) if callable(ang) else ang)+J[i,2]*aj; l=L*(1+.35*J[i,3])/2
            c.set_source_rgba(min(1,max(0,p[2]/255/al*v+t)),min(1,max(0,p[1]/255/al*v)),min(1,max(0,p[0]/255/al*v-t)),op)
            c.set_line_width(max(1,wd*(1+.3*J[i,4]))); dx,dy=math.cos(t0)*l,math.sin(t0)*l
            c.move_to(x-dx,y-dy); c.curve_to(x-dx*.3,y-dy*.3+l*.12,x+dx*.3,y+dy*.3+l*.12,x+dx,y+dy); c.stroke()
        s.flush()
    return s
def layer(draw,passes,ang,seed,sc=S,wob=3,aj=.35,pad=300):
    s=surf(int((W+2*pad)*sc),int((H+2*pad)*sc)); c=C.Context(s); c.scale(sc,sc); c.translate(pad,pad); draw(c); s.flush()
    paint(s,passes,ang,seed,wob,aj); return arr(s).copy(),sc,pad
def poly(c,p):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def hill(c,pts,bot):
    c.move_to(pts[0][0],bot); c.line_to(*pts[0])
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        m=(x0+x1)/2; c.curve_to(m,y0,m,y1,x1,y1)
    c.line_to(pts[-1][0],bot); c.close_path()
def pine(c,x,y,h,r,dark='#17324a',mid='#24506a',snow='#c9dcf0',lit=None):
    w=h*.46
    c.set_source_rgb(*hexc('#2a1d22')); c.rectangle(x-h*.03,y-h*.1,h*.06,h*.12); c.fill()
    T=6
    for i in range(T):
        yb=y-h*.07-(T-1-i)*h*.0-(i)*h*.145; hw=w*(1-i/T*.86)/1; yt=yb-h*.27
        def tier(k,dy,c1):
            c.move_to(x+r.normal()*2,yt+dy)
            n=5
            c.curve_to(x+hw*.2*k,yt+h*.12+dy,x+hw*.6*k,yb-h*.03+dy,x+hw*k,yb+dy)
            for j in range(n):
                xa=x+hw*k*(1-2*(j+.5)/n); xb=x+hw*k*(1-2*(j+1)/n)
                c.curve_to(xa+4,yb+h*.035+dy,xa-4,yb+h*.035+dy,xb,yb+dy+(0 if j%2 else -h*.012))
            c.curve_to(x-hw*.6*k,yb-h*.03+dy,x-hw*.2*k,yt+h*.12+dy,x,yt+dy); c.close_path()
        tier(1,0,0); c.set_source(lin(x-hw,0,x+hw,0,(0,mid),(.55,dark),(1,dark))); c.fill()
        # neige posee sur les branches, du cote de la lune (gauche)
        c.save(); tier(1,0,0); c.clip(); c.move_to(x+hw*.12,yt-4)
        c.curve_to(x-hw*.02,yt+h*.15,x-hw*.42,yb-h*.015,x-hw*1.05,yb+h*.02); c.line_to(x-hw*1.1,yt); c.close_path()
        c.set_source_rgb(*hexc(snow)); c.fill()
        c.move_to(x+hw*.02,yt-4); c.curve_to(x+hw*.12,yt+h*.13,x+hw*.5,yb-h*.028,x+hw*1.03,yb+h*.012); c.line_to(x+hw,yt); c.close_path()
        c.set_source_rgb(*hexc(lit or '#7f9cc4')); c.fill(); c.restore()
def d_sky(c):
    c.set_source(lin(0,-300,0,1300,(0,'#0a1636'),(.45,'#14305e'),(.75,'#2f5a86'),(1,'#7d8fb0'))); c.paint()
    c.set_source(rad(800,370,620,(0,'#f6e8c0',.55),(.25,'#9fb8d8',.35),(1,'#2f5a86',0))); c.paint()
    r=np.random.default_rng(5)
    for i in range(9):
        x,y,w=r.uniform(-200,1200),r.uniform(480,860),r.uniform(260,560)
        for j in range(5):
            c.save(); c.translate(x+(j-2)*w*.2,y+r.normal()*10); c.scale(w*.22,26+r.uniform(0,16)); c.arc(0,0,1,0,7); c.restore()
            c.set_source_rgba(*hexc('#6f8db8'),.28); c.fill()
def d_moon(c):
    c.set_source(rad(800,370,82,(0,'#fff8df',1),(.8,'#fbe9b4',1),(1,'#f0d591',1))); c.arc(800,370,82,0,7); c.fill()
    for x,y,r in ((775,350,15),(825,392,20),(812,338,8),(782,402,9)): c.set_source_rgba(*hexc('#dcc489'),.6); c.arc(x,y,r,0,7); c.fill()
def d_far(c):
    r=np.random.default_rng(3)
    hill(c,[(-300,960),(-60,860),(160,900),(420,800),(640,880),(860,790),(1090,870),(1380,800)],2300)
    c.set_source(lin(0,780,0,1250,(0,'#a9bfdd'),(.5,'#7191bf'),(1,'#5879ab'))); c.fill()
    for i in range(46):
        x=r.uniform(-280,1360); pine(c,x,900+60*math.sin(x/130)+r.uniform(0,40),r.uniform(80,130),r,'#2c4f78','#3d6690','#a9c1de','#6c8ebb')
def d_mid(c):
    r=np.random.default_rng(8)
    hill(c,[(-300,1040),(0,1070),(300,1120),(620,1090),(900,1030),(1380,1060)],2300)
    c.set_source(lin(0,1020,0,1500,(0,'#b7cbe6'),(1,'#5f80b3'))); c.fill()
    for x,y,h in ((-150,1120,420),(60,1110,350),(-30,1150,480),(930,1090,420),(1060,1110,520),(1190,1120,480),(830,1085,300),(180,1125,270)): pine(c,x,y,h,r,'#173650','#285a72','#bdd3ea')
def ground_glow(c):
    c.save(); c.translate(FX,1235); c.scale(1,.42); c.set_source(rad(0,0,330,(0,'#ffd27a',.85),(.45,'#f7ae58',.42),(1,'#e88f4a',0))); c.arc(0,0,330,0,7); c.fill(); c.restore()
def d_house(c):
    # sol
    hill(c,[(-300,1200),(60,1170),(360,1192),(700,1190),(960,1165),(1380,1205)],2400)
    c.set_source(lin(0,1150,0,1750,(0,'#d3e0f2'),(.35,'#93aeda'),(1,'#50709f'))); c.fill()
    # chemin
    c.move_to(655,1192); c.curve_to(640,1270,560,1330,500,1420); c.curve_to(430,1530,470,1700,560,2100); c.line_to(980,2100)
    c.curve_to(760,1700,640,1560,690,1430); c.curve_to(730,1330,745,1260,742,1192); c.close_path(); c.set_source(lin(0,1190,0,1700,(0,'#c9b9c4'),(.25,'#8299c6'),(1,'#456494'))); c.fill()
    # cheminee
    c.set_source(lin(690,0,765,0,(0,'#a5563f'),(1,'#5f2c30'))); c.rectangle(690,615,74,190); c.fill()
    c.save(); c.rectangle(690,615,74,190); c.clip()
    for j in range(8):
        for i in range(4):
            c.set_source_rgba(*hexc('#3e1c22'),.5); c.set_line_width(2.5); c.rectangle(690+i*27-(j%2)*13,615+j*22,27,22); c.stroke()
    c.restore(); c.set_source_rgb(*hexc('#eef4fc')); c.move_to(676,622); c.curve_to(678,585,776,585,778,622); c.curve_to(760,634,700,630,676,622); c.fill()
    # murs
    wall=[(250,900),(830,900),(822,1200),(258,1200)]
    poly(c,wall); c.set_source(lin(250,0,830,0,(0,'#c98f5e'),(.5,'#a7683f'),(1,'#6d3f33'))); c.fill()
    for i in range(8):
        y=905+i*38; c.set_source_rgba(*hexc('#4a2722'),.55); c.set_line_width(4); c.move_to(252,y); c.curve_to(440,y+4,640,y-3,828,y); c.stroke()
        c.set_source_rgba(*hexc('#f2c48b'),.25); c.set_line_width(3); c.move_to(252,y+6); c.line_to(700,y+5); c.stroke()
    # pignon
    poly(c,[(240,905),(540,655),(840,905)]); c.set_source(lin(300,650,800,900,(0,'#b97c50'),(1,'#613730'))); c.fill()
    for i in range(1,14):
        x=240+i*43; c.set_source_rgba(*hexc('#46241f'),.45); c.set_line_width(3); c.move_to(x,905); c.line_to(x,905-250*(1-abs(x-540)/300)); c.stroke()
    c.arc(540,800,38,0,7); c.set_source(rad(540,800,40,(0,'#ffe9a6',1),(1,'#f3a94e',1))); c.fill_preserve(); c.set_source_rgb(*hexc('#4d2b24')); c.set_line_width(10); c.stroke()
    c.set_line_width(5); c.move_to(540,762); c.line_to(540,838); c.move_to(502,800); c.line_to(578,800); c.stroke()
    # toit de neige
    c.move_to(185,945); c.curve_to(200,890,300,800,400,718); c.curve_to(470,655,505,612,540,606); c.curve_to(580,612,620,660,690,722)
    c.curve_to(780,800,880,890,896,945); c.curve_to(880,972,850,968,838,940); c.curve_to(760,860,620,745,540,690)
    c.curve_to(450,750,320,860,246,940); c.curve_to(232,970,198,970,185,945); c.close_path()
    c.set_source(lin(200,640,880,960,(0,'#f7fbff'),(.45,'#dbe7f7'),(1,'#7b98c8'))); c.fill()
    r=np.random.default_rng(4)
    for i in range(18):   # glacons
        t=(i+.5)/18; x=250+580*t; y=905-240*(1-abs(x-540)/300)+22
        c.set_source_rgba(*hexc('#dcebfb'),.9); l=r.uniform(14,40); poly(c,[(x-5,y),(x+5,y),(x,y+l)]); c.fill()
    # porte
    c.set_source(lin(640,0,755,0,(0,'#8f2f34'),(1,'#5a1c2a'))); c.move_to(645,1200); c.line_to(645,1010); c.curve_to(645,950,752,950,752,1010); c.line_to(752,1200); c.fill_preserve()
    c.set_source_rgb(*hexc('#3b1a1c')); c.set_line_width(9); c.stroke()
    c.set_source_rgb(*hexc('#f1c25c')); c.arc(735,1110,7,0,7); c.fill()
    c.set_line_width(17); c.set_source_rgb(*hexc('#2c6a48')); c.arc(698,1045,27,0,7); c.stroke()
    for a in range(7): c.set_source_rgb(*hexc('#d8413c')); c.arc(698+27*math.cos(a*.9),1045+27*math.sin(a*.9),5,0,7); c.fill()
    c.set_source_rgb(*hexc('#d23b3a')); poly(c,[(698,1072),(680,1060),(680,1086)]); c.fill(); poly(c,[(698,1072),(716,1060),(716,1086)]); c.fill()
    # marche enneigee et congeres
    c.set_source_rgb(*hexc('#e6eefa')); c.move_to(612,1214); c.curve_to(620,1186,780,1186,790,1214); c.fill()
    hill(c,[(180,1216),(300,1172),(430,1198),(600,1206)],1235); c.set_source(lin(0,1170,0,1235,(0,'#f3f7fd'),(1,'#b9cbe6'))); c.fill()
    hill(c,[(770,1212),(850,1170),(930,1208)],1232); c.fill()
    ground_glow(c)
    # chaleur autour de la fenetre
    c.set_source(rad(FX,FY,260,(0,'#ffcf72',.55),(1,'#f0a04a',0))); c.arc(FX,FY,260,0,7); c.save(); c.clip(); c.paint(); c.restore()
    # ouverture
    c.set_operator(C.OPERATOR_CLEAR); c.rectangle(FX-96,FY-92,192,184); c.fill(); c.set_operator(C.OPERATOR_OVER)
def d_frame(c):   # menuiserie de la fenetre, volets, appui
    for k in (-1,1):
        x0=FX+k*112; x1=FX+k*170; poly(c,[(x0,FY-104),(x1,FY-100),(x1,FY+100),(x0,FY+106)]); c.set_source(lin(x0,0,x1,0,(0,'#3f8262'),(1,'#1f4a42'))); c.fill()
        for j in range(8): c.set_source_rgba(*hexc('#143229'),.7); c.set_line_width(3); y=FY-84+j*24; c.move_to(x0+k*7,y); c.line_to(x1-k*7,y); c.stroke()
    c.set_source_rgb(*hexc('#f1e3c6')); c.set_line_width(18); c.rectangle(FX-101,FY-97,202,194); c.stroke()
    c.set_source_rgba(*hexc('#8c6a4a'),.7); c.set_line_width(3); c.rectangle(FX-111,FY-107,222,214); c.stroke(); c.rectangle(FX-92,FY-88,184,176); c.stroke()
    c.set_source_rgb(*hexc('#f1e3c6')); c.set_line_width(8); c.move_to(FX,FY-92); c.line_to(FX,FY+92); c.move_to(FX-94,FY-22); c.line_to(FX+94,FY-22); c.stroke()
    c.set_source(lin(0,FY+86,0,FY+124,(0,'#ffffff'),(1,'#b7cae6'))); c.move_to(FX-128,FY+116); c.curve_to(FX-128,FY+84,FX-60,FY+92,FX-10,FY+86); c.curve_to(FX+50,FY+80,FX+128,FY+84,FX+128,FY+116); c.close_path(); c.fill()
    c.move_to(FX-116,FY-100); c.curve_to(FX-100,FY-132,FX+100,FY-132,FX+116,FY-100); c.close_path(); c.fill()
def d_fore(c):
    r=np.random.default_rng(2)
    hill(c,[(-300,1560),(80,1500),(420,1590),(800,1580),(1100,1490),(1380,1530)],2400)
    c.set_source(lin(0,1490,0,1950,(0,'#a9c0e2'),(.25,'#6c8dc0'),(1,'#2f4b7c'))); c.fill()
    pine(c,-20,1640,1050,r,'#0d2136','#1b3f56','#9db9dc','#4a6b9c'); pine(c,1115,1650,1180,r,'#0d2136','#1b3f56','#9db9dc','#4a6b9c')
INK=hexc('#3a1a12')
def coin_bebe(c,x,y,R,look,sq,blink,arms):
    c.save(); c.translate(x,y); c.scale(1/ sq**.5,sq); lw=R*.055
    for k in (-1,1):
        c.set_line_cap(C.LINE_CAP_ROUND)
        ex,ey=k*R*1.42,-R*(.15+.75*arms)
        for col,w in ((INK,R*.27),(hexc('#f6b233'),R*.16)):
            c.set_source_rgb(*col); c.set_line_width(w); c.move_to(k*R*.9,R*.15); c.curve_to(k*R*1.3,R*.35,k*R*1.5,R*.1,ex,ey); c.stroke()
        for a,l in ((0,.0),(-.7,.2),(0,.24),(.7,.2)):
            c.arc(ex+math.sin(a)*R*l,ey-R*.08-math.cos(a)*R*l,R*(.2 if l==0 else .1),0,7); c.set_source_rgb(*hexc('#fff6e2')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw*.7); c.stroke()
        c.arc(ex,ey-R*.08,R*.17,0,7); c.set_source_rgb(*hexc('#fff6e2')); c.fill()
    c.arc(0,0,R,0,7); c.set_source_rgb(*hexc('#f3a62a')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw*1.5); c.stroke()
    c.arc(0,0,R*.84,0,7); c.set_source(lin(-R,-R,R,R,(0,'#ffe07a'),(.5,'#ffc53d'),(1,'#f0a52a'))); c.fill_preserve(); c.set_source_rgba(*hexc('#a8621b'),.9); c.set_line_width(lw*.7); c.stroke()
    c.save(); c.arc(0,0,R*.82,0,7); c.clip(); c.set_source_rgba(1,1,.9,.28); poly(c,[(-R*.75,R*.3),(R*.15,-R),(R*.5,-R),(-R*.5,R*.7)]); c.fill(); c.restore()
    for k in (-1,1):
        c.save(); c.translate(k*R*.3,-R*.14); c.scale(R*.2,R*.31*(1 if not blink else .08)); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hexc('#fffaf0')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        if not blink:
            c.save(); c.translate(k*R*.3+look*R*.06,-R*.08); c.scale(R*.12,R*.21); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*INK); c.fill()
            c.arc(k*R*.3+look*R*.06+R*.04,-R*.17,R*.045,0,7); c.set_source_rgb(1,1,1); c.fill()
        c.arc(k*R*.56,R*.2,R*.13,0,7); c.set_source_rgba(*hexc('#f2703f'),.5); c.fill()
        c.move_to(k*R*.42,-R*.6); c.curve_to(k*R*.36,-R*.68,k*R*.24,-R*.68,k*R*.18,-R*.6); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.move_to(-R*.36,R*.26); c.curve_to(-R*.2,R*.72,R*.2,R*.72,R*.36,R*.26); c.close_path(); c.set_source_rgb(*hexc('#6e1f1c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    c.save(); c.translate(0,R*.52); c.scale(R*.16,R*.08); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*hexc('#f08a78')); c.fill()
    c.move_to(-R*.8,R*.66); c.curve_to(-R*.3,R*1.05,R*.3,R*1.05,R*.8,R*.66); c.line_to(R*.7,R*.95); c.curve_to(R*.3,R*1.28,-R*.3,R*1.28,-R*.7,R*.95); c.close_path()
    c.set_source_rgb(*hexc('#d5352f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke(); c.restore()
def d_room(c):
    c.set_source(lin(0,FY-150,0,FY+150,(0,'#f2b35a'),(.6,'#e8953f'),(1,'#a9552d'))); c.paint()
    for i in range(14): c.set_source_rgba(*hexc('#c9742f'),.35); c.rectangle(FX-190+i*30,FY-170,12,330); c.fill()
    c.set_source(rad(FX+20,FY-40,190,(0,'#fff1b0',.9),(1,'#ffd070',0))); c.paint()
    x,y=FX+52,FY+100
    for i,(hw,yb,yt) in enumerate(((66,0,-80),(54,-42,-118),(40,-84,-152),(25,-122,-178))):
        c.move_to(x,y+yt); c.curve_to(x+hw*.3,y+yt+30,x+hw*.7,y+yb-10,x+hw,y+yb); c.curve_to(x+hw*.4,y+yb+14,x-hw*.4,y+yb+14,x-hw,y+yb); c.curve_to(x-hw*.7,y+yb-10,x-hw*.3,y+yt+30,x,y+yt); c.close_path()
        c.set_source(lin(x-hw,0,x+hw,0,(0,'#3f9160'),(1,'#1d5a44'))); c.fill()
    c.set_source_rgb(*hexc('#d8433a')); c.rectangle(FX-88,FY+52,52,50); c.fill(); c.set_source_rgb(*hexc('#ffd45e')); c.rectangle(FX-67,FY+52,10,50); c.fill()
BOULES=[(52,30),(25,72),(80,80),(66,-8),(36,2),(58,-46),(44,52),(92,98),(70,48),(48,-28)]
def room_live(c,t):
    x0,y0=FX,FY
    for i,(dx,dy) in enumerate(BOULES):
        col=('#ff5b4a','#ffd75e','#7fd0ff','#ff9ad0')[i%4]; g=.65+.35*math.sin(t*2.2+i*1.7)
        c.arc(x0+dx,y0+dy,5.2,0,7); c.set_source_rgb(*hexc(col)); c.fill()
        c.set_source(rad(x0+dx,y0+dy,17,(0,'#fff2b8',.75*g),(1,'#ffd070',0))); c.arc(x0+dx,y0+dy,17,0,7); c.fill()
    c.set_source_rgb(*hexc('#ffe27a')); st=[(x0+52+(13 if k%2==0 else 5.5)*math.sin(k*math.pi/5),y0-82-(13 if k%2==0 else 5.5)*math.cos(k*math.pi/5)) for k in range(10)]; poly(c,st); c.fill()
    # Bebe Coin sautille d'impatience (0,62 s par saut, ecrasement au contact)
    p=(t/.62)%1; hop=max(0,math.sin(p*math.pi))**.8; land=max(0,1-p/.14)+max(0,(p-.9)/.1)
    coin_bebe(c,x0-38,y0+46-hop*30,31,.9+.2*math.sin(t*1.3),1+.10*hop-.09*min(1,land),(t%2.7)>2.58,hop)
def ease(u): return u*u*(3-2*u)
def comp(bg,l):
    inv=cv2.cvtColor(255-l[:,:,3],cv2.COLOR_GRAY2BGR); return cv2.add(cv2.multiply(bg,inv,scale=1/255),l[:,:,:3])
def place(L,z,cx,cy):
    a,sc,pad=L; k=z/sc
    M=np.float32([[k,0,cx-(FX+pad)*z+ (0)],[0,k,cy-(FY+pad)*z]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR)
print('peinture',flush=True)
P=lambda n:[(n,110,34,.34),(n*2,64,16,.42),(n*3,30,7,.45)]
if __name__=='__main__':
    L_sky=layer(d_sky,P(3200),lambda x,y:math.sin(x*4+y*3)*.35,1,1.1,0)
    L_moon=layer(d_moon,[(300,24,8,.35)],.6,2,1.3,1)
    L_far=layer(d_far,[(2500,70,20,.3),(9000,24,6,.45)],.12,3,1.35,2)
    L_mid=layer(d_mid,[(3000,80,22,.3),(12000,28,7,.45)],.2,4,1.6,2.5)
    L_house=layer(d_house,[(4000,80,20,.28),(18000,36,8,.40),(14000,18,4,.45)],lambda x,y:.08,5,2.0,2.5,.25)
    L_frame=layer(d_frame,[(2500,22,5,.4)],.05,6,2.0,1.2,.2)
    L_room=layer(d_room,[(3000,34,9,.4)],1.4,7,2.0,1)
    L_fore=layer(d_fore,[(2500,120,30,.3),(9000,48,12,.42)],.25,8,1.5,3)
    r=np.random.default_rng(77); FL=[(r.uniform(-100,W+100),r.uniform(0,H+80),z,r.uniform(0,6.3),r.uniform(.7,1.3)) for z,n in ((.35,220),(.7,120),(1.5,46),(3.0,9)) for _ in range(n)]
    stars=[(r.uniform(-80,1160),r.uniform(20,720),r.uniform(1.2,3.2),r.uniform(0,6)) for _ in range(80)]
    grain=[np.clip(r.normal(128,5.2,(H//2,W//2)),0,255).astype(np.uint8) for _ in range(6)]
    paper=cv2.normalize(noise(H,W,3,90)+noise(H,W,9,91)*.8,None,241,255,cv2.NORM_MINMAX).astype(np.uint8); paper=cv2.cvtColor(paper,cv2.COLOR_GRAY2BGR)
    yy,xx=np.mgrid[0:H,0:W]; vg=np.clip(255*(1.02-.42*(((xx-540)/760)**2+((yy-900)/1180)**2)**1.25),0,255).astype(np.uint8); vg=cv2.cvtColor(vg,cv2.COLOR_GRAY2BGR)
    static=cv2.multiply(vg,paper,scale=1/255)
    def frame(i):
        t=i/FPS; u=ease(min(1,i/(N-1)))*.96+.04*i/(N-1)
        cx=FX+(540-FX)*u; cy=FY+(860-FY)*u; Z=lambda e:math.exp(math.log(2.05)*u*e)
        ofs=lambda e:(FX+(cx-FX)*e,FY+(cy-FY)*e)
        f=place(L_sky,Z(.05)*1.02,*ofs(.1))[:,:,:3].copy()
        s=surf(W,H); c=C.Context(s)
        for x,y,rr,ph in stars:
            a=.45+.45*math.sin(t*1.8+ph); c.set_source_rgba(1,.97,.85,a); c.arc(x+(cx-FX)*.1,y+(cy-FY)*.1,rr,0,7); c.fill()
        s.flush(); f=comp(f,arr(s))
        f=comp(f,place(L_moon,Z(.06),*ofs(.1))); f=comp(f,place(L_far,Z(.22),*ofs(.3))); f=comp(f,place(L_mid,Z(.5),*ofs(.6)))
        # fumee (derriere la maison)
        s=surf(W,H); c=C.Context(s); z=Z(1); c.translate(cx,cy); c.scale(z,z); c.translate(-FX,-FY)
        for k in range(15):
            q=((t*.16+k/15)%1); x=727+q*150+22*math.sin(q*7+t*.7+k*.3); y=600-q*430; R=16+62*q; al=.42*min(1,q*8)*(1-q)**1.2
            c.set_source(C.RadialGradient(x,y,0,x,y,R)); g=C.RadialGradient(x-R*.25,y-R*.25,0,x,y,R); g.add_color_stop_rgba(0,.93,.93,.98,al); g.add_color_stop_rgba(.7,.66,.72,.86,al*.8); g.add_color_stop_rgba(1,.6,.68,.85,0); c.set_source(g); c.arc(x,y,R,0,7); c.fill()
        s.flush(); f=comp(f,arr(s))
        rz=Z(.9); room=place(L_room,rz,*ofs(1)); m=place(L_house,z,cx,cy)
        # interieur, visible seulement dans l'ouverture
        s=surf(W,H); c=C.Context(s); c.translate(cx,cy); c.scale(rz,rz); c.translate(-FX,-FY); room_live(c,t); s.flush()
        inn=comp(room[:,:,:3],arr(s)); x0,x1,y0,y1=[int(v) for v in (cx-100*z,cx+100*z,cy-96*z,cy+96*z)]
        f[max(0,y0):y1,max(0,x0):x1]=inn[max(0,y0):y1,max(0,x0):x1]
        f=comp(f,m); f=comp(f,place(L_frame,z,cx,cy))
        # reflet froid sur la vitre + halo chaud qui respire
        s=surf(W,H); c=C.Context(s); c.translate(cx,cy); c.scale(z,z); g=.92+.08*math.sin(t*3.1)*math.sin(t*1.3+1)
        c.rectangle(-92,-88,184,176); c.save(); c.clip(); c.set_source_rgba(.85,.93,1,.13); poly(c,[(-92,40),(20,-88),(56,-88),(-92,88)]); c.fill(); c.restore()
        s.flush(); f=comp(f,arr(s))
        s=surf(W//4,H//4); c=C.Context(s); c.scale(.25,.25); c.set_source(rad(cx,cy,430*z**.7,(0,'#ffb850',.40*g),(.4,'#f59a40',.16*g),(1,'#f59a40',0))); c.paint(); s.flush()
        f=cv2.add(f,cv2.resize(arr(s)[:,:,:3],(W,H)))
        s=surf(W,H); c=C.Context(s)
        def flakes(lo,hi):
            for x,y,d,ph,sp in FL:
                if not lo<=d<hi: continue
                e=1+(Z(.4+.4*d)-1); yy=(y+t*(62+58*d)*sp)%(H+80)-40; X=x+math.sin(t*.9*sp+ph)*(10+9*d)+t*10*d
                X=cx+(X-cx)*e; Y=cy+(yy-cy)*e; R=2.1+2.5*d; warm=math.exp(-((X-cx)**2+(Y-cy)**2)/(2*(230*z)**2))
                al=.9 if d<2 else .42
                if d<2: c.set_source_rgba(.90+.1*warm,.95-.03*warm,1-.25*warm,al); c.arc(X,Y,R,0,7); c.fill()
                else:
                    gr=C.RadialGradient(X,Y,0,X,Y,R*1.7); gr.add_color_stop_rgba(0,.93,.96,1,al); gr.add_color_stop_rgba(.5,.93,.96,1,al*.8); gr.add_color_stop_rgba(1,.93,.96,1,0); c.set_source(gr); c.arc(X,Y,R*1.7,0,7); c.fill()
        flakes(0,1); s.flush(); f=comp(f,arr(s)); f=comp(f,place(L_fore,Z(2.3),*ofs(1.25)))
        s=surf(W,H); c=C.Context(s); flakes(1,9); s.flush(); f=comp(f,arr(s))
        f=cv2.multiply(f,static,scale=1/255)
        G=cv2.cvtColor(cv2.resize(grain[(i//2)%6],(W,H)),cv2.COLOR_GRAY2BGR); f=cv2.addWeighted(f,1,G,.5,-64)
        return f
    if len(sys.argv)>1 and sys.argv[1]=='png':
        for i in map(int,sys.argv[2:]): cv2.imwrite(f'p1_{i:03d}.jpg',frame(i),[1,92])
    else:
        ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -movflags +faststart plan1_tmp.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(N): ff.stdin.write(frame(i).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
