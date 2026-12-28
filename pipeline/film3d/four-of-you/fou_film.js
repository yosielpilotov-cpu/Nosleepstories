const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),V=(a,b,q)=>a.map((v,i)=>mix(v,b[i],q)),mv=(A,B,q)=>[V(A[0],B[0],q),V(A[1],B[1],q),mix(A[2],B[2],q)],PI=Math.PI;
export const T={hook:0,five:1.78,still:3.10,locks:5.50,idea:6.90,ask:8.20,owes:11.35,him:13.50,right1:15.50,right2:16.40,listen:17.30,rem:19.65,lamps:21.10,off:23.10,see1:25.10,see2:25.80,see3:26.50,see4:27.20,stare:28.30,reveal:31.45,mirror:33.00,stop:34.80};
const K=Object.keys(T);const sh=(n,f)=>{const a=T[n],b=T[K[K.indexOf(n)+1]];return [n,{set:'road',a,b,fps:30,f:t=>f(t,seg(t,a,b))}];};
const FR=(z=-3.6,y=1.62,x=0,f=40,ty=1.36)=>[[x,y,z],[0,ty,.3],f],LT={front:1,mz:-12,cab:1.3,cp3:[0,1.66,.30]},LF={front:1,mz:-12,cab:1.25,cp3:[0,1.60,-.75]},DK={front:1,mz:-12,cab:0,dk:1};
const see=(n,x,z,k)=>(t,u)=>({...DK,mr:0,w:{you:null,cap:null,laugh:null,sleep:null,loyal:null,[n]:{h:[k,-.02],f:'calm'}},cam:mv([[x*.55,1.56,z-1.55],[x,1.38,z],44],[[x*.62,1.55,z-1.38],[x,1.38,z],44],u)});
// seen from the driver's seat: the mirror, in the dark
const MIR=(t,q)=>({cab:0,dk:1,me:1,w:{laugh:null,sleep:null,loyal:null,you:{h:[-.25,.0]},cap:{h:[0,0]}},cam:mv([[-.02,1.50,1.05],[0,1.60,-.46],56],[[-.01,1.55,.72],[0,1.63,-.46],54],q)});
export const SHOT=Object.fromEntries([
 sh('hook',(t,u)=>MIR(t,u*.8)),
 sh('five',(t,u)=>({...LF,mr:0,w:{you:{},cap:{},laugh:{h:[.05,0]},sleep:{h:[-.05,0]},loyal:{}},cam:mv(FR(-4.6,2.20,.12,42,1.22),FR(-3.9,2.12,.12,42,1.26),u)})),
 // everybody looks at everybody
 sh('still',(t,u)=>{const a=sm(seg(t,3.25,3.5)),b=sm(seg(t,4.4,4.65));return {...LF,mr:0,w:{you:{h:[mix(0,-1.0,a)+b*.35,0],e:[-.5*a,0]},cap:{h:[mix(0,1.0,a)-b*.4,0],e:[.5*a,0]},laugh:{h:[mix(0,.6,a)-b*.2,0],e:[.5*a-b,0]},sleep:{h:[-.6*a,0],e:[-.6*a,0]},loyal:{h:[mix(0,-.45,a)+b*.9,0],e:[-.5*a+b,0]}},cam:mv(FR(-3.7,2.00,.10,40,1.28),FR(-3.2,1.95,.06,40,1.30),u)};}),
 sh('locks',(t,u)=>{const p=[5.72,6.02,6.32,6.60].map(k=>sm(seg(t,k,k+.06)));return {cab:1.2,mr:0,pin:[p[1],p[0],p[2],p[3]],none:1,cam:t<5.98?[[.28,1.36,-.56],[.88,1.07,-.10],44]:t<6.28?[[-.28,1.36,-.56],[-.88,1.07,-.10],44]:t<6.56?[[.28,1.36,.52],[.88,1.07,.98],44]:[[-.28,1.36,.52],[-.88,1.07,.98],44]};}),
 // she takes charge
 sh('idea',(t,u)=>{const q=sm(seg(t,7.0,7.35));return {...LT,pin:1,mr:0,w:{you:null,cap:null,laugh:{h:[.7,0]},sleep:{h:[-.7,0]},loyal:{h:[mix(-.3,0,q),mix(.12,-.03,q)],ps:{rh:V([.235,.9,.05],[.27,1.38,.22],q),re:[.34,1.12,.05]}}},cam:mv([[.0,1.60,-.90],[.03,1.38,.86],42],[[.0,1.58,-.66],[.05,1.39,.86],42],u)};}),
 sh('ask',(t,u)=>{const p=t<9.5?0:t<10.0?1:t<10.5?2:3,X=[-.2,.75,-.75,.45][p],pr=[.3,.3,.3,.3];return {...LF,pin:1,mr:0,w:{loyal:{h:[mix([-.2,-.2,.75,-.75][p],X,sm(seg(t,[8.2,9.5,10,10.5][p],[8.2,9.5,10,10.5][p]+.2))),0],ps:{rh:[.30,1.20,.36],re:[.34,1.05,.02]}},you:{ry:-.35,h:[-1.0,0]},cap:{ry:.35,h:[1.0,0]},laugh:{h:[.75,0]},sleep:{h:[-.75,0]}},cam:mv([[.0,1.86,-2.75],[0,1.32,.6],42],[[.0,1.80,-2.25],[0,1.33,.6],42],u)};}),
 // twenty dollars
 sh('owes',(t,u)=>{const q=sm(seg(t,11.45,11.8)),d=sm(seg(t,12.55,12.9));return {...LT,pin:1,mr:0,w:{you:null,cap:null,sleep:null,loyal:{h:[-.75,0]},laugh:{h:[.25*d,.18*d],e:[.7*d,.8*d],ps:{rh:V([.235,.85,.05],[.25,1.42,.20],q),re:[.36,1.10,.02]}}},cam:mv([[.12,1.57,-.72],[.45,1.40,.86],44],[[.18,1.56,-.52],[.46,1.41,.86],44],u)};}),
 sh('him',(t,u)=>{const n=.10*Math.max(0,Math.sin((t-14.4)*9))*(t>14.4&&t<15.2?1:0);return {...LF,pin:1,mr:0,w:{sleep:null,cap:null,loyal:{h:[-.6,0]},laugh:{h:[.55,.10],e:[.3,.3]},you:{ry:-.3,h:[-.55,.02+n],e:[-.7,0]}},cam:mv([[-.02,1.64,-2.35],[.02,1.36,.1],44],[[-.02,1.62,-2.10],[.02,1.36,.1],44],u)};}),
 sh('right1',(t,u)=>({...LT,pin:1,mr:0,w:{you:null,laugh:null,sleep:null,loyal:null,cap:{h:[.35,.02-.10*Math.sin(u*PI*2)]}},cam:mv([[.12,1.58,-1.62],[.42,1.40,-.12],42],[[.14,1.57,-1.48],[.42,1.40,-.12],42],u)})),
 sh('right2',(t,u)=>({...LT,pin:1,mr:0,w:{you:null,cap:null,laugh:null,loyal:{h:[.8,0]},sleep:{h:[-.3,.02-.10*Math.sin(u*PI*2)]}},cam:mv([[-.12,1.57,-.62],[-.50,1.39,.86],44],[[-.16,1.56,-.50],[-.50,1.39,.86],44],u)})),
 // five heads in a small box of light
 sh('listen',(t,u)=>({pin:1,mr:0,cab:2.4,cp3:[0,1.66,.35],w:{you:{ry:-.3,h:[-.9,0]},cap:{ry:.3,h:[.9,0]},laugh:{h:[.6,0]},sleep:{h:[-.6,0]},loyal:{}},cam:mv([[0,2.25,8.4],[0,1.75,-1],44],[[0,1.95,5.6],[0,1.60,-1],44],sm(u))})),
 sh('rem',(t,u)=>{const o=t>20.0;return {...LT,pin:1,mr:0,w:{you:null,cap:null,laugh:{h:[.7,0]},sleep:{h:[-.7,0]},loyal:{f:o?'shock':'calm',h:[0,o?-.04:.12]}},cam:mv([[.0,1.60,-.80],[0,1.40,.86],42],[[.0,1.56,-.40],[0,1.41,.86],42],sm(u))};}),
 // what they had seen on the road
 sh('lamps',(t,u)=>({none:1,mr:0,cab:0,beam:0,it:{p:[.2,-6.2],s:1.25,on:t>21.95?1:0,hz:.22*sm(seg(t,22.2,22.9)),li:4},cam:mv([[0,1.75,-1.4],[.1,2.75,-6.2],52],[[0,1.75,-2.1],[.12,3.0,-6.2],52],u)})),
 sh('off',(t,u)=>{const q=sm(seg(t,23.3,24.2)),k=t>=24.50;return {...(k?DK:LT),pin:1,mr:0,w:{you:null,cap:null,laugh:{h:[.6,-.15]},sleep:{h:[-.6,-.15]},loyal:{h:[0,-.25*q],ps:{rh:V([.235,.9,.05],[.03,1.81,.38],q),re:V([.33,1.0,0],[.33,1.42,.10],q)}}},cam:mv([[.05,1.42,-1.05],[.02,1.52,.7],54],[[.04,1.40,-.90],[.02,1.54,.7],54],u)};}),
 sh('see1',see('cap',.43,-.12,.5)),sh('see2',see('laugh',.50,.86,.4)),sh('see3',see('sleep',-.52,.86,-.2)),sh('see4',see('loyal',0,.90,.1)),
 // from your seat
 sh('stare',(t,u)=>{const f=t>30.6?'shock':'calm';return {...DK,pin:1,mr:0,w:{you:null,cap:t<30.05?null:{ry:.45,h:[.80,0],f},laugh:{h:[.26,0],f},sleep:{h:[-.30,0],f},loyal:{h:[-.02,0],f}},cam:t<30.05?mv([[.04,1.62,-1.30],[.0,1.36,.86],62],[[.03,1.60,-1.02],[.0,1.37,.86],62],sm(seg(t,28.3,30.05))):mv([[-.55,1.50,-.42],[.43,1.40,-.12],44],[[-.44,1.49,-.38],[.43,1.41,-.12],44],sm(seg(t,30.05,31.45)))};}),
 sh('reveal',(t,u)=>{const b=(t>32.36&&t<32.46)?0:1;return {...DK,pin:1,mr:0,w:{you:{lamp:b,h:[0,.0],f:'calm'},cap:{ry:.4,h:[.95,0],lean:[0,-.10],f:'shock'},laugh:{h:[.75,0],f:'shock'},sleep:{h:[-.1,0],f:'shock'},loyal:{h:[.40,0],f:'shock'}},cam:mv(FR(-3.3,1.80,-.05,40,1.34),[[-.30,1.60,-2.05],[-.25,1.42,.0],40],sm(u))};}),
 sh('mirror',(t,u)=>MIR(t,.8*(1-sm(u))))]);
