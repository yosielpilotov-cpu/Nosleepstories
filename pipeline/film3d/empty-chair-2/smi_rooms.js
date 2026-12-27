// "The Empty Chair": a ski lift at night. Up goes to -z. Rope 1 (x=-1.05) carries you up; rope 2 (x=1.45) brings the others down.
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,person,PI} from './house_sets.js';import {lights} from './house_rooms.js';import {flat} from './house_ink.js';import {clothT} from './house_toon.js';
const hx=c=>{const k=new THREE.Color(c);return [k.r,k.g,k.b].map(v=>Math.pow(v,1/2.2));};
export const SL=.30,GY=-6.2,ROPE=2.95;const gy=z=>GY-z*SL;
const icy=(top,leg)=>{const m=clothT(hx(top),hx(leg));m.fragmentShader=m.fragmentShader.replace('vec3(.98,.82,.64)','vec3(.62,.76,.90)');return m;};
// your smile after you gave it one: wider than a face, with teeth, under eyes that want to stop
function grin(p){const V0=p.sv??+(new URLSearchParams(globalThis.location?.search||'').get('sm')||3);const h=p.heads.grin;h.children[8].visible=false;h.children[8].userData={};const g=G(null,h);p.gr=g;
 const EP=(a,y,l)=>{const n=Math.max(-1,Math.min(1,(y-.02)/.152)),r=Math.sqrt(1-n*n)*(n<0?1-.17*n*n:1);return [(.099*r+l)*Math.sin(a),y,(.118*r+l)*Math.cos(a)-.012];};
 // three smiles: 1 a clean open smile, too wide; 2 lips shut, stretched to the ears; 3 clenched teeth in two rows
 const A=[.80,.98,1.16][V0-1],up=a=>[-.050,-.066,-.038][V0-1]+[.034,.052,.050][V0-1]*(a/A)**2,lo=a=>up(a)-[.044,0,.062][V0-1]*Math.pow(Math.max(0,1-(a/A)**2),V0==3?.36:.62);
 const patch=(f0,f1,c,l,id,k0=-A,k1=A)=>{const n=40,m=8,P=[],I=[];for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const a=k0+(k1-k0)*i/n,q=j/m;P.push(...EP(a,f0(a)+(f1(a)-f0(a))*q,l));}for(let i=0;i<n;i++)for(let j=0;j<m;j++){const k=i*(m+1)+j;I.push(k,k+1,k+m+1,k+1,k+m+2,k+m+1);}const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(P,3));q.setIndex(I);q.computeVertexNormals();const nn=q.attributes.normal;if(nn.getZ((n/2)*(m+1)+4)<0){q.setIndex(I.reduce((o,_,k)=>k%3?o:(o.push(I[k],I[k+2],I[k+1]),o),[]));q.computeVertexNormals();}return M(q,c,null,g,{id,sh:false});};
 const line=(f,r,c,id,k0=-A,k1=A,l=.0015)=>T([...Array(17)].map((_,k)=>{const a=k0+(k1-k0)*k/16;return EP(a,f(a),l);}),r,c,g,{n:44,id});
 if(V0!=2){patch(up,lo,'#fffaf0',.0022,964);line(up,.0021,'#1a0710',963);line(lo,.0021,'#1a0710',963);
  if(V0==3){line(a=>(up(a)+lo(a))/2,.0011,'#5a3a40',966,-A*.97,A*.97,.0030);for(let k=-7;k<=7;k++){const a=k*A/8.2;T([0,.5,1].map(q=>EP(a,up(a)+(lo(a)-up(a))*q,.0030)),.0008,'#5a3a40',g,{n:6,id:966});}}
  else for(let k=-4;k<=4;k++){const a=k*A/5.6;T([.06,.45,.80].map(q=>EP(a,up(a)+(lo(a)-up(a))*q,.0026)),.0006,'#c9b9b0',g,{n:6,id:966});}}
 else line(up,.0027,'#1a0710',963);
 for(const q of [-1,1]){const c=[up(A),up(A)];T([[-.10,.016],[.02,.004],[.05,-.012]].map(([d,y])=>EP(q*(A+d*.6+.03),c[0]+y,.001)),.0016,'#1a0710',g,{n:12,id:967});   // the crease of the cheek
  for(const [y,r] of [[-.004,.0042],[-.022,.0056]]){const t=S(1,'#bfe4ff',EP(q*.42,y+.012,.003),g,{id:965,sh:false});t.scale.set(r*.8,r*1.5,r*.5);}}}
