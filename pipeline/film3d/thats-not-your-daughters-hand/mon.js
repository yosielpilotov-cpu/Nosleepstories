// The face: three mouths, no eyes. Sculpted and lit in face/smiles.py as a set of states; this picks one for every frame.
const A={};let M;const cl=x=>Math.max(0,Math.min(1,x)),rnd=n=>{const q=Math.sin(n*127.1+3.7)*43758.5453;return q-Math.floor(q);},near=(L,v)=>L.reduce((b,x,i)=>Math.abs(x-v)<Math.abs(L[b]-v)?i:b,0);
export async function loadFace(load){M=await fetch('sp/meta.json').then(r=>r.json());await Promise.all(M.f.map(async k=>{A[k]=await load(`sp/${k}.png`);}));}
// drawn upright at 0,0 = bridge of the nose. rot: how far the caller has turned it.
// open: the main mouth 0..1, sq: how hard it is squeezing (the grins stretch), yaw: 0..1 turned to the right of the screen, el/er: the two mouths in the sockets
export function face(c,o={}){const v=Math.cos(o.rot||0)<-.15?'i':'u',op=Math.max(0,o.open||0),sq=Math.max(0,o.sq||0),p=op+sq*(op>.9?.42:.48),yaw=Math.round(cl(o.yaw||0)*3);
 let e=p<.05?0:p<.42?.5:p<1.05?1:1.3,el=o.el??e,er=o.er??e;
 // small twitches: long stillness, then one corner of the face moves for two or three frames
 if(o.t!=null&&!yaw){const k=Math.floor(o.t/.46),f=o.t/.46-k;if(rnd(k)<.55&&f<.22){const d=rnd(k+50)<.5?.5:-.5;if(rnd(k+90)<.5)el+=d;else er+=d;}}
 let j=near(M.lv,p);if(v==='i')j=Math.min(j,7);const E=x=>{let q=near(M.ev,x);if(v==='i')q=Math.min(q,2);if(yaw)q=v==='i'?Math.max(1,q):Math.min(1,q);return q;};if(yaw&&v==='u')j=Math.min(j,2);
 const a=A[`${v}${j}_${E(el)}_${yaw}`],b=A[`${v}${j}_${E(er)}_${yaw}`],m=M.m[v],z=380/m.S,W=m.W,H=m.H,X=-W/2,Y=-m.T*m.S;c.save();c.scale(z,z);
 if(a===b||yaw)c.drawImage(a,X,Y);else{c.drawImage(a,0,0,W/2,H,X,Y,W/2,H);c.drawImage(b,W/2,0,W/2,H,0,Y,W/2,H);}c.restore();}
