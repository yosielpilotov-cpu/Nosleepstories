// Eleven eyes, one small mouth. The states come from face/eleven.py; here every eye looks and blinks on its own.
const A={},Q={};let M,OC,OX,TC,TX2;const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),rnd=n=>{const q=Math.sin(n*127.1+3.7)*43758.5453;return q-Math.floor(q);};
const mk=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k;};
export const NE=11;
function cut(im,cx,cy,rx,ry,rot,hard){const S=M.m.S,R=Math.ceil(Math.max(rx,ry)*S*1.02),X=Math.round(cx*S+M.m.W/2)-R,Y=Math.round((cy+M.m.T)*S)-R,k=mk(2*R,2*R),x=k.getContext('2d'),m=mk(2*R,2*R),y=m.getContext('2d');y.translate(R,R);y.rotate(rot);y.scale(rx*S,ry*S);const g=y.createRadialGradient(0,0,hard,0,0,1);g.addColorStop(0,'#000');g.addColorStop(1,'#0000');y.fillStyle=g;y.fillRect(-2,-2,4,4);x.drawImage(im,-X,-Y);x.globalCompositeOperation='destination-in';x.drawImage(m,0,0);return{k,m,X,Y};}
export async function loadFace(load){M=await fetch('sp/meta.json').then(r=>r.json());const N=M.lv.length;for(const s of 'lr'){for(let j=0;j<N;j++)A[s+j]=await load(`sp/${s}${j}.png`);for(let j=0;j<M.mo.length;j++)Q[s+j+'m']=cut(await load(`sp/m${s}${j}.png`),0,M.my+.30,.62,.44,0,.80);for(let i=0;i<NE;i++)A['b'+i+s]=await load(`sp/b${i}${s}.png`);}for(let i=0;i<NE;i++)A['i'+i]=await load(`sp/i${i}.png`);
 for(const s of 'lr')for(let j=1;j<N;j++){M.eyes.forEach(([x,y,r,a],i)=>{Q[s+j+'e'+i]=cut(A[s+j],x,y,r*1.5,r*1.5,a,.72);});const h=M.hole;Q[s+j+'h']=cut(A[s+j],h[0],h[1],h[2]*1.45,h[2]*1.45,h[3],.72);}
 OC=mk(M.m.W,M.m.H);OX=OC.getContext('2d');TC=mk(M.m.W,M.m.H);TX2=TC.getContext('2d');}
const lev=v=>{let b=0;M.lv.forEach((q,i)=>{if(Math.abs(q-v)<Math.abs(M.lv[b]-v))b=i;});return b;};
// where each eye looks and how open it is. o.look: [x,y] for all, o.eyes: {i:{look,open}} for one, o.lag: how late they follow
export function eyeState(i,t,o){let lk=(o.look||[0,0]).slice(),op=o.open??1;
 // blinks, never together
 const P=2.1+1.9*rnd(i+5),ph=(t+rnd(i+9)*P)%P;if(!o.still&&ph<.21)op*=ph<.05?.45:ph<.13?0:.45;
 // tiny restless movements
 const k=Math.floor(t*2.3+i*.37);lk[0]+=(rnd(k*3+i)-.5)*.07;lk[1]+=(rnd(k*5+i+40)-.5)*.05;
 if(!o.still&&!o.wild&&!(o.eyes||{})[i]){const T=.55+.5*rnd(i+31),w=Math.floor(t/T+rnd(i+17)*9);if(rnd(w*13+i*7)<.2){lk[0]=rnd(w*7+i)*1.5-.75;lk[1]=rnd(w*11+i+3)*1.1-.5;}}
 if(o.wild){const w=Math.floor(t*(2.2+1.6*rnd(i+70))+i);lk[0]=lk[0]*(1-o.wild)+o.wild*(rnd(w*7+i)*1.5-.75);lk[1]=lk[1]*(1-o.wild)+o.wild*(rnd(w*11+i+3)*1.1-.5);}
 const e=(o.eyes||{})[i];if(e){if(e.look)lk=[e.look[0]+(rnd(k*3+i)-.5)*.04,e.look[1]+(rnd(k*5+i)-.5)*.03];if(e.open!=null)op=e.open*(op>.9||e.force?1:op);if(e.force)op=e.open;}return{lk,op};}
