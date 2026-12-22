import bpy,math,random,sys
from mathutils import Vector
R=random.Random(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.data.collections.new('s'); S.collection.children.link(C)
# ---------- materiaux
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); return m,t,b
def N(t,k,**kw):
    n=t.nodes.new(k)
    for a,v in kw.items():
        if a[0]=='_': n.inputs[a[1:].replace('_',' ')].default_value=v
        else: setattr(n,a,v)
    return n
def ramp(t,src,*st):
    r=N(t,'ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(st): e.new(.5)
    for x,(p,c) in zip(e,st): x.position=p; x.color=(*c,1) if len(c)==3 else c
    t.links.new(src,r.inputs[0]); return r.outputs[0]
def hx(h): 
    f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4); return tuple(f(int(h[i:i+2],16)/255) for i in (1,3,5))
g=lambda v:(v,v,v)
def obj_coord(t,scale=(1,1,1),kind='Object'):
    c=N(t,'ShaderNodeTexCoord'); m=N(t,'ShaderNodeMapping'); m.inputs['Scale'].default_value=scale; t.links.new(c.outputs[kind],m.inputs[0]); return m.outputs[0]
def mix(t,f,a,b,bl='MIX'):
    m=N(t,'ShaderNodeMix',data_type='RGBA',blend_type=bl); 
    for s,v in ((m.inputs[0],f),(m.inputs[6],a),(m.inputs[7],b)):
        if hasattr(v,'links') or hasattr(v,'is_linked'): t.links.new(v,s)
        else: s.default_value=v if not isinstance(v,tuple) or len(v)==4 else (*v,1)
    return m.outputs[2]
def metal(name,clean,dirty,r0,r1,wear=1.0,scr=(3,60,60),bump=.12,bev=.02,ao=.35):
    """metal vieilli : patine dans les creux (AO), aretes polies, rayures, traces de doigts"""
    m,t,b=mat(name); L=t.links.new
    co=obj_coord(t); n1=N(t,'ShaderNodeTexNoise',_Scale=2.3,_Detail=9,_Roughness=.68); L(co,n1.inputs[0])
    n2=N(t,'ShaderNodeTexNoise',_Scale=1,_Detail=6); L(obj_coord(t,scr),n2.inputs[0])
    a=N(t,'ShaderNodeAmbientOcclusion',samples=6,_Distance=ao); gr=ramp(t,a.outputs['AO'],(.35,g(1)),(.92,g(0)))
    gm=ramp(t,n1.outputs[0],(.42,g(0)),(.68,g(1)))
    f=N(t,'ShaderNodeMath',operation='MAXIMUM'); L(gr,f.inputs[0]); q=N(t,'ShaderNodeMath',operation='MULTIPLY'); L(gm,q.inputs[0]); q.inputs[1].default_value=.55*wear; L(q.outputs[0],f.inputs[1])
    L(mix(t,f.outputs[0],hx(clean),hx(dirty)),b.inputs['Base Color'])
    ro=N(t,'ShaderNodeMapRange',_To_Min=r0,_To_Max=r1); L(f.outputs[0],ro.inputs[0]); rs=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(n2.outputs[0],rs.inputs[0]); rs.inputs[1].default_value=.16; L(ro.outputs[0],rs.inputs[2]); L(rs.outputs[0],b.inputs['Roughness'])
    b.inputs['Metallic'].default_value=1
    bv=N(t,'ShaderNodeBevel',samples=3,_Radius=bev); bu=N(t,'ShaderNodeBump',_Strength=bump,_Distance=.02); L(n2.outputs[0],bu.inputs['Height']); L(bv.outputs[0],bu.inputs['Normal']); L(bu.outputs[0],b.inputs['Normal']); return m
