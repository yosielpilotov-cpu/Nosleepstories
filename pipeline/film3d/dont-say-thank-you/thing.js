// The thing with its head on upside down. Human skin, human teeth, human eyes; the head is the wrong way up and the arms have too many elbows.
import {S,L,sp,use,fill,clip,lg,rg,out,ink,rim,form,path,mix,rnd,cl,sm} from './ink.js';import {limb,INK} from './man.js';
const TAU=Math.PI*2;
export const TK={l:'#a39a88',m:'#69645f',d:'#34353c',x:'#121319',h:'#cdc3aa'};
// o: rot (screen rotation of the head, used for the way the hair falls), look, lid[2], open 0..1, skew, rc rim colour, rd rim direction (screen), sway, t
export function face(c,o={}){const r=o.rot||0,K=o.skin||TK,J=(o.open||0)*190,lk=o.look||[0,0],lid=o.lid||[0,0],sw=o.sway||0,cr=Math.cos(-r),sr=Math.sin(-r),loc=(x,y)=>[x*cr-y*sr,x*sr+y*cr],G=loc(sw*.25,1),rd=loc(...(o.rd||[-.6,.6])),rb=loc(...(o.rb||[.8,-.4])),RC=o.rc||'#ffb765',RB=o.rbc||'#6fae9a',HL=o.hair??1;
 // hair: every lock starts on the scalp and falls with gravity, whichever way up the head is
 const lock=(a,len,w,k,col,ed)=>{const R=[Math.sin(a)*238,-210-Math.cos(a)*236],rad=[Math.sin(a),-Math.cos(a)],q=(u,o1)=>{const s=Math.sin((o.t||0)*1.7+k*1.3+u*2.4)*16*u+sw*60*u*u;return[R[0]+rad[0]*o1+G[0]*len*u+G[1]*s,R[1]+rad[1]*o1+G[1]*len*u-G[0]*s];};
  const P=[[R[0]*.8,R[1]*.9-20],q(.06,34),q(.34,58),q(.68,40+20*rnd(k)),q(1,20+40*rnd(k+5))],s=limb(P,[w*.7,w,w*.92,w*.6,5],0);fill(s,col);out(s,ed||9,INK);ink(L(...P.map(p=>[p[0]+w*.14,p[1]])),5,'#4d4552',.2,0);return s;};
 const N=13;for(let i=0;i<N;i++){const a=mix(-1.75,1.75,i/(N-1));lock(a,(430+230*rnd(i+2))*HL,74+26*rnd(i),i,i%2?'#15121a':'#1d1923');}
 // ears
 for(const q of [-1,1]){const e=S([q*226,-120],[q*276,-150],[q*296,-70],[q*268,26],[q*222,40]);fill(e,K.m);form(e,-q*12,-8,K.d);out(e,11);ink([[q*240,-106],[q*268,-104],[q*262,-34],[q*244,4]],6,K.x,.2,0);}
 const half=[[146,-446],[228,-344],[254,-190],[240,-60],[230,60],[200,190+J*.42],[146,318+J*.9],[74,394+J]],f=S([0,-472],...half,[0,408+J],...half.map(p=>[-p[0],p[1]]).reverse());
 const D=o.dark??1;fill(f,K.l);clip(f,()=>{// D: the side that gets no light
  for(const q of [-1,1]){const dk=q==D;
   fill(S([q*320,-480,1],[q*(dk?20:150),-480,1],[q*(dk?60:196),-340],[q*(dk?96:178),-220],[q*(dk?70:220),-130],[q*(dk?60:226),-30],[q*(dk?84:170),46],[q*(dk?52:128),100],[q*(dk?40:112),190+J*.3],[q*(dk?78:134),286+J*.7],[q*(dk?30:96),410+J],[q*100,560+J,1],[q*330,560+J,1]),K.m);
   fill(S([q*320,-480,1],[q*(dk?150:224),-480,1],[q*(dk?176:232),-300],[q*(dk?150:226),-200],[q*(dk?196:240),-90],[q*(dk?170:214),30],[q*(dk?118:156),110],[q*(dk?106:140),190+J*.4],[q*(dk?132:162),280+J*.7],[q*(dk?90:150),400+J],[q*190,560+J,1],[q*330,560+J,1]),K.d);
   if(dk)fill(S([q*320,-480,1],[q*214,-470],[q*226,-300],[q*214,-100],[q*216,40],[q*160,130],[q*148,210+J*.4],[q*176,300+J*.7],[q*140,420+J,1],[q*330,500+J,1]),K.x);
   else fill(S([q*84,82,1],[q*146,54],[q*214,10,1],[q*188,56],[q*130,96]),K.h);}
  fill(S([-D*30,-380],[-D*120,-372],[-D*172,-300],[-D*140,-246],[-D*70,-262],[-D*36,-310]),K.h);
  for(const [y,a] of [[-318,136],[-286,150],[-254,116]])ink([[-a,y+10],[-a*.4,y-6],[a*.3,y+5],[a,y+2]],6,K.d,0,0);
  for(const P of [[[-150,-420],[-176,-360],[-160,-310],[-190,-262]],[[-176,-360],[-206,-330],[-210,-290]],[[-196,110],[-172,160],[-184,220]]])ink(P,5,'#6d7a80',.7,0);
  // sockets: deep, bruised
  for(const q of [-1,1]){fill(S([q*24,-96],[q*54,-170],[q*124,-204],[q*200,-178],[q*226,-100],[q*190,-16],[q*124,14],[q*58,-20]),q==D?K.x:K.d);fill(S([q*38,-100],[q*64,-156],[q*126,-184],[q*190,-160],[q*208,-98],[q*180,-38],[q*124,-14],[q*66,-38]),q==D?'#0c0c12':'#26222a');for(const k of [0,1,2])ink([[q*56,6+k*17],[q*124,34+k*18],[q*(196-k*6),4+k*18]],8-k,K.x,0,0);}
  fill(S([-54,360+J],[0,346+J],[54,360+J],[40,392+J],[-40,392+J]),K.h);});
 // nose: long and thin, the nostrils too narrow
 fill(S([-22,-140],[0,-156],[20,-140],[20,-20],[38,44],[18,72],[-18,72],[-38,44],[-24,-20]),K.l);fill(S([o.dark<0?-24:24,-140],[o.dark<0?-8:8,-120],[o.dark<0?-6:6,20],[o.dark<0?-14:14,66],[o.dark<0?-42:42,46],[o.dark<0?-28:28,-20]),K.d);
 ink([[-30,-120],[-22,-40],[-40,32],[-44,60],[-22,76]],8,INK,0,.4);ink([[42,28],[48,56],[24,76]],8,INK,0,.4);for(const q of [-1,1])fill(S([q*8,68],[q*18,54],[q*34,60],[q*26,80],[q*12,80]),INK);
 // eyes: a person's eyes, very dark, held open a little too long. No white left above, a line of white below
 for(const q of [-1,1]){const i=q<0?0:1,x0=q*124,y0=-92,l=lid[i],top=y0-58*(1-l),e=S([q*48,y0+14,1],[q*76,mix(y0+6,top,.78)],[x0,top],[q*168,mix(y0+2,top,.82)],[q*204,y0-6,1],[q*172,y0+34],[x0,y0+46],[q*80,y0+38]);
  fill(e,q==D?'#a79f8c':'#ddd2b2');clip(e,()=>{fill(S([q*30,-300,1],[q*230,-300,1],[q*230,top+34,1],[x0,top+20],[q*30,top+44,1]),'#54494a');
   for(let k=0;k<5;k++){const sd=k%2?1:-1,ux=x0+sd*74,uy=y0+2+k*6-6;ink([[ux,uy],[ux-sd*14,uy+4*(k-2)],[ux-sd*26,uy+3]],3.2,'#9a3a2e',1,0);}
   const x=x0+lk[0]*38,y=y0-4+lk[1]*26,R=44,C=(r,k,a=0,b=0)=>{c.fillStyle=k;c.beginPath();c.arc(x+a,y+b,r,0,TAU);c.fill();};C(R,INK);C(R-5,'#17130f');const g=loc(...(o.gl||[-.5,.7]));c.fillStyle='#4a3522';c.beginPath();c.ellipse(x+g[0]*15,y+g[1]*15,25,17,Math.atan2(g[1],g[0])+1.57,0,TAU);c.fill();C(16*(o.pup||1),INK);C(8.5,'#fff4d2',g[0]*17,g[1]*17);C(4,'#9fd0c4',-g[0]*20,-g[1]*20);});
  ink([[q*40,y0+18],[q*76,mix(y0+6,top,.78)-4],[x0,top-5],[q*168,mix(y0+2,top,.82)-4],[q*216,y0-8]],18,INK,.3,.3);ink([[q*58,y0+26],[q*82,y0+40],[x0,y0+49],[q*172,y0+36],[q*198,y0+4]],8,INK,.1,.1);ink([[q*60,top-6],[q*100,top-28],[q*150,top-28],[q*196,top]],7,K.d,0,0);}
 // mouth. Shut: one long thin line, pulled tight. Open: far more than a jaw allows
 {const op=o.open||0,w=mix(104,96,op),y=216+J*.1,y2=y+14+J*1.02,sk=(o.skew||0);const lp=S([-w-8,y+6+J*.34+sk,1],[-w*.55,y-16-op*18],[0,y-20-op*20],[w*.55,y-16-op*18],[w+8,y+6+J*.34-sk,1],[w*.66,y2+6],[0,y2+18],[-w*.66,y2+6]);fill(lp,'#6a4440');
  for(let i=0;i<13;i++){const u=mix(-.9,.9,i/12);ink([[u*w,y-18-op*16*(1-u*u)],[u*w*.97,y-4-op*8]],4,K.x,0,.4);ink([[u*w*.8,y2+14*(1-u*u)],[u*w*.78,y2+2*(1-u*u)]],4,K.x,0,.4);}
  if(op>.03){const m=S([-w+4,y+6+J*.34+sk,1],[-w*.55,y-4-op*4],[0,y-7-op*4],[w*.55,y-4-op*4],[w-4,y+6+J*.34-sk,1],[w*.62,y2-8],[0,y2+4],[-w*.62,y2-8]);fill(m,'#12060a');clip(m,()=>{fill(S([-w*.5,y2+30],[-w*.3,y2-J*.34],[0,y2-J*.42],[w*.3,y2-J*.34],[w*.5,y2+30]),'#4e1c22');
    for(const [yy,dir] of [[y-10,1],[y2+6,-1]])for(let i=0;i<9;i++){const u=(i-4)/4.2,x=u*w*.9,ww=w*.105*(1-.18*Math.abs(u)),h=(30+8*rnd(i+dir*3))*Math.min(1,op*3)*(1-.25*Math.abs(u)),b=yy+dir*(op*6)*(1-u*u)+(dir>0?0:0),s=S([x-ww,b-dir*10,1],[x+ww,b-dir*10,1],[x+ww*.9,b+dir*h*.8],[x,b+dir*h],[x-ww*.9,b+dir*h*.8]);fill(s,i%3?'#d3c49a':'#b9a67c');form(s,0,dir*9,'#8b7856');out(s,5);}});out(m,9);}
  else ink([[-w-18,y+14+sk],[-w*.6,y+1],[0,y+4],[w*.6,y],[w+18,y+12-sk]],11,INK,.1,.1);
  out(lp,7,INK,[0,1],.4);for(const q of [-1,1]){ink([[q*60,76],[q*104,130+J*.1],[q*(w+26),y-16+J*.3],[q*(w+22),y+46+J*.5]],9,K.x,0,0);if(op>.25)for(const k of [0,1,2])ink([[q*(w+4),y+J*(.16+.14*k)],[q*(w+46),y+J*(.10+.18*k)-10]],6,K.x,.5,0);}
  ink([[-50,y2+46],[0,y2+54],[50,y2+46]],8,K.x,0,0);}
 // hairline, thin and wet
 const h=S([-240,-214,1],[-280,-320],[-214,-450],[-90,-512],[0,-522],[90,-512],[214,-450],[280,-320],[240,-214,1],[214,-300],[150,-366],[60,-396],[0,-378,1],[-60,-398],[-150,-366],[-214,-300]);fill(h,'#1a1620');clip(h,()=>{for(let i=-7;i<8;i++)ink([[i*10,-520],[i*26,-456],[i*36,-330]],7,i%2?'#393141':'#0b090f',0,0);});
 out(f,18,INK,rd,.5,(x,y)=>y>-330);out(h,12);rim(f,rd,15,RC,15,.25,(x,y)=>y>-360);rim(f,rb,10,RB,14,.45,(x,y)=>y>-300);rim(h,rd,9,RC,11,.5);
 // a few wet locks stuck across the face
 for(const [x,l,k] of [[-150,.5,1],[96,.62,2],[196,.9,3]]){const a=[x,-400],P=[a,[x+G[0]*90+20*rnd(k),-400+G[1]*90+(G[1]<0?-10:0)],[x*1.1+G[0]*240,-400+G[1]*240],[x*1.16+G[0]*520*l+sw*40,-400+G[1]*520*l]];ink(P,13,'#120f17',.8,0,.1);}
}
// an arm of bones and skin through any number of joints; W = width; returns nothing. J: [x,y] joints
export function arm(c,P,o={}){const K=o.skin||TK,w=o.w||64,ln=o.line||15,li=o.li||[.6,-.5],rd=o.rd||[-.5,.7],RC=o.rc||'#ffb765',segs=[];
 for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,bow=(o.bow??.05)*l*(i%2?1:-1),n=[-dy/l,dx/l];segs.push(limb([a,[mix(a[0],b[0],.34)+n[0]*bow,mix(a[1],b[1],.34)+n[1]*bow],[mix(a[0],b[0],.7)+n[0]*bow*.6,mix(a[1],b[1],.7)+n[1]*bow*.6],b],[w*(i?.92:.9),w*1.16,w*.74,w*(i<P.length-2?.86:.72)],.6,1));}
 const kn=P.slice(1,-1).map((p,i)=>{const a=P[i],b=P[i+2],ax=p[0]-a[0],ay=p[1]-a[1],bx=p[0]-b[0],by=p[1]-b[1],la=Math.hypot(ax,ay)||1,lb=Math.hypot(bx,by)||1;let ux=ax/la+bx/lb,uy=ay/la+by/lb;const u=Math.hypot(ux,uy)||1;ux/=u;uy/=u;const A=[ax/la,ay/la],B=[bx/lb,by/lb],m=(v,d,e)=>[p[0]-v[0]*w*d+ux*w*e,p[1]-v[1]*w*d+uy*w*e],s=S(m(A,1.1,.36),m(A,.42,.50),[p[0]+ux*w*.80,p[1]+uy*w*.80],m(B,.42,.50),m(B,1.1,.36),m(B,.7,-.36),[p[0]-ux*w*.5,p[1]-uy*w*.5],m(A,.7,-.36));s.u=[ux,uy];s.p=[p[0]+ux*w*.2,p[1]+uy*w*.2];return s;});
 const A=[...segs,...kn];c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=ln*2;for(const s of A)c.stroke(path(s));
 for(const s of segs){fill(s,K.l);form(s,rd[0]*w*.50,rd[1]*w*.50,K.m);form(s,rd[0]*w*.26,rd[1]*w*.26,K.d);}
 for(const s of kn){fill(s,K.l);}
 segs.forEach((s,i)=>{const a=P[i],b=P[i+1],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,n=[-dy/l,dx/l];for(const [u,v,z] of [[.18,.10,.86],[.3,-.14,.72]])ink([[mix(a[0],b[0],u)+n[0]*w*z*0+n[0]*w*v,mix(a[1],b[1],u)+n[1]*w*v],[mix(a[0],b[0],.5)+n[0]*w*(v+.05),mix(a[1],b[1],.5)+n[1]*w*(v+.05)],[mix(a[0],b[0],z)+n[0]*w*v*.7,mix(a[1],b[1],z)+n[1]*w*v*.7]],w*.075,K.d,0,0);rim(s,rd,w*.12,RC,w*.12,.35,(x,y)=>P.slice(1,-1).every(p=>Math.hypot(x-p[0],y-p[1])>w*1.15));});
 for(const s of kn){const [x,y]=s.p,[ux,uy]=s.u;for(const k of [.10,.30])ink([[x+ux*w*k-uy*w*.34,y+uy*w*k+ux*w*.34],[x+ux*w*(k+.14),y+uy*w*(k+.14)],[x+ux*w*k+uy*w*.34,y+uy*w*k-ux*w*.34]],w*.07,K.d,0,0);const h=[x+ux*w*.34,y+uy*w*.34];c.fillStyle=K.h;c.beginPath();c.ellipse(h[0],h[1],w*.2,w*.13,Math.atan2(uy,ux)+1.57,0,TAU);c.fill();}
}
// long fingers closed across something. 0,0 = centre of what they hold, which runs along y; w its width. sq 0..1 squeeze, op 0..1 per finger opening
export function grip(c,o={}){const K=o.skin||TK,w=o.w||170,sq=o.sq||0,op=o.op||[0,0,0,0],s=o.side||1,g=o.gap||58,RC=o.rc||'#ffb765',rd=o.rd||[-.5,.7],z=o.z||1;
 // palm behind is drawn by the caller (gripBack). Fingers come from the s side and run past the other edge
 for(let k=3;k>=0;k--){const y=(k-1.5)*g*(1-.10*sq),a=op[k]||0,x0=s*(w*.62-sq*7),e=-s*(w*(.66+.10*Math.sin(k*2.1))-sq*10),lift=a*w*1.05,P=[[x0,y-6],[mix(x0,e,.26)-0,y-26*z+4*sq-lift*.45],[mix(x0,e,.60),y-10*z+k*3-lift*.8],[mix(e,x0,a*.55),y+22*z+k*7-sq*6-lift*1.1]],f=limb(P,[50*z,54*z,44*z,46*z,38*z,24*z],.7);
  out(f,20*z*1.1,INK,[0,0],1);fill(f,K.l);form(f,rd[0]*15*z,rd[1]*15*z,K.m);
  for(const u of [1,2]){const [x,yy]=P[u],q=[x-P[u-1][0],yy-P[u-1][1]],l=Math.hypot(...q)||1;c.fillStyle=sq>.3?'#f6efd6':K.h;c.beginPath();c.ellipse(x,yy-8*z,15*z,9*z,Math.atan2(q[1],q[0]),0,TAU);c.fill();for(const d of [-9,0,9])ink([[x+d*z-3,yy-16*z],[x+d*z+2,yy-4*z],[x+d*z-2,yy+8*z]],3.6*z,K.d,0,0);}
  // nail: long, human, dirty
  const [tx,ty]=P[3],[bx,by]=P[2],an=Math.atan2(ty-by,tx-bx);c.save();c.translate(tx+Math.cos(an)*4*z,ty+Math.sin(an)*4*z);c.rotate(an);const n=S([-14*z,-9*z],[10*z,-9*z],[22*z,0],[10*z,9*z],[-14*z,9*z],[-18*z,0]);if(o.skin){const m=S([-14*z,-8*z],[2*z,-9*z],[9*z,0],[2*z,9*z],[-14*z,8*z]);fill(m,o.nail||'#f2cfae');out(m,4*z);c.restore();rim(f,rd,7*z,RC,7*z,.4);continue;}fill(n,'#a79a7c');form(n,8*z,0,'#5a4c40');out(n,5*z);c.restore();
  rim(f,rd,7*z,RC,7*z,.4);}
 if(o.back!==0){const X=u=>s*(w*.62-sq*7+u*z),hh=2.05*g,bk=S([X(-34),-hh-8],[X(20),-hh-20],[X(84),-hh*.72],[X(122),-hh*.15],[X(112),hh*.45],[X(66),hh*.92],[X(10),hh*1.02],[X(-30),hh*.86],[X(-16),hh*.5],[X(-36),hh*.25],[X(-18),0],[X(-40),-hh*.28],[X(-22),-hh*.55],[X(-44),-hh*.8]);out(bk,20*z,INK,[0,0],1,(x,y)=>(x-X(0))*s>0);fill(bk,K.l);form(bk,rd[0]*30*z,rd[1]*26*z,K.m);clip(bk,()=>{for(let k=0;k<4;k++){const y=(k-1.5)*g;ink([[X(-22),y-6],[X(40),y*.72],[X(104),y*.35]],6*z,K.d,0,0);const kx=X(-14);c.fillStyle=K.h;c.beginPath();c.ellipse(kx,y-4*z,11*z,15*z,0,0,TAU);c.fill();ink([[kx-10*s,y-18*z],[kx+8*s,y-4*z],[kx-8*s,y+12*z]],4*z,K.d,0,0);}});rim(bk,rd,8*z,RC,8*z,.4,(x,y)=>(x-X(20))*s>0);}}
