// "Under You": a public pool at 2 PM, full sun. Everybody stands on the edge and looks at the same spot.
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,canvas,leafBall,plant,EGG,HAIR,egg,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {you} from './ele_rooms.js';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t;
export const X0=3.0,ZB=-3.6,ZF=4.9,DK=.22;
// a person who only has to stand and look. The feet are at y=0
function guy(par,p,o={}){const g=G(p,par);g.userData.rigid=1;const s=o.s||1;g.scale.setScalar(s);const sk=o.sk||'#f0cfa6',c=o.c||'#5b8fd0',w=o.w||1,I=o.id||0,ID=n=>({id:600+(I*9+n)%380});
 const L=[[0,.80],[.165,.80],[.172,.90],[.160,1.04],[.172,1.18],[.185,1.28],[.165,1.36],[.10,1.415],[.055,1.44]].map(q=>new THREE.Vector2(q[0]*(q[0]>.06?w:1),q[1])),tr=M(new THREE.LatheGeometry(L,28),c,null,g,ID(0));tr.scale.z=.72;C(.052,.058,.12,sk,[0,1.45,0],g,ID(1));
 if(o.dress){const q=C(.17,.27,.42,c,[0,.72,0],g,ID(0));q.scale.z=.8;}
 for(const q of [-1,1]){C(.062,.050,.80,sk,[q*.085,.42,0],g,ID(2));if(!o.dress)C(.092*w,.098*w,.34,o.sh||'#33406b',[q*.085,.70,0],g,ID(3));RB(.10,.07,.23,.034,sk,[q*.095,.035,.045],g,ID(4));}
 let A=[];g.arms=(q={})=>{for(const m of A){g.remove(m);m.geometry.dispose();}A=[];const add=m=>(A.push(m),m);for(const s of [-1,1]){const h=(s>0?q.rh:q.lh)||[s*.235*w,.82,.05],e=(s>0?q.re:q.le)||[s*.245*w,1.07,-.02];add(S(1,c,[s*.158*w,1.312,0],g,ID(5))).scale.set(.064,.062,.060);add(T([[s*.150*w,1.315,0],[s*.208*w,1.23,-.01],[mix(s*.208*w,e[0],.6),mix(1.23,e[1],.6),mix(-.01,e[2],.6)]],.054,c,g,{n:12,...ID(5)}));add(T([[s*.208*w,1.23,-.01],e,h],.040,sk,g,{n:18,...ID(6)}));add(S(1,sk,h,g,ID(6))).scale.set(.045,.055,.04);
   if(s>0&&q.fg)add(T([h,[h[0]+q.fg[0]*.5,h[1]+q.fg[1]*.5,h[2]+q.fg[2]*.5],[h[0]+q.fg[0],h[1]+q.fg[1],h[2]+q.fg[2]]],.014,sk,g,{n:8,...ID(6)}));}};g.arms(o.a);
 const hp=G([0,1.45,0],g);hp.rotation.order='YXZ';g.hp=hp;const h=G([0,.137,.024],hp);h.scale.setScalar((o.hd||1)*.78);const S1=new THREE.SphereGeometry(1,18,14),O=ID(7),on=(m,a,y)=>{const [X,Y,Z]=egg(a,y);m.position.set(X,Y,Z);m.rotation.set(0,a,0,'YXZ');return m;},bk=(q,cc='#141216')=>M(q,cc,null,h,{sh:false});M(EGG,sk,null,h,O);g.dots=[];
 for(const q of [-1,1]){const a=q*.40,e=on(bk(S1),a,.016);e.scale.set(.0118,.0165,.0062);g.dots.push([e,e.position.clone(),a]);const b=on(bk(new THREE.CapsuleGeometry(.0038,.026,4,8)),a,.058);b.rotation.z=PI/2-q*.16;M(S1,sk,[q*.098,.010,-.012],h,O).scale.set(.012,.024,.018);}
 M(S1,sk,[0,-.012,.112],h,O).scale.set(.011,.0165,.015);const mo=on(bk(new THREE.CapsuleGeometry(.0036,.022,4,8)),0,-.062);mo.rotation.z=PI/2;g.mo=mo;
 const hc=o.hair||'#4a3226';if(o.cap){const c1=M(new THREE.SphereGeometry(.118,24,12,0,2*PI,0,PI/2),o.cap,[0,.040,-.004],h,ID(8));c1.scale.set(1,1.05,1.10);const v=C(.085,.085,.014,o.cap,[0,.046,.105],h,ID(8));v.scale.z=.9;}else M(HAIR,hc,null,h,ID(8));
 if(o.long){const q=M(S1,hc,[0,-.055,-.052],h,ID(8));q.scale.set(.105,.150,.062);}if(o.bun)S(.050,hc,[0,.150,-.05],h,ID(8));if(o.pig)for(const q of [-1,1])M(S1,hc,[q*.135,-.02,-.02],h,ID(8)).scale.set(.035,.062,.035);
 // look at a point of the pool
 g.look=(X,Y,Z,k=1)=>{const wx=X-p[0],wz=Z-p[2],r=g.rotation.y,ya=Math.atan2(wx,wz)-r,d=Math.hypot(wx,wz),pt=Math.atan2(p[1]+1.55*s-Y,d);hp.rotation.set(cl(pt*k*1.3,-.3,.66),cl(Math.atan2(Math.sin(ya),Math.cos(ya)),-1,1),0);for(const [e,b,a] of g.dots)e.position.set(b.x,b.y-.016*k,b.z);};
 return g;}