brass=metal('laiton','#e0ab52','#5a3a17',.16,.5); brassD=metal('laiton sombre','#a87434','#2e1c0d',.28,.6)
steel=metal('acier','#a9a7a2','#3a3632',.24,.55,scr=(2,2,90)); steelD=metal('acier sombre','#5d5b58','#1d1a18',.34,.62,scr=(70,2,2))
gold=metal('or','#ffd060','#e8a22e',.20,.36,wear=.5,scr=(30,30,8),bump=.10,bev=.01,ao=.05)
def enamel(name,c1,c2,ro):
    m,t,b=mat(name); L=t.links.new; n=N(t,'ShaderNodeTexNoise',_Scale=1.4,_Detail=10,_Roughness=.7); L(obj_coord(t,kind='Object'),n.inputs[0])
    a=N(t,'ShaderNodeAmbientOcclusion',samples=6,_Distance=.25); d=ramp(t,a.outputs['AO'],(.3,g(.25)),(.95,g(1)))
    L(mix(t,1.0,mix(t,ramp(t,n.outputs[0],(.3,g(0)),(.7,g(1))),hx(c1),hx(c2)),d,'MULTIPLY'),b.inputs['Base Color']); r=N(t,'ShaderNodeMapRange',_To_Min=ro,_To_Max=ro+.25); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness'])
    b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.12; bv=N(t,'ShaderNodeBevel',samples=3,_Radius=.015); bu=N(t,'ShaderNodeBump',_Strength=.08,_Distance=.02); L(n.outputs[0],bu.inputs['Height']); L(bv.outputs[0],bu.inputs['Normal']); L(bu.outputs[0],b.inputs['Normal']); return m
green=enamel('email vert','#1d4a3c','#12332b',.3); black=enamel('email noir','#0b0908','#16110e',.18); plaster=enamel('plafond','#5c4a34','#3f3122',.6)
def veins(t,co,sc,seed,w0=.012,w1=.05):
    """veines de marbre : bandes fines la ou un bruit deforme passe par 0,5"""
    L=t.links.new; o=N(t,'ShaderNodeVectorMath',operation='ADD'); L(co,o.inputs[0]); o.inputs[1].default_value=(seed,seed*1.7,seed*.6)
    n=N(t,'ShaderNodeTexNoise',_Scale=sc,_Detail=8,_Roughness=.62,_Distortion=1.4); L(o.outputs[0],n.inputs[0]); s=N(t,'ShaderNodeMath',operation='SUBTRACT'); L(n.outputs[0],s.inputs[0]); s.inputs[1].default_value=.5
    a=N(t,'ShaderNodeMath',operation='ABSOLUTE'); L(s.outputs[0],a.inputs[0]); return ramp(t,a.outputs[0],(0,g(1)),(w0,g(.55)),(w1,g(0))),n.outputs[0]
