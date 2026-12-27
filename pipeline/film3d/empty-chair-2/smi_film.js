// "The Empty Chair, Part 2" as numbers. World: you sit at x=-1.35, it sits at x=-.73, uphill is -z; up() makes a camera ride with your chair (z=u).
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,k)=>mix(v,B[0][k],q)),A[1].map((v,k)=>mix(v,B[1][k],q)),mix(A[2],B[2],q)];
export const SL=.30;const up=(c,z)=>c.map((p,i)=>i<2?[p[0],p[1]-z*SL,p[2]+z]:p),U=t=>-1.1*t,D=40;
export const T={grin:0,ph:4.02,full:6.62,shut:8.50,look:12.10,ahead:17.50,hand:20.95,snap:27.42,turn:28.45,rev:31.35,end:36.40};
const pic=f=>({set:'lift',a:0,b:1/30,fps:30,f:()=>f});const HIM=(z,x)=>({p:[x,-6.2-z*SL-.05,z],s:1.7,ry:.25,hx:.03});
export const SHOT={
 // your face, and it will not let go; the thing beside you is enjoying it
 grin:{set:'lift',a:T.grin,b:T.ph,fps:30,f(t){const u=-12+U(t),q=sm(seg(t,0,T.ph)),s=sm(seg(t,1.1,3.4));return {u,d:u+D,mz:-1,lamps:0,him:null,yf:'grin',gw:mix(1.01,1.13,s)+.008*Math.sin(t*39)*s,ye:[t>1.5&&t<2.5||t>3?-.9:0,0],yh:[.02*Math.sin(t*3),-.03+.012*Math.sin(t*37)*s],th:{hy:mix(1.0,.86,q),hx:.12,hz:-.10,dy:-.24,lean:mix(.10,.24,q)},cam:up(mv([[-1.26,1.70,-.86],[-1.30,1.655,0],44],[[-1.12,1.74,-1.30],[-1.14,1.655,0],42],sm(seg(t,1.2,T.ph))),u)};}},
 bg:{set:'lift',a:T.ph,b:T.full,fps:15,f(t){const u=-14+U(t-T.ph);return {u,d:u+D,pov:1,lamps:0,him:null,cam:up([[-1.35,1.72,-.1],[-1.0,1.55,-5],58],u)};}},
 two:pic({u:-20,d:D,mz:-1,lamps:0,him:null,yf:'grin',gw:1.13,ye:[0,0],yh:[.05,-.02],th:{hy:-.02,hx:.06,hz:-.12,lean:.25,dy:-.28,arms:['lapR']},cam:up([[-1.12,1.84,-1.35],[-1.20,1.70,0],44],-20)}),
 shut:{set:'lift',a:T.shut,b:T.look,fps:30,f(t){const u=-15+U(t-T.shut),p=sm(seg(t,8.7,9.6)),f=sm(seg(t,10.45,10.75)),q=seg(t,T.shut,T.look);return {u,d:u+D,mz:-1,lamps:0,him:null,yf:'grin',mut:.24*sm(seg(t,9.4,11.6)),mt:mix(.2,1,p)-1.6*f,gw:mix(1.13,1.02,p)+.15*f+.012*Math.sin(t*43)*p*(1-f),ye:[0,.3*p],yh:[.04*Math.sin(t*8)*p*(1-f),.05*p-.06*f],cam:up(mv([[-1.35,1.73,-1.02],[-1.35,1.62,0],40],[[-1.35,1.70,-.80],[-1.35,1.65,0],40],q),u)};}},
 look:{set:'lift',a:T.look,b:T.ahead,fps:30,f(t){const u=-16+U(t-T.look),q=sm(seg(t,12.9,14.2)),e=[-1.42,1.78,.02],n=q*1.13,z=sm(seg(t,14.4,17.4));return {u,d:u+D,pov:1,lamps:0,him:null,rock:.05,cam:up([e,[e[0]+3*Math.sin(n),e[1]-.5*(1-q)-2.55*q,e[2]-3*Math.cos(n)*(1-.55*q)],mix(60,54-7*z,q)],u)};}},
 ahead:{set:'lift',a:T.ahead,b:T.hand,fps:30,f(t){const u=-17+U(t-T.ahead),q=sm(seg(t,18.6,20.8));return {u,d:u+D,pov:1,rider:1,lamps:0,him:HIM(-52,-3.4),cam:up([[-1.62,1.80,-.55],[mix(-1.30,-.90,q),mix(2.6,3.75,q),-7.5],mix(56,25,q)],u)};}},
 vf:{set:'lift',a:T.hand,b:T.snap,fps:15,f(t){const u=-21+U(t-T.hand);return {u,d:u+D,pov:1,rider:1,lamps:0,him:null,cam:up([[-1.62,2.62,-2.9],[-1.10,3.72,-7.5],34],u)};}},
 shot:pic({u:-28.2,d:D,pov:1,rider:1,lamps:0,him:null,cam:up([[-1.62,2.62,-2.9],[-1.10,3.72,-7.5],31],-28.2)}),
 // the picture is taken, and what took it finishes arriving
 turn:{set:'lift',a:T.turn,b:T.rev,fps:30,f(t){const u=-24+U(t-T.turn),m=mix(.22,1,seg(t,T.turn+.15,T.turn+2.25)),c=sm((m-.42)/.58),k=sm(seg(t,T.turn+2.15,T.turn+2.4));return {u,d:u+D,mz:-1,lamps:0,him:null,yf:'grin',gw:1.13+.02*Math.sin(t*43)*(1-c),mut:m,yh:[.05*Math.sin(t*9)*(1-c)+.10*k,mix(.10,-.10,c)],cam:up([[-1.35,mix(1.70,1.74,c),mix(-1.05,-1.28,c)],[-1.35,mix(1.62,1.72,c),0],mix(44,46,c)-3*k],u)};}},
 // now you are the one in the chair behind
 rev:{set:'lift',a:T.rev,b:T.end,fps:30,f(t){const u=-20+U(t-T.rev),z=sm(seg(t,33.35,35.9)),l=sm(seg(t,31.9,32.3));return {u,d:u+D,mz:-1,rider:1,rf:t>32.8?'shock':'calm',rh:[0,mix(.0,.28,l)],lamps:0,him:null,yf:'grin',gw:1.13,mut:1,yh:[.02,-.16],cam:up([[-1.66,4.75,-10.3],[mix(-1.42,-1.36,z),mix(3.35,1.83,z),mix(-6.5,0,z)],Math.exp(mix(Math.log(46),Math.log(6.6),z))],u)};}},
};
