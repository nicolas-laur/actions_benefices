import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1080,H=1920;
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.setPixelRatio(1);
r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.0;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;document.body.appendChild(r.domElement);
const sc=new T.Scene();sc.background=new T.Color('#0B0E14');sc.fog=new T.Fog('#0B0E14',70,150);
const pm=new T.PMREMGenerator(r);sc.environment=pm.fromScene(new RoomEnvironment(),.03).texture;sc.environmentIntensity=.55;
const cam=new T.PerspectiveCamera(30,W/H,.1,200);
const key=new T.DirectionalLight('#ffe2b0',3.2);key.position.set(-4,24,20);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-18,right:18,top:18,bottom:-18,near:1,far:70});key.shadow.bias=-.0006;key.shadow.normalBias=.03;sc.add(key);
const rim=new T.DirectionalLight('#6f97ff',1.3);rim.position.set(-14,3,-6);sc.add(rim);

const fl=new T.Mesh(new T.CircleGeometry(160,64),new T.MeshStandardMaterial({color:'#1c2330',roughness:.9,metalness:0,envMapIntensity:.12}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);
const mat=new T.MeshStandardMaterial({color:'#ffb52e',metalness:1,roughness:.33});
const mk=(w,h,n,b)=>{const m=new T.InstancedMesh(new RoundedBoxGeometry(w,h,w,1,b),mat,n);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;sc.add(m);return m};
const A=mk(1,10,100,.07),B=mk(.5,10,400,.05),D=mk(.5,1,4000,.05);
const o=new T.Object3D(),col=new T.Color(),Z0=new T.Matrix4().makeScale(0,0,0);const e=x=>{x=Math.min(1,Math.max(0,x));return x*x*x*(x*(6*x-15)+10)};
const rn=i=>{const s=Math.sin(i*127.1+3.3)*43758.5;return s-Math.floor(s)};
const T1=1.8,T2=3.7,T3=6.0;
window.draw=t=>{
 const back=e((t-T3)/1.2);
 const put=(m,i,x,y,z,ry,b)=>{o.position.set(x,y,z);o.rotation.set(0,ry,0);o.updateMatrix();m.setMatrixAt(i,o.matrix);col.setRGB(b,b,b);m.setColorAt(i,col)};
 for(let X=0;X<10;X++)for(let Z=0;Z<10;Z++){
  const c=X*10+Z,d=Math.hypot(X-4.5,Z-4.5)/6.4,w=e((t+.35-d*.55)/1.0),drop=-(1-w)*10.6;
  const u1=(t-T1-d*.45)/.7,u2=(t-T2-d*.45)/.95;
  const s1=e(u1)*(1-back*.72),g=1+.16*(1-back*.75)+.10*e(u1)*(1-back);
  const px=(X-4.5)*g,pz=(Z-4.5)*g;
  if(u1<=0)put(A,c,px,5+drop,pz,0,.9+.16*rn(c));else A.setMatrixAt(c,Z0);
  for(let q=0;q<4;q++){const fx=(q&1)-.5,fz=(q>>1)-.5,bi=c*4+q,xx=px+fx*(.5+.13*s1),zz=pz+fz*(.5+.13*s1);
   if(u1>0&&u2<=0)put(B,bi,xx,5,zz,0,.9+.16*rn(c)*(1-e(u1))+.2*rn(bi)*e(u1));else B.setMatrixAt(bi,Z0);
   for(let y=0;y<10;y++){const k=bi*10+y;if(u2>0){const v=e(u2-y*.02),j=rn(k),f=v*(1-back);
     put(D,k,xx,.5+y*(1+.16*v*(1-back*.8))+f*.04*Math.sin(t*2+j*6.3),zz,f*(j-.5)*.5*Math.sin(Math.min(1,Math.max(0,u2)/2.2)*Math.PI),.9+.2*rn(bi)*(1-v)+.24*j*v)}else D.setMatrixAt(k,Z0)}}}
 for(const m of [A,B,D]){m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true}
 A.visible=t<T1+.6;B.visible=t>T1&&t<T2+.6;D.visible=t>T2;
 const an=.52+t*.13,R=61+5*e((t-T2)/1.4)*(1-back),y=33-9*e((t-T2+.3)/2.2)+7*back;
 cam.position.set(Math.sin(an)*R,y,Math.cos(an)*R);cam.lookAt(0,4.9,0);r.render(sc,cam)};
window.ready=1;