def marble(name,base,cloud,vein,ro=.06,sc=.9,checker=None):
    m,t,b=mat(name); L=t.links.new; co=obj_coord(t); 
    if checker:   # dalles posees en diagonale, chacune coupee dans un bloc different
        rot=N(t,'ShaderNodeMapping'); rot.inputs['Rotation'].default_value=(0,0,math.pi/4); L(co,rot.inputs[0]); T=1.25
        sp=N(t,'ShaderNodeSeparateXYZ'); L(rot.outputs[0],sp.inputs[0]); fl=[];fr=[]
        for k in 'XY':
            d=N(t,'ShaderNodeMath',operation='DIVIDE'); L(sp.outputs[k],d.inputs[0]); d.inputs[1].default_value=T; f=N(t,'ShaderNodeMath',operation='FLOOR'); L(d.outputs[0],f.inputs[0]); fl.append(f); p=N(t,'ShaderNodeMath',operation='PINGPONG'); L(d.outputs[0],p.inputs[0]); p.inputs[1].default_value=.5; fr.append(p)
        cb=N(t,'ShaderNodeCombineXYZ'); L(fl[0].outputs[0],cb.inputs[0]); L(fl[1].outputs[0],cb.inputs[1]); wn=N(t,'ShaderNodeTexWhiteNoise'); L(cb.outputs[0],wn.inputs[0])
        off=N(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD'); L(wn.outputs['Color'],off.inputs[0]); off.inputs[1].default_value=(40,40,40); L(co,off.inputs[2]); cv=off.outputs[0]
        ad=N(t,'ShaderNodeMath',operation='ADD'); L(fl[0].outputs[0],ad.inputs[0]); L(fl[1].outputs[0],ad.inputs[1]); par=N(t,'ShaderNodeMath',operation='FLOORED_MODULO'); L(ad.outputs[0],par.inputs[0]); par.inputs[1].default_value=2
        mn=N(t,'ShaderNodeMath',operation='MINIMUM'); L(fr[0].outputs[0],mn.inputs[0]); L(fr[1].outputs[0],mn.inputs[1]); joint=ramp(t,mn.outputs[0],(.0035,g(0)),(.0075,g(1)))
    else: cv=co
    def one(b0,c0,v0,s):
        v,n=veins(t,cv,sc,s); v2,_=veins(t,cv,sc*2.7,s+9,.006,.022); c=mix(t,ramp(t,n,(.3,g(0)),(.72,g(1))),hx(b0),hx(c0)); c=mix(t,v,c,hx(v0)); q=N(t,'ShaderNodeMath',operation='MULTIPLY'); L(v2,q.inputs[0]); q.inputs[1].default_value=.45; return mix(t,q.outputs[0],c,hx(v0))
    c=one(base,cloud,vein,2.0); n=N(t,'ShaderNodeTexNoise',_Scale=1.1,_Detail=9,_Roughness=.72); L(co,n.inputs[0])
    if checker:
        c=mix(t,par.outputs[0],c,one(*checker,31.0)); vr=N(t,'ShaderNodeMapRange',_To_Min=.78,_To_Max=1.08); L(wn.outputs['Value'],vr.inputs[0]); c=mix(t,1.0,c,vr.outputs[0],'MULTIPLY'); c=mix(t,joint,hx('#1a140e'),c)
        bu=N(t,'ShaderNodeBump',_Strength=.5,_Distance=.01); L(joint,bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    else:
        bv=N(t,'ShaderNodeBevel',samples=3,_Radius=.03); L(bv.outputs[0],b.inputs['Normal'])
    L(c,b.inputs['Base Color']); r=N(t,'ShaderNodeMapRange',_From_Min=.35,_From_Max=.72,_To_Min=ro,_To_Max=ro+.20); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness']); b.inputs['IOR'].default_value=1.75 if checker else 1.55; return m
floor=marble('sol','#dccfb4','#cbb68f','#9a7c54',.03,.6,('#1a2a25','#0e1815','#4f6257')); verde=marble('marbre vert','#12382d','#081d17','#8fae98',.05,1.1); noir=marble('marbre noir','#0e0c0b','#1b1613','#c69a55',.05,1.0)
def emis(n,c,s):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=N(t,'ShaderNodeEmission'); e.inputs[0].default_value=(*hx(c),1); e.inputs[1].default_value=s; o=N(t,'ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
bulb=emis('opaline','#ffd394',2.0)
# ---------- geometrie
def put(o,m=None,bevel=0,smooth=False,seg=3):
    for c in list(o.users_collection): c.objects.unlink(o)
    C.objects.link(o)
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    if smooth or bevel:
        for p in o.data.polygons: p.use_smooth=True
        if bevel: w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def box(x,y,z,sx,sy,sz,m,bv=.03): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return put(o,m,bv)
def cyl(x,y,z,r,h,m,ax='Z',bv=0,v=96,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z),rotation={'Z':(0,0,0),'Y':(math.pi/2,0,0),'X':(0,math.pi/2,0)}[ax]); o=bpy.context.object; put(o,m,bv)
    if not bv: 
        for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def tor(x,y,z,r,w,m,ax='Y',v=144): bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,major_segments=v,minor_segments=20,location=(x,y,z),rotation={'Z':(0,0,0),'Y':(math.pi/2,0,0),'X':(0,math.pi/2,0)}[ax]); return put(bpy.context.object,m,0,True)
def sph(x,y,z,r,m): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=40,ring_count=24,location=(x,y,z)); return put(bpy.context.object,m,0,True)
def inst(o,x,y,z,rot=(0,0,0)): q=o.copy(); q.location=(x,y,z); q.rotation_euler=rot; C.objects.link(q); return q
def join(l):
    bpy.ops.object.select_all(action='DESELECT')
    for o in l:
        bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.convert(target='MESH'); bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); return bpy.context.object