// you, turning into it. m 0..1: the skin goes first, then the eyes, then the neck leaves the hood
const lc=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join(''),sst=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v);};
function mutant(p){const h=p.heads.grin,sk=[0,3,6,7].map(i=>h.children[i]),brow=[2,5].map(i=>h.children[i]),hair=h.children[9],eyes=h.dots.map(d=>[d[0],d[0].scale.clone()]),tears=p.gr.children.filter(c=>c.userData.id==965);
 const gl=h.dots.map(()=>S(1,'#ffffff',[0,0,0],h,{em:[4,4,4],sh:false,id:952})),hr=G(null,h),r=rng(5);for(let k=0;k<17;k++){const a=PI*(.02+.96*k/16),x=Math.cos(a),z=-Math.sin(a);T([[0,.176,-.02],[x*.075,.145,z*.09-.01],[x*.112,.02,z*.125-.012],[x*(.125+.02*r()),-.20,z*.12-.02],[x*(.12+.03*r()),-.34-.12*r(),z*.11-.03]],.018,'#10121f',hr,{n:22,id:955});}
 let nk=null;return (m,t)=>{const a=sst(m/.45),e=sst((m-.12)/.45),c=sst((m-.42)/.58),q=Math.round(a*24)/24,j=c*(1-c)*4;sk.forEach(o=>o.userData.f=flat(lc('#f0cfa6','#c3cfe2',q)));hair.userData.f=flat(lc('#4a3226','#10121f',q));
  eyes.forEach(([o,s],k)=>{o.scale.set(s.x*(1+1.9*e),s.y*(1+1.7*e),s.z*(1+.7*e));gl[k].visible=e>.35;gl[k].position.set(o.position.x*.96,o.position.y+.006,o.position.z+.0115);gl[k].scale.setScalar(.0052*sst((e-.35)/.4)+1e-4);});
  brow.forEach(o=>o.visible=e<.5);tears.forEach(o=>o.visible=e<.35);hr.visible=c>.02;hr.scale.set(1,Math.max(.05,c),1);
  h.scale.set(.78*(1-.04*c),.78*(1+.42*c*c*c),.78);p.hp.position.set(.012*j*Math.sin(t*41),1.44+.21*c*c*c,-.01+.27*Math.sqrt(c)*(.35+.65*c));
  if(nk){p.remove(nk);nk.geometry.dispose();nk=null;}if(c>.02){const y=p.hp.position.y,z=p.hp.position.z;nk=T([[0,1.38,.0],[0,1.455,.035+.03*c],[0,1.47+.07*c,.02+.17*c],[0,y+.05,z+.012]],.037,'#c3cfe2',p,{n:26,id:956});}};}
export async function sitter(bin,par,o){const h=await person(bin,par,{p:o.p||[0,0,0],ry:o.ry||0,lo:1,body:'/sit_lo.bin',faces:['calm','shock','grin'],cl:o.ice?icy(o.top,o.leg||'#34406b'):clothT(hx(o.top),hx(o.leg||'#34406b')),c:o.top,hair:o.hair});
 grin(h);
 if(o.ice){for(const k in h.heads)[0,3,6,7].forEach(i=>h.heads[k].children[i].userData.f=flat('#a4c2de'));const W='#eef5ff',id=930;S(1,W,[0,.292,-.03],h.hp,{id}).scale.set(.098,.040,.110);for(const q of [-1,1])S(1,W,[q*.20,1.385,.0],h,{id}).scale.set(.105,.040,.095);S(1,W,[0,.93,.36],h,{id}).scale.set(.20,.045,.13);}
 return h;}
