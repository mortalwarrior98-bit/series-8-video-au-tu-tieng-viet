import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {T};
export const W=1920,H=1080,FONT='BVP';
export const C={ink:'#23262f',cream:'#f4ead6',white:'#fbfaf6',red:'#d8483f',green:'#3fae62',teal:'#2f8f8b',blue:'#3e6fb5',gold:'#f2b632',orange:'#ec7f3c',brown:'#7a4b34',wood:'#b9824f',grass:'#7fb648',pave:'#d9d3c7',skin:'#f0c39a',skin2:'#d9a074',grey:'#8b909a',dark:'#3a3f4b'};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,k)=>a+(b-a)*k;
export const ez=k=>{k=cl(k);return k*k*(3-2*k)};
export const seg=(t,a,d)=>ez((t-a)/d);
export const pop=(t,a,d=.5)=>{const k=cl((t-a)/d);if(k<=0)return 0.0001;const s=1.70158*1.1;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
export const drop=(t,a,h,d=.45)=>{const k=cl((t-a)/d);return h*(1-k*k)+(k>=1?Math.abs(Math.sin((t-a-d)*14))*.12*Math.exp(-(t-a-d)*7):0)};
export const rng=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const mc={};export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return mc[k]??=new T.MeshStandardMaterial({color:c,roughness:.78,metalness:0,...o})};
const gc={};export const rgeo=(w,h,d,r=.05)=>gc[[w,h,d,r]]??=new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.01,h/2.01,d/2.01));
const sh=m=>{m.castShadow=m.receiveShadow=true;return m};
export const box=(w,h,d,c,x=0,y=0,z=0,r=.05,o)=>{const m=sh(new T.Mesh(rgeo(w,h,d,r),mat(c,o)));m.position.set(x,y,z);return m};
export const cyl=(r1,r2,h,c,x=0,y=0,z=0,n=28,o)=>{const m=sh(new T.Mesh(new T.CylinderGeometry(r1,r2,h,n),mat(c,o)));m.position.set(x,y,z);return m};
export const grp=(...a)=>{const g=new T.Group();a.length&&g.add(...a);return g};
export const at=(o,x,y,z,ry=0,s=1)=>{o.position.set(x,y,z);o.rotation.y=ry;o.scale.setScalar(s);return o};
export const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
export const tex=c=>{const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
export const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
/* 3D sign: lines of text on a rounded slab, optional legs */
export function board(w,h,text,bg=C.white,fg=C.ink,o={}){
  const g=grp(box(w,h,.16,bg,0,0,0,.07));const c=cv(Math.round(w*220),Math.round(h*220)),x=c.getContext('2d');
  const m=new T.MeshStandardMaterial({map:tex(c),transparent:true,roughness:.8,emissive:'#fff',emissiveMap:null,emissiveIntensity:0});const p=new T.Mesh(new T.PlaneGeometry(w*.97,h*.95),m);p.position.z=.085;p.receiveShadow=true;g.add(p);
  let last;g.set=s=>{if(s===last)return;last=s;x.clearRect(0,0,c.width,c.height);x.textAlign='center';x.textBaseline='middle';
    const L=s.split('\n').map(q=>{const m=q.match(/^\{(.+?)\}(.*)$/);return m?{s:+m[1].split(',')[0],c:m[1].split(',')[1],q:m[2]}:{s:1,q}});
    const tot=L.reduce((a,l)=>a+l.s*1.22,0);let fs=c.height*.84/tot;
    for(const l of L){x.font=`800 100px ${FONT}`;fs=Math.min(fs,c.width*.9/(x.measureText(l.q).width/100)/l.s)}
    let y=c.height/2-tot*fs/2;for(const l of L){x.font=`800 ${fs*l.s}px ${FONT}`;x.fillStyle=l.c||fg;y+=l.s*.61*fs;x.fillText(l.q,c.width/2,y+fs*l.s*.04);y+=l.s*.61*fs}
    m.map.needsUpdate=true};g.set(text);
  if(o.legs)for(const s of[-1,1])g.add(box(.1,o.legs,.1,C.dark,s*w*.33,-h/2-o.legs/2+.02,-.02,.02));
  return g}
/* faces */
const fc={};function face(e,skin){return fc[e+skin]??=(()=>{const c=cv(256,240),x=c.getContext('2d');x.lineCap='round';x.lineJoin='round';
  const eye=(X,Y,o)=>{x.fillStyle='#fff';x.beginPath();x.roundRect(X-22,Y-24,44,48,14);x.fill();x.fillStyle='#2a211d';x.beginPath();x.roundRect(X-12,Y-(o?10:16),24,o?24:34,9);x.fill();x.fillStyle='#fff';x.fillRect(X-6,Y-10,8,8)};
  x.strokeStyle='#2a211d';x.lineWidth=9;const ln=(...p)=>{x.beginPath();x.moveTo(p[0],p[1]);if(p.length==6)x.quadraticCurveTo(...p.slice(2));else x.lineTo(p[2],p[3]);x.stroke()};
  const E=e.replace('_b','');
  if(e.endsWith('_b')){ln(56,104,72,112,90,104);ln(166,104,182,112,200,104)}
  else if(E=='cool'){x.fillStyle='#16181f';x.beginPath();x.roundRect(28,74,92,56,16);x.fill();x.beginPath();x.roundRect(136,74,92,56,16);x.fill();x.fillRect(110,84,40,12);x.fillStyle='#ffffff55';x.fillRect(44,84,16,30);x.fillRect(152,84,16,30)}
  else{eye(74,104,E=='wow');eye(182,104,E=='wow')}
  if(E=='sad'){ln(46,72,92,56);ln(164,56,210,72)}else if(E=='wow'){ln(50,54,96,50);ln(160,50,206,54)}else if(E!='cool'){ln(50,66,94,64);ln(162,64,206,66)}
  if(E=='happy'||E=='cool'){x.fillStyle='#7c2f2a';x.beginPath();x.moveTo(94,164);x.quadraticCurveTo(128,168,162,164);x.quadraticCurveTo(128,220,94,164);x.fill()}
  else if(E=='wow'){x.fillStyle='#7c2f2a';x.beginPath();x.ellipse(128,184,17,22,0,0,7);x.fill()}
  else if(E=='sad')ln(100,194,128,166,156,194);else ln(104,180,152,180);
  x.fillStyle='#e8776555';if(E!='cool'){x.beginPath();x.ellipse(38,152,18,11,0,0,7);x.ellipse(218,152,18,11,0,0,7);x.fill()}
  return new T.MeshStandardMaterial({map:tex(c),transparent:true,roughness:.8})})()}
/* blocky person, feet at y=0, faces +z, about 2.1 tall */
export function person(o={}){const p={shirt:C.teal,pants:'#33415c',skin:C.skin,hair:'#2b211e',...o};const g=grp(),b=grp();g.add(b);
  const limb=(x,y,w,h,c,end,ec)=>{const l=grp(box(w,h,w*1.1,c,0,-h/2+.04,0,.06),box(w*1.06,end,w*1.2,ec,0,-h-end/2+.1,0,.05));l.position.set(x,y,0);b.add(l);return l};
  const LL=limb(-.17,.6,.28,.46,p.pants,.2,'#2b2b33'),LR=limb(.17,.6,.28,.46,p.pants,.2,'#2b2b33');
  b.add(box(.72,.66,.44,p.shirt,0,.9,0,.09));if(p.apron)b.add(box(.52,.62,.05,p.apron,0,.82,.225,.03));if(p.tie)b.add(box(.12,.4,.04,p.tie,0,.95,.23,.02));
  const AL=limb(-.47,1.16,.21,.46,p.shirt,.18,p.skin),AR=limb(.47,1.16,.21,.46,p.shirt,.18,p.skin);
  const hd=grp(box(.9,.82,.78,p.skin,0,.4,0,.12));hd.position.y=1.24;b.add(hd);
  const f=new T.Mesh(new T.PlaneGeometry(.82,.77),face('happy',''));f.position.set(0,.36,.396);hd.add(f);
  if(p.cap){hd.add(box(.96,.26,.86,p.cap,0,.8,-.01,.08),box(.8,.07,.36,p.cap,0,.71,.5,.03))}
  else hd.add(box(.97,.27,.86,p.hair,0,.79,-.02,.09),box(.97,.5,.2,p.hair,0,.55,-.36,.08));
  if(p.long)hd.add(box(1.0,.95,.24,p.hair,0,.35,-.38,.09));if(p.bun)hd.add(box(.34,.3,.34,p.hair,0,1.02,-.12,.1));
  const id=(o.seed??(p.shirt.charCodeAt(2)+p.pants.charCodeAt(3)))%7;
  g.head=hd;g.AL=AL;g.AR=AR;g.body=b;
  g.act=(t,a='idle',e='happy')=>{const u=t+id*.37,s=Math.sin;b.position.y=0;b.rotation.set(0,0,0);AL.rotation.set(0,0,-.08);AR.rotation.set(0,0,.08);LL.rotation.x=LR.rotation.x=0;hd.rotation.set(s(u*1.7)*.03,s(u*.9)*.08,0);b.scale.y=1+s(u*2.6)*.008;
    if(a=='walk'){const q=s(u*9);LL.rotation.x=q*.65;LR.rotation.x=-q*.65;AL.rotation.x=-q*.6;AR.rotation.x=q*.6;b.position.y=Math.abs(Math.cos(u*9))*.06}
    if(a=='cheer'){AL.rotation.z=-2.6+s(u*11)*.2;AR.rotation.z=2.6-s(u*11)*.2;b.position.y=Math.abs(s(u*5.5))*.28}
    if(a=='wow'){AL.rotation.set(-.3,0,-2.35);AR.rotation.set(-.3,0,2.35);b.position.y=.02}
    if(a=='shrug'){AL.rotation.set(-.7,0,-.75+s(u*4)*.06);AR.rotation.set(-.7,0,.75-s(u*4)*.06);hd.rotation.z=.12}
    if(a=='sad'){hd.rotation.x=.26;AL.rotation.x=.08;AR.rotation.x=.08;b.rotation.x=.05}
    if(a=='give'){AR.rotation.x=-1.35+s(u*3)*.05;AL.rotation.x=-.1}
    if(a=='hold'){AR.rotation.x=AL.rotation.x=-1.4}
    if(a=='up'){AR.rotation.z=2.95+s(u*6)*.07}
    if(a=='think'){AR.rotation.set(-2.3,0,-.45);hd.rotation.z=-.12}
    if(a=='hips'){AL.rotation.set(.1,0,-.7);AR.rotation.set(.1,0,.7);b.rotation.x=-.06}
    if(a=='pull'){AL.rotation.x=AR.rotation.x=-1.5;b.rotation.x=-.28+s(u*8)*.07}
    if(a=='sit'){LL.rotation.x=LR.rotation.x=-1.5;b.position.y=-.12}
    f.material=face(e+((u*.31)%1<.035&&e!='cool'?'_b':''),'')};g.act(0);return g}
/* things */
export const coin=(r=.32)=>{const g=grp(cyl(r,r,.1,C.gold,0,0,0,30,{metalness:.35,roughness:.35}),cyl(r*.78,r*.78,.12,'#ffd465',0,0,0,30,{metalness:.35,roughness:.4}));g.children.forEach(m=>m.rotation.x=Math.PI/2);const c=cv(128,128),x=c.getContext('2d');x.font=`800 92px ${FONT}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#8a5a10';x.fillText('$',64,70);for(const s of[1,-1]){const p=new T.Mesh(new T.PlaneGeometry(r*1.5,r*1.5),new T.MeshStandardMaterial({map:tex(c),transparent:true}));p.position.z=s*.065;p.rotation.y=s<0?Math.PI:0;g.add(p)}return g};
/* money: one slab = 50 AUD */
export function money(max){const g=grp(),a=[];const r=rng(7);for(let i=0;i<max;i++){const s=grp(box(1.5,.105,.78,i%2?'#57b36a':'#49a05c',0,0,0,.03),box(.3,.112,.8,C.cream,0,0,0,.02));s.userData={y:.055+i*.11,r:(r()-.5)*.1};g.add(s);a.push(s)}
  g.fill=(n,t0,t,gap=.03)=>a.forEach((s,i)=>{const k=cl((t-t0-i*gap)/.28);s.visible=i<n&&k>0;s.position.set(0,s.userData.y+(1-k*k)*2.2,0);s.rotation.y=s.userData.r});g.slabs=a;return g}
export const cross=(s=1)=>{const g=grp();for(const q of[-1,1]){const b=box(1.5*s,.24*s,.16,C.red);b.rotation.z=q*Math.PI/4;g.add(b)}return g};
export const arrow=(c,l=1.6)=>{const g=grp(box(.36,l,.3,c,0,l/2,0,.05));const h=sh(new T.Mesh(new T.CylinderGeometry(0,.62,.8,4,1),mat(c)));h.rotation.y=Math.PI/4;h.scale.z=.6;h.position.y=l+.36;g.add(h);return g};
export const share=(s=.7)=>{const g=grp(box(s,s,s,C.gold,0,0,0,s*.12));const c=cv(128,128),x=c.getContext('2d');x.fillStyle='#fff7dc';x.translate(64,66);x.beginPath();for(let i=0;i<10;i++){const r=i%2?20:48,a=-Math.PI/2+i*Math.PI/5;x.lineTo(Math.cos(a)*r,Math.sin(a)*r)}x.fill();for(let i=0;i<4;i++){const p=new T.Mesh(new T.PlaneGeometry(s*.8,s*.8),new T.MeshStandardMaterial({map:tex(c),transparent:true}));p.rotation.y=i*Math.PI/2;p.position.set(Math.sin(p.rotation.y)*s*.505,0,Math.cos(p.rotation.y)*s*.505);g.add(p)}return g};
export const phone=t=>{const g=grp(box(1.5,2.6,.16,'#1c1f27',0,0,0,.16));const b=board(1.34,2.36,t,'#f7f9fc');b.children[0].scale.z=.3;b.position.z=.07;g.add(b);return g};
export function table(u){const g=grp(cyl(.55,.55,.08,C.white,0,.85,0),cyl(.06,.06,.85,C.dark,0,.42,0),cyl(.3,.34,.06,C.dark,0,.03,0));for(const s of[-1,1])g.add(chair().translateX(s*.95).rotateY(-s*Math.PI/2));if(u){g.add(cyl(.04,.04,2.3,C.wood,0,1.7,0));const c=cyl(.05,1.25,.5,u,0,2.75,0,8);g.add(c)}g.add(cup(.8).translateY(.89).translateX(.18));return g}
export const chair=(c=C.wood)=>grp(box(.5,.08,.5,c,0,.5,0,.03),box(.5,.55,.07,c,0,.82,-.22,.03),...[[-1,-1],[1,-1],[-1,1],[1,1]].map(([a,b])=>box(.07,.5,.07,c,a*.2,.25,b*.2,.02)));
export const cup=(s=1)=>at(grp(cyl(.13,.1,.24,C.white,0,.12,0,18),cyl(.115,.115,.02,C.brown,0,.235,0,18)),0,0,0,0,s);
export function cafe(){const g=grp();g.add(box(5.4,.16,3.8,'#b8afa0',0,.08,0,.03),box(5,3.1,3.4,C.cream,0,1.7,0,.05),box(5.3,.34,3.7,C.brown,0,3.4,0,.05),box(4.6,.2,3,'#8d5a40',0,3.62,0,.05));
  const lit={emissive:'#ffc873',emissiveIntensity:.55};g.win=[];for(const x of[-1.55,1.55]){g.add(box(1.55,1.5,.1,C.wood,x,1.45,1.69,.03));const w=box(1.35,1.3,.12,'#ffe2a6',x,1.45,1.7,.02,lit);g.win.push(w);g.add(w,box(.06,1.3,.14,C.wood,x,1.45,1.71,.01))}
  g.add(box(1.05,2.05,.12,C.brown,0,1.18,1.7,.03),box(.8,1.1,.14,'#ffe2a6',0,1.5,1.71,.02,lit),box(.07,.26,.1,C.gold,.38,.95,1.8,.02));
  for(let i=0;i<13;i++){const s=box(.4,.07,1,i%2?C.white:C.red,-2.4+i*.4,2.42,2.12,.02);s.rotation.x=.42;g.add(s)}
  g.sign=board(3.9,.72,'CÀ PHÊ SAO NAM',C.teal,'#fff6df');g.sign.position.set(0,3.15,1.95);g.add(g.sign);
  const c=cup(3.4);c.position.set(0,3.72,.3);g.add(c);for(const x of[-2.55,2.55])g.add(cyl(.22,.17,.36,C.orange,x,.34,2,14),ball(.34,'#4c9a4a',x,.72,2));return g}
export const ball=(r,c,x,y,z)=>{const m=sh(new T.Mesh(new T.IcosahedronGeometry(r,1),mat(c,{flatShading:true})));m.position.set(x,y,z);return m};
export const tree=(s=1,c='#5aa04a')=>at(grp(box(.3,1.3,.3,C.brown,0,.65,0),box(1.5,1.2,1.5,c,0,1.8,0,.16),box(1.05,.8,1.05,c,.1,2.7,.05,.14)),0,0,0,0,s);
/* cafe rebuilt from little cubes */
export function voxCafe(u=.2){const P=[],X=25,Y=19,Z=17;for(let i=0;i<X;i++)for(let j=0;j<Y;j++)for(let k=0;k<Z;k++){const front=k==Z-1;if(!(i==0||i==X-1||j==0||j==Y-1||k==0||front||j==16))continue;let c=C.cream;if(j>=16)c=j>=17&&(i<1||i>23||k<1||k>15)?null:C.brown;else if(front){if(j>=13&&i>2&&i<22)c=C.teal;else if(j==11||j==12)c=(i>>1)%2?C.white:C.red;else if(i>=10&&i<=14&&j<10)c=j>4&&i>10&&i<14?'#ffe2a6':C.brown;else if(((i>=2&&i<=7)||(i>=17&&i<=22))&&j>=3&&j<10)c=(i==2||i==7||i==17||i==22||j==3||j==9)?C.wood:'#ffe2a6'}if(c)P.push([(i-12)*u,(j+.5)*u,(k-8)*u,c])}
  const m=sh(new T.InstancedMesh(new T.BoxGeometry(u*.97,u*.97,u*.97),new T.MeshStandardMaterial({roughness:.8}),P.length));m.frustumCulled=false;const M=new T.Matrix4(),c=new T.Color();P.forEach((p,i)=>m.setColorAt(i,c.set(p[3])));
  m.spread=(k,t)=>{P.forEach((p,i)=>{const s=1+k*.62;M.makeTranslation(p[0]*s,p[1]*s+k*(.25+.09*Math.sin(t*2+p[0]*2+p[2]*1.4)),p[2]*s);m.setMatrixAt(i,M)});m.instanceMatrix.needsUpdate=true};m.spread(0,0);return m}
/* environments */
export function world(mode='sun'){const s=new T.Scene(),G=mode=='grey',D=mode=='dusk';
  const sky=G?['#76808e','#b9bfc4']:D?['#6d6fb4','#f8b884']:['#4c93d6','#cfe7f5'];const c=cv(16,512),x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,sky[0]);g.addColorStop(.62,sky[1]);x.fillStyle=g;x.fillRect(0,0,16,512);s.background=tex(c);s.fog=new T.Fog(sky[1],38,120);
  s.add(new T.HemisphereLight(G?'#c9d2dc':D?'#d9c4ee':'#d3e8ff',G?'#6d6a64':'#b59a6d',G?1.9:1.65));
  const L=new T.DirectionalLight(G?'#dfe6ee':D?'#ffc38f':'#fff0d2',G?1.1:3.1);L.position.set(-9,15,11);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-15,right:15,top:15,bottom:-15,near:1,far:50});L.shadow.bias=-.0004;L.shadow.normalBias=.03;L.shadow.radius=4;s.add(L,L.target);s.sun=L;
  const gr=new T.Mesh(new T.PlaneGeometry(400,400,80,80),mat(G?'#74875a':C.grass));gr.rotation.x=-Math.PI/2;gr.position.y=-.02;gr.receiveShadow=true;s.gr=gr;s.add(gr);
  const pc=cv(256,256),px=pc.getContext('2d');px.fillStyle=G?'#a5a5a3':C.pave;px.fillRect(0,0,256,256);px.strokeStyle='#00000018';px.lineWidth=5;px.strokeRect(0,0,256,256);const pt=tex(pc);pt.wrapS=pt.wrapT=T.RepeatWrapping;pt.repeat.set(20,9);
  const pv=new T.Mesh(new T.PlaneGeometry(44,18,44,18),new T.MeshStandardMaterial({map:pt,roughness:.9}));pv.rotation.x=-Math.PI/2;pv.position.set(0,0,2);pv.receiveShadow=true;s.add(pv);
  const r=rng(11);const wc=cv(128,256),w=wc.getContext('2d');w.fillStyle='#fff';w.fillRect(0,0,128,256);w.fillStyle='#7f9cb8';for(let a=0;a<5;a++)for(let b=0;b<11;b++)w.fillRect(10+a*23,10+b*22,14,13);const wt=tex(wc);
  const bg=new T.BoxGeometry(1,1,1),bm=new T.MeshStandardMaterial({map:wt,roughness:.9}),N=130,im=new T.InstancedMesh(bg,bm,N),M=new T.Matrix4(),q=new T.Color(),pal=['#efe6d6','#e9d2b4','#dfe7ee','#8fb4d6','#e7b9a0','#c9d8cf'];for(let i=0;i<N;i++){const z=-26-r()*38,h=(z<-42?3:2)+Math.pow(r(),1.8)*(z<-42?12:4.5),W=3+r()*2.6;M.makeScale(W,h,3.5);M.setPosition((r()-.5)*130,h/2,z);im.setMatrixAt(i,M);im.setColorAt(i,q.set(pal[i%6]))}im.frustumCulled=false;s.add(im);
  for(let i=0;i<16;i++)s.add(at(tree(1+r()*.6,i%3?'#5aa04a':'#79b04c'),(i<8?-1:1)*(9+r()*15),0,-8-r()*12,r()*3));
  s.clouds=grp();const cm=new T.MeshStandardMaterial({color:G?'#8d949e':'#ffffff',emissive:G?'#6d747e':D?'#f2b7a0':'#dfeaf5',emissiveIntensity:.45,roughness:1});for(let i=0;i<13;i++){const c=grp();for(let j=0;j<5;j++){const m=new T.Mesh(rgeo(3+j%3*1.6,.8,2.2,.2),cm);m.position.set((j-2)*2.1,(j%2)*.55,(j%3)*.6);c.add(m)}c.position.set((i-6)*13+r()*6,13+r()*15,-62-r()*14);c.scale.setScalar(.7+r()*.6);s.clouds.add(c)}s.add(s.clouds);
  if(G){const n=420,ra=new T.InstancedMesh(new T.BoxGeometry(.02,.7,.02),new T.MeshBasicMaterial({color:'#dbe6f2',transparent:true,opacity:.5}),n),pp=[];for(let i=0;i<n;i++)pp.push([(r()-.5)*28,r()*14,(r()-.5)*17-1.5]);ra.frustumCulled=false;s.rain=t=>{pp.forEach((p,i)=>{M.makeTranslation(p[0],((p[1]-t*13)%14+14)%14,p[2]);ra.setMatrixAt(i,M)});ra.instanceMatrix.needsUpdate=true};s.add(ra)}
  s.tick=t=>{s.clouds.position.x=t*.35;s.rain?.(t)};return s}
export const pedestal=(r=3,c='#f3f1ec')=>grp(cyl(r,r*1.04,.35,c,0,.175,0,64),cyl(r*.94,r*.94,.02,'#ffffff',0,.36,0,64));
export function confetti(n=70,seed=5){const r=rng(seed),g=grp(),a=[];for(let i=0;i<n;i++){const m=new T.Mesh(new T.BoxGeometry(.13,.13,.03),mat([C.red,C.gold,C.teal,C.blue,C.green][i%5]));m.userData=[(r()-.5)*7,3+r()*4,(r()-.5)*4,r()*6];g.add(m);a.push(m)}g.run=(t,t0)=>{const u=t-t0;g.visible=u>0&&u<4;a.forEach(m=>{const[x,v,z,p]=m.userData;m.position.set(x*Math.min(1,u*1.6),1+v*u-2.4*u*u,z*Math.min(1,u*1.6));m.rotation.set(u*5+p,u*4,p);if(m.position.y<.05)m.position.y=.05})};return g}
/* camera: shots [start,pos,look,pos2?,look2?,fov?] with a slow drift inside each shot */
export function shoot(cam,t,dur,S){let i=S.length-1;while(i>0&&t<S[i][0])i--;const s=S[i],e=S[i+1]?.[0]??dur,k=cl((t-s[0])/(e-s[0]));const kk=lerp(k,ez(k),.6),L=(a,b)=>a.map((v,j)=>lerp(v,(b??a)[j],kk));cam.fov=s[5]??32;cam.updateProjectionMatrix();cam.position.set(...L(s[1],s[3]));cam.lookAt(...L(s[2],s[4]))}
