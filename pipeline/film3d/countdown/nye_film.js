// The film "The Countdown" as numbers: shots, cameras, actions. Shared by the 3D page and the compositor.
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=v=>{v=cl(v);return v*v*(3-2*v);},mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a)),mv=(A,B,q)=>[A[0].map((v,k)=>mix(v,B[0][k],q)),A[1].map((v,k)=>mix(v,B[1][k],q)),mix(A[2],B[2],q)];
const back=v=>{v=cl(v);const c=1.35;return 1+(c+1)*Math.pow(v-1,3)+c*Math.pow(v-1,2);};
export const T={hit:2.62,win:4.32,side:7.42,door:10.02,yell:12.62,lock:15.72,st:18.62,mir:21.22,party:24.62,mid:26.10,look:29.80,turn:31.42,no:34.25,beh:35.65,off:36.72,end:38.70};
export const SHOT={
 open:{set:'nye',a:0,b:T.win,fps:30,f(t){const A=[[.12,3.35,4.3],[.10,2.86,0],50],B=[[0,4.15,7.0],[0,3.02,0],55],Z=[[.08,3.05,3.9],[.16,2.92,.7],27];return {cam:t<T.hit?mv(A,B,sm(seg(t,.0,1.7))):mv(B,Z,back(seg(t,T.hit,T.hit+.36))-.0+.06*seg(t,T.hit+.36,T.win))};}},
 win:{set:'win',a:T.win,b:T.side,fps:15,f(t){return {cam:mv([[-.10,1.62,6.8],[.0,1.90,0],46],[[.22,2.0,4.7],[.10,2.22,0],42],sm(seg(t,T.win-.4,T.side+.5)))};}},
 side:{set:'side',a:T.side,b:T.door,fps:15,f(t){return {cam:mv([[-.5,2.9,7.6],[.10,1.45,0],50],[[-.1,2.6,6.0],[.42,1.72,0],47],sm(seg(t,T.side-.4,T.door+.5)))};}},
 door:{set:'door5',a:T.door,b:T.yell,fps:15,f(t){return {cam:mv([[.20,1.70,7.0],[.55,1.75,0],50],[[.55,1.75,5.5],[.80,1.88,0],48],sm(seg(t,T.door-.4,T.yell+.5)))};}},
 yell:{set:'nye',a:T.yell,b:T.lock,fps:15,f(t){return {you:1,pos:{p:[.95,0,t<14.25?-.6:1.5],s:1.05,hx:.06,ry:-.05},cam:mv([[.0,1.62,7.4],[.10,1.72,0],46],[[-.02,1.66,6.8],[.06,1.80,0],46],seg(t,T.yell,T.lock))};}},
 lock:{set:'lock',a:T.lock,b:T.st,fps:30,f(t){return {q:sm(seg(t,17.10,17.28)),cam:mv([[.55,1.72,2.5],[-.05,1.52,0],50],[[.30,1.56,1.55],[.08,1.44,0],42],sm(seg(t,T.lock-.2,17.5)))};}},
 stairs:{set:'stairs2',a:T.st,b:T.mir,fps:15,f(t){return {cam:mv([[.16,1.36,2.85],[.10,2.98,-3.5],56],[[.14,1.70,1.3],[.12,3.42,-3.5],50],sm(seg(t,T.st-.3,T.mir+.6)))};}},
 mirror:{set:'mirror1',a:T.mir,b:T.party,fps:30,f(t){return {q:seg(t,22.95,23.45),eyes:.95*sm(seg(t,23.75,24.3)),drip:seg(t,23.5,24.6),cam:mv([[.0,1.55,3.5],[0,1.60,0],46],[[.05,1.74,2.35],[.03,1.78,0],44],sm(seg(t,T.mir-.2,T.party+.3)))};}},
 party:{set:'nye',a:T.party,b:T.mid,fps:30,f(t){return {jump:1,pack:1,pos:{p:[0,-60,0]},cam:mv([[0,4.4,8.4],[0,3.2,0],58],[[0,4.6,7.6],[0,3.3,0],57],seg(t,T.party,T.mid))};}},
 quiet:{set:'nye',a:T.mid,b:T.look,fps:15,f(t){return {still:1,fw:0,pack:1,pos:{p:[0,-60,0]},cam:mv([[0,4.6,7.6],[0,3.3,0],57],[[0,4.4,6.6],[0,2.7,0],54],seg(t,T.mid,T.look))};}},
 look:{set:'nye',a:T.look,b:T.end,fps:15,f(t){const s=t>=T.turn;return {still:1,fw:0,pack:1,turn:s,pos:{p:[0,-60,0]},cam:s?mv([[0,4.9,8.0],[0,1.6,0],50],[[0,4.5,6.9],[0,1.55,0],47],sm(seg(t,T.turn,T.off))):[[0,5.0,8.6],[0,1.9,0],54]};}},
 face:{set:'face',a:T.no,b:T.off+.1,fps:15,f(t){return {e:1,cam:mv([[0,1.95,5.0],[.08,2.10,.8],46],[[.06,2.2,3.9],[.16,2.45,.8],42],sm(seg(t,T.no,T.off)))};}},
};