export function chair(par,p,dir){const g=G(p,par);g.userData.rigid=1;g.rotation.y=dir>0?0:PI;const m='#5d6b86',w='#c98a4a';
 for(let k=0;k<3;k++)RB(1.30,.05,.12,.02,w,[0,.735,-.06+k*.15],g);for(let k=0;k<3;k++)RB(1.30,.12,.045,.02,w,[0,.92+k*.17,-.20-.02*k],g);
 for(const q of [-1,1])T([[q*.66,.72,.32],[q*.67,.72,-.12],[q*.66,.84,-.22],[q*.64,1.42,-.27]],.024,m,g,{n:20});T([[-.64,1.42,-.27],[0,1.46,-.28],[.64,1.42,-.27]],.024,m,g);
 T([[0,1.45,-.28],[0,2.0,-.36],[0,2.55,-.24],[0,ROPE-.02,0]],.030,m,g,{n:24});B(.10,.12,.34,'#39435a',[0,ROPE,0],g);
 T([[-.64,1.12,-.24],[-.66,1.12,.30],[-.60,1.10,.46],[.60,1.10,.46],[.66,1.12,.30],[.64,1.12,-.24]],.022,m,g,{n:50});return g;}
function pine(par,x,z,h,seed){const g=G([x,gy(z)-.1,z],par);g.userData.rigid=1;g.rotation.y=seed;C(h*.022,h*.030,h*.2,'#5b4038',[0,h*.1,0],g,{n:8});for(let k=0;k<4;k++){const u=k/4,r=h*(.21-.145*u),H=h*.34;C(.0,r,H,'#2f5a5c',[0,h*(.27+.205*k),0],g,{n:11,id:700+k});C(.0,r*.60,H*.62,'#e6eefc',[0,h*(.27+.205*k)+H*.215,.0],g,{n:11,id:710+k});}return g;}

const lampM=(p,par,on)=>S(.17,on?'#ffe2a0':'#39435a',p,par,{...(on?{em:[3.2,2.4,1.1]}:{}),sh:false,n:16});
// the one who takes the photos. Seated on your chair, taller than you; its arms are as long as it needs. Chair space: +z is uphill, your place is x=.30, its place x=-.32
export function thing(par){const g=G([-.32,0,0],par);g.userData.rigid=1;const K='#1b1f33',PL='#c3cfe2',HR='#10121f',b=G([0,.80,0],g);g.b=b;
 const tr=C(.135,.235,1.02,K,[0,.42,0],b,{n:30});S(1,K,[0,.90,0],b,{id:tr.userData.id}).scale.set(.215,.115,.135);T([[0,.92,0],[0,1.08,.005],[0,1.24,0]],.047,PL,b,{n:10});
 for(const q of [-1,1])T([[q*.10,-.02,.0],[q*.12,.02,.42],[q*.12,-.25,.52],[q*.11,-1.10,.50]],.062,K,g.b,{n:30});
 const h=G([0,1.36,.01],b);h.rotation.order='YXZ';g.h=h;S(1,PL,[0,0,0],h).scale.set(.118,.215,.125);
 for(const q of [-1,1]){const e=S(1,'#07080f',[q*.050,.045,.097],h,{id:951});e.scale.set(.033,.044,.030);S(.0085,'#ffffff',[q*.050,.047,.128],h,{em:[4,4,4],sh:false,id:952});}
 const sm=[[-.092,-.035,.074],[-.055,-.098,.103],[0,-.118,.113],[.055,-.098,.103],[.092,-.035,.074]];const cv=new THREE.CatmullRomCurve3(sm.map(p=>new THREE.Vector3(...p)));T(sm,.0215,'#0b0710',h,{n:40,id:953});
 for(let k=0;k<13;k++){const p=cv.getPoint(.07+.86*k/12);const t=RB(.0118,.026,.008,.003,'#f4f1e2',[p.x*1.05,p.y,p.z*1.0+.0185],h,{id:954,sh:false});t.rotation.y=p.x*6;}
 const r=rng(3);for(let k=0;k<17;k++){const a=PI*(.02+.96*k/16),x=Math.cos(a),z=-Math.sin(a);T([[0,.205,-.02],[x*.085,.165,z*.10-.01],[x*.135,.02,z*.135-.01],[x*(.15+.02*r()),-.25,z*.13-.02],[x*(.14+.03*r()),-.42-.16*r(),z*.12-.03]],.022,HR,h,{n:22,id:955});}
 const hand=(p,dir,par,n=5)=>{const f=new THREE.Vector3(...dir).normalize(),s=new THREE.Vector3(0,1,0).cross(f).normalize(),u=f.clone().cross(s);S(.040,PL,p,par,{id:956});for(let k=0;k<n;k++){const o=(k-(n-1)/2)*.020,at=(a,b,c)=>[p[0]+f.x*a+s.x*b+u.x*c,p[1]+f.y*a+s.y*b+u.y*c,p[2]+f.z*a+s.z*b+u.z*c];T([at(0,o,0),at(.10,o*1.9,.035),at(.19,o*2.3,.018),at(.27,o*2.4,-.04)],.0095,PL,par,{n:14,m:8,id:956});}};
 const arm=(pts,dir)=>{const a=G(null,b);T(dir?pts.slice(0,3):pts,.050,K,a,{n:30});if(dir){T(pts.slice(1),.030,PL,a,{n:40});hand(pts.at(-1),dir,a);}a.visible=false;return a;};
 const lap=q=>arm([[q*.20,.88,0],[q*.27,.45,.02],[q*.20,.10,.20],[q*.13,.02,.44]]);
 g.arms={lapL:lap(-1),lapR:lap(1),back:arm([[-.20,.88,0],[-.36,.62,-.30],[-.42,.70,-.85],[-.36,.92,-1.48]],[.35,.2,-1]),front:arm([[-.20,.88,0],[-.40,.52,.35],[-.25,.40,.95],[.30,.56,1.02]],[.9,.25,-.12])};
 const ph=G([.47,.62,1.0],g.arms.front);RB(.10,.20,.014,.008,'#0b0c14',[0,0,0],ph);RB(.088,.182,.006,.003,'#cfe6ff',[0,0,-.009],ph,{em:[1.6,1.9,2.4],sh:false});ph.rotation.set(0,.25,0);return g;}
