// New Year's Eve: a street full of people watching the fireworks, and one who watches you.
import {THREE,rng} from './world.js';import {G,M,B,C,S,T,house,leafBall,person,canvas,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {clothT} from './house_toon.js';
const hx=c=>{const k=new THREE.Color(c);return [k.r,k.g,k.b].map(v=>Math.pow(v,1/2.2));};
export function burst(par,p,r,col,n=70,seed=1){const q=rng(seed),g=G(p,par);g.userData.rigid=1;const e=new THREE.Color(col).toArray().map(v=>v*5+.25);for(let k=0;k<n;k++){const y=1-2*(k+.5)/n,a=k*2.39996,R=Math.sqrt(1-y*y),d=new THREE.Vector3(R*Math.cos(a),y,R*Math.sin(a)),L=r*(.82+.25*q());for(let i=0;i<3;i++){const f=1-.23*i,m=S(.34*(1-.27*i),col,[d.x*L*f,d.y*L*f-.03*r,d.z*L*f],g,{em:e,sh:false,n:8,id:900});m.scale.y*=1;}}return g;}
export async function stander(bin,g,p,o){const h=await person(bin,g,{p,ry:o.ry??PI,body:'/man_down.bin',faces:['calm'],cl:clothT(hx(o.top),hx(o.leg||'#34406b')),c:o.top,hair:o.hair});h.scale.setScalar(o.s||1);
 if(o.hat){const c=C(.004,.078,.20,o.hat,[0,.385,-.01],h.hp,{r:[-.10,0,.06]});S(.026,'#fff2c0',[0,.49,-.02],h.hp,{});}h.hp.rotation.x=-(o.up??.30);return h;}
export const SETS={
 async nye(g,c){const cache={},bin=u=>cache[u]??=c.bin(u);
  M(new THREE.PlaneGeometry(140,160),'#4b5670',[0,-.02,-40],g,{r:[-PI/2,0,0]});for(const q of [-1,1]){B(2.4,.16,90,'#a7a0a8',[q*5.6,.05,-30],g);}
  const W=['#e0b46e','#8fb9b0','#cf8a78','#9a94c4','#a5c4b4','#d9a9a0'],lit=[1.25,.86,.40];
  for(let k=0;k<4;k++)for(const q of [-1,1])house(g,{p:[q*7.4,0,-4.5-k*8.6-(q>0?2.2:0)],ry:-q*PI/2,wall:W[(k*2+(q>0))%6],roof:['#5f4a68','#4a5a78'][k%2],shut:'#4d5670',lit:{b:k%2?lit:0,c:lit,d:lit,e:q>0?lit:0},porch:1});
  // strings of bulbs across the street
  const bc=['#ffd873','#ff7a6a','#7ad0ff','#a6e07a'];for(let r=0;r<4;r++){const z=-2.5-r*6.5,P=[];for(let k=0;k<=14;k++){const u=k/14;P.push([(u-.5)*11,5.3-1.0*Math.sin(u*PI),z]);}T(P,.018,'#20202c',g,{n:40});P.forEach((p,k)=>{if(k%14)S(.10,bc[(k+r)%4],[p[0],p[1]-.12,p[2]],g,{em:new THREE.Color(bc[(k+r)%4]).toArray().map(v=>v*3+.2),sh:false,n:14});});}
  const T_=['#e4574c','#f0b23c','#3f9c92','#7c6ac0','#e88fa8','#4f86c6','#efe4cc','#6fa34f'],H_=['#4a3226','#1f1a22','#c98a3c','#8a4428'],HT_=['#ffd23f','#ff5d8f','#4cc3ff',null,'#8ee06a',null];
  const at=[[-1.15,1.5],[1.25,1.9],[-2.35,2.7],[2.55,3.0],[-.98,3.35],[1.08,3.75],[-1.75,.1],[1.9,.35],[-3.2,.9],[3.3,1.2],[-.95,-1.3],[1.05,-1.2],[-2.6,-1.5],[2.7,-1.4],[.62,-2.9],[-.7,-2.6],[-1.7,-3.1],[1.75,-3.0],[-3.5,-3],[3.6,-3.2],[.5,-4.6],[-.9,-5],[-2.6,-5.2],[2.6,-5]];
  let k=0;for(const [x,z] of at){await stander(bin,g,[x,0,z],{top:T_[(k*3)%8],hair:H_[(k*5+1)%4],hat:HT_[k%6],s:.93+.05*(k*7%4),ry:PI+.12*Math.sin(k*5),leg:['#34406b','#4a3a52','#5a4632'][k%3]});k++;}
  lights(g,{hemi:.20,sky:0xa890ff,ground:0x403050,l:[{spot:1,p:[1.2,7.5,5.5],to:[0,1.6,0],i:62,a:.62,pen:.7,sh:1,c:0xfff0dc,decay:1.3},{dir:1,p:[-8,16,-30],to:[0,0,0],i:1.0,c:0xff80b0}]});
  return {day:0,hk:2.6,stars:1,fog:90,gl:[.5,.62,.5,.8],expo:.75,cam:[[0,4.15,7.0],[0,3.02,0],55],him:{p:[0,0,.75],s:1.08,hx:.0,ry:0}};}
};