XW,YB,ZC=3.75,10.2,9.2
box(0,0,-.5,30,60,1,floor,0)
# murs de casiers
def casier(w,h,key=2):
    l=[box(0,0,0,w-.03,.10,h-.03,green,.012),box(0,-.055,0,w-.12,.04,h-.12,brassD,.014),box(0,-.082,0,w-.19,.03,h-.19,brass,.012)]
    for k in range(key): x=(k-.5*(key-1))*.17; l+=[cyl(x,-.105,-h*.12,.047,.03,brass,'Y',.006,32),box(x,-.122,-h*.12,.012,.006,.045,black,0)]
    l+=[box(0,-.102,h*.17,.21,.012,.085,brassD,.006),box(0,-.110,h*.17,.17,.006,.055,plaster,0)]
    o=join(l); o.location=(0,0,-50); return o
c1,c2=casier(.78,.52),casier(1.56,.86)
z=.62; rows=[]
for h in (.86,.86,.52,.52,.52,.52,.52,.52,.52,.52,.52,.52,.52): rows.append((z+h/2,h)); z+=h
for s in (-1,1):
    box(s*(XW+.42),0,5,.6,42,10,steelD,0); box(s*(XW+.02),0,.3,.34,42,.6,noir,.03); box(s*(XW-.03),0,.63,.32,42,.07,brass,.02); box(s*(XW-.05),0,z+.1,.4,42,.2,brass,.05); box(s*(XW-.1),0,z+.42,.6,42,.42,green,.08); box(s*(XW-.2),0,z+.68,.8,42,.12,brassD,.04)
    for zz,h in rows:
        w=1.56 if h>.6 else .78; y=-9.0
        while y<YB-.3:
            inst(c2 if h>.6 else c1,s*(XW+.06)+R.gauss(0,.003),y+w/2,zz,(R.gauss(0,.004),0,-s*math.pi/2+R.gauss(0,.006))); y+=w
    for y in (-4.4,.9,6.2): box(s*(XW-.06),y,4.0,.36,.42,z-.6,verde,.05); box(s*(XW-.1),y,.95,.46,.52,.5,brass,.05); box(s*(XW-.1),y,z-.2,.46,.52,.4,brass,.06)
# plafond a caissons
box(0,0,ZC+.5,12,42,.6,plaster,0)
for y in [-9+i*2.65 for i in range(9)]: box(0,y,ZC,8,.34,.5,green,.05); box(0,y,ZC-.27,8,.22,.06,brass,.02)
for x in (-1.5,1.5): box(x,0,ZC,.34,42,.48,green,.05); box(x,0,ZC-.27,.22,42,.06,brass,.02)
# lampes opalines
for y in (-1.2,5.2):
    cyl(0,y,ZC-.75,.035,1.3,brass,v=20); cyl(0,y,ZC-.32,.3,.12,brass,bv=.03,v=48); cyl(0,y,ZC-1.42,.2,.16,brass,bv=.03,v=48); sph(0,y,ZC-1.82,.40,bulb); tor(0,y,ZC-1.82,.42,.022,brass,'Z'); 
# mur du fond et porte ronde encastree
box(0,YB+1.2,5,9,1,11,steelD,0); DZ=4.7
for a in range(-2,3):
    for b in range(6):
        x,zz=a*1.62,.95+b*1.62
        if math.hypot(x,zz-DZ)>2.3: 
            box(x,YB+.62,zz,1.58,.3,1.58,steel,.045)
            for i in range(4):
                for s in (-1,1): sph(x-.63+i*.42,YB+.47,zz+s*.68,.045,brassD) if False else None
rv=cyl(0,0,-50,.055,.05,brassD,'Y',.018,20)
for a in range(-2,3):
    for b in range(6):
        for i in range(5):
            for s in (-1,1):
                for x,zz in ((a*1.62-.66+i*.33,.95+b*1.62+s*.68),(a*1.62+s*.68,.95+b*1.62-.66+i*.33)):
                    if math.hypot(x,zz-DZ)>3.25: inst(rv,x,YB+.455,zz,rv.rotation_euler)
def ring(r0,r1,y0,y1,m,bv=.04):   # anneau creux
    pr=[(r0,y1),(r0,y0),(r1,y0),(r1,y1)]; n=160; v=[(r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)) for i in range(n) for r,y in pr]
    f=[(i*4+j,i*4+(j+1)%4,((i+1)%n)*4+(j+1)%4,((i+1)%n)*4+j) for i in range(n) for j in range(4)]; me=bpy.data.meshes.new('a'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('a',me); C.objects.link(o); o.location=(0,0,DZ); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); return put(o,m,bv)
