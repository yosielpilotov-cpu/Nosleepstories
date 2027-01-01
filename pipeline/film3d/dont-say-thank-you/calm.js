// A calm front-facing human head: nothing monstrous in it. The unease comes from what it is doing.
import {S,L,wp,fill,clip,lg,rg,out,ink,rim,form,path,mix,rnd} from './ink.js';import {INK,WARM,COOL} from './man.js';
export const SKINS={old:{l:'#b99a80',m:'#7a5d54',d:'#46343a',x:'#21171d',h:'#e6cdb0',lip:'#7d4a48'},pale:{l:'#a9aa9a',m:'#6d746e',d:'#3b4649',x:'#1a2126',h:'#d3d3bf',lip:'#7a5a58'},warm:{l:'#d09a6c',m:'#8a5442',d:'#4b2a2d',x:'#221218',h:'#f6cd95',lip:'#93463c'}};
export function calm(c,o={}){const K=o.skin||SKINS.pale,s=o.s||1,jw=o.jw??1,ln=o.line||17,lk=o.look||[0,0],lid=o.lid||[.3,.3],br=o.brow||[0,0],mo=o.mouth||{},len=o.len??1,X=(...P)=>S(...P.map(p=>[p[0]*s,p[1],p[2]])),V=y=>y>0?y*len:y;
 const R=o.rim||WARM,R2=o.rim2||COOL,half=[[150,-425],[230,-310],[246,-150],[238,-20],[232*mix(1,jw,.6),110],[186*jw,V(260)],[104*jw,V(376)]];
 const f=S([0,-452],...half,[0,V(414)],...half.map(p=>[-p[0],p[1]]).reverse());
 for(const q of [-1,1]){const e=S([q*232,-96],[q*276,-120],[q*292,-50],[q*266,50],[q*228,64]);fill(e,q==s?K.m:K.d);out(e,ln*.65);ink([[q*246,-80],[q*270,-80],[q*266,-10],[q*248,30]],6,K.x);if(q==s)rim(e,[q,-.2],7,R,8,.3);}
 fill(f,o.below?K.m:K.l);
 clip(f,()=>{
  if(o.below){const fk=o.fk||0,fs=o.fs||0,X=(...P)=>S(...P.map(p=>[p[0]*s+fs*10,p[1]-fk*(p[1]<0?16:9),p[2]])),Q=(...P)=>S(...P.map(p=>[p[0]+fs*12,p[1]-fk*11,p[2]]));// light from under the chin
   fill(X([-400,-600,1],[400,-600,1],[400,-250],[236,-226],[120,-214],[0,-190],[-120,-214],[-236,-226],[-400,-250]),K.d);
   fill(X([-400,-600,1],[400,-600,1],[400,-390],[150,-350],[-150,-350],[-400,-390]),K.x);
   for(const q of [-1,1]){fill(Q([q*300,0,1],[q*214,10],[q*150,40],[q*70,60],[q*58,150],[q*100,220],[q*84,320],[q*160,440,1],[q*320,440,1]),q>0?K.l:K.l);fill(Q([q*52,-134],[q*120,-176],[q*196,-150],[q*204,-120],[q*126,-140],[q*60,-108]),K.l);fill(Q([q*320,-160,1],[q*224,-60],[q*206,60],[q*176,210],[q*150,300],[q*320,420,1]),K.m);}
   fill(X([-90,300],[0,286],[90,300],[110,440,1],[-110,440,1]),K.h);for(const q of [-1,1])fill(Q([q*66,72,1],[q*130,52],[q*208,14,1],[q*180,66],[q*120,92]),K.h);
   c.fillStyle=lg(0,-430,0,430,'#0d060cd0','#1a0a1260','#0000','#0000','#ffb35a26');c.fillRect(-400,-600,800,1200);c.fillStyle=lg(-260,0,260,0,'#1206087a','#0000','#0000','#0000','#1206087a');c.fillRect(-400,-600,800,1200);
   fill(X([-24,-84],[0,-100],[24,-84],[20,30],[0,52],[-20,30]),K.d);for(const q of [-1,1])fill(S([q*20,-110],[q*46,-60],[q*30,24],[q*22,-30]),'#0000001c');
  }else{
   fill(X([-420,-600,1],[-30,-600,1],[-66,-380],[4,-250],[-40,-196,1],[-30,-60],[-44,60,1],[-90,120],[-36,200],[-60,300],[-30,500,1],[-420,500,1]),K.m);
   fill(X([-420,-600,1],[-130,-600,1],[-180,-350],[-146,-230],[-214,-150],[-206,20],[-150,130],[-120,230],[-130,320],[-90,500,1],[-420,500,1]),K.d);
   fill(X([260,-60,1],[206,0],[176,90],[150,190],[180,260],[300,200,1]),K.m);
   fill(X([20,-400],[110,-396],[180,-310],[150,-250],[60,-262]),K.h);fill(X([84,52,1],[140,34],[206,-6,1],[190,40],[140,66]),K.h);
   for(const q of [-1,1])fill(S([q*34,-126,1],[q*80,-176],[q*150,-184],[q*214,-140],[q*206,-60],[q*140,-22],[q*70,-32]),q==s?K.m:K.d);
  }
  if(o.age)for(const [y,a] of [[-296,110],[-334,90],[-258,120]])ink([[-a,y+8],[-a*.3,y-8],[a*.4,y+4],[a,y-4]],7*o.age,K.d,0,0);
 });
 // nose
 if(!o.below){fill(X([-10,-150,1],[-4,-50],[4,30],[-10,74],[-52,84,1],[-50,48],[-34,10],[-30,-80]),K.d);fill(X([2,-130],[18,-60],[24,20],[30,58],[8,66],[2,0]),K.h);}
 else fill(X([-46,74,1],[-30,46],[0,40],[30,46],[46,74,1],[20,92],[-20,92]),K.h);
 ink([[-34,96],[-58,82],[-54,50]],8,INK,.2,0);ink([[34,96],[58,82],[54,50]],8,INK,.2,0);ink([[-18,100],[0,108],[18,100]],7,INK,0,0);for(const q of [-1,1])fill(S([q*20,90],[q*38,84],[q*42,94],[q*28,101]),INK);
 // eyes: ordinary, attentive
 for(const q of [-1,1]){const i=q<0?0:1,x0=q*124,y=-88,l=lid[i],top=y-52*(1-l),e=S([q*56,y+12,1],[q*84,mix(y+4,top,.8)],[x0,top],[q*166,mix(y,top,.8)],[q*194,y-2,1],[q*166,y+30],[x0,y+38],[q*84,y+32]);
  fill(e,q==s||o.below?'#ddd3bb':'#a59f92');clip(e,()=>{fill(S([q*40,-260,1],[q*220,-260,1],[q*220,top+36,1],[x0,top+20],[q*40,top+42,1]),'#6d6462');
   const [x,yy]=wp(x0+lk[0]*34,y-4+lk[1]*22),r=35;const col=o.iris||['#2d2a24','#7a6a45'];c.fillStyle=INK;c.beginPath();c.arc(x,yy,r+4,0,7);c.fill();c.fillStyle=col[0];c.beginPath();c.arc(x,yy,r-2,0,7);c.fill();c.fillStyle=col[1];c.beginPath();c.ellipse(x,yy+9,r*.72,r*.56,0,0,7);c.fill();c.fillStyle=INK;c.beginPath();c.arc(x,yy,14,0,7);c.fill();c.fillStyle='#fffaf0';c.beginPath();if(o.below)c.ellipse(x+4,yy+13,5,9,0,0,7);else c.arc(x+s*12,yy-12,8,0,7);c.fill();});
  ink([[q*48,y+16],[q*84,mix(y+4,top,.8)-3],[x0,top-4],[q*166,mix(y,top,.8)-3],[q*204,y-6]],16,INK,.25,.3);ink([[q*66,y+24],[q*88,y+34],[x0,y+41],[q*166,y+31],[q*190,y+4]],7,INK,.1,.1);
  ink([[q*62,top+4],[q*96,top-22],[q*140,top-26],[q*190,top+4]],7,K.x,0,0);ink([[q*74,y+62],[q*124,y+76],[q*176,y+58]],7,o.below?K.d:K.x,0,0);if(o.age){ink([[q*210,y+2],[q*232,y-12]],5,K.x,.6,0);ink([[q*210,y+16],[q*234,y+24]],5,K.x,.6,0);}
  const b=br[i],bc=o.browc||'#1d1820';const sd=o.sad||0;fill(S([q*42,-166-b*6-sd*30,1],[q*96,-196-b*34-sd*12],[q*160,-196-b*42+sd*8],[q*222,-152-b*20+sd*20,1],[q*160,-176-b*38+sd*8],[q*98,-172-b*30-sd*12]),bc);}
 // mouth: closed; cu = corner lift per side
 const cu=mo.cu||[0,0],mw=mo.w??84,my=V(236),op=mo.open||0,l=[-mw,my-cu[0]*30],r=[mw,my-cu[1]*30];
 const up=S([...l,1],[-mw*.4,my-18],[-12,my-26],[0,my-20],[12,my-26],[mw*.4,my-18],[...r,1],[mw*.45,my+3],[0,my+6],[-mw*.45,my+3]);fill(up,o.below?K.lip:K.lip);
 const lo=S([l[0]+12,l[1]+3,1],[-mw*.45,my+4+op*10],[0,my+7+op*14],[mw*.45,my+4+op*10],[r[0]-12,r[1]+3,1],[mw*.45,my+28+op*14],[0,my+34+op*16],[-mw*.45,my+28+op*14]);fill(lo,o.below?'#c4745a':K.lip);if(!o.below)clip(lo,()=>fill(X([10,my+14+op*14],[50,my+12+op*12],[40,my+24+op*14],[10,my+26+op*15]),K.l));
 if(op){const m=S([l[0]+10,l[1],1],[0,my+4],[r[0]-10,r[1],1],[mw*.4,my+6+op*11],[0,my+9+op*15],[-mw*.4,my+6+op*11]);fill(m,'#170a0d');}
 ink([[l[0]-8,l[1]-4],[l[0]+14,l[1]+2],[-mw*.4,my+4],[0,my+7],[mw*.4,my+4],[r[0]-14,r[1]+2],[r[0]+8,r[1]-4]],10,INK,.4,.4);ink([[-34,my+50+op*16],[0,my+56+op*16],[34,my+50+op*16]],7,K.x,0,0);
 for(const q of [-1,1]){if(!o.young)ink([[q*64,80],[q*98,130],[q*(mw+24),my-34-cu[q<0?0:1]*24]],7,o.below?K.d:K.x,0,.1);if(cu[q<0?0:1]>.3)ink([[q*(mw+16),my-44],[q*(mw+26),my-16],[q*(mw+14),my+6]],7,K.x,0,0);}
 out(f,ln,INK,[.6*s,-.4],.5);rim(f,[s,.15],13,R,14,.3,(x,y)=>y>-330);rim(f,[-s,.2],8,R2,13,.5,(x,y)=>y>-200);
}
// fingers closed round a vertical handle at 0,0 (front of the fist)
export function grip(c,K,o={}){const li=o.li||[.7,-.4],bk=S([20,-70],[64,-54],[84,10],[70,84],[20,104],[-10,60],[-6,-30]);out(bk,20);fill(bk,K.m);form(bk,-14,-6,K.d);
 for(let k=0;k<4;k++){const y=-46+k*38,q=limb0([[62,y+8],[14,y-2],[-44,y+4]],[44,42,34]);out(q,17,INK,li);fill(q,K.l);form(q,2,-11,K.m);rim(q,[0,-1],5,o.rim||WARM,6,.5);}
 const t=limb0([[58,-40],[34,-86],[4,-116]],[46,42,32]);out(t,17,INK,li);fill(t,K.l);form(t,8,-4,K.m);}
import {limb} from './man.js';const limb0=(a,b)=>limb(a,b);
