// "Face Unlock": your bedroom at 3 AM. You in bed, the phone on the nightstand looking at the ceiling, and what looks back at it.
import {THREE,rng} from './world.js';import {G,M,B,C,RB,S,T,P,person,room,win,canvas,PI} from './house_sets.js';import {lights} from './house_rooms.js';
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

export const PH=[.66,.625,.62];   // the phone, lying on its back
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t;
export const SETS={
 async face(g,c){const cache={},bin=u=>cache[u]??=c.bin(u),W=4.0,D=4.4,HH=2.75,PJ='#4f86c6',PJ2='#e9eefc',SK='#f0cfa6';
  room(g,W,D,HH,{wall:'#7d86b8',side:'#747db0',floor:'#8a5f45',ceil:'#8f97c4',bb:'#c9cbe6'});P(W,HH,'#747db0',[0,HH/2,D],g,{r:[0,PI,0],sh:false});
  win(g,-1.52,1.72,.05,.52,.80,{glass:'#2b3f86',trim:'#d6d8ee'});const fu=G([0,0,0],g);fu.userData.rigid=1;
  // bed
  const bd=G([-.42,0,0],fu);RB(1.62,1.05,.10,.05,'#7a4a30',[0,.62,.09],bd);RB(1.56,.24,2.2,.06,'#6b4029',[0,.24,1.22],bd);RB(1.50,.24,2.12,.10,'#f0efe9',[0,.46,1.20],bd);
  const pl=RB(.78,.17,.46,.085,'#ffffff',[-.02,.66,.40],bd);pl.rotation.x=-.30;
  RB(1.58,.17,1.52,.075,'#2f9c95',[0,.60,1.56],bd);RB(1.60,.11,.24,.05,'#e8f1ee',[0,.735,.86],bd);S(1,'#2f9c95',[-.02,.60,1.42],bd,{id:801}).scale.set(.31,.23,.66);
  S(1,PJ,[-.02,.68,.72],bd,{id:802}).scale.set(.24,.115,.17);
  // nightstand, lamp, clock, phone
  const ns=G([PH[0]+.05,0,0],fu);RB(.62,.56,.52,.03,'#8a5a3a',[0,.30,.50],ns);RB(.66,.04,.56,.015,'#a06c46',[0,.595,.50],ns);RB(.50,.18,.02,.01,'#a06c46',[0,.40,.765],ns);S(.022,'#e6c766',[0,.40,.785],ns);
  C(.07,.08,.03,'#d8b24a',[.17,.63,.34],ns);C(.016,.016,.22,'#d8b24a',[.17,.75,.34],ns);C(.09,.15,.20,'#e9dcc0',[.17,.93,.34],ns,{open:1,side:2,n:36});
  RB(.20,.09,.07,.02,'#20223a',[-.17,.66,.33],ns);P(.165,.066,'#ffffff',[-.17,.66,.367],ns,{map:canvas(330,132,(x,w,h)=>{x.fillStyle='#0c0d18';x.fillRect(0,0,w,h);x.fillStyle='#ff4a3a';x.font='bold 118px monospace';x.textAlign='center';x.textBaseline='middle';x.fillText('3:07',w/2,h/2+6);}),em:[1.4,1.4,1.4],sh:false});
  const ph=G(PH,fu);RB(.150,.014,.290,.007,'#0b0c14',[0,0,0],ph);const scr=RB(.134,.004,.270,.002,'#cfe6ff',[0,.0075,0],ph,{em:[2.1,2.5,3.1],sh:false}),off=RB(.134,.004,.270,.002,'#12141f',[0,.0074,0],ph,{sh:false});
  B(.9,.9,.02,'#d9b46a',[1.15,1.75,.02],g);B(.80,.80,.02,'#45639c',[1.15,1.75,.035],g);S(1,'#f2e6b0',[1.28,1.90,.045],g).scale.set(.11,.11,.01);
  // you
  const YOU=await person(bin,fu,{p:[0,0,0],faces:['calm','shock'],hair:'#4a3226',c:PJ});YOU.children.slice(0,4).forEach(m=>m.visible=false);YOU.hp.position.set(-.44,.735,.555);
  // it: your face, your pyjamas, and arms that hold on to the ceiling
  const IT=G([-.02,HH,1.02],g);IT.userData.rigid=1;const F=await person(bin,IT,{p:[0,0,0],faces:['calm','shock','grin'],hair:'#4a3226',c:PJ});F.children.slice(0,4).forEach(m=>m.visible=false);grin(F);F.gr.children.filter(m=>m.userData.id==965).forEach(m=>m.visible=false);F.gr.scale.set(1.08,1.08,1);
  const tr=S(1,PJ,[0,-.15,.62],IT,{id:811});tr.scale.set(.185,.125,.40);for(let k=0;k<4;k++){const z=.38+k*.16,r=Math.sqrt(Math.max(0,1-((z-.62)/.40)**2));T([...Array(9)].map((_,i)=>{const a=PI*(.05+.9*i/8);return [Math.cos(a)*.188*r,-.15-Math.sin(a)*.128*r,z];}),.008,PJ2,IT,{n:24,id:812});}
  for(const q of [-1,1]){T([[q*.13,-.16,.40],[q*.36,-.42,.22],[q*.52,-.30,-.02],[q*.60,-.05,-.20]],.046,PJ,IT,{n:36,id:811});T([[q*.12,-.15,.92],[q*.40,-.46,1.02],[q*.50,-.28,1.35],[q*.52,-.05,1.55]],.055,PJ,IT,{n:36,id:811});
   for(const [x,z,s] of [[q*.60,-.20,-1],[q*.52,1.55,1]]){S(1,SK,[x,-.035,z],IT,{id:813}).scale.set(.055,.030,.055);for(let k=0;k<5;k++){const a=(k-2)*.36;T([[x,-.035,z],[x+Math.sin(a)*.10,-.060,z+s*Math.cos(a)*.10],[x+Math.sin(a)*.20,-.014,z+s*Math.cos(a)*.20]],.0125,SK,IT,{n:12,m:8,id:813});}}}
  let nk=null;const L=lights(g,{hemi:.10,sky:0x8fa2ff,ground:0x40406a,l:[{dir:1,p:[-3.2,4.5,6.5],to:[-.2,.5,.8],i:.16,c:0xa9b8ff},{p:[PH[0],PH[1]+.16,PH[2]],i:0,d:9,c:0xbfe0ff,decay:1.5},{p:[PH[0]-.3,PH[1]+.75,PH[2]+.35],i:0,d:4,c:0xbfe0ff,decay:1.8}]});
  return {day:0,hk:1,stars:0,fog:60,gl:[.5,.5,.6,.3],expo:.80,cam:[[1.2,1.5,3.6],[-.1,.8,.5],50],him:null,
   at(f,t,o){const on=o.on??0;scr.visible=on>.03;off.visible=!scr.visible;L.L[1].intensity=1.6*on;L.L[2].intensity=.35*on;
    YOU.face(o.yf||'calm');YOU.hp.rotation.set(-1.02+(o.yh?.[1]||0),o.yh?.[0]||0,o.yh?.[2]||0,'YXZ');YOU.eyes(o.ye?.[0]||0,o.ye?.[1]||0);
    IT.visible=!!o.it;if(o.it){const d=o.drop||0,h=F.hp;h.position.set(mix(0,o.dx||0,d),-.27-d,mix(.16,.16+(o.dz||0),d));h.rotation.set(PI/2-.18+(o.ih?.[1]||0),PI+(o.ih?.[0]||0),o.ih?.[2]||0,'YXZ');F.face(o.itf||'grin');if(nk){IT.remove(nk);nk.geometry.dispose();}const p=h.position;nk=T([[0,-.15,.34],[p.x*.1,-.17-d*.12,.27],[p.x*.6,-.20-d*.55,mix(.24,p.z+.05,.5)],[p.x,p.y+.02,p.z-.05]],.046,SK,IT,{n:26,id:813});}}};},
};