ring(2.95,3.35,YB+.05,YB+.9,brass,.09); ring(2.82,2.97,YB+.22,YB+.9,steelD); ring(2.45,2.8,YB-.02,YB+.9,steel,.05); ring(2.28,2.45,YB+.1,YB+.9,brassD,.03); cyl(0,YB+.5,DZ,2.3,.7,steel,'Y',.05,160); ring(1.62,1.74,YB+.02,YB+.3,brass,.03); ring(1.72,2.1,YB+.10,YB+.3,steelD,.02)
cyl(0,YB+.05,DZ,1.0,.3,brassD,'Y',.06,96); ring(.78,.86,YB-.17,YB+0,brass,.02)
for i in range(24): a=i/24*2*math.pi; cyl(3.15*math.cos(a),YB+.03,DZ+3.15*math.sin(a),.085,.1,brassD,'Y',.025,24)
for i in range(16): a=(i+.5)/16*2*math.pi; o=cyl(2.62*math.cos(a),YB-.07,DZ+2.62*math.sin(a),.11,.52,brass,'Z',.03,32); o.rotation_euler=(0,-a+math.pi/2,0)
for i in range(12): a=(i+.5)/12*2*math.pi; cyl(1.91*math.cos(a),YB+.06,DZ+1.91*math.sin(a),.07,.1,brass,'Y',.02,24)
tor(0,YB-.62,DZ,.92,.065,brass); cyl(0,YB-.45,DZ,.24,.75,brass,'Y',.06,48); sph(0,YB-.82,DZ,.2,brass)
for i in range(5):
    a=i/5*2*math.pi+.35; o=cyl(.66*math.cos(a),YB-.62,DZ+.66*math.sin(a),.045,1.32,brass,'Z',.01,24); o.rotation_euler=(0,-a+math.pi/2,0); sph(1.32*math.cos(a),YB-.62,DZ+1.32*math.sin(a),.105,brass)
