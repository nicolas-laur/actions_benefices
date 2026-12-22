import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {Reflector} from 'three/examples/jsm/objects/Reflector.js';
const W=1080,H=1920,r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.05;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;document.body.appendChild(r.domElement);
const sc=new T.Scene();sc.background=new T.Color('#0c0a0a');sc.fog=new T.Fog('#160f0b',20,46);
sc.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.32;
const cam=new T.PerspectiveCamera(42,W/H,.1,100);
const key=new T.SpotLight('#ffdba6',900,60,.62,.6,2);key.position.set(-6,14,13);key.target.position.set(.6,2,-3);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.02;key.shadow.radius=5;sc.add(key,key.target);
const cool=new T.DirectionalLight('#7fa0d8',.35);cool.position.set(8,6,8);sc.add(cool);
// textures procedurales
const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
const brushed=cv(512,512,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<5000;i++){const v=90+rnd()*90|0;g.fillStyle=`rgba(${v},${v},${v},.22)`;g.fillRect(rnd()*w,rnd()*h,30+rnd()*200,1)}for(let i=0;i<40;i++){g.fillStyle=`rgba(40,36,30,${rnd()*.08})`;g.beginPath();g.arc(rnd()*w,rnd()*h,20+rnd()*70,0,7);g.fill()}});brushed.colorSpace=T.NoColorSpace;
const std=(c,m,ro,o={})=>new T.MeshStandardMaterial({color:c,metalness:m,roughness:ro,roughnessMap:brushed,bumpMap:brushed,bumpScale:.4,...o});
const steel=std('#8f8a83',1,.62),dark=std('#4a4643',.95,.7),brass=std('#d29a3f',1,.5),brass2=std('#a8732b',1,.6),green=std('#1f4236',.25,.8);
const add=(g,m,x,y,z,p=sc)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
// sol damier marbre + reflet
const marble=cv(1024,1024,(g)=>{for(let a=0;a<4;a++)for(let b=0;b<4;b++){const l=(a+b)%2;g.save();g.beginPath();g.rect(a*256,b*256,256,256);g.clip();g.fillStyle=l?'#e2d3b4':'#26352f';g.fillRect(a*256,b*256,256,256);for(let i=0;i<14;i++){g.strokeStyle=l?`rgba(120,92,60,${rnd()*.28})`:`rgba(190,205,180,${rnd()*.22})`;g.lineWidth=.6+rnd()*2.2;g.beginPath();let x=a*256+rnd()*256,y=b*256+rnd()*256;g.moveTo(x,y);for(let k=0;k<6;k++){x+=(rnd()-.4)*70;y+=(rnd()-.4)*70;g.lineTo(x,y)}g.stroke()}g.restore();g.strokeStyle='rgba(20,16,12,.8)';g.lineWidth=2.5;g.strokeRect(a*256,b*256,256,256)}});
marble.repeat.set(6,6);
const mir=new Reflector(new T.PlaneGeometry(40,40),{textureWidth:W*.5|0,textureHeight:H*.5|0,color:0x999999,multisample:0});mir.rotation.x=-Math.PI/2;mir.position.y=-.004;sc.add(mir);
const fl=add(new T.PlaneGeometry(40,40),new T.MeshStandardMaterial({map:marble,roughness:.35,metalness:0,transparent:true,opacity:.88,envMapIntensity:.5}),0,0,0);fl.rotation.x=-Math.PI/2;fl.rotation.z=Math.PI/4;fl.castShadow=false;
// mur blinde : panneaux rivetes, casiers, corniche
const Zw=-9;add(new T.BoxGeometry(30,20,1),dark,0,10,Zw-.9);
const riv=[];for(let a=-4;a<=4;a++)for(let b=0;b<5;b++){const x=a*2.9,y=1.75+b*2.9;if(Math.hypot(x-.3,y-6.3)<3.3)continue;add(new RoundedBoxGeometry(2.78,2.78,.3,2,.07),steel,x,y,Zw-.3);for(let i=0;i<4;i++)for(const s of[-1,1]){riv.push([x-1.2+i*.8,y+s*1.2]);if(i&&i<3)riv.push([x+s*1.2,y-1.2+i*.8])}}
const rv=new T.InstancedMesh(new T.SphereGeometry(.075,12,8),brass2,riv.length);riv.forEach((p,i)=>rv.setMatrixAt(i,new T.Matrix4().makeTranslation(p[0],p[1],Zw-.13)));sc.add(rv);
add(new RoundedBoxGeometry(30,.5,.9,2,.1),brass2,0,.25,Zw);
// porte ronde encastree
const D=new T.Group();D.position.set(.3,6.3,Zw);sc.add(D);const cyl=(ra,rb,h,m,z,seg=96)=>{const q=add(new T.CylinderGeometry(ra,rb,h,seg),m,0,0,z,D);q.rotation.x=Math.PI/2;return q};
add(new T.RingGeometry(3.7,6,96),steel,0,0,-.18,D);
add(new T.TorusGeometry(3.95,.34,24,120),brass,0,0,-.02,D);cyl(3.75,3.75,.5,dark,-.2);cyl(3.45,3.6,.5,steel,.12);add(new T.TorusGeometry(3.05,.09,16,120),brass,0,0,.38,D);cyl(2.75,2.85,.22,steel,.44);add(new T.TorusGeometry(2.1,.07,16,100),brass2,0,0,.57,D);cyl(1.35,1.45,.25,brass2,.62);
for(let i=0;i<24;i++){const a=i/24*Math.PI*2;const q=add(new T.SphereGeometry(.13,16,12),brass,Math.cos(a)*3.95,Math.sin(a)*3.95,.3,D);q.scale.z=.7;if(i%2==0){const b=add(new T.CylinderGeometry(.15,.15,.55,20),brass,Math.cos(a)*3.25,Math.sin(a)*3.25,.42,D);b.rotation.z=a+Math.PI/2}}
const wh=new T.Group();wh.position.z=1.05;D.add(wh);add(new T.TorusGeometry(1.25,.1,18,80),brass,0,0,0,wh);const hb=add(new T.CylinderGeometry(.32,.38,.7,32),brass,0,0,-.1,wh);hb.rotation.x=Math.PI/2;
for(let i=0;i<5;i++){const a=i/5*Math.PI*2+.3,q=add(new T.CylinderGeometry(.065,.085,1.7,14),brass,Math.cos(a)*.85,Math.sin(a)*.85,0,wh);q.rotation.z=a+Math.PI/2;add(new T.SphereGeometry(.15,20,14),brass,Math.cos(a)*1.72,Math.sin(a)*1.72,0,wh)}
for(const s of[-1,1]){const y=6.3+s*1.7;add(new RoundedBoxGeometry(1.9,.7,.7,2,.1),brass2,-3.9,y,Zw+.1);add(new T.CylinderGeometry(.26,.26,1.1,24),brass,-4.75,y,Zw+.35)}
// colonnes laterales avec appliques
for(const s of[-1,1]){add(new T.CylinderGeometry(.75,.8,18,48),green,s*6.1,9,-6.2);add(new T.TorusGeometry(.86,.16,16,48),brass,s*6.1,.75,-6.2).rotation.x=Math.PI/2;add(new T.CylinderGeometry(1.05,1.12,.7,48),brass2,s*6.1,.35,-6.2)}
const lamps=[];for(const s of[-1,1]){const x=s*3.95,y=9.6,z=-6.6;add(new T.CylinderGeometry(.05,.05,8,10),brass2,x,y+4.4,z);add(new T.ConeGeometry(.75,.55,40,1,true),new T.MeshStandardMaterial({color:'#d29a3f',metalness:1,roughness:.35,side:2}),x,y+.3,z);const b=new T.Mesh(new T.SphereGeometry(.3,24,16),new T.MeshBasicMaterial({color:'#fff0c4',toneMapped:false}));b.position.set(x,y,z);sc.add(b);const L=new T.PointLight('#ffc070',70,22,2);L.position.set(x,y-.6,z+.6);sc.add(L);lamps.push(L)}
// socle et bloc
const PX=1.52,PZ=-2.6,PH=2.1;add(new RoundedBoxGeometry(3.7,.35,3.7,3,.06),brass2,PX,.17,PZ);add(new RoundedBoxGeometry(3.1,PH-.5,3.1,3,.06),green,PX,PH/2,PZ);add(new RoundedBoxGeometry(3.5,.26,3.5,3,.06),brass,PX,PH-.13,PZ);
const pc=document.createElement('canvas');pc.width=1024;pc.height=512;const pt=new T.CanvasTexture(pc);pt.colorSpace=T.SRGBColorSpace;pt.anisotropy=8;let last='';
const plate=n=>{if(n===last)return;last=n;const g=pc.getContext('2d');const q=g.createLinearGradient(0,0,0,512);q.addColorStop(0,'#1b1512');q.addColorStop(1,'#0f0c0a');g.fillStyle=q;g.fillRect(0,0,1024,512);g.strokeStyle='#d9a349';g.lineWidth=12;g.strokeRect(22,22,980,468);g.textAlign='center';g.fillStyle='#ffd27a';g.font='900 270px ID';g.fillText(n,512,285);g.fillStyle='#fff3d8';g.font='900 110px ID';g.fillText('actions',512,425);pt.needsUpdate=true};
add(new RoundedBoxGeometry(2.66,1.42,.1,2,.04),brass,PX,1.13,PZ+1.56);const pm=new T.Mesh(new T.PlaneGeometry(2.52,1.28),new T.MeshBasicMaterial({map:pt,toneMapped:false}));pm.position.set(PX,1.13,PZ+1.625);sc.add(pm);
const G=new T.Group();G.position.set(PX,PH,PZ);G.scale.setScalar(.212);G.rotation.y=.62;sc.add(G);
const gold=new T.MeshStandardMaterial({color:'#ffb52e',metalness:1,roughness:.3,envMap:sc.environment,envMapIntensity:.95});
const mk=(w,h,n,b)=>{const m=new T.InstancedMesh(new RoundedBoxGeometry(w,h,w,1,b),gold,n);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;G.add(m);return m};const A=mk(1,10,100,.08),B=mk(.5,10,400,.06),Q=mk(.5,1,4000,.06);
const o=new T.Object3D(),col=new T.Color(),Z0=new T.Matrix4().makeScale(0,0,0),e=x=>{x=Math.min(1,Math.max(0,x));return x*x*x*(x*(6*x-15)+10)},rn=i=>{const s=Math.sin(i*127.1+3.3)*43758.5;return s-Math.floor(s)};
const T1=1.7,T2=3.4;
const blocks=t=>{const put=(m,i,x,y,z,ry,b)=>{o.position.set(x,y,z);o.rotation.set(0,ry,0);o.updateMatrix();m.setMatrixAt(i,o.matrix);col.setRGB(b,b,b);m.setColorAt(i,col)};
 for(let X=0;X<10;X++)for(let Z=0;Z<10;Z++){const c=X*10+Z,d=Math.hypot(X-4.5,Z-4.5)/6.4,u1=(t-T1-d*.45)/.7,u2=(t-T2-d*.45)/.95,s1=e(u1),g=1.13+.07*s1,px=(X-4.5)*g,pz=(Z-4.5)*g;if(u1<=0)put(A,c,px,5,pz,0,.9+.16*rn(c));else A.setMatrixAt(c,Z0);
 for(let q=0;q<4;q++){const fx=(q&1)-.5,fz=(q>>1)-.5,bi=c*4+q,xx=px+fx*(.5+.13*s1),zz=pz+fz*(.5+.13*s1);if(u1>0&&u2<=0)put(B,bi,xx,5,zz,0,.9+.16*rn(c)*(1-s1)+.2*rn(bi)*s1);else B.setMatrixAt(bi,Z0);
 for(let y=0;y<10;y++){const k=bi*10+y;if(u2>0){const v=e(u2-y*.02),j=rn(k);put(Q,k,xx,.5+y*(1+.17*v),zz,v*(j-.5)*.3,.9+.2*rn(bi)*(1-v)+.24*j*v)}else Q.setMatrixAt(k,Z0)}}}
 for(const m of[A,B,Q]){m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}A.visible=t<T1+.6;B.visible=t>T1&&t<T2+.6;Q.visible=t>T2};
