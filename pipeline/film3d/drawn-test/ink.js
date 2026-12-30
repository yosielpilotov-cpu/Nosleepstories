// Ink engine: illustrated shapes on a canvas. Everything is a function of its parameters, so it can be animated later.
export const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t,sm=(a,b,v)=>{v=cl((v-a)/(b-a));return v*v*(3-2*v);};
export const rnd=n=>{const v=Math.sin(n*127.1+31.7)*43758.5453;return v-Math.floor(v);};
let c;export const use=x=>c=x;
// curve through points; a third value of 1 makes that point a hard corner
// optional warp of every point drawn: used to turn a flat face as if it had volume
let WP=null;export const warp=f=>{WP=f;},wp=(x,y)=>WP?WP(x,y):[x,y];
export const turn=(yaw,pitch,k=1,rx=275,ry=480,d=185)=>(x,y)=>{const u=1-(x/rx)**2-(y/ry)**2,n=Math.exp(-((x/46)**2)-(((y-30)/90)**2)),z=(Math.sqrt(Math.max(0,u))*d+n*58)*k;return[x*Math.cos(yaw)+z*Math.sin(yaw),y*Math.cos(pitch)+z*Math.sin(pitch)];};
export function sp(P,closed=true,n=16){if(WP)P=P.map(p=>[...WP(p[0],p[1]),p[2]]);const N=P.length,at=i=>closed?P[(i+N)%N]:P[cl(i,0,N-1)],o=[];const K=closed?N:N-1;
 for(let i=0;i<K;i++){const a=at(i-1),p=at(i),q=at(i+1),d=at(i+2),L=Math.hypot(q[0]-p[0],q[1]-p[1]);
  const tn=(u,v,w,cor,out)=>{let x,y;if(cor){x=out?w[0]-v[0]:v[0]-u[0];y=out?w[1]-v[1]:v[1]-u[1];}else{x=w[0]-u[0];y=w[1]-u[1];}const l=Math.hypot(x,y)||1;return[x/l*L,y/l*L];};
  const m=tn(a,p,q,p[2],1),k=tn(p,q,d,q[2],0),S=Math.max(3,Math.min(40,Math.round(L/8)+3));for(let j=0;j<S;j++){const t=j/S,t2=t*t,t3=t2*t,A=2*t3-3*t2+1,B=t3-2*t2+t,C=-2*t3+3*t2,D=t3-t2;o.push([A*p[0]+B*m[0]*.9+C*q[0]+D*k[0]*.9,A*p[1]+B*m[1]*.9+C*q[1]+D*k[1]*.9]);}}
 if(!closed)o.push(P[N-1].slice(0,2));o.closed=closed;return o;}
export const path=s=>{if(s.path)return s.path;const p=new Path2D();s.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));if(s.closed!==false)p.closePath();return s.path=p;};
export const S=(...P)=>sp(P,true),L=(...P)=>sp(P,false);
export const fill=(s,col)=>{c.fillStyle=col;c.fill(path(s));};
export const clip=(s,f)=>{c.save();c.clip(path(s));f();c.restore();};
export const lg=(x0,y0,x1,y1,...st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((q,i)=>g.addColorStop(i/(st.length-1),q));return g;};
export const rg=(x,y,r,...st)=>{const g=c.createRadialGradient(x,y,0,x,y,r);st.forEach((q,i)=>g.addColorStop(i/(st.length-1),q));return g;};
function nrm(s){if(s.n)return s.n;const N=s.length,cz=s.closed!==false;let A=0;for(let i=0;i<N;i++){const p=s[i],q=s[(i+1)%N];A+=p[0]*q[1]-q[0]*p[1];}const g=A>0?1:-1;const o=[];for(let i=0;i<N;i++){const p=s[cz?(i-2+N)%N:Math.max(0,i-2)],q=s[cz?(i+2)%N:Math.min(N-1,i+2)],x=q[0]-p[0],y=q[1]-p[1],l=Math.hypot(x,y)||1;o.push([y/l*g,-x/l*g]);}return s.n=o;}
// contour line: heavy on the side away from the light, thin towards it
export function out(s,w=12,col='#0c0810',li=[.7,-.5],min=.45,keep){const n=nrm(s),N=s.length;c.strokeStyle=col;c.lineCap='round';let W=[];for(let i=0;i<N;i++)W.push(w*(min+(1-min)*(.5-.5*(n[i][0]*li[0]+n[i][1]*li[1]))));for(let k=0;k<4;k++)W=W.map((v,i)=>(W[(i-3+N)%N]+2*v+W[(i+3)%N])/4);for(let i=0;i<(s.closed!==false?N:N-1);i++){const p=s[i],q=s[(i+1)%N];if(keep&&!keep(p[0],p[1]))continue;c.lineWidth=W[i];c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(q[0],q[1]);c.stroke();}}
// brush line: tapers at both ends (a,b = how thin each end is)
export function ink(P,w=8,col='#0c0810',a=0,b=0,pk=.45){const s=P.path||P.closed===false?P:sp(P,false),N=s.length;c.strokeStyle=col;c.lineCap='round';for(let i=0;i<N-1;i++){const u=i/(N-1),k=u<pk?mix(a,1,Math.sin(u/pk*Math.PI/2)):mix(b,1,Math.cos((u-pk)/(1-pk)*Math.PI/2));c.lineWidth=Math.max(.6,w*k);c.beginPath();c.moveTo(s[i][0],s[i][1]);c.lineTo(s[i+1][0],s[i+1][1]);c.stroke();}}
// rim light: a clean bright band just inside the contour, only where it faces the light
export function rim(s,dir,w=12,col='#ffc27a',inset=9,th=.35,keep){const n=nrm(s),N=s.length;c.save();c.clip(path(s));c.strokeStyle=col;c.lineCap='round';let W=n.map((q,i)=>keep&&!keep(s[i][0],s[i][1])?0:cl((q[0]*dir[0]+q[1]*dir[1]-th)/(1-th)));W=W.map((v,i)=>{const a=n[(i-4+N)%N],b=n[(i+4)%N];return a[0]*b[0]+a[1]*b[1]<.55?0:v;});for(let k=0;k<3;k++)W=W.map((v,i)=>(W[(i-2+N)%N]+2*v+W[(i+2)%N])/4);for(let i=0;i<N;i++){const j=(i+1)%N;if(W[i]<.10||W[j]<.10)continue;c.lineWidth=w*(.3+.7*W[i]);c.beginPath();c.moveTo(s[i][0]-n[i][0]*inset,s[i][1]-n[i][1]*inset);c.lineTo(s[j][0]-n[j][0]*inset,s[j][1]-n[j][1]*inset);c.stroke();}c.restore();}
// form shadow with a hard edge: the part of the shape its own shifted copy doesn't cover
export function form(s,dx,dy,col){c.save();c.clip(path(s));const p=new Path2D();p.rect(-4000,-4000,8000,8000);p.addPath(path(s),new DOMMatrix([1,0,0,1,dx,dy]));c.fillStyle=col;c.fill(p,'evenodd');c.restore();}
// parallel hatching inside a shape
export function hatch(s,x,y,w,h,ang,gap,lw,col,seed=1){c.save();c.clip(path(s));c.translate(x,y);c.rotate(ang);for(let i=0,k=0;i<h;i+=gap,k++){const a=rnd(k+seed)*w*.25,b=w*(1-rnd(k*3+seed)*.3);ink([[a,i],[(a+b)/2,i+3],[b,i+rnd(k)*4]],lw,col);}c.restore();}
