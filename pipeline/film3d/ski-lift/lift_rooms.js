// "The Last Chair": a ski lift at night. Up goes to -z. Rope 1 (x=-1.05) carries you up; rope 2 (x=1.45) brings the others down.
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,person,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {flat} from './house_ink.js';import {clothT} from './house_toon.js';
const hx=c=>{const k=new THREE.Color(c);return [k.r,k.g,k.b].map(v=>Math.pow(v,1/2.2));};
export const SL=.30,GY=-6.2,ROPE=2.95;const gy=z=>GY-z*SL;
const icy=(top,leg)=>{const m=clothT(hx(top),hx(leg));m.fragmentShader=m.fragmentShader.replace('vec3(.98,.82,.64)','vec3(.62,.76,.90)');return m;};
export async function sitter(bin,par,o){const h=await person(bin,par,{p:o.p||[0,0,0],ry:o.ry||0,lo:1,body:'/sit_lo.bin',faces:[o.face||'calm'],cl:o.ice?icy(o.top,o.leg||'#34406b'):clothT(hx(o.top),hx(o.leg||'#34406b')),c:o.top,hair:o.hair});
 if(o.ice){for(const k in h.heads)[0,3,6,7].forEach(i=>h.heads[k].children[i].userData.f=flat('#a4c2de'));const W='#eef5ff',id=930;S(1,W,[0,.292,-.03],h.hp,{id}).scale.set(.098,.040,.110);for(const q of [-1,1])S(1,W,[q*.20,1.385,.0],h,{id}).scale.set(.105,.040,.095);S(1,W,[0,.93,.36],h,{id}).scale.set(.20,.045,.13);}
 return h;}
export function chair(par,p,dir){const g=G(p,par);g.userData.rigid=1;g.rotation.y=dir>0?0:PI;const m='#5d6b86',w='#c98a4a';
 for(let k=0;k<3;k++)RB(1.30,.05,.12,.02,w,[0,.735,-.06+k*.15],g);for(let k=0;k<3;k++)RB(1.30,.12,.045,.02,w,[0,.92+k*.17,-.20-.02*k],g);
 for(const q of [-1,1])T([[q*.66,.72,.32],[q*.67,.72,-.12],[q*.66,.84,-.22],[q*.64,1.42,-.27]],.024,m,g,{n:20});T([[-.64,1.42,-.27],[0,1.46,-.28],[.64,1.42,-.27]],.024,m,g);
 T([[0,1.45,-.28],[0,2.0,-.36],[0,2.55,-.24],[0,ROPE-.02,0]],.030,m,g,{n:24});B(.10,.12,.34,'#39435a',[0,ROPE,0],g);
 T([[-.64,1.12,-.24],[-.66,1.12,.30],[-.60,1.10,.46],[.60,1.10,.46],[.66,1.12,.30],[.64,1.12,-.24]],.022,m,g,{n:50});return g;}
function pine(par,x,z,h,seed){const g=G([x,gy(z)-.1,z],par);g.userData.rigid=1;g.rotation.y=seed;C(h*.022,h*.030,h*.2,'#5b4038',[0,h*.1,0],g,{n:8});for(let k=0;k<4;k++){const u=k/4,r=h*(.21-.145*u),H=h*.34;C(.0,r,H,'#2f5a5c',[0,h*(.27+.205*k),0],g,{n:11,id:700+k});C(.0,r*.60,H*.62,'#e6eefc',[0,h*(.27+.205*k)+H*.215,.0],g,{n:11,id:710+k});}return g;}
export const SETS={
 async lift(g,c){const cache={},bin=u=>cache[u]??=c.bin(u),r=rng(12),a=Math.atan(SL);
  M(new THREE.PlaneGeometry(160,200),'#93a3d6',[0,GY+.0,0],g,{r:[-PI/2+a,0,0]});
  for(const x of [-1.05,1.45])T([[x,ROPE-30*SL,30],[x,ROPE,0],[x,ROPE+60*SL,-60]],.028,'#262b3c',g,{n:4,m:8});
  let n=0;for(let k=0;k<120&&n<46;k++){const q=k%2?1:-1,z=4-r()*52,x=(q>0?1.45:-1.05)+q*(2.7+r()*r()*17+Math.max(0,z+6)*.4);if(q<0&&z<-14&&z>-21&&x>-5.6)continue;if(q<0&&z>-8&&x>-6)continue;pine(g,x,z,5.5+r()*4,r()*6);n++;}
  for(const z of [-31]){const y=ROPE-z*SL,t=G([.2,0,z],g);C(.17,.24,y-gy(z)+.3,'#6f7b96',[0,(y+gy(z))/2,0],t,{n:16,rs:false});B(3.9,.24,.26,'#6f7b96',[0,y+.30,0],t);for(const q of [-1.25,1.25])for(const k of [-1,1])C(.15,.15,.07,'#39435a',[q,y+.10,k*.26],t,{r:[0,0,PI/2],n:16});B(.5,.16,.22,'#39435a',[0,y+.62,.05],t);}
  const up=[],dn=[];for(const z of [0,-7.5,-15,-22.5,-30])up.push(chair(g,[-1.05,-z*SL,z],-1));
  const YOU=await sitter(bin,up[0],{p:[.05,0,.0],top:'#cc4533',hair:'#4a3226',face:'shock'});
  const D=[[['#cc4533','#4a3226','#34406b',.26]],[['#f0b23c','#1f1a22','#4a3a52',-.30],['#3f9c92','#8a4428','#34406b',.31]],[['#7c6ac0','#c98a3c','#34406b',0]],[['#4f86c6','#4a3226','#5a4632',-.3],['#e88fa8','#1f1a22','#34406b',.3]],[['#6fa34f','#4a3226','#34406b',.1]],[['#efe4cc','#8a4428','#4a3a52',0]]];
  for(let k=0;k<D.length;k++){const z=-2.1-k*5.2,h=chair(g,[1.45,-z*SL,z],1);RB(1.2,.05,.10,.02,'#eef5ff',[0,1.33,-.25],h);for(const [t,hr,l,x] of D[k])await sitter(bin,h,{p:[x,0,0],top:t,hair:hr,leg:l,ice:1});dn.push(h);}
  const L=lights(g,{hemi:.34,sky:0x9ab4ff,ground:0x5a6aa0,l:[{dir:1,p:[9,16,12],to:[0,0,-6],i:1.25,c:0xc4d4ff,sh:14},{spot:1,p:[.2,10.5,-15],to:[.6,2,-3],i:34,d:40,a:.75,pen:.8,c:0xffd9a0,decay:1.1}]});
  return {day:0,hk:2.4,stars:1,fog:60,gl:[.5,.55,.6,.8],expo:.75,cam:[[.16,2.75,5.5],[.13,2.12,-3],55],him:{p:[-6.75,gy(-22)-.05,-22],s:1.75,ry:.2,hx:.05},
   at(f,t,o){YOU.hp.rotation.y=o.hy??-1.15;YOU.hp.rotation.x=o.hx??.02;for(const u of up)u.rotation.x=(o.sw||0)*Math.sin(t*1.9+u.position.z);}};}};
