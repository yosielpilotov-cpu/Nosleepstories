// "The Last Chair": a ski lift at night. Up goes to -z. Rope 1 (x=-1.05) carries you up; rope 2 (x=1.45) brings the others down.
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,person,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {flat} from './house_ink.js';import {clothT} from './house_toon.js';
const hx=c=>{const k=new THREE.Color(c);return [k.r,k.g,k.b].map(v=>Math.pow(v,1/2.2));};
export const SL=.30,GY=-6.2,ROPE=2.95;const gy=z=>GY-z*SL;
const icy=(top,leg)=>{const m=clothT(hx(top),hx(leg));m.fragmentShader=m.fragmentShader.replace('vec3(.98,.82,.64)','vec3(.62,.76,.90)');return m;};
export async function sitter(bin,par,o){const h=await person(bin,par,{p:o.p||[0,0,0],ry:o.ry||0,lo:1,body:'/sit_lo.bin',faces:['calm','shock'],cl:o.ice?icy(o.top,o.leg||'#34406b'):clothT(hx(o.top),hx(o.leg||'#34406b')),c:o.top,hair:o.hair});
 if(o.ice){for(const k in h.heads)[0,3,6,7].forEach(i=>h.heads[k].children[i].userData.f=flat('#a4c2de'));const W='#eef5ff',id=930;S(1,W,[0,.292,-.03],h.hp,{id}).scale.set(.098,.040,.110);for(const q of [-1,1])S(1,W,[q*.20,1.385,.0],h,{id}).scale.set(.105,.040,.095);S(1,W,[0,.93,.36],h,{id}).scale.set(.20,.045,.13);}
 return h;}
export function chair(par,p,dir){const g=G(p,par);g.userData.rigid=1;g.rotation.y=dir>0?0:PI;const m='#5d6b86',w='#c98a4a';
 for(let k=0;k<3;k++)RB(1.30,.05,.12,.02,w,[0,.735,-.06+k*.15],g);for(let k=0;k<3;k++)RB(1.30,.12,.045,.02,w,[0,.92+k*.17,-.20-.02*k],g);
 for(const q of [-1,1])T([[q*.66,.72,.32],[q*.67,.72,-.12],[q*.66,.84,-.22],[q*.64,1.42,-.27]],.024,m,g,{n:20});T([[-.64,1.42,-.27],[0,1.46,-.28],[.64,1.42,-.27]],.024,m,g);
 T([[0,1.45,-.28],[0,2.0,-.36],[0,2.55,-.24],[0,ROPE-.02,0]],.030,m,g,{n:24});B(.10,.12,.34,'#39435a',[0,ROPE,0],g);
 T([[-.64,1.12,-.24],[-.66,1.12,.30],[-.60,1.10,.46],[.60,1.10,.46],[.66,1.12,.30],[.64,1.12,-.24]],.022,m,g,{n:50});return g;}
function pine(par,x,z,h,seed){const g=G([x,gy(z)-.1,z],par);g.userData.rigid=1;g.rotation.y=seed;C(h*.022,h*.030,h*.2,'#5b4038',[0,h*.1,0],g,{n:8});for(let k=0;k<4;k++){const u=k/4,r=h*(.21-.145*u),H=h*.34;C(.0,r,H,'#2f5a5c',[0,h*(.27+.205*k),0],g,{n:11,id:700+k});C(.0,r*.60,H*.62,'#e6eefc',[0,h*(.27+.205*k)+H*.215,.0],g,{n:11,id:710+k});}return g;}