// flat dark shapes, one triangle soup per layer
class Soup{constructor(par,c,id,y){this.m=M(new THREE.BufferGeometry(),c,null,par,{id,sh:false,rs:false,side:2});this.m.frustumCulled=false;this.m.userData.rigid=1;this.y=y;this.p=[];}
 begin(){this.p=[];}
 tri(a,b,c){if((b[1]-a[1])*(c[0]-a[0])-(b[0]-a[0])*(c[1]-a[1])<0)[b,c]=[c,b];for(const q of [a,b,c])this.p.push(q[0],this.y,q[1]);}
 disc(x,z,rx,rz=rx,a=0,n=22){const f=k=>{const t=k/n*2*PI,X=Math.cos(t)*rx,Z=Math.sin(t)*rz;return [x+X*Math.cos(a)-Z*Math.sin(a),z+X*Math.sin(a)+Z*Math.cos(a)];};for(let k=0;k<n;k++)this.tri([x,z],f(k+1),f(k));}
 rib(P,W){for(let i=0;i<P.length;i++){const w=Array.isArray(W)?W[i]:W;this.disc(P[i][0],P[i][1],w,w,0,12);if(i){const [ax,az]=P[i-1],[bx,bz]=P[i],l=Math.hypot(bx-ax,bz-az)||1,nx=-(bz-az)/l,nz=(bx-ax)/l,v=Array.isArray(W)?W[i-1]:W;const A=[ax+nx*v,az+nz*v],B=[ax-nx*v,az-nz*v],C=[bx+nx*w,bz+nz*w],D=[bx-nx*w,bz-nz*w];this.tri(A,B,C);this.tri(B,D,C);}}}
 ring(x,z,r,w,n=40){for(let k=0;k<n;k++){const a=k/n*2*PI,b=(k+1)/n*2*PI,q=(t,R)=>[x+Math.cos(t)*R,z+Math.sin(t)*R];this.tri(q(a,r),q(b,r),q(a,r+w));this.tri(q(b,r),q(b,r+w),q(a,r+w));}}
 end(f){const v=new Float32Array(this.p);if(f)for(let i=0;i<v.length;i+=3){const [a,b]=f(v[i],v[i+2]);v[i]=a;v[i+2]=b;}const n=new Float32Array(v.length);for(let i=1;i<n.length;i+=3)n[i]=1;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(v,3));g.setAttribute('normal',new THREE.BufferAttribute(n,3));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(v.length/3*2),2));this.m.geometry.dispose();this.m.geometry=g;this.m.visible=v.length>0;}}