# socle
PX,PY,PH=1.45,2.7,2.1
box(PX,PY,.14,3.5,3.5,.28,noir,.05); box(PX,PY,.34,3.3,3.3,.12,brass,.05); box(PX,PY,PH/2+.1,2.95,2.95,PH-.5,verde,.05); box(PX,PY,PH-.24,3.15,3.15,.12,brass,.04); box(PX,PY,PH-.09,3.4,3.4,.18,noir,.05)
fy=PY-1.475
for sx in (-1,1): box(PX+sx*1.36,fy-.02,PH/2+.08,.1,.06,1.42,brass,.02)
box(PX,fy-.03,1.13,2.46,.08,1.2,brass,.05); box(PX,fy-.055,1.13,2.26,.08,1.0,black,.03)
font=bpy.data.fonts.load('/home/claude/actions_benefices/fonts/InterDisplay-Black.otf')
def txt(s,z,size):
    bpy.ops.object.text_add(location=(PX,fy-.10,z),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.body=s; o.data.font=font; o.data.size=size; o.data.align_x='CENTER'; o.data.space_character=1.0 if size>.5 else 1.09; o.data.offset=0 if size>.5 else -.004; o.data.extrude=.018; o.data.bevel_depth=.0015; o.data.bevel_resolution=2
    for c in list(o.users_collection): c.objects.unlink(o)
    C.objects.link(o); m,t,b=mat('lettres'); b.inputs['Base Color'].default_value=(*hx('#ffcf6b'),1); b.inputs['Metallic'].default_value=.6; b.inputs['Roughness'].default_value=.32; b.inputs['Emission Color'].default_value=(*hx('#ffb63e'),1); b.inputs['Emission Strength'].default_value=.55; o.data.materials.append(m)
NB=sys.argv[1] if len(sys.argv)>1 else '4000'
# bloc d'or : 100, 400 ou 4 000 pieces, leger desordre
sc=.215; nx,nz={'100':(10,1),'400':(20,1),'4000':(20,10)}[NB]; w=10/nx*sc; h=10/nz*sc; gp=1.075
protos=[]
for k in range(5):
    o=box(0,0,-60,w*.985,w*.985,h*.975,gold,.012 if nx>10 else .02); protos.append(o)
Rz=.60; ca,sa=math.cos(Rz),math.sin(Rz)

# deux etats du bloc : 400 lingots, puis 4 000 (chaque lingot coupe en 10)
bar=[box(0,0,-60,w*.985,w*.985,10*sc*.998,gold,.012) for k in range(3)]; BARS=[];PCS=[]
for i in range(nx):
    for j in range(nx):
        X=(i-(nx-1)/2)*w*gp+R.gauss(0,.0022); Y=(j-(nx-1)/2)*w*gp+R.gauss(0,.0022); x,y=PX+X*ca-Y*sa,PY+X*sa+Y*ca; d=math.hypot(i-9.5,j-9.5)/13.4; rz=Rz+R.gauss(0,.008)
        BARS.append((inst(bar[R.randrange(3)],x,y,PH+5*sc,(0,0,rz)),d))
        for k in range(nz):
            if 2<i<nx-3 and 2<j<nx-3 and k<nz-1: continue
            PCS.append((inst(protos[R.randrange(5)],x,y,PH+h*(k+.5),(0,0,rz)),d,k,R.gauss(0,.016),rz))
eo=lambda x:(lambda x:1-(1-x)**3)(min(1,max(0,x)))
def bloc(t):
    for o,d in BARS: u=(t-.25-.35*d)/.75; o.hide_render=u>0
    for o,d,k,j,rz in PCS:
        u=(t-.25-.35*d)/.75; o.hide_render=u<=0; v=eo(u); o.location.z=PH+h*(k*(1+.13*v)+.5); o.rotation_euler[2]=rz+j*v
# ---------- Mister Coin : invisible pour la camera (compose ensuite), mais il eclaire, se reflete et porte ombre
KF=sys.argv[2] if len(sys.argv)>2 else '300'
import cv2; im=cv2.imread(f'/tmp/demo/coin/{KF}.webp',-1); cv2.imwrite('coin.png',im)
U=3.2/806; cw,ch=1200*U,912*U; CX,CY=-1.12,-2.0
bpy.ops.mesh.primitive_plane_add(size=1,location=(CX+20*U,CY,ch/2-12*U),rotation=(math.pi/2,0,0)); q=bpy.context.object; q.scale=(cw,ch,1); 
m=bpy.data.materials.new('coin'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); L=t.links.new
ti=N(t,'ShaderNodeTexImage'); ti.image=bpy.data.images.load('//coin.png' if False else __import__('os').path.abspath('coin.png')); e=N(t,'ShaderNodeEmission'); L(ti.outputs[0],e.inputs[0]); lp=N(t,'ShaderNodeLightPath')
st=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); L(lp.outputs['Is Diffuse Ray'],st.inputs[0]); st.inputs[1].default_value=14; st.inputs[2].default_value=2.0; L(st.outputs[0],e.inputs[1])
tr=N(t,'ShaderNodeBsdfTransparent'); mx=N(t,'ShaderNodeMixShader'); inv=N(t,'ShaderNodeMath',operation='SUBTRACT'); inv.inputs[0].default_value=1; L(lp.outputs['Is Camera Ray'],inv.inputs[1]); al=N(t,'ShaderNodeMath',operation='MULTIPLY'); L(ti.outputs[1],al.inputs[0]); L(inv.outputs[0],al.inputs[1]); L(al.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o=N(t,'ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); q.data.materials.append(m)
for c in list(q.users_collection): c.objects.unlink(q)
C.objects.link(q)
# ---------- lumieres
def area(loc,tgt,size,p,col,sp=math.pi):
    l=bpy.data.lights.new('a','AREA'); l.energy=p; l.size=size; l.color=hx(col); l.spread=sp; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.objects.link(o); o.visible_glossy=True; return o
area((-2.6,-7.5,8.4),(1.35,2.7,3.0),.9,210,'#fff0d6',.42)      # cle
area((3.3,-6.5,5.5),(1.4,2.6,2.6),1.6,170,'#ffe2b8',1.6)
area((0,8.6,8.4),(0,YB,4.4),2.6,75,'#ffd6a0')                 # porte
area((-2.6,6.8,7.6),(1.4,2.7,3.6),1.2,420,'#c4d8ff',1.2)      # contre-jour froid
pl=bpy.data.lights.new('coin','POINT'); pl.energy=380; pl.color=hx('#ffbf52'); pl.shadow_soft_size=.75; o=bpy.data.objects.new('coin',pl); o.location=(CX,CY-.30,1.25); o.visible_glossy=False; C.objects.link(o)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*hx('#5a4632'),1); w.node_tree.nodes['Background'].inputs[1].default_value=.05
# ---------- camera
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); C.objects.link(cam); S.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.lens=18/math.tan(math.radians(21)); cd.dof.use_dof=True; cd.dof.focus_distance=16.3; cd.dof.aperture_fstop=.75; cd.clip_end=200
# ---------- rendu
r=S.render; r.engine='CYCLES'; pc=float(sys.argv[3]) if len(sys.argv)>3 else 40; sp=int(sys.argv[4]) if len(sys.argv)>4 else 48
r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=int(pc); cy=S.cycles; cy.samples=sp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.015; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=8; cy.diffuse_bounces=3; cy.glossy_bounces=5; cy.transparent_max_bounces=6; cy.sample_clamp_indirect=6; cy.caustics_reflective=False; cy.blur_glossy=.6
if len(sys.argv)>6:
    x0,x1,y0,y1=map(float,sys.argv[6].split(',')); r.use_border=True; r.use_crop_to_border=False; r.border_min_x=x0/1080; r.border_max_x=x1/1080; r.border_min_y=1-y1/1920; r.border_max_y=1-y0/1920
