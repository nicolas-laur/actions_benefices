"""Titres en lettres d'or 3D enneigées (Blender Cycles).
python3 montage/titre3d.py noel dossier [images à rendre, ex. 0,40,90] | python3 montage/titre3d.py couv sortie.png"""
import bpy,sys,os,math,random,numpy as np
from mathutils import Vector
from PIL import ImageFont
MODE=sys.argv[1]; POL=os.path.abspath('../../fonts/Limelight-Regular.ttf'); SAMP=int(os.environ.get('SAMP','40'))
LIG={'noel':[("Joyeux Noël",1.0,1.0),("à vous tous !",.66,-.12)],'couv':[("Une histoire",.95,1.0),("de Noël",1.12,-.18)]}[MODE]
W,H=1080,(620 if MODE=='noel' else 760)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def mat(n,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,b
or_,b=mat('or',Base_Color=(1.0,.66,.25,1),Metallic=1.0,Roughness=.24)
t=or_.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=26; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.045; t.links.new(nz.outputs['Fac'],bu.inputs['Height']); t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.05
nei,b2=mat('neige',Base_Color=(.93,.96,1,1),Roughness=.55); b2.inputs['Subsurface Weight'].default_value=.5; b2.inputs['Subsurface Radius'].default_value=(.06,.08,.12); b2.inputs['Subsurface Scale'].default_value=.6
fo=bpy.data.fonts.load(POL); pil=ImageFont.truetype(POL,1000)
def texte(s,taille,bev=.022,ext=.11):
    c=bpy.data.curves.new('t','FONT'); c.font=fo; c.body=s; c.size=taille; c.extrude=ext*taille; c.bevel_depth=bev*taille; c.bevel_resolution=4; c.resolution_u=10; c.offset=-.004*taille
    return c
def maille(cu):
    o=bpy.data.objects.new('tmp',cu); col.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return me
def largeur(s,z): me=maille(texte(s,z)); x=[v.co.x for v in me.vertices]; return min(x),max(x)
racine=bpy.data.objects.new('racine',None); col.objects.link(racine); LET=[]; rng=random.Random(4)
def neige(me,taille):
    """neige : boules semées sur les faces tournées vers le haut, fondues en une seule masse lissée"""
    F=[p for p in me.polygons if p.normal.y>.72 and p.area>1e-7]
    if not F: return None
    vs=[]; fs=[]; tot=sum(p.area for p in F); n=max(6,min(150,int(tot/taille**2*2600)))
    import bmesh; bm=bmesh.new()
    for p in rng.choices(F,weights=[p.area for p in F],k=n):
        q=[me.vertices[i].co for i in p.vertices]; w=[rng.random() for _ in q]; c=sum((a*k for a,k in zip(q,w)),Vector())/sum(w); r=taille*rng.uniform(.030,.052)
        g=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); bmesh.ops.scale(bm,vec=(1.25,.82,1.15),verts=g['verts']); bmesh.ops.translate(bm,vec=c+Vector((0,r*.35,0)),verts=g['verts'])
    m=bpy.data.meshes.new('n'); bm.to_mesh(m); bm.free(); o=bpy.data.objects.new('n',m); col.objects.link(o)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.0085*taille; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.factor=.6; s.iterations=7; m.materials.append(nei); return o
for li,(s,z,y) in enumerate(LIG):
    a0,b0=largeur(s,z); k=(b0-a0)/(pil.getbbox(s)[2]-pil.getbbox(s)[0]); x0=-(a0+b0)/2
    for i,ch in enumerate(s):
        if ch==' ': continue
        me=maille(texte(ch,z)); me.materials.clear(); me.materials.append(or_)
        px=x0+k*(pil.getlength(s[:i+1])-pil.getlength(ch)); mx=sum(v.co.x for v in me.vertices)/len(me.vertices)
        piv=bpy.data.objects.new('p',None); col.objects.link(piv); piv.parent=racine; piv.location=(px+mx,0,y); piv.rotation_mode='XYZ'
        for o in (bpy.data.objects.new('l',me),neige(me,z)):
            if o is None: continue
            if o.name not in col.objects: col.objects.link(o)
            o.parent=piv; o.location=(-mx,0,0); o.rotation_euler=(math.pi/2,0,0) if False else (math.pi/2,0,0)
        LET.append((piv,(px+mx,0,y),li,i))