const cat=(P,n=14)=>{const c=new THREE.CatmullRomCurve3(P.map(q=>new THREE.Vector3(q[0],0,q[1])));return c.getPoints(n).map(q=>[q.x,q.z]);};
// a shadow lying on the ground. o: {x,z,a (where its head points; 0 = away from the camera), k (body length), l:[left,right] arms {t: angle from hanging down, L: length, b: elbow bend, f: finger length}, w: legs trailing}
function shade(s,o){const k=o.k||1,ca=Math.cos(o.a||0),sa=Math.sin(o.a||0),W=(u,v)=>[o.x+(u*ca+v*sa)*k,o.z+(u*sa-v*ca)*k];const D=(u,v,r)=>{const q=W(u,v);s.disc(q[0],q[1],r*k);};const R=(P,w)=>s.rib(cat(P).map(q=>W(...q)),Array.isArray(w)?[...Array(15)].map((_,i)=>mix(w[0],w[1],i/14)*k):w*k);
 const g=o.sw||0;for(const q of [-1,1])R([[q*.09,.86],[q*.10+g*.04*q,.44],[q*.10+g*.09*Math.sin((o.t||0)*9+q),.02]],[.085,.055]);
 R([[0,.82],[0,1.0],[0,1.2],[0,1.30]],[.165,.175]);D(-.10,1.31,.09);D(.10,1.31,.09);R([[0,1.3],[0,1.45],[0,1.52]],.055);const hq=W(o.hx||0,1.64);s.disc(hq[0],hq[1],.108*k,.142*k,o.a||0);
 for(const q of [-1,1]){const A=o.arm?.[q<0?0:1]||{},t=A.t??.10,L=A.L??.60,b=A.b??0,F=A.f??.0,sx=q*.17,sy=1.33,d=(t)=>[q*Math.sin(t),-Math.cos(t)],e=d(t),f=d(t+b),E=[sx+e[0]*L*.48,sy+e[1]*L*.48],H=[E[0]+f[0]*L*.52,E[1]+f[1]*L*.52],th=mix(.052,.040,cl((L-.6)));
  R([[sx,sy],[mix(sx,E[0],.6),mix(sy,E[1],.6)],E,[mix(E[0],H[0],.5),mix(E[1],H[1],.5)],H],[.062,th*.82]);D(...H,.052);if(F>0)for(let j=0;j<4;j++){const a=t+b+(j-1.5)*.26,c=d(a),c2=d(a+(A.cu||0)*(1+j*.1)),M2=[H[0]+c[0]*F*.55,H[1]+c[1]*F*.55];R([H,M2,[M2[0]+c2[0]*F*.5,M2[1]+c2[1]*F*.5]],[.021,.010]);}}
 return {head:hq};}