export const SETS={
 async lift(g,c){const cache={},bin=u=>cache[u]??=c.bin(u),r=rng(12),a=Math.atan(SL);
  M(new THREE.PlaneGeometry(160,260),'#7585c4',[0,GY,0],g,{r:[-PI/2+a,0,0]});
  for(const x of [-1.05,1.45])T([[x,ROPE-60*SL,60],[x,ROPE,0],[x,ROPE+75*SL,-75]],.028,'#262b3c',g,{n:4,m:8});
  let n=0;for(let k=0;k<260&&n<92;k++){const q=k%2?1:-1,z=26-r()*88,x=(q>0?1.45:-1.05)+q*(3.0+r()*r()*17);if(Math.abs(z+23)<3.5&&q<0&&x>-7.2)continue;pine(g,x,z,5.5+r()*4,r()*6);n++;}
  const LP=[];for(const z of [-19,-29,-39,-49]){const y=ROPE-z*SL,t=G([.2,0,z],g);t.userData.rigid=1;C(.15,.20,y-gy(z)+.3,'#6f7b96',[0,(y+gy(z))/2,0],t,{n:16,rs:false});B(3.7,.22,.24,'#6f7b96',[0,y+.30,0],t);for(const q of [-1.25,1.25])for(const k of [-1,1])C(.15,.15,.07,'#39435a',[q,y+.10,k*.26],t,{r:[0,0,PI/2],n:16});C(.05,.05,.8,'#6f7b96',[0,y+.75,0],t,{n:10});LP.push({on:lampM([0,y+1.22,.05],t,1),off:lampM([0,y+1.22,.05],t,0),z,y});}
  const up=[],dn=[];for(let k=0;k<6;k++)up.push(chair(g,[-1.05,0,0],-1));for(let k=0;k<6;k++)dn.push(chair(g,[1.45,0,0],1));
  const O={top:'#cc4533',hair:'#4a3226'},YOU=await sitter(bin,up[0],{...O,p:[.05,0,0]}),IT=await sitter(bin,dn[0],{...O,p:[.05,0,0],ice:1});IT.visible=false;const MU=mutant(YOU);YOU.position.x=.30;const X=thing(up[0]),R2=await sitter(bin,up[1],{top:'#e8b52c',hair:'#2b2230',leg:'#3b3a4a',p:[.0,0,0]});{const f=G([.0,1.02,.40],up[1]);R2.ph=f;f.rotation.x=-.7;RB(.085,.165,.014,.006,'#0b0c14',[0,0,0],f);RB(.074,.148,.006,.003,'#cfe6ff',[0,.0,-.009],f,{em:[1.8,2.1,2.6],sh:false});for(const q of [-1,1])S(.050,'#f0f2fa',[q*.062,-.045,0],f,{id:970});}const MT=[-1,1].map(q=>{const m=G(null,YOU.hp);S(1,'#8c1f26',[0,0,0],m,{id:971}).scale.set(.040,.060,.045);S(1,'#8c1f26',[-q*.010,.048,.022],m,{id:971}).scale.set(.017,.036,.018);T([[0,-.03,0],[q*.05,-.16,.05],[q*.13,-.34,.02]],.052,'#cc4533',m,{n:16,id:972});m.visible=false;return m;});
  const L=lights(g,{hemi:.36,sky:0x9ab4ff,ground:0x5a6aa0,l:[{dir:1,p:[5,16,14],to:[0,0,0],i:1.25,c:0xc4d4ff,sh:13},...LP.map(l=>({p:[.2,l.y+1.0,l.z+.6],i:9,d:22,c:0xffcf85,decay:1.1}))]}),MN=L.L[0];
  return {day:0,hk:2.4,stars:1,fog:62,gl:[.5,.55,.6,.8],expo:.75,cam:[[.16,2.75,5.5],[.13,2.12,-3],55],him:{p:[-6.2,gy(-23)-.05,-23],s:1.7,ry:.2,hx:.05},
   at(f,t,o){const u=o.u??0,d=o.d??-3,sw=(z)=>.018*Math.sin(t*1.9+z*.4);up.forEach((h,k)=>{const z=u-7.5*(k==5?-1:k);h.position.set(-1.05,-z*SL,z);h.rotation.x=sw(k*3);});dn.forEach((h,k)=>{const z=d-7.5*(k==5?-1:k);h.position.set(1.45,-z*SL,z);h.rotation.x=sw(k*5+1);});
    YOU.visible=!o.pov;R2.visible=R2.ph.visible=!!o.rider;R2.face(o.rf||'calm');R2.hp.rotation.set(o.rh?.[1]||0,o.rh?.[0]||0,0,'YXZ');R2.eyes(o.re?.[0]||0,o.re?.[1]||0);YOU.gr.scale.set(o.gw||1,o.gw||1,1);MT.forEach((m,k)=>{const q=k?1:-1;m.visible=!!o.mt;if(o.mt)m.position.set(q*(.088-.012*o.mt+.003*Math.sin(t*31+k)),.045+.004*Math.sin(t*27+k*2),.090);});YOU.eyes(o.ye?.[0]||0,o.ye?.[1]||0);MU(o.mut||0,t);const th=o.th;X.visible=!!th;if(th){X.b.rotation.set(0,0,-(th.lean||0));X.b.position.y=.80+(th.dy||0);X.h.rotation.set(th.hx||0,th.hy||0,th.hz||0);for(const k in X.arms)X.arms[k].visible=(th.arms||['lapL','lapR']).includes(k);}for(const h of up)h.children.forEach(m=>{});up[5].rotation.x+=(o.rock||0)*Math.sin(t*3.1);YOU.face(o.yf||'calm');IT.face(o.df||'calm');YOU.hp.rotation.set(o.yh?.[1]||0,o.yh?.[0]||0,0,'YXZ');IT.hp.rotation.set(o.dh?.[1]||0,o.dh?.[0]||0,0,'YXZ');
    const n=o.lamps??4;LP.forEach((l,k)=>{const on=k<n;l.on.visible=on;l.off.visible=!on;L.L[k+1].intensity=on?15:0;});MN.intensity=n?1.1:.88;
    MN.position.set(5,16-u*SL,(o.mz||1)*14+u);MN.target.position.set(0,-u*SL,u);MN.target.updateMatrixWorld();}};},
};
