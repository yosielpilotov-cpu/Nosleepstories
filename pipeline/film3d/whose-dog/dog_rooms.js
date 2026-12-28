// "Whose Dog Is It": a park at noon, and the front of your house
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,canvas,leafBall,house,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {you} from './ele_rooms.js';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t;
// a dog looking towards +z, feet at y=0. set({w: gallop phase, k: how much, bark 0..1, hy, hx, sit})
export function dog(par,o={}){const g=G(o.p||[0,0,0],par);g.userData.rigid=1;g.scale.setScalar(o.s||1);const c=o.c||'#d99a4e',c2=o.c2||'#f6ead2',I=(o.id||0)*12+640,D=n=>({id:I+n});
 const b=G([0,.44,0],g),lb=o.lb||1;const tr=S(1,c,[0,0,0],b,D(0));tr.scale.set(.135,.145,.33*lb);const ch=S(1,c2,[0,-.035,.17*lb],b,D(1));ch.scale.set(.125,.135,.165);S(1,c,[0,.02,-.20*lb],b,D(0)).scale.set(.128,.138,.16);
 const legs=[];for(const z of [1,-1])for(const x of [-1,1]){const h=G([x*.075,-.05,z*.21*lb],b),up=T([[0,.03,0],[0,-.09,z>0?.0:-.02],[0,-.18,0]],.046,c,h,{n:8,...D(2+(x>0?1:0))}),k=G([0,-.18,0],h);T([[0,.01,0],[0,-.10,z>0?0:.02],[0,-.185,0]],.032,c,k,{n:8,...D(2+(x>0?1:0))});S(1,c2,[0,-.195,.025],k,D(4)).scale.set(.042,.028,.060);legs.push([h,k,z,x]);}
 const tl=G([0,.07,-.31*lb],b);T([[0,0,0],[0,.10,-.10],[0,.24,-.13]],.030,c,tl,{n:12,...D(5)});S(.034,c2,[0,.245,-.13],tl,D(4));
 T([[0,.06,.22*lb],[0,.17,.30*lb],[0,.25,.33*lb]],.080,c,b,{n:10,...D(0)});C(.090,.095,.040,o.col||'#d8392f',[0,.155,.292*lb],b,{r:[.65,0,0],...D(6)});
 const h=G([0,.30,.35*lb],b);h.rotation.order='YXZ';S(1,c,[0,0,0],h,D(7)).scale.set(.118,.112,.118);const sn=o.sn||1;S(1,c2,[0,-.030,.115*sn],h,D(8)).scale.set(.060,.045,.090*sn);S(1,'#1b171c',[0,-.004,.200*sn],h,D(9)).scale.set(.026,.020,.018);
 const jw=G([0,-.050,.050],h);S(1,c2,[0,-.012,.055*sn],jw,D(8)).scale.set(.046,.020,.075*sn);const mo=S(1,'#7a2430',[0,.000,.060*sn],jw,D(10));mo.scale.set(.038,.016,.064*sn);
 const br=[];for(const q of [-1,1]){const e=S(1,'#141216',[q*.052,.030,.098],h,{sh:false});e.scale.set(.0135,.0185,.009);const w=T([[q*.030,.076,.092],[q*.052,.080,.090],[q*.072,.068,.084]],.0045,'#141216',h,{n:6,sh:false});br.push(w);
  const ea=G([q*.085,.075,-.005],h);if(o.up){const m=C(.004,.048,.13,o.ear||c,[q*.004,.055,0],ea,{n:12,...D(11)});m.scale.z=.45;}else{const m=S(1,o.ear||c,[q*.028,-.055,.010],ea,D(11));m.scale.set(.026,.085,.052);m.rotation.z=q*.25;}ea.rotation.z=0;br.push(ea);}
 if(o.patch){S(1,o.patch,[.058,.040,.020],h,D(7)).scale.set(.068,.082,.086);}
 g.collar=()=>{b.updateWorldMatrix(true,false);return new THREE.Vector3(0,.20,.24*lb).applyMatrix4(b.matrixWorld);};
 g.set=(q={})=>{const w=q.w||0,k=q.k||0;b.position.y=.44+.07*k*Math.max(0,Math.sin(w));b.rotation.x=.13*k*Math.cos(w)-(q.sit||0)*.75;for(const [H,K,z,x] of legs){const f=w+(z>0?0:2.5)+x*.28;H.rotation.x=-.95*k*Math.sin(f);K.rotation.x=z>0?1.0*k*Math.max(0,Math.cos(f)):-.2*k+.9*k*Math.max(0,Math.cos(f));}
  tl.rotation.x=k?-.9:(q.tail||0);const bk=q.bark||0;h.rotation.set((q.hx||0)-.22*bk,q.hy||0,q.hz||0);jw.rotation.x=.50*bk;mo.visible=bk>.08;br[1].rotation.x=br[3].rotation.x=-.55*k*(1+.4*Math.sin(w*2))-.2*bk;};
 g.head=h;g.legs=legs;g.set();return g;}
