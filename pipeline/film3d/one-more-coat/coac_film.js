const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),V=(a,b,q)=>a.map((v,i)=>mix(v,b[i],q)),mv=(A,B,q)=>[V(A[0],B[0],q),V(A[1],B[1],q),mix(A[2],B[2],q)],PI=Math.PI;
export const T={hook:0,feet:2.55,party:4.80,nine:7.36,away:8.62,closer:9.72,rule:12.14,take:14.90,dana:17.86,grab:19.76,hand:21.12,safe:22.58,give:23.90,one:27.05,not:29.60,yours:31.48,keys:34.10,wrap:35.92,lock:36.86,end:39.66,stop:41.20};
const SET={safe:'road',yours:'road',keys:'road'};
const K_=Object.keys(T);const sh=(n,f)=>{const a=T[n],b=T[K_[K_.indexOf(n)+1]];return [n,{set:SET[n]||'hall',a,b,fps:30,f:t=>f(t,seg(t,a,b))}];};
const pulse=(t,P,d=3.5)=>P.reduce((a,p)=>a+(t<p?0:Math.min(1,(t-p)/.07)*Math.exp(-Math.max(0,t-p-.07)*d)),0);
const HX=k=>-1.75+k*.40;
const idle=(t,o={})=>({ft:{},r:[0,0,.012*Math.sin(t*1.1)],...o});
// a step of the shoes: phase w
const step=(w,k=1)=>({r:.07*k*Math.max(0,Math.sin(w)),l:.07*k*Math.max(0,-Math.sin(w)),rx:.05*k*Math.cos(w),lx:.05*k*Math.cos(w)});
const HOOK=[[-.15,1.02,3.60],[-.15,.70,0],46],HOOK2=[[-.15,1.00,3.30],[-.15,.66,0],46];
const none=n=>Object.fromEntries([...Array(8)].map((_,k)=>[k,k<n?null:undefined]).filter(q=>q[1]===null));
const hold=(q=1)=>({rh:[.16,1.12,.36],re:[.31,1.04,.08],lh:[-.16,1.12,.36],le:[-.31,1.04,.08]});
export const SHOT=Object.fromEntries([
 sh('hook',(t,u)=>({slot:4,r:idle(t),cam:mv(HOOK,HOOK2,u)})),
 // toes that wiggle
 sh('feet',(t,u)=>{const a=pulse(t,[3.05,4.15],5),b=pulse(t,[3.45,4.4],5);return {slot:4,r:idle(t,{ft:{rt:-.45*a,lt:-.45*b,r:.012*a,l:.012*b}}),cam:mv([[-.10,.62,1.75],[-.15,.36,.2],42],[[-.12,.40,1.45],[-.15,.03,.3],42],sm(u*1.3))};}),
 sh('party',(t,u)=>{const b=k=>.03*Math.sin(t*3+k);return {slot:4,r:idle(t),y:{p:[.42,2.55,-.30],f:'calm',h:[-.5*sm(seg(t,6.4,6.9)),.05],e:[-.6*seg(t,6.4,6.9),0],ps:{rh:[.20,1.14,.26],re:[.31,1.04,.04]}},f:{p:[1.02,2.1,-.55],f:'calm',h:[b(1),.0,b(2)],ps:{rh:[.18,1.20+b(0),.28],re:[.32,1.06,.04]}},a:{p:[-.80,2.1,.55],f:'calm',h:[b(3),0,b(4)],ps:{lh:[-.18,1.18+b(5),.28],le:[-.32,1.05,.04]}},b:{p:[-1.32,1.7,.9],f:'calm',h:[0,b(6),0]},d:{p:[1.55,1.5,-.8],f:'calm',h:[b(7),0,b(8)]},cam:mv([[0,1.62,7.1],[0,1.16,1],45],[[0,1.62,6.7],[0,1.16,1],44],u)};}),
 sh('nine',(t,u)=>({slot:4,r:idle(t),cam:mv([[-1.35,1.45,3.3],[-1.45,1.12,0],45],[[.95,1.45,3.3],[1.05,1.12,0],45],sm(u))})),
 sh('away',(t,u)=>{const q=sm(seg(t,8.75,9.05));return {slot:4,r:idle(t),y:{p:[.42,1.55,-.35],f:'calm',h:[mix(-.45,.75,q),.02],e:[mix(-.6,.6,q),0],ps:{rh:[.20,1.14,.26],re:[.31,1.04,.04]}},cam:mv([[.18,1.52,3.55],[.18,1.34,1],40],[[.18,1.52,3.40],[.18,1.34,1],40],u)};}),
 // one hook further, still settling
 sh('closer',(t,u)=>{const q=Math.exp(-(t-9.72)*2.2);return {slot:5,r:{...idle(t),r:[0,0,.16*q*Math.cos((t-9.72)*8)],ft:{rt:-.4*pulse(t,[11.1],5),r:.01}},cam:mv([[.05,1.05,3.75],[.12,.70,0],48],[[.22,1.02,3.35],[.25,.68,0],47],sm(u))};}),
 // someone goes home. The door shuts, and it sidesteps
 sh('rule',(t,u)=>{const d=seg(t,12.14,13.15),D=t<13.0?1-sm(seg(t,12.75,13.35)):1-sm(seg(t,12.75,13.35)),q=sm(seg(t,13.45,14.35)),x=mix(HX(5),HX(6),q),mvg=t>13.45&&t<14.35?1:0,w=t*11;return {slot:5,door:D,a2:t<13.0?{p:[mix(1.75,2.32,d),mix(1.1,-.10,d),PI-.35],ps:{k:.8,w:t*8}}:null,K:{0:null,5:[mix(HX(6),HX(5),sm(seg(t,13.75,14.1))),1.95,.17,.10*Math.sin(t*14)*mvg]},r:{p:[x,1.95+.02*mvg*Math.abs(Math.sin(w)),.36+.10*Math.sin(q*PI)],r:[0,.25*Math.sin(q*PI),.05*mvg*Math.sin(w)],ft:step(w,mvg)},cam:mv([[1.15,1.40,4.9],[1.12,.86,0],45],[[1.05,1.32,4.4],[1.05,.80,0],45],sm(u))};}),
 // it offers itself: the sleeves come up round a guest's shoulders
 sh('take',(t,u)=>{const q=sm(seg(t,15.7,17.3));return {slot:6,K:{0:null},r:{p:[HX(6),1.95,.34],r:[.03*q,0,0],ra:[V([.29,-.52,.02],[.40,-.34,.36],q),V([.275,-.90,.04],[.27,-.42,.72],q)],la:[V([-.29,-.52,.02],[-.40,-.34,.36],q),V([-.275,-.90,.04],[-.27,-.42,.72],q)],ft:{}},b:{p:[HX(6),1.42,0],f:'calm',h:[.35*Math.sin(t*1.6),.04],e:[.4*Math.sin(t*1.6),0],ps:{rh:[.18,1.08,.26],re:[.30,1.04,.04]}},cam:mv([[.40,1.40,3.75],[.63,1.06,.6],43],[[.52,1.42,3.35],[.65,1.14,.6],42],sm(u))};}),
 sh('dana',(t,u)=>{const q=sm(seg(t,18.0,19.6)),w=t*7;return {slot:6,K:{0:null},r:idle(t,{r:[0,.22*q,0]}),d:{p:[mix(-.75,.10,q),1.25,mix(1.1,.75,q)],f:'calm',h:[0,.04],ps:{k:.6*(1-seg(t,19.3,19.6)),w,rh:t<18.7?[.30,1.62+.0*q,.16]:V([.30,1.62,.16],[.10,1.18,.40],sm(seg(t,18.7,19.4))),re:[.34,1.24,.06]}},cam:mv([[.05,1.42,4.2],[.10,1.00,.6],44],[[.20,1.42,3.8],[.28,1.00,.6],43],sm(u))};}),
 // you get there first
 sh('grab',(t,u)=>{const q=sm(seg(t,19.80,20.12)),r=sm(seg(t,20.32,20.95));return {slot:6,K:{0:null,1:[mix(HX(1),.02,r),mix(1.95,1.62,r),mix(.17,1.62,r),.25*r]},r:idle(t),y:{p:[mix(.1,-.45,q),mix(1.5,.98,q),PI+.55-1.7*r],f:'shock',h:[.2*r,.05],lean:[.12*(1-r),0],ps:{rh:V([-.02,1.62,.52],[.14,1.42,.40],r),re:V([.24,1.40,.26],[.30,1.12,.12],r),lh:[-.22,1.0,.12],le:[-.29,1.06,0],k:.6*(1-q),w:t*12}},cam:mv([[-.45,1.48,4.0],[-.45,1.02,.4],44],[[-.25,1.48,3.6],[-.25,1.00,.4],43],sm(u))};}),
 sh('hand',(t,u)=>{const q=sm(seg(t,21.35,21.95));return {slot:6,K:{0:null,1:[mix(-.18,.22,q),1.58,1.62,.10*Math.sin(t*5)]},r:idle(t,{r:[0,.10,0]}),y:{p:[-.52,1.45,PI/2-.25],f:'calm',h:[0,.05],ps:{lh:V([-.10,1.26,.36],[-.12,1.24,.44],q),le:[-.30,1.10,.14]}},d:{p:[.58,1.45,-PI/2+.25],f:'calm',h:[0,.10*q],ps:{rh:V([.20,1.0,.10],[.10,1.26,.36],q),re:[.30,1.08,.10]}},cam:mv([[.02,1.48,4.6],[.03,1.04,1],42],[[.02,1.48,4.2],[.03,1.06,1],42],u)};}),
 // out in the street, walking home. Someone very tall stands under the trees
 sh('safe',(t,u)=>({d2:{p:[.05,mix(-2.6,-1.5,u),.05],f:'calm',ps:{k:.9,w:t*7}},him:t>22.62&&t<23.88?{p:[-2.75,0,-8.4],ry:.28,s:1.03}:null,cam:[[0,1.45,2.9],[-.25,1.08,-3],45]})),
 // coat after coat goes out
 sh('give',(t,u)=>{const g=[1,2,3,4,5,6],K={0:null,1:null};[24.35,24.95,25.5,26.05,26.55].forEach((a,i)=>{const k=i+2,q=sm(seg(t,a,a+.42));if(q>=1)K[k]=null;else if(q>0)K[k]=[mix(HX(k<6?k:k+1),HX(k<6?k:k+1)+.5,q),mix(1.95,1.45,q),mix(.17,1.6,q),.5*q,0,1.0*q];});const wk=(a,c)=>{const q=seg(t,a,a+1.5);return q>0&&q<1?{p:[mix(-2.6,2.9,q),2.3,PI/2],ps:{k:.9,w:t*9}}:null;};const n=[24.35,24.95,25.5,26.05,26.55].reduce((a,p)=>a+(t>p?1:0),0);return {slot:6,K,r:idle(t,{r:[0,0,.05*pulse(t,[24.9,25.5,26.1,26.6],4)]}),y:{p:[mix(-1.1,.85,sm(seg(t,24.1,26.8))),1.15,PI-.5+.9*Math.sin(t*5.5)],f:'calm',ps:{k:.5,w:t*9,rh:[.12,1.45,.44],re:[.30,1.22,.16]}},b2:wk(24.6),c2:wk(25.6),cam:mv([[-.05,1.46,5.5],[0,1.0,0],45],[[-.0,1.44,4.9],[.05,.98,0],45],u)};}),
 // the last one: flat, and nothing under it
 sh('one',(t,u)=>({slot:6,K:{...none(8)},r:{p:[HX(6),1.95,.17],ft:null},y:{p:[-.45,mix(2.9,2.1,sm(u)),PI-.40],h:[0,.05],ps:{k:.35*(1-seg(t,28.8,29.3)),w:t*6}},cam:mv([[-.10,1.52,5.6],[.20,1.0,0],46],[[-.0,1.50,4.9],[.32,.98,0],45],sm(u))})),
 sh('not',(t,u)=>t<30.62?{slot:6,K:none(8),r:{ft:null},y:{p:[.62,1.55,.05],f:'calm',h:[-.05,.10],ps:hold()},cam:mv([[.62,1.42,3.1],[.62,1.38,1],38],[[.62,1.44,2.8],[.62,1.42,1],38],seg(t,29.6,30.62))}:{slot:6,K:none(8),r:{ft:null},cam:mv([[.62,.95,2.3],[HX(6),.92,0],42],[[.62,.50,1.7],[HX(6),.24,0],42],sm(seg(t,30.62,31.35)))}),
 // yours went home without you
 sh('yours',(t,u)=>{const q=sm(seg(t,33.0,33.7));return {w:{p:[.05,mix(-2.0,-4.4,u),PI-.05],hd:[2.45*q,0],ps:{k:.9*(1-.6*q),w:t*5.6}},cam:[[-.15,1.45,1.6],[.0,1.02,-3],46]};}),
 sh('keys',(t,u)=>{const w=t*5.6;return {w:{p:[mix(-.10,.02,u),-1.0,.30],hd:[-.2,.1],ps:{k:.28,w}},cam:mv([[.30,.98,.55],[.16,.84,-1],40],[[.26,.96,.20],[.17,.82,-1],40],sm(u))};}),
 // the empty one needs somebody
 sh('wrap',(t,u)=>{const q=sm(seg(t,35.94,36.10)),s=sm(seg(t,36.10,36.85));return {slot:6,K:none(8),r:{p:[HX(6),1.95+.02*Math.sin(t*50),.62],r:[.10*q,0,.02*Math.sin(t*43)],s:1.02,ra:[V([.29,-.52,.02],[.48,-.40,.50],q),V([.275,-.90,.04],[mix(.34,.02,s),-.50,.86],q)],la:[V([-.29,-.52,.02],[-.48,-.40,.50],q),V([-.275,-.90,.04],[mix(-.34,-.02,s),-.62,.84],q)],ft:null},y:{p:[HX(6),mix(1.05,.95,s),0],f:'shock',h:[.10*Math.sin(t*30)*(1-s),-.05],lean:[-.05*s,0],ps:{rh:[.36,1.30+.05*Math.sin(t*24),.30],re:[.36,1.10,.08],lh:[-.36,1.32+.05*Math.sin(t*27),.30],le:[-.36,1.10,.08]}},cam:mv([[.66,1.50,3.0],[.65,1.24,.5],44],[[.66,1.50,2.75],[.65,1.26,.5],44],u)};}),
 sh('lock',(t,u)=>{const q=sm(seg(t,38.1,38.7)),n=sm(seg(t,38.95,39.45));return {slot:6,K:none(8),key:-PI/2*q,r:idle(t,{r:[0,0,.05*Math.exp(-(t-36.86)*1.4)*Math.sin(t*7)],ft:{rt:-.4*pulse(t,[37.6],5),lt:-.4*pulse(t,[38.0],5)}}),f:{p:[1.70,.78,mix(PI-.62,-.25,n)],f:'calm',h:[.0,.05],ps:{rh:V([.05,1.22,.52],[.22,.95,.12],n),re:V([.28,1.12,.20],[.30,1.06,0],n)}},cam:mv([[1.10,1.46,4.7],[1.25,.98,0],44],[[1.02,1.44,4.3],[1.18,.96,0],44],sm(u))};}),
 // the first picture again
 sh('end',(t,u)=>({slot:4,K:t<40.62?none(8):undefined,r:idle(t,{r:[0,0,mix(.012*Math.sin(t*1.1),0,u)]}),cam:HOOK})),
]);

SHOT.cov={set:'hall',a:0,b:1,fps:30,f:t=>({slot:4,r:{ft:{rt:-.35,r:.012},r:[0,0,.03]},cam:[[-.05,.80,4.15],[-.13,1.38,0],54]})};
