// "The Empty Chair" as numbers. World: you sit at x=-1.35, it sits at x=-.73, uphill is -z; up() makes a camera ride with your chair (z=u).
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,k)=>mix(v,B[0][k],q)),A[1].map((v,k)=>mix(v,B[1][k],q)),mix(A[2],B[2],q)];
export const SL=.30;const up=(c,z)=>c.map((p,i)=>i<2?[p[0],p[1]-z*SL,p[2]+z]:p),U=t=>-1.1*t,D=40;
export const T={p1:0,t1:4.52,p2:7.42,t2:10.72,p3:14.28,show:17.62,full:18.88,dont:21.55,arm:23.45,snap:26.05,smile:29.10,jump:31.04,end:33.40};
const back=(t,a,u,o)=>{const q=sm(seg(t,a+.10,a+.62)),an=Math.PI*q,s=sm(seg(t,a+.7,a+2.9)),e=[-1.35,1.72-u*SL,u-.05];return {u,d:u+D,pov:1,...o,cam:[[e[0]-.20*q,e[1]+.12*q,e[2]],[e[0]+5*Math.sin(an)+.18*q,e[1]+(.25*(1-q)*5-1.75*q)+.0,e[2]-5*Math.cos(an)],mix(58,42-11*s,q)]};};
const bg=(a,b,z,lamps)=>({set:'lift',a,b,fps:15,f(t){const u=z+U(t-a);return {u,d:u+D,pov:1,lamps,him:null,cam:up([[-1.35,1.72,-.1],[-1.0,1.55,-5],58],u)};}});
const pic=f=>({set:'lift',a:0,b:1/30,fps:30,f:()=>f});
export const SHOT={
 bg1:bg(T.p1,T.t1,-2,4),bg2:bg(T.p2,T.t2,-8,2),bg3:bg(T.p3,T.full,-14,0),
 ph1:pic({u:-2,d:D,lamps:4,him:null,cam:up([[-1.85,1.05,5.0],[-1.12,1.50,0],31],-2)}),
 ph2:pic({u:-7,d:D,lamps:2,him:null,cam:up([[-1.05,1.98,1.75],[-1.30,1.58,0],40],-7)}),
 ph3:pic({u:-13,d:D,lamps:0,him:null,th:{hy:Math.PI-.10,hx:.02,lean:.04,arms:['back','lapR']},cam:up([[-.80,2.22,2.05],[-1.02,1.72,0],50],-13)}),
 ph4:pic({u:-20,d:D,mz:-1,lamps:0,him:null,yf:'shock',ye:[.0,0],yh:[0,-.02],th:{hy:-.02,hx:.06,hz:-.12,lean:.25,dy:-.28,arms:['lapR']},cam:up([[-1.12,1.84,-1.35],[-1.20,1.70,0],44],-20)}),
 t1:{set:'lift',a:T.t1,b:T.p2,fps:30,f(t){return back(t,T.t1,-6+U(t-T.t1),{lamps:3,him:null,rock:.02});}},
 t2:{set:'lift',a:T.t2,b:T.p3,fps:30,f(t){return back(t,T.t2,-11+U(t-T.t2),{lamps:1,rock:.10,him:{p:[-2.75,-6.2-9*SL-.05,9],s:1.7,ry:2.9,hx:-.05}});}},
 dont:{set:'lift',a:T.dont,b:T.arm,fps:30,f(t){const u=-16+U(t-T.dont),q=sm(seg(t,T.dont,T.arm));return {u,d:u+D,mz:-1,lamps:0,him:null,yf:t<22.3?'calm':'shock',ye:[-.9*sm(seg(t,22.0,22.4)),0],yh:[0,-.03],th:{hy:mix(.9,1.05,q),hx:.10,hz:-.08,dy:-.22,lean:mix(-.12,.16,q)},cam:up(mv([[-1.32,1.72,-1.55],[-1.30,1.62,0],40],[[-1.22,1.74,-1.50],[-1.17,1.67,0],42],q),u)};}},
 down:{set:'lift',a:T.jump,b:T.end,fps:30,f(t){const u=-19.5+U(t-T.jump),q=sm(seg(t,T.jump,T.end));return {u,d:u+D,lamps:0,him:null,yf:'shock',th:{hy:.9,hx:.3,lean:.05,arms:['front','lapR']},cam:up(mv([[-1.30,2.35,-.62],[-1.32,.3,-.98],62],[[-1.30,2.15,-.75],[-1.32,.3,-1.15],66],q),u)};}},
 arm:{set:'lift',a:T.arm,b:T.snap,fps:30,f(t){const u=-18+U(t-T.arm),q=sm(seg(t,T.arm,T.snap));return {u,d:u+D,mz:-1,lamps:0,him:null,yf:'shock',ye:[-.6,0],yh:[0,-.03],th:{hy:mix(.55,.20,q),hx:.05,hz:-.18,lean:.10,arms:['front','lapR']},cam:up(mv([[-.75,1.95,-3.3],[-1.14,1.62,0],46],[[-.90,1.90,-2.8],[-1.17,1.68,0],46],q),u)};}},
};