S.view_settings.view_transform='AgX'; 
for lk in ('AgX - Medium High Contrast','Medium High Contrast'):
    try: S.view_settings.look=lk; break
    except TypeError: pass
S.view_settings.exposure=float(sys.argv[5]) if len(sys.argv)>5 else 0; r.image_settings.file_format='PNG'; 

import json,os,time
OUT='an'+str(int(pc)); os.makedirs(OUT,exist_ok=True); NF=120; r.use_persistent_data=True
def camera(f):
    u=f/(NF-1); u=u*u*(3-2*u)*.6+u*.4; cam.location=(-1.10+.42*u,-15.25+.62*u,5.02-.10*u); cam.rotation_euler=(Vector((.05,1,3.05))-cam.location).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
json.dump({f:(camera(f),[list(l) for l in cam.matrix_world.inverted()])[1] for f in range(NF)},open(OUT+'/cams.json','w'))
def go(p): r.filepath=os.path.abspath(p); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDU',p,round(time.time()-t,1),flush=True)
def cadre(b=None):
    r.use_border=b is not None
    if b: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b[0]/1080,b[1]/1080,1-b[3]/1920,1-b[2]/1920
    r.use_crop_to_border=False
VL=S.view_layers[0]; pm=bpy.data.materials.new('pos'); pm.use_nodes=True; t=pm.node_tree; t.nodes.clear(); ge=N(t,'ShaderNodeNewGeometry'); e=N(t,'ShaderNodeEmission'); t.links.new(ge.outputs['Position'],e.inputs[0]); o=N(t,'ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0])
# 1. deux vues de reference en pleine qualite
for n,f in (('k0',0),('k1',NF-1)):
    if not os.path.exists(f'{OUT}/{n}.png'): camera(f); bloc(f/60); cadre(); cy.samples=sp; go(f'{OUT}/{n}.png')
# 2. le bloc d'or, recalcule une image sur deux pendant la decoupe
for f in range(12,92,2):
    p=f'{OUT}/b{f:03d}.png'
    if not os.path.exists(p): camera(f); bloc(f/60); cadre((470,1010,690,1130)); cy.samples=max(8,sp*2//3); go(p)
# 3. positions 3D par pixel (couleur = position), sans flou ni eclairage
q.hide_render=True; VL.material_override=pm; cy.use_denoising=False; cy.samples=1; cy.use_adaptive_sampling=False; cy.max_bounces=0; cd.dof.use_dof=False; cy.filter_width=.01; cy.sample_clamp_indirect=0; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; cadre()
for f in range(NF):
    p=f'{OUT}/p{f:03d}.exr'
    if not os.path.exists(p): camera(f); bloc(f/60); go(p)
print('FINI')