// a leash from A to B; sag in metres; loop round the hand
function leash(par,col='#c8202a'){let m=null,l=null;return (A,Bb,sag,o={})=>{if(m){par.remove(m);m.geometry.dispose();par.remove(l);l.geometry.dispose();m=null;}if(!A)return;const n=14,p=[];for(let k=0;k<=n;k++){const u=k/n;p.push([mix(A[0],Bb[0],u),Math.max(.02,mix(A[1],Bb[1],u)-4*u*(1-u)*sag+(o.v||0)*Math.sin(u*9.4+o.t*60)*u*(1-u)),mix(A[2],Bb[2],u)]);}m=T(p,o.r||.013,col,par,{n:44,m:8,id:771});m.userData.rigid=1;l=T([...Array(13)].map((_,k)=>{const a=k/12*2*PI;return [A[0]+.012+.050*Math.cos(a),A[1]+.066*Math.sin(a),A[2]+.02*Math.cos(a)];}),o.r||.013,col,par,{n:30,m:8,id:771});l.userData.rigid=1;m.frustumCulled=l.frustumCulled=false;};}
const setY=(Y,o,t)=>{Y.visible=!!o.y;if(!o.y)return;Y.y0=0;Y.position.set(o.y[0],0,o.y[1]);Y.rotation.y=o.y[2]||0;Y.pose(o.ps||{});Y.F.face(o.yf||'calm');Y.F.hp.rotation.set(o.yh?.[1]||0,o.yh?.[0]||0,o.yh?.[2]||0,'YXZ');Y.F.eyes(o.ye?.[0]||0,o.ye?.[1]||0);};
const faceFix=(Y,egg)=>{Y.F.eyes=(q,p)=>{for(const k in Y.F.heads)for(const [e,b,a] of Y.F.heads[k].dots){const A=a+.24*q,[X,y,Z]=egg(A,b.y-.030*p);e.position.set(X,y,Z);e.rotation.set(0,A,0,'YXZ');}};};
import {egg} from './house_sets.js';
const grass=(w,h,path)=>canvas(4096,4096,(x,W,H)=>{x.fillStyle='#8fbf62';x.fillRect(0,0,W,H);const r=rng(5);for(let k=0;k<26;k++){x.fillStyle=k%2?'#86b659':'#98c76b';x.beginPath();x.ellipse(r()*W,r()*H,240+r()*360,120+r()*160,r()*3,0,7);x.fill();}x.strokeStyle='#6f9f49';x.lineWidth=5;for(let k=0;k<1500;k++){const X=r()*W,Y=r()*H;x.beginPath();x.moveTo(X-9,Y);x.lineTo(X-14,Y-17);x.moveTo(X,Y);x.lineTo(X+1,Y-24);x.moveTo(X+9,Y);x.lineTo(X+15,Y-15);x.stroke();}if(path)path(x,W,H);});
const tree=(g,x,z,s,c,q)=>{T([[x,-.1,z],[x+.05*s,1.0*s,z],[x-.03*s,2.1*s,z]],.17*s,'#8a5f3e',g,{n:10,id:760});leafBall(g,x,3.0*s,z,1.35*s,c,q);leafBall(g,x-.85*s,2.55*s,z+.2,.85*s,c,q+20);leafBall(g,x+.85*s,2.6*s,z+.1,.9*s,c,q+40);};
export const SETS={async park(g,c){
 P(40,40,'#ffffff',[0,0,-8],g,{r:[-PI/2,0,0],sh:false,id:750,map:grass(40,40,(x,W,H)=>{x.strokeStyle='#e8d3a2';x.lineCap='round';x.lineWidth=250;x.beginPath();x.moveTo(W*.5,H*1.05);x.bezierCurveTo(W*.5,H*.75,W*.49,H*.62,W*.52,H*.5);x.bezierCurveTo(W*.56,H*.34,W*.40,H*.26,W*.44,H*.1);x.stroke();})});
 for(const [x,z,s,cc,q] of [[-3.6,-6.5,1.25,'#5fa35a',1],[3.7,-7.5,1.35,'#78b661',2],[-1.6,-13,1.5,'#6cae5c',3],[2.0,-14,1.4,'#549a58',4],[-5.6,-11,1.5,'#78b661',5],[5.8,-12,1.6,'#5fa35a',6],[-4.8,-1.0,1.3,'#6cae5c',7],[5.0,-1.6,1.3,'#549a58',8]])tree(g,x,z,s,cc,q);
 for(let k=0;k<9;k++)leafBall(g,-8+k*2,.35,-17+.6*Math.sin(k*2),1.25,k%2?'#549a58':'#5fa35a',60+k);
 const bn=G([-2.35,0,-4.2],g);bn.rotation.y=.35;for(let k=0;k<3;k++){B(1.5,.05,.12,'#c98a52',[0,.46,-.13+k*.14],bn,{id:762});B(1.5,.11,.045,'#c98a52',[0,.62+k*.15,-.24-.03*k],bn,{id:762});}for(const q of [-1,1])B(.07,.48,.42,'#4d5561',[q*.6,.23,0],bn,{id:763});
 const lp=G([2.1,0,-5.2],g);C(.035,.05,2.9,'#3f4a55',[0,1.45,0],lp);S(.17,'#fff3cf',[0,3.02,0],lp);C(.05,.15,.10,'#3f4a55',[0,3.20,0],lp);
 leafBall(g,2.75,.42,-2.5,.72,'#5fa35a',91);leafBall(g,3.5,.36,-2.1,.62,'#6cae5c',92);
 const Y=await you(c.bin,g,{}),O1=await you(c.bin,g,{c:'#8a6cc4',c2:'#62499a',hair:'#d9b04a',id:30}),O2=await you(c.bin,g,{c:'#4fb0b0',c2:'#2f8584',hair:'#8a4a2a',id:60});[Y,O1,O2].forEach(y=>faceFix(y,egg));
 const DG=[{c:'#d99a4e',s:1.05,ear:'#a86a34'},{c:'#f4efe2',c2:'#ffffff',s:.72,up:1,sn:.7,ear:'#d9cdb4',col:'#2f7fd0'},{c:'#5a4238',c2:'#d99a5a',s:1.22,up:1,col:'#f2b632'},{c:'#a9744a',s:.78,lb:1.35,ear:'#74482a',col:'#6fb27a'},{c:'#8f97a3',c2:'#eef0f2',s:1.12,ear:'#666f7d',col:'#d8392f'},{c:'#f0d9a8',c2:'#fff7e6',s:.80,ear:'#d9a860',col:'#d0679a'}].map((o,k)=>dog(g,{...o,id:k}));
 const FI=G([0,0,0],g);FI.userData.rigid=1;for(let k=0;k<4;k++)T([[-.030,.034-k*.024,.012],[-.006,.036-k*.025,.046],[.030,.034-k*.024,.036],[.036,.032-k*.023,.008]],.0145,'#f0cfa6',FI,{n:12,id:774+k});T([[-.030,.050,.0],[-.004,.064,.030],[.026,.050,.044]],.0155,'#f0cfa6',FI,{n:12,id:779});
 const L0=leash(g),L1=leash(g,'#3a4fa0'),L2=leash(g,'#f2b632'),L3=leash(g,'#6b4630');const ball=S(.075,'#d6e04a',[0,-5,0],g,{id:772});ball.userData.rigid=1;
 const dust=[...Array(26)].map((_,k)=>{const m=S(1,'#f3e6c4',[0,-9,0],g,{sh:false,id:773,n:10});m.userData.rigid=1;return m;}),hr=n=>{const v=Math.sin(n*127.1+31.7)*43758.5453;return v-Math.floor(v);};
 lights(g,{hemi:1.15,sky:0xdff2ff,ground:0xb8cc98,l:[{dir:1,p:[3.4,9,5.5],to:[0,0,-1.5],i:2.5,c:0xfff0d2,sh:9}]});
 return {day:1,hor:.42,expo:.36,cam:[[0,.9,4.5],[0,.9,-2],50],him:null,at(f,t,o){setY(Y,o,t);
  const R=o.run;DG.forEach((d,k)=>{d.visible=!!R;if(!R)return;const q=R[k],z=q.z+q.v*t;d.position.set(q.x+q.dx*sm((z+1.5)/5),0,z);d.rotation.y=Math.atan2(q.dx*.45,1);d.visible=z<4.3;d.set({w:t*q.f+k*1.9,k:1,bark:Math.max(0,Math.sin(t*13+k*2.1))*(k%2?1:.8),hy:(k==1||k==3)?0:-.25*Math.sign(q.x),hx:-.05});});
  [[O1,2,L1],[O2,4,L2]].forEach(([y,k,L])=>{y.visible=!!R;if(!R){L(null);return;}const d=DG[k],z=d.position.z-1.55,x=d.position.x+(R[k].x>0?.16:-.16),w=t*15+k;y.position.set(x,0,z);y.rotation.y=0;y.rotation.x=.16;y.y0=0;y.pose({k:1.5,w,step:.10,rh:[.14,1.18,.52],re:[.25,1.10,.22],lh:[-.26,1.22,-.16+.2*Math.sin(w)],le:[-.31,1.12,-.20]});y.F.face('shock');y.F.hp.rotation.set(-.10,0,0);y.F.eyes(0,0);y.visible=z<3.4;const c2=d.collar();if(y.visible)L([x+.14,1.16-.02,z+.62],[c2.x,c2.y,c2.z],.02,{t});else L(null);});
  if(R&&DG[0].visible){const a=DG[0].collar();L3([a.x,a.y,a.z],[a.x-.1,.05,a.z-1.1],.16+.05*Math.sin(t*17),{t});}else L3(null);
  if(o.l){const [A,Bb,sag,v]=o.l;L0(A,Bb,sag,{v,t,r:o.lr});}else L0(null);
  FI.visible=!!o.fist;if(o.fist)FI.position.set(...o.fist);
  const b=o.ball;ball.position.set(...(b?[b[0],.075,b[1]]:[0,-5,0]));ball.rotation.x=b?b[1]/.075:0;
  dust.forEach((m,k)=>{if(!R){m.position.y=-9;return;}const d=DG[k%6],u=(t*2.6+hr(k))%1;if(!d.visible){m.position.y=-9;return;}m.position.set(d.position.x+(hr(k+3)-.5)*.35,.05+.22*u,d.position.z-.45-u*.9);m.scale.setScalar((.02+.036*hr(k+9))*(1-u*u)*(.4+u));});
 }};},
async front(g,c){
 P(40,34,'#ffffff',[0,0,8],g,{r:[-PI/2,0,0],sh:false,id:750,map:grass(40,34,(x,W,H)=>{x.fillStyle='#ddd0b8';x.fillRect(W*.474,0,W*.052,H);x.strokeStyle='#b9a988';x.lineWidth=8;for(let k=0;k<30;k++){x.beginPath();x.moveTo(W*.474,k*H/30);x.lineTo(W*.526,k*H/30);x.stroke();}})});
 const h=house(g,{lit:{}});for(const [x,z,s,cc,q] of [[-6.2,-2,1.6,'#5fa35a',1],[6.6,-3,1.7,'#78b661',2],[-5.5,-10,2.2,'#6cae5c',3],[5.5,-11,2.3,'#549a58',4]])tree(g,x,z,s,cc,q);for(const [x,q] of [[-3.0,1],[-2.1,2],[2.0,3],[2.9,4],[3.8,5]])leafBall(g,x,.30,2.75,.46,q%2?'#549a58':'#6cae5c',70+q);
 // the window on the right, rebuilt with a room behind the glass
 const X=2.35,Yy=1.95,W=G([X,Yy,0],g);W.userData.rigid=1;B(1.25,1.5,.02,'#46505e',[0,0,.072],W,{sh:false,id:780});B(1.25,.55,.02,'#5a4f55',[0,-.475,.080],W,{sh:false,id:781});const cu=[-1,1].map(q=>{const m=B(.24,1.5,.03,'#e9d3a0',[q*.53,0,.105],W,{sh:false,id:782});return m;});
 const D=dog(W,{c:'#f1e6cf',c2:'#fffaf0',ear:'#9a5f34',patch:'#b9763f',col:'#2f7fd0',s:1.38,id:9});D.position.set(0,-1.22,.10);D.scale.z*=.42;D.legs.forEach(q=>{q[0].visible=false;});for(const q of [-1,1]){const f=G([0,0,0],W);f.userData.paw=q;T([[q*.20,-.70,.24],[q*.22,-.50,.27],[q*.23,-.36,.29]],.055,'#f1e6cf',f,{n:8,id:783});S(1,'#fffaf0',[q*.23,-.34,.30],f,{id:784}).scale.set(.068,.060,.030);cu.push(f);}
 for(const q of [-1,1])B(.12,1.74,.10,'#f4ecd8',[q*.685,0,.30],W,{id:785});for(const q of [-1,1])B(1.49,.12,.10,'#f4ecd8',[0,q*.81,.30],W,{id:785});B(1.62,.09,.20,'#f4ecd8',[0,-.90,.32],W,{id:786});
 const gl=[[-.42,.30,.55],[-.30,.22,.36]].map(([x,y,l])=>{const m=B(.035,l,.004,'#dff0f4',[x,y,.36],W,{sh:false,id:787});m.rotation.z=-.62;return m;});
 const Y=await you(c.bin,g,{});faceFix(Y,egg);const L0=leash(g);
 lights(g,{hemi:1.35,sky:0xeaf2ff,ground:0xc8c0a0,l:[{dir:1,p:[-3.5,7,10],to:[1,0,2],i:2.3,c:0xffe6bd,sh:10}]});
 return {day:1,hor:.40,expo:.36,cam:[[.6,1.7,9.8],[1.2,1.9,0],52],him:null,at(f,t,o){setY(Y,o,t);const bt=t,j=Math.max(0,...[7.2,7.78,8.30,9.12,10.14,10.92].map(b=>t<b-.04?0:t<b+.05?(t-b+.04)/.09:Math.max(0,1-(t-b-.05)/.26)));D.set({bark:Math.pow(j,.7),hx:.05,hy:(o.dy||0),k:0});D.position.y=-1.22+.055*j;cu[2].position.y=.04*j+.05*Math.max(0,Math.sin(bt*9));cu[3].position.y=.04*j+.05*Math.max(0,-Math.sin(bt*9));
  if(o.l){const [A,Bb,sag,v]=o.l;L0(A,Bb,sag,{v,t,r:o.lr});}else L0(null);}};}};