export const SETS={async pool(g,c){
 const r=rng(11),W1=4.6;const tile=(w,h,s=130)=>canvas(Math.round(w*s),Math.round(h*s),(x,W,H)=>{x.fillStyle='#ecd9b0';x.fillRect(0,0,W,H);const n=Math.round(w/.6),m=Math.round(h/.6);for(let i=0;i<n;i++)for(let j=0;j<m;j++)if((i+j)%2){x.fillStyle='#e2c998';x.fillRect(i*W/n,j*H/m,W/n,H/m);}x.strokeStyle='#c7a873';x.lineWidth=2.5;for(let i=0;i<=n;i++){x.beginPath();x.moveTo(i*W/n,0);x.lineTo(i*W/n,H);x.stroke();}for(let j=0;j<=m;j++){x.beginPath();x.moveTo(0,j*H/m);x.lineTo(W,j*H/m);x.stroke();}});
 const deck=(w,h,x,z)=>P(w,h,'#ffffff',[x,DK,z],g,{r:[-PI/2,0,0],map:tile(w,h),sh:false,id:501});
 deck(12,6,0,ZB-3);deck(12,6,0,ZF+3);for(const q of [-1,1])deck(3,ZF-ZB,q*(X0+1.5),(ZF+ZB)/2);
 const wt=canvas(900,1275,(x,W,H)=>{x.fillStyle='#57c9de';x.fillRect(0,0,W,H);x.strokeStyle='#7fdcea';x.lineWidth=5;const R=rng(3);for(let j=0;j<34;j++)for(let i=0;i<24;i++){const X=i/23*W+(R()-.5)*40,Y=j/33*H+(R()-.5)*34;x.beginPath();x.moveTo(X-22,Y);x.quadraticCurveTo(X-8,Y-14*R()-6,X+4,Y+2);x.quadraticCurveTo(X+14,Y+12*R(),X+26,Y-3);x.stroke();}});
 P(X0*2,ZF-ZB,'#ffffff',[0,0,(ZF+ZB)/2],g,{r:[-PI/2,0,0],map:wt,sh:false,rs:false,id:502});
 // the blue rim
 const RM='#f7f3e6',rim=(w,d,x,z)=>{B(w,.10,d,RM,[x,DK-.02,z],g,{id:503});};rim(X0*2+.5,.25,0,ZB-.125);rim(X0*2+.5,.25,0,ZF+.125);for(const q of [-1,1])rim(.25,ZF-ZB,q*(X0+.125),(ZF+ZB)/2);P(X0*2,.24,'#2f8fb5',[0,.08,ZB+.004],g,{sh:false,id:504});for(const q of [-1,1])P(ZF-ZB,.24,'#2f8fb5',[q*(X0-.004),.08,(ZF+ZB)/2],g,{r:[0,-q*PI/2,0],sh:false,id:504});
 // ladder at the front
 for(const q of [-1,1])T([[q*.24,-.3,ZF-.10],[q*.24,.55,ZF-.10],[q*.24,.92,ZF+.05],[q*.24,.80,ZF+.42],[q*.24,.20,ZF+.50]],.026,'#d3dde4',g,{n:40,id:505});
 // fence, trees, umbrellas
 for(let k=0;k<26;k++)B(.40,1.7,.05,k%2?'#f4ecd8':'#eadfc4',[-6+k*.48,DK+.85,ZB-3.6],g,{id:510+k%2});B(12.6,.12,.07,'#e0d2b0',[0,DK+1.45,ZB-3.55],g);
 for(const [x,y,z,s,cc,q] of [[-3.2,3.4,-9.4,1.7,'#5fa35a',1],[-1.0,3.0,-10.2,1.5,'#78b661',2],[1.7,3.5,-9.8,1.8,'#549a58',3],[4.1,3.0,-9.4,1.6,'#6cae5c',4],[-5.3,2.9,-9.2,1.6,'#78b661',5]])leafBall(g,x,y,z,s,cc,q);
 const umb=(x,z,a,b)=>{const u=G([x,DK,z],g);u.userData.rigid=1;C(.03,.03,2.4,'#f4ecd8',[0,1.2,0],u);for(let k=0;k<8;k++){const q=new THREE.ConeGeometry(1.15,.55,4,1,true,k*PI/4,PI/4);M(q,k%2?a:b,[0,2.45,0],u,{side:2,id:520+k%2});}};umb(-3.9,-5.5,'#e8574a','#fff3dc');umb(4.0,-5.7,'#f2b632','#fff3dc');
 for(const q of [-1,1]){for(let k=0;k<30;k++)B(.05,1.7,.40,k%2?'#f4ecd8':'#eadfc4',[q*5.9,DK+.85,-6.8+k*.48],g,{id:512+k%2,sh:false});B(.07,.12,14.4,'#e0d2b0',[q*5.84,DK+1.45,0],g,{sh:false});}
 for(const [x,y,z,s,cc,q] of [[8.6,3.1,-1.6,1.7,'#5fa35a',6],[9.0,3.4,1.2,1.8,'#78b661',7],[8.7,2.9,3.8,1.6,'#549a58',8]])leafBall(g,x,y,z,s,cc,q);
 // lifeguard chair
 const lg=G([-2.05,DK,ZB-1.25],g);lg.userData.rigid=1;for(const x of [-.36,.36])for(const z of [-.3,.3])B(.07,1.55,.07,'#f4ecd8',[x,.775,z],lg,{id:530});for(let k=0;k<3;k++)B(.72,.05,.06,'#e8574a',[0,.35+k*.38,.32],lg,{id:531});B(.86,.07,.74,'#e8574a',[0,1.55,0],lg,{id:531});
 const LG=guy(g,[-2.05,DK+1.58,ZB-1.25],{c:'#e23b31',sh:'#e23b31',cap:'#e23b31',sk:'#d79f6f',id:30});
 // the people round the edge
 const CO=['#5b8fd0','#f2b632','#6fb27a','#d0679a','#8a6cc4','#ef8a4a','#4fb0b0','#d9574c','#f4ecd8'],HC=['#2d2220','#6b4326','#c98f3e','#8a4a2a','#3a2a24','#d9b04a'],SKN=['#f0cfa6','#d79f6f','#a86f48','#7a4c32','#f3d6b8'];
 const ring=[];let n=0;const add=(x,z,o={})=>{const k=n++;const q=guy(g,[x,DK+.02,z],{c:CO[(k*4)%9],hair:HC[(k*5)%6],sk:SKN[(k*3)%5],w:[1,1.14,.95,1.05][k%4],s:[1,.96,1.05,.92,1.02][k%5],id:k,long:k%3==1,bun:k%7==4,cap:k%6==5?CO[(k+2)%9]:null,...o});q.rotation.y=Math.atan2(-x,.0-z);ring.push(q);return q;};
 for(const [x,z] of [[-1.30,-4.0],[-.74,-3.95],[-.20,-4.05],[.36,-3.95],[.90,-4.02],[1.46,-3.95],[2.10,-4.05],[2.75,-4.0]])add(x,z);
 for(const z of [-2.6,-1.5,-.4,.8,2.0,3.2])for(const q of [-1,1])if(!(q>0&&z==.8))add(q*(X0+.36+.1*(z%1)),z+.2*q);
 const GIRL=guy(g,[X0+.34,DK+.02,.75],{s:.66,hd:1.35,c:'#f2c230',dress:1,hair:'#7a3f22',pig:1,id:33});GIRL.rotation.y=-PI/2;
 // the second circle, on the deck
 const EX=0,EZ=7.5,C2=[],AN=[.35,1.05,1.75,2.45,3.14,3.85,4.55,5.25,5.93];AN.forEach((a,k)=>{const R=k==4?2.35:1.75;const q=guy(g,[EX+Math.sin(a)*R*.86,DK+.02,EZ+Math.cos(a)*R],{c:CO[(k*4+1)%9],hair:HC[(k*5+2)%6],sk:SKN[(k*3+1)%5],w:[1,1.14,.95][k%3],s:[1,.95,1.04,.98][k%4],id:k+12,long:k%3==0,cap:k==5?'#e8574a':null});q.rotation.y=a+PI;C2.push(q);});
 // you, in the orange shirt
 const Y=await you(c.bin,g,{});const ball=G([0,.12,0],g);ball.userData.rigid=1;const bt=canvas(512,256,(x,W,H)=>{const q=['#e23b31','#fffdf2','#2f7fd0','#fffdf2','#f2b632','#fffdf2'];q.forEach((c,k)=>{x.fillStyle=c;x.fillRect(k*W/6,0,W/6+1,H);});x.fillStyle='#fffdf2';x.fillRect(0,0,W,16);x.fillRect(0,H-16,W,16);});S(.19,'#ffffff',[0,0,0],ball,{map:bt,id:540});
 const sha=new Soup(g,'#1c6f96',502,.016),dk=new Soup(g,'#143350',502,.018),foam=new Soup(g,'#e9fbff',502,.028),dsh=new Soup(g,'#8a7a78',501,DK+.014),dsd=new Soup(g,'#1c1a30',501,DK+.016),eye=new Soup(g,'#fffdf2',560,DK+.030),ink=new Soup(g,'#fffdf2',502,.0008);
 const drops=[...Array(34)].map((_,k)=>{const m=S(1,'#e9fbff',[0,-9,0],g,{sh:false,id:541,n:10});m.userData.rigid=1;return m;}),hr=n=>{const v=Math.sin(n*127.1+31.7)*43758.5453;return v-Math.floor(v);};
 const L=lights(g,{hemi:1.15,sky:0xdff2ff,ground:0xcdbb98,l:[{dir:1,p:[2.4,10,7.5],to:[0,0,0],i:2.5,c:0xfff0d2,sh:9}]});
 return {day:1,hor:.34,expo:.36,cam:[[0,.9,3],[0,.5,-1],50],him:null,at(f,t,o){
  Y.visible=!!o.y;if(o.y){Y.y0=o.dk?DK:-1.12+(o.bob??.014*Math.sin(t*2.3));Y.position.set(o.y[0],Y.y0,o.y[1]);Y.rotation.y=o.y[2]||0;Y.pose(o.ps||{});Y.F.face(o.yf||'calm');Y.F.hp.rotation.set(o.yh?.[1]||0,o.yh?.[0]||0,0,'YXZ');Y.F.eyes(o.ye?.[0]||0,o.ye?.[1]||0);Y.traverse(m=>{if(m.isMesh)m.castShadow=false;});}
  const lk=o.lk||[0,0,0];ring.forEach((q,k)=>{q.visible=!o.c2;q.look(lk[0],lk[1],lk[2]);if(o.sway)q.hp.rotation.z=.02*Math.sin(t+k);});C2.forEach((q,k)=>{q.visible=!!o.c2&&!(o.nf&&(k==0||k==8));q.look(EX+(o.lx||0),DK,EZ+(o.lz??-.6),1.1);});
  LG.visible=!o.c2;LG.look(...lk,1);const s=o.shh||0;LG.arms(s?{rh:[mix(.235,.045,s),mix(.82,1.385,s),mix(.05,.190,s)],re:[mix(.245,.27,s),mix(1.07,1.12,s),mix(-.02,.17,s)],fg:[-.040*s,.150*s,-.030*s]}:{});if(o.lgl){LG.hp.rotation.set(.10,o.lgl,0);for(const [e,b] of LG.dots)e.position.copy(b);}
  GIRL.visible=!o.c2;const gw=o.gw||0;GIRL.look(...(gw?[0,.3,0]:lk),1);GIRL.arms(gw?{lh:[mix(-.235,-.125,gw),mix(.82,1.45,gw),mix(.05,.19,gw)],le:[mix(-.245,-.33,gw),1.14,mix(0,.06,gw)]}:{});GIRL.rotation.x=0;GIRL.mo.scale.set(1,1+(gw?1.6*Math.abs(Math.sin(t*11)):0),1);
  const b=o.ball||[-1.35,-.9];ball.position.set(b[0],.12+.02*Math.sin(t*2+1),b[1]);ball.rotation.set(.4+(b[2]||0),.6,.3+(b[2]||0)*.6);ball.visible=!o.nb;
  // water
  const wob=(x,z)=>[x+.022*Math.sin(z*5+t*2.1)+.012*Math.sin(z*11-t*3),z+.018*Math.sin(x*6+t*1.8)];
  sha.begin();dk.begin();if(o.sd){shade(o.sd.dark?dk:sha,{t,...o.sd});}sha.end(wob);dk.end(wob);
  foam.begin();if(o.y&&!o.dk){const [yx,yz]=o.y;for(let k=0;k<3;k++){const u=((t*.35*(o.rp??1)+k/3)%1);foam.ring(yx,yz,.24+u*.75,.020*(1-u)+.001);}foam.ring(yx,yz,.20,.03);}if(!o.nb)foam.ring(b[0],b[1],.15+.02*Math.sin(t*2),.018);
   for(const [rx,rz,rt] of o.rings||[]){const u=t-rt;if(u>0&&u<1.6)for(let k=0;k<3;k++){const q=u*1.1-k*.16;if(q>0)foam.ring(rx,rz,.1+q,.035*(1-u/1.6)+.001);}}
   for(let k=0;k<46;k++){const x=-X0+.3+hr(k)*(2*X0-.6)+.12*Math.sin(t*.7+k),z=ZB+.3+hr(k+60)*(ZF-ZB-.6)+.10*Math.sin(t*.9+k*2),l=.10+.16*hr(k+9),a=.35+.65*Math.abs(Math.sin(t*.8+k*1.7));foam.rib([...Array(6)].map((_,i)=>[x+(i/5-.5)*l*a*2,z+.022*Math.sin(i*1.4+t*2+k)]),.007);}foam.end();
  dsh.begin();dsd.begin();eye.begin();if(o.ds){const S2=o.ds.dark?dsd:dsh,q=shade(S2,{t,x:EX,z:EZ,...o.ds});if(o.ds.eye){const e=o.ds.eye;for(const s of [-1,1])eye.disc(q.head[0]+s*.043*(o.ds.k||1),q.head[1]+.005,.026,.034*e);}}dsh.end();dsd.end();eye.end();ink.begin();ink.end();
  drops.forEach((m,k)=>{const q=o.sp;if(!q){m.position.y=-9;return;}const [sx,sz,rate=3]=q,u=(t*rate+hr(k))%1,n=Math.floor(t*rate+hr(k)),a=hr(k*3+n)*6.28,v=.35+.6*hr(k*7+n);m.position.set(sx+Math.cos(a)*v*u,.02+(1.1+.9*hr(k+n))*u*1.0-1.9*u*u,sz+Math.sin(a)*v*u*.8);m.scale.setScalar(.016+.022*hr(k+4*n));});
 }};}};