// Mister Coin : clip Veo detoure, plan face camera pose au sol
const U=3.2/806,cw=1200*U,ch=912*U;const cg=new T.PlaneGeometry(cw,ch);cg.translate((600-580)*U*1,ch/2-12*U,0);
const cm=new T.MeshBasicMaterial({transparent:true,toneMapped:false,color:new T.Color(1,.965,.9),alphaTest:.02,fog:false});const coin=new T.Mesh(cg,cm);coin.position.set(-1.02,0,2);coin.castShadow=true;coin.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,alphaTest:.5,side:2});sc.add(coin);
const ct=cv(256,128,g=>{const q=g.createRadialGradient(128,64,0,128,64,64);q.addColorStop(0,'rgba(8,4,2,.75)');q.addColorStop(.45,'rgba(8,4,2,.35)');q.addColorStop(1,'rgba(8,4,2,0)');g.setTransform(2,0,0,1,-128,0);g.fillStyle=q;g.fillRect(0,0,256,128)});
const ombre=new T.Mesh(new T.PlaneGeometry(2.3,.75),new T.MeshBasicMaterial({map:ct,transparent:true,depthWrite:false}));ombre.rotation.x=-Math.PI/2;ombre.position.set(-1.02,.008,2.0);ombre.renderOrder=1;coin.renderOrder=2;sc.add(ombre);
const wl=new T.PointLight('#ffbe5c',7,6,2);wl.position.set(-1.1,1.7,2.7);sc.add(wl);
const ld=new T.TextureLoader();const fmt=n=>String(n).replace(/(\d)(\d{3})$/,'$1\u202f$2');
window.draw=async(k)=>{const t=k/60;const tx=await ld.loadAsync(`coin/${String(k).padStart(3,'0')}.webp`);tx.colorSpace=T.SRGBColorSpace;tx.generateMipmaps=false;tx.minFilter=T.LinearFilter;cm.map?.dispose();cm.map=tx;cm.needsUpdate=true;coin.customDepthMaterial.map=tx;coin.customDepthMaterial.alphaMap=null;coin.customDepthMaterial.needsUpdate=true;
 blocks(t);plate(fmt(Math.round(100*4**e((t-T1)/1.05)*10**e((t-T2)/1.25))));const u=e(t/6.6)*.85+t/6.5*.15;wh.rotation.z=.35*Math.sin(t*.35);
 cam.position.set(-1.75+1.35*u,4.75-.35*u,15.0-.7*u);cam.lookAt(.02+.02*u,3.12,-1);coin.rotation.y=Math.atan2(cam.position.x-coin.position.x,cam.position.z-coin.position.z);r.render(sc,cam);return r.domElement.toDataURL('image/jpeg',.96)};
const ff=new FontFace('ID','url(id.otf)');ff.load().then(f=>{document.fonts.add(f);window.ready=1});