const lampM=(p,par,on)=>S(.17,on?'#ffe2a0':'#39435a',p,par,{...(on?{em:[3.2,2.4,1.1]}:{}),sh:false,n:16});
export const SETS={
 async lift(g,c){const cache={},bin=u=>cache[u]??=c.bin(u),r=rng(12),a=Math.atan(SL);
  M(new THREE.PlaneGeometry(160,260),'#7585c4',[0,GY,0],g,{r:[-PI/2+a,0,0]});
  for(const x of [-1.05,1.45])T([[x,ROPE-60*SL,60],[x,ROPE,0],[x,ROPE+75*SL,-75]],.028,'#262b3c',g,{n:4,m:8});
  let n=0;for(let k=0;k<260&&n<92;k++){const q=k%2?1:-1,z=26-r()*88,x=(q>0?1.45:-1.05)+q*(3.0+r()*r()*17);if(Math.abs(z+23)<3.5&&q<0&&x>-7.2)continue;pine(g,x,z,5.5+r()*4,r()*6);n++;}
  const LP=[];for(const z of [-19,-29,-39,-49]){const y=ROPE-z*SL,t=G([.2,0,z],g);t.userData.rigid=1;C(.15,.20,y-gy(z)+.3,'#6f7b96',[0,(y+gy(z))/2,0],t,{n:16,rs:false});B(3.7,.22,.24,'#6f7b96',[0,y+.30,0],t);for(const q of [-1.25,1.25])for(const k of [-1,1])C(.15,.15,.07,'#39435a',[q,y+.10,k*.26],t,{r:[0,0,PI/2],n:16});C(.05,.05,.8,'#6f7b96',[0,y+.75,0],t,{n:10});LP.push({on:lampM([0,y+1.22,.05],t,1),off:lampM([0,y+1.22,.05],t,0),z,y});}
  const up=[],dn=[];for(let k=0;k<6;k++)up.push(chair(g,[-1.05,0,0],-1));for(let k=0;k<6;k++)dn.push(chair(g,[1.45,0,0],1));
  const O={top:'#cc4533',hair:'#4a3226'},YOU=await sitter(bin,up[0],{...O,p:[.05,0,0]}),IT=await sitter(bin,dn[0],{...O,p:[.05,0,0],ice:1});RB(1.2,.05,.10,.02,'#eef5ff',[0,1.33,-.25],dn[0]);
  const L=lights(g,{hemi:.36,sky:0x9ab4ff,ground:0x5a6aa0,l:[{dir:1,p:[5,16,14],to:[0,0,0],i:1.25,c:0xc4d4ff,sh:13},...LP.map(l=>({p:[.2,l.y+1.0,l.z+.6],i:9,d:22,c:0xffcf85,decay:1.1}))]}),MN=L.L[0];
  return {day:0,hk:2.4,stars:1,fog:62,gl:[.5,.55,.6,.8],expo:.75,cam:[[.16,2.75,5.5],[.13,2.12,-3],55],him:{p:[-6.2,gy(-23)-.05,-23],s:1.7,ry:.2,hx:.05},
   at(f,t,o){const u=o.u??0,d=o.d??-3,sw=(z)=>.018*Math.sin(t*1.9+z*.4);up.forEach((h,k)=>{const z=u-7.5*(k==5?-1:k);h.position.set(-1.05,-z*SL,z);h.rotation.x=sw(k*3);});dn.forEach((h,k)=>{const z=d-7.5*(k==5?-1:k);h.position.set(1.45,-z*SL,z);h.rotation.x=sw(k*5+1);});
    YOU.face(o.yf||'calm');IT.face(o.df||'calm');YOU.hp.rotation.set(o.yh?.[1]||0,o.yh?.[0]||0,0,'YXZ');IT.hp.rotation.set(o.dh?.[1]||0,o.dh?.[0]||0,0,'YXZ');
    const n=o.lamps??4;LP.forEach((l,k)=>{const on=k<n;l.on.visible=on;l.off.visible=!on;L.L[k+1].intensity=on?15:0;});MN.intensity=n?1.1:.88;
    MN.position.set(5,16-u*SL,(o.mz||1)*14+u);MN.target.position.set(0,-u*SL,u);MN.target.updateMatrixWorld();}};},
 async top(g,c){const cache={},bin=u=>cache[u]??=c.bin(u),r=rng(5);M(new THREE.PlaneGeometry(90,90),'#8595d0',[0,0,-10],g,{r:[-PI/2,0,0]});
  const m='#5d6b86',w=G([.2,ROPE+.03,0],g);w.userData.rigid=1;const W=[];for(let k=0;k<=48;k++){const a=k/48*PI*2;W.push([1.25*Math.cos(a),0,1.25*Math.sin(a)]);}T(W.slice(0,48),.075,m,w,{n:96,loop:1});for(let k=0;k<3;k++){const a=k*PI/3;B(2.4,.06,.08,m,[0,0,0],w,{r:[0,a,0]});}C(.20,.20,.34,'#39435a',[0,.02,0],w,{n:18});
  C(.17,.24,ROPE+.9,m,[.2,(ROPE+.9)/2,0],g,{n:18,rs:false});B(.5,.30,2.6,m,[.2,ROPE+.75,1.1],g);for(const x of [-1.05,1.45])T([[x,ROPE,0],[x,ROPE-1.2,20]],.028,'#262b3c',g,{n:4,m:8});
  // the hut: nobody home
  const H=G([-3.0,0,-5.2],g);B(3.0,2.5,2.4,'#7a5640',[0,1.25,0],H,{pat:'clap'});B(1.15,.85,.08,'#e8d9b8',[-.15,1.5,1.21],H);B(.98,.68,.08,'#15132a',[-.15,1.5,1.235],H);B(.05,.68,.10,'#e8d9b8',[-.15,1.5,1.24],H);const R1=B(3.7,.16,1.9,'#e6eefc',[0,2.85,.72],H,{r:[.38,0,0]});B(3.7,.16,1.9,'#e6eefc',[0,2.85,-.72],H,{r:[-.38,0,0]});
  const sg=G([2.7,0,-2.6],g);sg.rotation.y=-.18;C(.05,.05,1.7,'#5b4038',[0,.85,0],sg,{n:10});B(1.25,.55,.07,'#f2e6c8',[0,1.62,.04],sg);sg.userData.rigid=1;const Z=(pts)=>T(pts.map(([a,b])=>[a,1.62+b,.09]),.014,'#a3262c',sg,{n:20,m:6,sh:false});const F=[[[.05,.10],[-.02,.13],[-.06,.0],[-.02,-.12],[.05,-.09]],[[-.05,.13],[-.05,-.12],[.05,-.12]],[[0,.13],[-.055,0],[0,-.12],[.055,0],[0,.13]],[[.05,.10],[-.03,.12],[-.03,.02],[.04,-.02],[.03,-.11],[-.05,-.10]],[[.05,.13],[-.05,.13],[-.05,0],[.03,0],[-.05,0],[-.05,-.12],[.05,-.12]],[[-.05,.13],[-.05,-.12],[.04,-.06],[.04,.06],[-.05,.13]]];F.forEach((q,k)=>Z(q.map(([a,b])=>[a*1.15+(k-2.5)*.18,b*1.1])));
  for(let k=0;k<26;k++){const q=k%2?1:-1,x=q*(3.6+r()*12),z=-7-r()*16;const h=5.5+r()*4,p=G([x,-.1,z],g);p.userData.rigid=1;C(h*.022,h*.030,h*.2,'#5b4038',[0,h*.1,0],p,{n:8});for(let i=0;i<4;i++){const R=h*(.21-.145*i/4),Q=h*.34;C(0,R,Q,'#2f5a5c',[0,h*(.27+.205*i),0],p,{n:11,id:700+i});C(0,R*.6,Q*.62,'#e6eefc',[0,h*(.27+.205*i)+Q*.215,0],p,{n:11,id:710+i});}}
  const ch=chair(g,[0,0,0],1),O={top:'#cc4533',hair:'#4a3226',p:[.05,0,0]},A=await sitter(bin,ch,O),I=await sitter(bin,ch,{...O,ice:1});
  lights(g,{hemi:.34,sky:0x9ab4ff,ground:0x5a6aa0,l:[{dir:1,p:[6,14,12],to:[0,0,-1],i:1.15,c:0xc4d4ff,sh:11}]});
  return {day:0,hk:2.4,stars:1,fog:40,gl:[.5,.55,.6,.8],expo:.75,cam:[[.55,2.1,6.6],[.2,1.85,-1],52],him:{p:[-.95,-.05,-6.6],s:1.12,ry:.1,hx:.05},
   at(f,t,o){const q=o.q??0;if(q<0){ch.position.set(-1.05,q*.06,-q);ch.rotation.set(.018*Math.sin(t*1.9),PI,0);}else{ch.position.set(.2-1.25*Math.cos(q),0,-1.25*Math.sin(q));ch.rotation.set(0,Math.atan2(Math.sin(q),-Math.cos(q)),.07*Math.sin(q));}const ice=q>1.55;A.visible=!ice;I.visible=ice;A.face(q>-.6?'shock':'calm');A.hp.rotation.x=.02;I.hp.rotation.x=.05;}};}};