// drawn upright with the middle of the face at 0,0. li: 0 lit from low left .. 1 low right. mo: mouth 0..1.2, hole: the twelfth place 0..1
export function face(c,o={}){const t=o.t||0,S=M.m.S,W=M.m.W,H=M.m.H,z=380/S,li=cl(o.li??.3),st=M.eyes.map((e,i)=>eyeState(i,t,o));
 const one=(s)=>{OX.globalCompositeOperation='source-over';OX.globalAlpha=1;OX.clearRect(0,0,W,H);OX.drawImage(A[s+0],0,0);
  const put=(q)=>{OX.globalCompositeOperation='destination-out';OX.drawImage(q.m,q.X,q.Y);OX.globalCompositeOperation='lighter';OX.drawImage(q.k,q.X,q.Y);};
  st.forEach((e,i)=>{const j=lev(e.op*(o.wide?1.25:1));if(j)put(Q[s+j+'e'+i]);});const jh=lev(o.hole||0);if(jh)put(Q[s+jh+'h']);{const v=cl(o.mo||0,0,M.mo.at(-1));let j=0;while(j<M.mo.length-2&&v>=M.mo[j+1])j++;const w=(v-M.mo[j])/(M.mo[j+1]-M.mo[j]),a=Q[s+j+'m'],b=Q[s+(j+1)+'m'];OX.globalCompositeOperation='destination-out';OX.drawImage(a.m,a.X,a.Y);OX.globalCompositeOperation='lighter';OX.globalAlpha=1-w;OX.drawImage(a.k,a.X,a.Y);OX.globalAlpha=w;OX.drawImage(b.k,b.X,b.Y);OX.globalAlpha=1;}
  OX.globalCompositeOperation='destination-over';M.eyes.forEach(([x,y,r,a],i)=>{if(!lev(st[i].op*(o.wide?1.25:1)))return;const cx=x*S+W/2,cy=(y+M.m.T)*S,b=A['b'+i+s],ir=A['i'+i],R=r*1.06*S,lx=st[i].lk[0],ly=st[i].lk[1],d=Math.hypot(lx,ly),sq=Math.sqrt(Math.max(.2,1-d*d*.55)),an=Math.atan2(ly,lx);
   // highlight, iris, ball: back to front because everything goes behind
   OX.fillStyle='#fffbe8';for(const [hx,hy,q,al] of [[(li<.5?-.20:.20),.20,.085,.95],[(li<.5?.16:-.16),-.22,.04,.5]]){OX.globalAlpha=al;OX.beginPath();OX.arc(cx+(hx+lx*.35)*R,cy+(hy+ly*.35)*R,q*R,0,7);OX.fill();}OX.globalAlpha=1;
   OX.save();OX.translate(cx+lx*.62*R,cy+ly*.62*R);OX.rotate(an);OX.scale(sq*(o.iris||.9),(o.iris||.9));OX.rotate(-an);OX.drawImage(ir,-ir.width/2,-ir.height/2);OX.restore();OX.drawImage(b,cx-b.width/2,cy-b.height/2);});
  OX.globalCompositeOperation='source-over';};
 c.save();c.scale(z,z);const X=-W/2,Y=-M.m.T*S;if(li<.03||li>.97){one(li<.5?'l':'r');c.drawImage(OC,X,Y);}else{one('l');TX2.globalCompositeOperation='copy';TX2.globalAlpha=1-li;TX2.drawImage(OC,0,0);one('r');TX2.globalCompositeOperation='lighter';TX2.globalAlpha=li;TX2.drawImage(OC,0,0);c.drawImage(TC,X,Y);}c.restore();}
