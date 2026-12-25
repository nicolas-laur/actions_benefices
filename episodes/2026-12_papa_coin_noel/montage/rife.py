"""Interpolation RIFE 4.25 (poids : releases GitHub HolyWu/vs-rife, code du paquet pip vsrife). Le mouvement est calculé en 540×960 puis appliqué aux images 1080×1920."""
import sys,types,importlib.util,cv2,numpy as np,torch,torch.nn.functional as TF
R='/home/claude/models/rife/'; pk=types.ModuleType('vsr'); pk.__path__=[R+'vsrife']; sys.modules['vsr']=pk
def _m(n):
    s=importlib.util.spec_from_file_location('vsr.'+n,f'{R}vsrife/{n}.py'); m=importlib.util.module_from_spec(s); sys.modules['vsr.'+n]=m; s.loader.exec_module(m); return m
_m('warplayer'); I4=_m('IFNet_HDv3_v4_25'); warp=sys.modules['vsr.warplayer'].warp
torch.set_grad_enabled(False)
class N(I4.IFNet):
    def forward(s,a,b,t,dv,g,f0,f1):                      # renvoie le mouvement et le masque au lieu de l'image
        fl=mk=None; wa,wb=a,b
        for i,B in enumerate([s.block0,s.block1,s.block2,s.block3,s.block4]):
            if fl is None: fl,mk,ft=B(torch.cat((a,b,f0,f1,t),1),None,scale=s.scale_list[i])
            else:
                fd,mk,ft=B(torch.cat((wa,wb,warp(f0,fl[:,:2],dv,g),warp(f1,fl[:,2:4],dv,g),t,mk,ft),1),fl,scale=s.scale_list[i]); fl=fl+fd
            if i<4: wa,wb=warp(a,fl[:,:2],dv,g),warp(b,fl[:,2:4],dv,g)
        return fl,torch.sigmoid(mk)
net=N(scale=1); sd=torch.load(R+'flownet_v4.25.pkl',map_location='cpu',weights_only=True); sd={k.replace('module.',''):v for k,v in sd.items() if 'teacher' not in k and 'caltime' not in k}
r=net.load_state_dict(sd,strict=False); assert not r.missing_keys,r.missing_keys; net.eval()
w,h,PW,PH=540,960,576,960
_g=torch.stack(torch.meshgrid(torch.linspace(-1,1,PW),torch.linspace(-1,1,PH),indexing='xy'))[None].float(); _dv=torch.tensor([(PW-1)/2,(PH-1)/2])
XX,YY=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32))
def prep(f):
    x=torch.from_numpy(cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)[...,::-1].copy()).permute(2,0,1)[None].float()/255; x=TF.pad(x,(0,PW-w,0,0),mode='replicate'); return x,net.encode(x)
def _net(pa,pb,t):
    fl,mk=net(pa[0],pb[0],torch.full((1,1,PH,PW),float(t)),_dv,_g,pa[1],pb[1]); return fl[0,:,:,:w].permute(1,2,0).numpy(),mk[0,0,:,:w].numpy()
_MI={}
def champ(cle,pa,pb,t):
    """mouvement à l'instant t. Petits mouvements : un seul calcul à mi-chemin, mis à l'échelle (régulier et rapide) ; grands gestes : calcul exact à t."""
    if cle not in _MI:
        if len(_MI)>6: _MI.clear()
        fl,mk=_net(pa,pb,.5); _MI[cle]=(fl,mk,float(np.percentile(np.abs(fl),99.7))*4)              # ampleur A vers B, en pixels 1080
    fl,mk,amp=_MI[cle]
    if amp<16:
        m=mk*(1-t); return np.dstack([fl[...,:2]*2*t,fl[...,2:]*2*(1-t)]),m/(m+(1-mk)*t+1e-6)
    return _net(pa,pb,t)
def entre(A,B,pa,pb,t,cle=None):
    fl,mk=champ(cle or (id(A),id(B)),pa,pb,t)
    up=cv2.resize(fl,(1080,1920),interpolation=cv2.INTER_LINEAR)*2; m=cv2.resize(mk.astype(np.float32),(1080,1920),interpolation=cv2.INTER_LINEAR)
    a=cv2.remap(A,XX+up[...,0],YY+up[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); b=cv2.remap(B,XX+up[...,2],YY+up[...,3],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.blendLinear(a,b,m,1-m)
def entre_couches(A,B,pa,pb,t,cle=None):
    """couches BGRA float prémultipliées : le mouvement est lu sur la couleur, appliqué à la couleur et à la transparence"""
    fl,mk=champ(cle or (id(A),id(B)),pa,pb,t)
    up=cv2.resize(fl,(1080,1920),interpolation=cv2.INTER_LINEAR)*2; m=cv2.resize(mk.astype(np.float32),(1080,1920),interpolation=cv2.INTER_LINEAR)[...,None]
    a=cv2.remap(A,XX+up[...,0],YY+up[...,1],cv2.INTER_LINEAR); b=cv2.remap(B,XX+up[...,2],YY+up[...,3],cv2.INTER_LINEAR); return a*m+b*(1-m)
