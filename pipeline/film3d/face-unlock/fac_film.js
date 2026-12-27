// "Face Unlock": the shots. Same helpers as the other films; T is read by the sound script too.
const PH=[.66,.625,.62];
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,i)=>mix(v,B[0][i],q)),A[1].map((v,i)=>mix(v,B[1][i],q)),mix(A[2],B[2],q)];
export const T={wide:0,eyes:2.75,top:5.35,look:9.35,ceil:11.60,end:14.60};
const fl=t=>1+.05*Math.sin(t*23)*Math.sin(t*7);
export const SHOT={
 // the phone wakes up on its own; you were awake already
 wide:{set:'face',a:T.wide,b:T.eyes,fps:30,f(t){const q=sm(seg(t,0,T.eyes));return {on:(t<.10?1:t<.17?.0:t<.24?1:t<.29?.15:1)*fl(t),yf:'calm',yh:[.10+.45*sm(seg(t,.5,1.1)),.16],ye:[.4*sm(seg(t,.35,.6)),0],cam:mv([[.62,1.62,3.55],[-.02,.86,.5],50],[[.52,1.50,3.15],[.06,.80,.5],48],q)};}},
 eyes:{set:'face',a:T.eyes,b:T.top,fps:30,f(t){const q=seg(t,T.eyes,T.top);return {on:fl(t),yf:'shock',yh:[.42,.22],ye:[.5,.0],cam:mv([[-.02,1.18,1.42],[-.42,.84,.55],34],[[-.05,1.12,1.25],[-.42,.85,.55],32],q)};}},
 top:{set:'face',a:0,b:1/30,fps:30,f:()=>({on:1,cam:[[PH[0]+.035,1.40,PH[2]+.13],[PH[0]+.035,.6,PH[2]],36]})},
 // your eyes climb the wall, following the light
 look:{set:'face',a:T.look,b:T.ceil,fps:30,f(t){const q=sm(seg(t,T.look+.15,T.ceil));return {on:fl(t),it:1,cam:mv([[-.36,1.02,.42],[.85,.72,.95],60],[[-.36,1.0,.42],[.02,2.40,1.35],62],q)};}},
 ceil:{set:'face',a:T.ceil,b:T.end,fps:30,f(t){const q=sm(seg(t,T.ceil,13.7)),d=Math.pow(seg(t,14.18,14.50),2.2);return {on:fl(t),it:1,itf:'grin',drop:1.15*d,dx:-.20,dz:-.36,ih:[.10*Math.sin(t*1.3)*(1-d)+.0,-.10*q,.42*sm(seg(t,12.9,13.3))*(1-d)],cam:mv([[-.30,.98,.42],[-.03,2.62,1.18],62],[[-.26,1.02,.46],[-.06,2.55,1.08],48],q)};}},
};