// where an eye is, in face units (380 = half a head)
export const eyeAt=i=>{const e=i<11?M.eyes[i]:M.hole;return[e[0]*380,e[1]*380,e[2]*380];};
// one eye filling the screen. i: 0 child, 1 make-up, 2 crying, 11 the empty one
export async function loadBig(load){for(const i of Object.keys(M.big)){for(let j=0;j<M.lv.length;j++)A[`x${i}_${j}`]=await load(`sp/x${i}_${j}.png`);if(i<11){A['xb'+i]=await load(`sp/xb${i}l.png`);A['xi'+i]=await load(`sp/xi${i}.png`);}}}
export function ecu(c,i,o={}){const im=A[`x${i}_${lev(o.open??1)}`],Z=1080*(o.z||1.25)/im.width,[lx,ly]=o.look||[0,0];c.save();c.translate(o.x??540,o.y??940);c.rotate(o.r||0);c.scale(Z,Z);
 // the neighbours
 {const e0=i<11?M.eyes[i]:M.hole,q=M.bigS/M.m.S;M.eyes.forEach((e,k)=>{if(k==i)return;const X=(e[0]-e0[0])*M.bigS,Y=(e[1]-e0[1])*M.bigS;if(Math.abs(X)>im.width*.9||Math.abs(Y)>im.height*.8)return;const b=A['b'+k+'l'],ir=A['i'+k],R=e[2]*1.06*M.bigS,n=o.near||[0,.1];c.drawImage(b,X-b.width*q/2,Y-b.height*q/2,b.width*q,b.height*q);c.drawImage(ir,X+n[0]*.62*R-ir.width*q/2,Y+n[1]*.62*R-ir.height*q/2,ir.width*q,ir.height*q);c.fillStyle='#fffbe8';c.beginPath();c.arc(X-.2*R,Y+.2*R,.07*R,0,7);c.fill();});}
 if(i<11){const b=A['xb'+i],ir=A['xi'+i],R=M.eyes[i][2]*1.06*M.bigS,d=Math.hypot(lx,ly),sq=Math.sqrt(Math.max(.2,1-d*d*.55)),an=Math.atan2(ly,lx);c.drawImage(b,-b.width/2,-b.height/2);c.save();c.translate(lx*.62*R,ly*.62*R);c.rotate(an);c.scale(sq*(o.iris||1),o.iris||1);c.rotate(-an);c.drawImage(ir,-ir.width/2,-ir.height/2);c.restore();
  // the lamp, reflected
  c.fillStyle='#fffbe8';for(const [hx,hy,q,al] of [[-.20,.16,.075,.95],[.15,-.20,.03,.5]]){c.globalAlpha=al;c.beginPath();c.ellipse((hx+lx*.35)*R,(hy+ly*.35)*R,q*R*.8,q*R,0,0,7);c.fill();}c.globalAlpha=1;if(o.refl)o.refl(c,lx*.62*R,ly*.62*R,R);}
 c.drawImage(im,-im.width/2,-im.height/2);
 // the twelfth socket, still closed
 if(o.shut){const h=M.hole,e=M.eyes[i],m=A.x11_0,q=M.bigS;if(!A.sh){const k=document.createElement('canvas');k.width=m.width;k.height=m.height;const x=k.getContext('2d');x.drawImage(m,0,0);x.globalCompositeOperation='destination-in';const g=x.createRadialGradient(m.width/2,m.height/2,.125*q,m.width/2,m.height/2,.185*q);g.addColorStop(0,'#000');g.addColorStop(1,'#0000');x.fillStyle=g;x.fillRect(0,0,m.width,m.height);A.sh=k;}c.drawImage(A.sh,(h[0]-e[0])*q-m.width/2,(h[1]-e[1])*q-m.height/2);}
 c.restore();}