# le texte est couché dans le plan XY puis redressé : axe Y du texte = Z du monde
for piv,*_ in LET:
    for o in piv.children: mx=-o.location.x; o.location=(-mx,0,0)
# ---------- lumière ----------
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); ra=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); mp=nt.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value=-1; nt.links.new(sp.outputs['Z'],mp.inputs[0]); nt.links.new(mp.outputs[0],ra.inputs[0]); nt.links.new(ra.outputs[0],bg.inputs[0])
e=ra.color_ramp.elements; e[0].position=.25; e[0].color=(.30,.13,.04,1); e[1].position=.8; e[1].color=(.03,.07,.20,1); m_=e.new(.5); m_.color=(.55,.27,.09,1); bg.inputs[1].default_value=.9
def aire(n,loc,cible,sx,sy,W_,c):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=W_; l.color=c; o=bpy.data.objects.new(n,l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(cible)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
aire('cle',(-3.5,-5,4.5),(0,0,.5),3.2,3.2,420,(1,.88,.70)); aire('face',(-1.5,-15,3.4),(0,0,.4),9,2.6,95,(1,.84,.58)); aire('face2',(3.5,-14,-1.6),(0,0,.4),6,1.6,38,(1,.60,.30)); aire('haut',(0,-1.5,6),(0,0,.4),7,1.6,260,(.75,.86,1)); aire('contre',(4.5,2.5,2.5),(0,0,.4),2,3,300,(.45,.66,1)); aire('bas',(0,-4,-3.2),(0,0,.4),7,1.2,120,(1,.55,.25))
ray=aire('rayon',(-8,-4,1.6),(-8,0,.5),.35,5,30,(1,.93,.78))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); sc.camera=co; cam.lens=62; cam.sensor_width=36
R={'noel':(10.9,.40),'couv':(10.6,.42)}[MODE]; co.location=(0,-R[0],R[1]+.25); co.rotation_euler=(Vector((0,0,R[1]))-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SAMP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=5; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; sc.render.film_transparent=True
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.color_depth='8'; sc.view_settings.view_transform='AgX' if False else 'Standard'; sc.render.threads_mode='FIXED'; sc.render.threads=2
def rebond(u):
    if u<=0: return 0.
    if u>=1: return 1.
    c=1.35; v=u-1; return 1+(c+1)*v**3+c*v**2
D0=.85                                                       # durée d'entrée d'une lettre
def pose(t):
    """t en secondes depuis l'apparition du titre"""
    n=0
    for piv,(x,y,z),li,i in LET:
        u=(t-(.05*i+.45*li))/D0; k=rebond(u); vis=u>.02
        for o in piv.children: o.hide_render=not vis
        piv.rotation_euler=(math.radians(-100)*(1-k),0,math.radians(26)*(1-min(1,max(0,u)))**2*(1 if i%2 else -1)); piv.location=(x,y+1.6*(1-k),z-.75*(1-k)); s=.55+.45*min(1.04,k); piv.scale=(s,)*3
        if u>=1: piv.location.z=z+.012*math.sin(1.7*t+i*.7)
    racine.rotation_euler=(math.radians(-2),0,math.radians(-9+4.2*t)); ray.location.x=-7+5.2*max(0,t-1.0); ray.rotation_euler=(Vector((ray.location.x*.55,0,.5))-ray.location).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    if MODE=='couv':
        pose(3.05); racine.rotation_euler=(math.radians(-2),0,math.radians(-7)); cy.samples=max(SAMP,160); sc.render.resolution_percentage=100; sc.render.filepath=os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
    else:
        d=sys.argv[2]; os.makedirs(d,exist_ok=True); L=[int(x) for x in sys.argv[3].split(',')]      # numéros d'images à 60 i/s
        for n in L:
            f=os.path.abspath(f'{d}/{n:03d}.png')
            if os.path.exists(f): continue
            pose(n/60); sc.render.filepath=f; bpy.ops.render.render(write_still=True)
