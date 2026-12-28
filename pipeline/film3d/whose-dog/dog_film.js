const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,i)=>mix(v,B[0][i],q)),A[1].map((v,i)=>mix(v,B[1][i],q)),mix(A[2],B[2],q)],PI=Math.PI;
export const T={run:0,empty:2.7,hand:4.6,home:6.75,win:8.3,stop:11.4};
const sh=(n,set,f)=>[n,{set,a:T[n],b:Object.values(T)[Object.keys(T).indexOf(n)+1],fps:30,f}];
const YZ=-1.7,RUN=[{x:.62,dx:.10,z:.55,v:2.0,f:15},{x:-.50,dx:-.05,z:.75,v:1.65,f:21},{x:-.98,dx:-.05,z:-1.15,v:1.75,f:14},{x:.62,dx:-.22,z:-2.1,v:1.95,f:19},{x:1.10,dx:-.10,z:-3.9,v:2.3,f:15},{x:-.62,dx:.12,z:-4.1,v:2.35,f:19}];
// your right hand holds the leash; w = world position of the hand for a body at (x,z) that looks at the camera
const HP=(q)=>({rh:[mix(.27,.40,q),mix(.92,1.02,q),mix(.12,.16,q)],re:[mix(.30,.36,q),1.10,-.02]});
export const SHOT=Object.fromEntries([
 sh('run','park',t=>({y:[0,YZ,0],yf:'calm',yh:[.35*Math.sin(t*2.2),0],ye:[.4*Math.sin(t*2.2),0],ps:HP(0),l:[[.27,.89,YZ+.12],[3.2,.42,YZ-.5],.16],run:RUN,cam:mv([[0,.72,4.6],[0,.98,-2],47],[[0,.84,4.0],[0,.98,-2],46],seg(t,0,2.7))})),
 sh('empty','park',t=>{const q=sm(seg(t,3.2,3.8));return {y:[0,YZ,0],yf:'shock',yh:[.62*q,.10*q],ye:[.5*q,.3*q],ps:HP(0),l:[[.27,.89,YZ+.12],[3.2,.42,YZ-.5],.16],ball:[-.62+.52*(1-Math.exp(-(t-2.7)*1.3)),-.35],cam:mv([[.12,1.05,3.0],[.12,.95,-2],46],[[.22,1.12,1.75],[.22,1.02,-2],44],seg(t,2.7,4.6))};}),
 sh('hand','park',t=>{const q=sm(seg(t,5.05,5.75)),p=sm(seg(t,5.95,6.5)),k=q+.0*p,H=[mix(.27,.40,q)+.10*p,mix(.92,1.02,q)-.05*p,mix(.12,.16,q)];return {y:[0,YZ,0],yf:'shock',yh:[.6,.1],ps:{rh:H,re:[mix(.30,.36,q)+.03*p,1.10,-.02]},lr:.011,l:[[H[0],H[1]-.03,YZ+H[2]],[3.2,.50,YZ-.3],mix(.30,.0,q),.012*q],fist:[H[0],H[1]-.03,YZ+H[2]],cam:mv([[.22,1.16,YZ+1.25],[.33,.93,YZ],40],[[.40,1.13,YZ+1.02],[.52,.95,YZ],40],seg(t,4.6,6.75))};}),
 sh('home','front',t=>{const v=seg(t,6.75,7.6),w=(t-6.75)*8,z=mix(6.6,5.9,sm(v)),k=1-sm(seg(t,7.35,7.6)),H=[.25,.92,-.30];return {y:[.55,z,PI],yh:[-.30*sm(seg(t,7.5,7.9)),-.06],ps:{k,w,rh:H,re:[.30,1.08,-.14]},l:[[.55-H[0],H[1]-.03,z-H[2]],[-.55,.10,11],.10,.01],bt:Math.max(0,t-7.0),cam:mv([[.55,1.75,9.9],[1.15,1.95,0],52],[[.75,1.75,9.3],[1.30,1.95,0],50],seg(t,6.75,8.3))};}),
 sh('win','front',t=>({bt:t-7.0,dy:-.0,cam:mv([[2.52,1.80,3.45],[2.52,1.80,.1],42],[[2.60,1.76,2.30],[2.60,1.76,.1],40],sm(seg(t,8.3,11.4)))}))]);
