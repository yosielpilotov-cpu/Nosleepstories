// The film "The House Was Cheap" as numbers: when every shot starts and ends, its camera and its action. Shared by the 3D page and by the compositor. t = film time in seconds.
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,k)=>mix(v,B[0][k],q)),A[1].map((v,k)=>mix(v,B[1][k],q)),mix(A[2],B[2],q)];
const back=v=>{v=cl(v);const c=1.35;return 1+(c+1)*Math.pow(v-1,3)+c*Math.pow(v-1,2);};
export const T={p0:1.86,p1:2.30,zoom:4.42,k:5.72,l:7.48,b:9.14,d:10.90,call:14.30,grid:16.25,six:20.55,st:21.20,dr:23.42,sr:25.72,yo:28.02,live:30.45,look:32.40,wide:34.30,j1:35.42,j2:35.90,j3:36.36,off:36.95,refl:37.45,on:40.80,win:41.35,end:42.70};
export const SHOT={
 yard:{set:'yard',a:0,b:T.k+.42,fps:30,f(t){const A=[[-.10,1.62,14.2],[.02,2.80,0],57],B=[[.02,1.66,13.5],[.06,2.72,0],56],Z=[[.55,1.75,12.9],[.86,2.15,6.95],25],Z2=[[.60,1.78,12.5],[.88,2.23,6.95],24];const C0=[[.72,1.92,11.2],[.90,2.70,6.95],15],C1=[[.72,1.92,10.9],[.90,2.70,6.95],13.5];if(t<T.p1){const q=sm(seg(t,T.p0,T.p1));return {cam:mv(mv(C0,C1,seg(t,0,T.p0)),mv(A,B,t/T.zoom),q)};}return {cam:t<T.zoom?mv(A,B,t/T.zoom):t<T.zoom+.34?mv(B,Z,back((t-T.zoom)/.34)):mv(Z,Z2,seg(t,T.zoom+.34,T.k+.42))};}},
 kitchen:{set:'kitchen',a:T.k,b:T.l+.42,fps:30,f(t){return {cam:mv([[-.10,1.46,5.25],[.50,1.40,0],58],[[.22,1.58,4.55],[.82,1.62,0],52],sm(seg(t,T.k-.3,T.l+.5)))};}},
 living:{set:'living',a:T.l,b:T.b+.42,fps:30,f(t){const q=sm(seg(t,T.l-.3,T.b+.5));return {cam:mv([[-.45,1.40,5.80],[.72,1.42,.3],55],[[.62,1.46,5.45],[.86,1.52,.3],52],q)};}},
 bath:{set:'bath',a:T.b,b:T.d+.42,fps:30,f(t){return {cam:mv([[-.12,1.05,4.75],[.26,1.52,0],58],[[.06,1.78,4.25],[.36,1.78,0],53],sm(seg(t,T.b-.2,T.d+.4)))};}},
 bed:{set:'bed',a:T.d,b:T.call,fps:30,f(t){const q=seg(t,T.d+.5,T.call+.15);return {cam:mv([[.02,1.30,5.45],[.30,1.90,0],60],[[.50,2.12,4.18],[.62,2.62,2.45],31],q*q*(1.6-.6*q))};}},
 call:{set:'mirror',a:T.call,b:T.grid,fps:15,f(t){return {him:null,phone:1,face:'calm',tv:5+.8*Math.sin(t*19),moon:.30,e:1.0,cat:1,tilt:-.17,turn:.05*Math.sin(t*1.3),cam:[[0,1.12,4.25],[0,1.56,1.0],47]};}},
 street:{set:'street',a:T.six-.3,b:T.dr+.1,fps:30,f(t){return {cam:mv([[-.35,1.55,9.2],[.18,2.55,-2],50],[[-.15,1.62,7.7],[.34,2.40,-2],46],sm(seg(t,T.six-.6,T.dr+.6)))};}},
 door:{set:'door',a:T.dr,b:T.sr+.1,fps:30,f(t){return {cam:mv([[.22,1.70,6.8],[.50,1.80,0],50],[[.40,1.78,5.6],[.62,1.92,0],47],sm(seg(t,T.dr-.3,T.sr+.6)))};}},
 stairs:{set:'stairs',a:T.sr,b:T.yo+.1,fps:30,f(t){return {cam:mv([[.16,1.36,2.85],[-.06,3.08,-3.5],56],[[.10,1.60,1.75],[-.10,3.46,-3.5],50],sm(seg(t,T.sr-.3,T.yo+.6)))};}},
 you:{set:'you',a:T.yo,b:T.off+.35,fps:15,f(t){const w=sm(seg(t,30.95,31.70))*(1-sm(seg(t,32.02,32.42))),W=[[.02,2.42,.10],[.0,.36,5.2],62];return {wave:w,lift:sm(seg(t,30.5,31.0))*(1-.5*sm(seg(t,33,34))),turn:t<T.j1?0:t<T.j2?.05:t<T.j3?.16:.16+.42*sm(seg(t,T.j3+.1,T.off+.2)),cam:t<T.j1?W:t<T.j2?[[.02,2.32,.24],[.0,.50,3.7],50]:t<T.j3?[[.02,2.14,.42],[.0,.62,3.3],43]:[[.06,1.94,.74],[.0,.66,3.2],39]};}},
 refl:{set:'mirror',a:T.refl-.2,b:T.on+.15,fps:30,f(t){const s=t>39.45;return {phone:0,face:s?'shock':'calm',up:s?1:0,nod:s?-.10:.02,e:.62*sm(seg(t,T.refl-.1,T.refl+1.0))+.10*sm(seg(t,39,40.2)),eb:.95*sm(seg(t,38.62,39.15)),hk:.06+.62*sm(seg(t,38.95,40.0)),moon:1,cat:0,dim:1-sm(seg(t,39.02,39.75)),cam:mv([[0,1.12,4.25],[0,1.56,1.0],47],[[0,1.16,4.02],[0,1.60,1.0],46],sm(seg(t,T.refl,T.on+.6)))};}},
 end:{set:'yard',a:T.on,b:T.end+.05,fps:30,f(t){const A=[[-.10,1.62,14.2],[.02,2.80,0],57],Z=[[-.9,2.7,12.2],[-1.78,4.30,0],9.5];return {cam:mv(A,Z,back(seg(t,T.win,T.win+.42)))};}},
};
export const still={yard:3.0,kitchen:7.2,living:8.6,bath:10.6,bed:11.4};
