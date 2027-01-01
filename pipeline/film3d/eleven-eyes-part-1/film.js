// "It Has Eleven Eyes", part 1 of 3. Every shot is a pure function of t.
import {S,L,use,fill,clip,lg,rg,out,ink,rim,form,path,mix,rnd,cl,sm} from './ink.js';import {limb,hand,INK} from './man.js';import {grip as fist} from './calm.js';import {grip} from './thing.js';import {face,ecu,loadFace,loadBig} from './mon.js';import {kid} from './kid.js';
const W=1080,H=1920,TAU=Math.PI*2;export const DUR=71.5;
const mk=(w=W,h=H)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k;};
const nz=(t,s)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return mix(rnd(i+s*57.3),rnd(i+1+s*57.3),u)*2-1;};
const kf=(t,...K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return mix(K[i-1][1],K[i][1],sm(K[i-1][0],K[i][0],t));return K[K.length-1][1];};
const P1=(...a)=>S(...a.map(p=>[p[0],p[1],1]));
let B={},GR,TX,LY,L2,ENV={};export const setEnv=e=>ENV=e;const env=(k,t)=>{const a=ENV[k];if(!a)return 0;const f=t*24,i=Math.floor(f);return mix(a[i]||0,a[i+1]||0,f-i);};
const blur=(k,b)=>{const o=mk(k.width,k.height),x=o.getContext('2d');x.filter=`blur(${b}px)`;x.drawImage(k,-b,-b,k.width+2*b,k.height+2*b);return o;};
const at=(c,x,y,s,r,f)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore();};
function grainy(x,s,n,a,b){clip(s,()=>{for(let i=0;i<n;i++){const X=rnd(i)*1300-60,Y=rnd(i+50)*2200-40;ink([[X,Y],[X+3,Y+60+150*rnd(i+9)]],1.5+4*rnd(i+3),i%3?a:b,.3,0);}});}
function flame(t,k=0,frz=0){const v=1-frz,h=(nz(t*7+k*9,1)*.5+nz(t*13+k*5,2)*.35+nz(t*2.1+k,3)*.5)*v,s=(nz(t*3.3+k*4,4)*.8+nz(t*9+k,5)*.4)*v;return{h,s,b:.92+.16*h};}
const glow=(c,x,y,r,a,rgb)=>{const e=c.createRadialGradient(x,y,0,x,y,r);e.addColorStop(0,`rgba(${rgb},${a})`);e.addColorStop(.5,`rgba(${rgb},${a*.3})`);e.addColorStop(1,`rgba(${rgb},0)`);c.fillStyle=e;c.fillRect(x-r,y-r,2*r,2*r);};
const reset=c=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';};
function bgd(c,im,x,y,s,dim=0,fx=1){c.save();c.translate(540+x,960+y);c.scale(s*fx,s);c.drawImage(im,-im.width/2,-im.height/2);c.restore();if(dim){c.fillStyle=`rgba(2,5,9,${dim})`;c.fillRect(0,0,W,H);}}
function layer(f){const l=LY.getContext('2d');reset(l);l.clearRect(0,0,W,H);use(l);f(l);reset(l);return l;}
function tex(l,x,y,s,a=.9){l.globalCompositeOperation='source-atop';l.globalAlpha=a;s=Math.max(.6,s);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)l.drawImage(TX,x-540*s+i*1080*s,y-960*s+j*1920*s,1080*s,1920*s);l.globalAlpha=1;}
function dust(c,t,fx,fy,R,frz=0){for(let i=0;i<54;i++){const d=rnd(i+3),near=d>.86,x=(rnd(i)*1200-60+nz(t*.25+i,60)*40+t*(6+8*d))%1200-40,y=((rnd(i+40)*2000-40-t*(5+16*d)+nz(t*.3+i,61)*30)%1980+1980)%1980-30,r=near?7+9*d*rnd(i+8):1+2.4*d,l=Math.exp(-Math.hypot(x-fx,y-fy)/R);c.globalAlpha=near?.05+.10*l:.10+.55*l;c.fillStyle=l>.25?'#ffd59a':'#b4d4e6';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.globalAlpha=1;}
function finish(c,t,v=.8,cx=540,cy=900){reset(c);{const p=power(t),a=p<.1?.975:(1-p)*.62;if(a>.005){c.fillStyle=`rgba(1,5,5,${a})`;c.fillRect(0,0,W,H);}}const g=c.createRadialGradient(cx,cy,520,540,960,1240);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(1,2,6,${v})`);c.fillStyle=g;c.fillRect(0,0,W,H);c.save();c.scale(2,2);c.drawImage(GR[Math.floor(t*24)%5],0,0);c.restore();}
function watcher(c,x,y,h,a){use(c);c.save();c.globalAlpha=a;c.translate(x,y);c.scale(h/1000,h/1000);fill(S([-40,-960],[0,-1000],[40,-960],[42,-890],[22,-850],[30,-820],[90,-770],[84,-500],[110,-250],[96,-40],[78,-30],[84,-260],[56,-520],[50,-420],[44,0,1],[10,0,1],[4,-380],[-4,-380],[-12,0,1],[-46,0,1],[-50,-420],[-56,-520],[-84,-260],[-78,-30],[-96,-40],[-110,-250],[-84,-500],[-90,-770],[-30,-820],[-22,-850],[-42,-890]),'#07080c');c.restore();}
const jerk=(t,d,...K)=>{let v=K[0][1];for(let i=1;i<K.length;i++)v=mix(v,K[i][1],back2((t-K[i][0])/d));return v;};const back2=u=>{u=cl(u);return 1+2.4*(u-1)**3+1.4*(u-1)**2;};
// light the layer from one flame: warm near it, night far from it
function lit(l,fx,fy,R,f,a=.84){l.globalCompositeOperation='source-atop';let g=l.createRadialGradient(fx,fy,30,fx,fy,R*(1+f.h*.06));g.addColorStop(0,'rgba(255,196,110,.16)');g.addColorStop(.38,`rgba(30,18,18,${.06-f.h*.03})`);g.addColorStop(.72,`rgba(6,10,20,${a*.5-f.h*.06})`);g.addColorStop(1,`rgba(2,5,12,${a})`);l.fillStyle=g;l.fillRect(0,0,W,H);g=l.createRadialGradient(fx,fy,0,fx,fy,R*.55);g.addColorStop(0,`rgba(255,190,100,${.24*f.b})`);g.addColorStop(1,'rgba(255,150,60,0)');l.fillStyle=g;l.fillRect(0,0,W,H);l.globalCompositeOperation='source-over';}
function stamp(c,dx=22,dy=26,a=.45,b=22){c.save();c.globalAlpha=a;c.filter=`blur(${b}px) brightness(0)`;c.drawImage(LY,dx,dy);c.restore();c.drawImage(LY,0,0);}
function head(l,x,y,s,r,o){at(l,x,y,s,r,()=>face(l,{rot:r,...o}));}

// ---------- the lamp is running out
const power=t=>{if((t>25.86&&t<26.34)||t>71.0)return .03;let p=kf(t,[0,1],[21,1],[30,.94],[48,.88],[62,.80],[64.5,.74],[70.5,.80]);const k=Math.floor(t*13);if(rnd(k+3)<.035+.0012*t)p*=.70;if(t>25.3&&t<25.86)p*=rnd(k*3)<.5?.45:1;if(t>26.34&&t<26.9)p*=rnd(k*5)<.35?.6:1;if(t>63.1&&t<64.6)p*=rnd(k*7)<.3?.6:1;return p;};
const swing=t=>.5+.46*Math.tanh(2.4*Math.sin(t*1.55+.9));
const AM='#ffb765',YOU={l:'#cf9a70',m:'#8a5747',d:'#4b2e30',x:'#22141a',h:'#f4cf9c'},FR={l:'#9a6446',m:'#5d372f',d:'#38222a',x:'#1c1119',h:'#dca06c',lip:'#7a3f3c'},HC={l:'#b3a78b',m:'#776e5b',d:'#4a463d',x:'#1c1917',h:'#cabd9d'};
const zig=(a,b,n)=>Array.from({length:n},(_,i)=>mix(a,b,i/(n-1)));
function room(){const k=mk(1400,2200),x=k.getContext('2d');use(x);x.fillStyle=lg(0,0,0,2200,'#16231f','#2c463c','#1a2a25');x.fillRect(0,0,1400,2200);
 for(let r=0;r<16;r++)for(let q=0;q<14;q++){const X=q*104-10,Y=r*104-20,v=rnd(r*31+q*7),b=rnd(r*17+q*3+5);const s=P1([X+4,Y+4],[X+100,Y+4],[X+100,Y+100],[X+4,Y+100]);fill(s,v<.06?'#0c1412':['#35544a','#2f4c42','#3a5b4f','#2b453c'][Math.floor(b*4)]);if(v>.06){x.fillStyle='#8fc0a81c';x.fillRect(X+8,Y+7,86,7);x.fillStyle='#00000038';x.fillRect(X+4,Y+88,96,12);}if(v>.86)ink([[X+10,Y+20+60*b],[X+46,Y+50],[X+92,Y+30+50*rnd(r+q)]],4,'#0d1714',.3,0);}
 // damp running down, rust
 for(let i=0;i<34;i++){const X=rnd(i+2)*1400,Y=rnd(i+40)*900,l=200+700*rnd(i+9),w=14+50*rnd(i+5),g=x.createLinearGradient(0,Y,0,Y+l);g.addColorStop(0,i%3?'#08100d90':'#5a301860');g.addColorStop(1,'#0000');x.fillStyle=g;x.beginPath();x.ellipse(X,Y+l/2,w,l/2,0,0,TAU);x.fill();}
 // pipes
 for(const [X,w] of [[120,46],[196,28]]){const p=P1([X-w/2,-20],[X+w/2,-20],[X+w/2,1640],[X-w/2,1640]);fill(p,lg(X-w/2,0,X+w/2,0,'#4a3a2c','#8b6a48','#2a201b'));grainy(x,p,90,'#2a150c','#b07a48');out(p,10);for(const Y of [300,820,1340]){const f=P1([X-w*.75,Y],[X+w*.75,Y],[X+w*.75,Y+36],[X-w*.75,Y+36]);fill(f,'#5c4936');out(f,8);}}
 // a doorway, and a corridor behind it
 const d=P1([950,640],[1290,640],[1290,1660],[950,1660]);fill(d,lg(950,640,1290,1660,'#16302c','#0a1513'));clip(d,()=>{x.fillStyle=rg(1120,1010,420,'#7fb59a90','#1c3a3200');x.fillRect(900,600,500,1100);fill(P1([1010,780],[1230,780],[1230,1560],[1010,1560]),'#4f7d6a');fill(P1([1010,1560],[1230,1560],[1290,1660],[950,1660]),'#2d4a40');x.fillStyle=rg(1120,1000,260,'#b5e0c4a0','#4f7d6a00');x.fillRect(900,640,400,900);});out(d,20,'#0a1210');ink([[950,640],[1290,640]],16,'#4a6a5c',1,1);
 const f=P1([-10,1640],[1410,1640],[1410,2210],[-10,2210]);fill(f,lg(0,1640,0,2200,'#22332c','#0c1512'));for(let i=0;i<11;i++)ink([[150+i*110,1644],[-700+i*280,2200]],6,'#0a1210',1,1);for(const Y of [1730,1860,2040])ink([[0,Y],[1400,Y]],6,'#0a1210',1,1);ink([[0,1640],[1400,1640]],14,'#0a1210',1,1);
 x.fillStyle='#04080760';x.beginPath();x.ellipse(820,1900,300,60,0,0,TAU);x.fill();return k;}
export async function init(load){await loadFace(load);await loadBig(load);const r=room();B.room=[2,9,20].map(b=>blur(r,b));
 const noise=(s,a)=>{const k=mk(540,960),x=k.getContext('2d'),d=x.createImageData(540,960);let q=s*7919+1;for(let i=0;i<d.data.length;i+=4){q=(q*16807)%2147483647;const v=q/2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=v>.5?255:0;d.data[i+3]=Math.abs(v-.5)*a;}x.putImageData(d,0,0);return k;};
 TX=noise(9,26);GR=[1,2,3,4,5].map(s=>noise(s,24));LY=mk();}
// the layer, with the bold ink contour of this style
function inkstamp(c,w=7,dx=-20,dy=-16,a=.5){c.save();c.globalAlpha=a;c.filter='blur(26px) brightness(0)';c.drawImage(LY,dx,dy);c.globalAlpha=1;c.filter='brightness(0)';for(let i=0;i<8;i++){const q=i*TAU/8;c.drawImage(LY,Math.cos(q)*w,Math.sin(q)*w);}c.filter='contrast(1.16) saturate(1.16) brightness(1.06)';c.drawImage(LY,0,0);c.restore();}
const sway=(t,k=0)=>[nz(t*.5,50+k)*8,nz(t*.43,52+k)*9];
// ---------- pieces
// body: nothing but dark cloth and a sewn neck
function body(l,x,y,s,r){at(l,x,y,s,0,()=>{const cx=-Math.sin(r)*330,nk=limb([[cx*.9,210],[cx*.6,470],[0,820]],[178,170,290],0);fill(nk,'#4b4236');form(nk,34,0,'#2a2620');form(nk,-20,0,'#37312a');clip(nk,()=>{for(const q of [-30,38])ink([[cx*.8+q*.5,430],[cx*.5+q*.9,560],[q*.7,740]],11,'#2a2620',.1,.1);for(const Y of [640,672])ink([[-90,Y],[0,Y+22],[92,Y-4]],6,'#2a2620',.1,.1);l.fillStyle=lg(0,330,0,560,'#050605f0','#05060500');l.fillRect(-300,200,600,400);});for(let i=0;i<8;i++){const X=-74+i*21+cx*.45;ink([[X,540+i*5],[X+6,578+i*5]],7,'#120d0b',.6,.6);}ink([[-84+cx*.45,554],[cx*.45,578],[84+cx*.45,594]],8,'#1d1310',.5,.5);out(nk,16);
 const b=S([-120,600],[-70,660],[0,690],[80,665],[130,600],[300,700],[520,800],[700,1100],[820,2300,1],[-820,2300,1],[-700,1100],[-520,800],[-300,700]);fill(b,lg(0,600,0,1500,'#101715','#040706'));clip(b,()=>{for(const P of [[[-110,640],[-170,1000],[-120,1500]],[[110,640],[150,1000],[230,1500]],[[-300,710],[-420,1000],[-380,1500]],[[320,710],[430,1000],[420,1500]],[[0,700],[20,1000],[-20,1500]]])ink(P,20,'#050807',.2,.2);for(const P of [[[-80,660],[-120,1000],[-70,1400]],[[150,660],[190,1000],[270,1400]]])ink(P,9,'#1f2c27',.1,0);});out(b,20);rim(b,[-.3,-1],8,'#7d5a35',12,.45);});}
function head2(l,t,x,y,s,r,o){at(l,x,y,s,r,()=>face(l,{t,li:o.li??swing(t),...o}));}
function key(l,x,y,s,r,kind){at(l,x,y,s,r,()=>{const K=kind?{l:'#7f8e92',m:'#47545a',h:'#d5e4e6',d:'#232b2f'}:{l:'#c0893c',m:'#7a4f24',h:'#ffe09a',d:'#3c2413'};
 const ring=(rx,ry,y0,w)=>{for(const [W2,col,o] of [[w+20,INK,0],[w,K.l,0],[w*.42,K.m,5],[w*.16,K.h,-5]]){l.lineWidth=W2;l.strokeStyle=col;l.beginPath();l.ellipse(o,y0,rx,ry,0,0,TAU);l.stroke();}};
 const sh=P1([-13,70],[13,70],[13,330],[-13,330]);const bt=kind?P1([8,236],[70,236],[70,262],[40,262],[40,280],[78,280],[78,312],[8,312]):P1([8,226],[74,226],[74,312],[52,312],[52,258],[36,258],[36,312],[8,312]);
 for(const s2 of [bt,sh]){out(s2,18,INK,[0,0],1);}for(const s2 of [bt,sh]){fill(s2,K.l);form(s2,-9,-4,K.m);}ink([[-6,80],[-6,322]],5,K.h,.6,.3);ring(kind?40:54,kind?56:44,10,22);const co=P1([-22,62],[22,62],[22,84],[-22,84]);fill(co,K.l);form(co,0,-8,K.m);out(co,9);});}
// one of its hands, holding a key up by its cord. They don't match either.
function keyHand(l,x,y,s,side,t,o={}){const K=HC,w=nz(t*.9,side+9)*.05+(o.sw||0);at(l,x,y,s,0,()=>{const sl=limb([[side*560,700],[side*330,330],[side*150,70]],[330,250,170],0);fill(sl,'#18211e');form(sl,side*40,0,'#0a0f0d');clip(sl,()=>{for(let i=0;i<4;i++)ink([[side*(150+i*40),60+i*50],[side*(300+i*50),330+i*40],[side*(520+i*40),660+i*40]],9,'#050807',.3,.3);});out(sl,20);rim(sl,[-side*.4,-1],10,'#c98a4c',12,.4);const wr=limb([[side*190,110],[side*110,44]],[104,112],0);fill(wr,K.m);out(wr,16);for(let i=0;i<5;i++)ink([[side*160-26+i*13,48+i*17],[side*160-4+i*13,36+i*17]],7,'#15100e',1,1);
  const q=w;ink([[6,30],[6+Math.sin(q)*90,140],[6+Math.sin(q)*190,200]],11,INK,1,1);ink([[6,30],[6+Math.sin(q)*90,140],[6+Math.sin(q)*190,200]],5,'#a08a66',1,1);key(l,6-Math.sin(q)*-200,236,1.02,-q*1.2,side>0?1:0);
  {const th=limb([[side*118,60],[side*88,138],[side*14,166]],[62,54,36],.7);fill(th,K.l);form(th,side*-8,-12,K.m);for(const d of [-7,3,13])ink([[side*(80+d),118],[side*(84+d),134],[side*(80+d),150]],4,K.d,0,0);out(th,15);rim(th,[-.3,.8],7,AM,8,.4);}grip(l,{w:150,side,skin:K,sq:o.sq||0,op:o.op||[0,0,0,0],gap:54});});}
function chain(l,P,s){const C=L(...P);let d=0,n=0;for(let i=1;i<C.length;i++){const a=C[i-1],b=C[i];d+=Math.hypot(b[0]-a[0],b[1]-a[1]);if(d>=26*s){d=0;const an=Math.atan2(b[1]-a[1],b[0]-a[0]);l.save();l.translate(b[0],b[1]);l.rotate(an);const e=n++%2;for(const [w,col] of [[17*s,INK],[9*s,'#5f6b6a'],[3*s,'#c8cfc0']]){l.lineWidth=w;l.strokeStyle=col;l.beginPath();if(e){l.moveTo(-15*s,0);l.lineTo(15*s,0);}else l.ellipse(0,0,18*s,10*s,0,0,TAU);l.stroke();}l.restore();}}}
function lockd(l,x,y,s,r){at(l,x,y,s,r,()=>{for(const [w,col] of [[40,INK],[22,'#6b7674'],[7,'#cdd6c8']]){l.lineWidth=w;l.strokeStyle=col;l.beginPath();l.arc(0,-40,46,Math.PI,0);l.lineTo(46,0);l.moveTo(-46,-40);l.lineTo(-46,0);l.stroke();}const b=S([-84,-20,1],[84,-20,1],[92,60],[70,130],[0,150],[-70,130],[-92,60]);fill(b,lg(-80,0,80,140,'#a07a42','#4d3419'));grainy(l,b,40,'#2a190d','#d9aa64');out(b,16);rim(b,[-.5,.8],9,AM,11,.4);l.fillStyle=INK;l.beginPath();l.arc(0,48,17,0,TAU);l.fill();fill(P1([-9,52],[9,52],[14,96],[-14,96]),INK);});}
// your arm on the arm of the chair, shackled
function myArm(l,x,y,s,q,t,o){const j=(o.pull||0)*Math.sin(t*33)*5;at(l,x,y,s,q*-.10,()=>{const w=P1([-120,-60],[120,-60],[170,900],[-170,900]);fill(w,lg(-130,0,130,0,'#3a281e','#6a4a32','#2a1b15'));grainy(l,w,90,'#180e0a','#9a7048');out(w,20);rim(w,[-.2,-1],10,AM,12,.5);
  const fa=limb([[j,640],[j,300],[j,120]],[210,180,128],0);fill(fa,YOU.l);form(fa,q*34,0,YOU.m);out(fa,17);const sl=S([-116+j,400,1],[0,374],[116+j,400,1],[160,1000,1],[-160,1000,1]);fill(sl,'#6b3f3a');form(sl,q*40,0,'#3c2226');clip(sl,()=>{for(let i=0;i<5;i++)ink([[-90+i*44,410],[-110+i*54,640],[-140+i*68,960]],9,'#2a161a',0,.4);});out(sl,17);
  at(l,j,40,1.12,0,()=>(q<0?l.scale(-1,1):0)||hand(l,{sk:YOU,palm:false,nails:true,len:1+.12*(o.reach||0),spread:.9+.3*(o.pull||0),curl:[.1,.22+(o.pull||0)*.3,.16+(o.pull||0)*.34,.18+(o.pull||0)*.3,.26+(o.pull||0)*.3],li:[-.6,-.6],rd:[0,-1],rc:AM}));
  const cf=S([-96,176,1],[0,150],[96,176,1],[100,262,1],[0,286],[-100,262,1]);fill(cf,lg(-96,0,96,0,'#39423f','#93a09a','#2c3330'));grainy(l,cf,26,'#5a3018','#c9d4c6');out(cf,17);ink([[-88,188],[0,163],[88,188]],6,'#dfe8da',.3,.3);for(const X of [-72,72]){l.fillStyle='#1c2220';l.beginPath();l.arc(X,220,10,0,TAU);l.fill();}});
 }
// both your arms on the chair: one chain from cuff to cuff, one padlock. Used in every shot.
function bound(l,t,o){at(l,o.x??540,o.y,o.s,0,()=>{const d=o.dx||300,w=d-62,p=o.pull||0;for(const q of [-1,1])myArm(l,q*d,0,1,q,t,{pull:p,reach:o.reach});chain(l,[[-w,222],[-w*.5,286-p*14],[0,312-p*22],[w*.5,286-p*14],[w,222]],1.7);lockd(l,0,362-p*22,.72,.04*Math.sin(t*2)+p*.06*Math.sin(t*30));});}
function bulb(c,l,x,y,s,r,p){at(l,x,y,s,r,()=>{ink([[0,-1700],[0,-150]],18,INK,1,1);ink([[-3,-1700],[-3,-150]],7,'#3f4a45',1,1);const so=P1([-44,-170],[44,-170],[52,-70],[-52,-70]);fill(so,lg(-44,0,44,0,'#2c221a','#8a6a40','#2a1d14'));out(so,15);for(const Y of [-140,-115,-92])ink([[-48,Y],[48,Y]],6,'#1c130d',1,1);const g=S([-46,-74,1],[-60,-20],[-112,60],[-96,160],[0,206],[96,160],[112,60],[60,-20],[46,-74,1]);l.globalAlpha=.95;fill(g,rg(0,60,150,p>.1?'#fff4cf':'#2b332f',p>.1?'#ffb54a':'#18201d'));l.globalAlpha=1;out(g,13,'#2b1607');ink([[-16,-60],[-20,40],[-34,70],[-14,48],[0,74],[14,48],[34,70],[20,40],[16,-60]],6,p>.1?'#fffdf0':'#57625c',1,1);ink([[-78,70],[-66,130],[-30,168]],9,'#ffffffb0',0,0);});}
const BH=(c,x,y,r,a)=>{reset(c);c.globalCompositeOperation='screen';glow(c,x,y,r,a,'196,118,44');glow(c,x,y,r*.4,a*.7,'255,196,110');reset(c);};
// slow mouth: the voice smoothed over a third of a second, so it stretches open and sinks shut
const env2=t=>{let a=0,b=0;for(let i=-9;i<=9;i++){const w=Math.exp(-i*i/22);a+=w*env('c',t+i/24);b+=w;}return cl(a/b*1.0,0,.72);};
// ---------- shots
const pulse=(t,a)=>sm(a,a+.13,t)*(1-sm(a+.34,a+.58,t));
// its face, close
function close(c,t,o){const [hx,hy]=sway(t),s=o.s,x=(o.x??540)+hx,y=Math.min(o.y??800,1500-455*s)+hy,r=(o.r||0)+nz(t*.35,7)*.012,f=flame(t,1),li=swing(t),fx=mix(180,900,li),fy=o.fy??1560;reset(c);bgd(c,B.room[2],hx*.3+(o.bx||0),hy*.3,1.3,.42);BH(c,fx,fy,1200,.36*f.b);
 const l=layer(l=>{if(!o.nobody)body(l,x,y,s,r);head2(l,t,x,y,s,r,{mo:env2(t),...o.f});});lit(l,fx,fy,2000,f,.34);tex(l,x,y,s,.7);reset(c);inkstamp(c,8);if(o.over){const g=layer(o.over);lit(g,fx,fy,1500,f,.5);tex(g,540,1300,1);reset(c);inkstamp(c,3);}BH(c,fx,fy+160,700,.15*f.b);dust(c,t,fx,fy,620);finish(c,t,.86);}
// your wrists, and it leaning over you
function pov(c,t,u){const [hx,hy]=sway(t,3),f=flame(t,2),p=kf(u,[1.2,0],[1.45,1],[2.3,1],[2.6,.1],[2.75,.9],[3.3,.5]);close(c,t,{s:1.0,y:455+kf(u,[0,-30],[3.3,25]),r:-.05,nobody:0,f:{look:[0,.62],open:1},fy:1250,over:l=>bound(l,t,{x:540+hx,y:1075+hy,s:1,pull:p})});}
const FHC={d:'#141014',m:'#2b2023',l:'#5a4038'};
function friend(l,t,x,y,s,o){at(l,x,y,s,o.r||0,()=>{const b=S([-130,300],[0,350],[130,300],[330,380],[440,620],[480,1700,1],[-480,1700,1],[-440,620],[-330,380]);fill(b,'#3f6a72');form(b,o.q?-60:60,0,'#213c46');clip(b,()=>{for(const P of [[[-60,360],[-90,620],[-60,1000]],[[150,350],[190,650],[150,1000]],[[-330,500],[-280,800],[-340,1100]]])ink(P,16,'#162a33',.1,.1);});out(b,20);rim(b,[-.5,-.8],11,AM,12,.4);const hd=S([-190,250],[0,330],[190,250],[240,330],[120,440],[0,470],[-120,440],[-240,330]);fill(hd,'#2f535c');out(hd,16);at(l,Math.sin(t*31)*1.6*(o.sh||0),Math.sin(t*27)*1.4*(o.sh||0),1,nz(t*.4,31)*.02,()=>kid(l,{skin:FR,hair:'cap',cap:['#c08a2c','#7d5219','#e0ad4a'],hc:FHC,light:-1,warm:AM,blush:'30',...o.f}));});}
function bars(l,X0,X1,n,y0,y1,w,skip){for(let i=0;i<n;i++){if(skip&&skip(i))continue;const X=mix(X0,X1,i/(n-1)),b=P1([X-w/2,y0],[X+w/2,y0],[X+w/2,y1],[X-w/2,y1]);fill(b,lg(X-w/2,0,X+w/2,0,'#c08a58','#5b4a3e','#1b1614'));grainy(l,b,16,'#2a150c','#d59a62');out(b,w*.3);}}
function pointArm(l,x,y,s,e){at(l,x,y,s,0,()=>{const a=limb([[150,170],[60,70],[-90*e,10]],[170,136,96],0);fill(a,'#3f6a72');form(a,0,-26,'#213c46');out(a,17,INK,[.7,-.5],.45,(x,y)=>x<70);for(const q of [0,1])ink([[20-q*50,20],[40-q*60,70],[30-q*50,120-q*20]],9,'#162a33',.1,.1);at(l,-90*e-34,8,1.12,-1.57,()=>l.scale(-1,1)||hand(l,{sk:FR,palm:false,spread:.25,len:1.1,curl:[.7,0,1,1,1],li:[.3,-.6],rd:[-.7,-.3],rc:AM}));});}
function cage(c,t,u,o){const [hx,hy]=sway(t,6),f=flame(t,3),z=o.z,li=swing(t),fx=mix(60,240,li),fy=520;reset(c);bgd(c,B.room[0],(o.bx||0)+hx*.5,hy*.5+(o.by||0),z,.10);
 if(o.w){c.save();c.translate(540+(o.bx||0)+hx*.5,960+hy*.5);c.scale(z,z);c.filter='blur(5px)';watcher(c,1120-700,1560-1100,720,o.w);c.restore();}
 BH(c,fx,fy,1100,.5*f.b);const X=o.x+hx,Y=o.y+hy,s=o.s;
 const l=layer(l=>{at(l,X,Y,s,0,()=>{const bk=P1([-360,-560],[360,-560],[360,700],[-360,700]);l.globalAlpha=.55;fill(bk,'#050a09');l.globalAlpha=1;bars(l,-320,320,7,-540,690,16);l.save();l.beginPath();l.rect(-420,-900,840,1600);l.clip();friend(l,t,-10,-60,.72,{f:o.f,sh:o.sh});l.restore();
   bars(l,-370,370,7,-580,720,30,o.skip);const top=P1([-420,-640],[420,-640],[420,-570],[-420,-570]),bo=P1([-430,690],[430,690],[430,770],[-430,770]);for(const q of [top,bo]){fill(q,'#6a5442');grainy(l,q,50,'#2a150c','#d59a62');out(q,18);rim(q,[-.3,-1],9,AM,10,.5);}
   for(const q of [-1,1])if(!(o.pt&&q<0))at(l,q*124+2,250+q*14,.62,0,()=>fist(l,FR,{rim:AM}));if(o.pt)pointArm(l,-190,230,.9,o.pt);lockd(l,374,90,.78,Math.sin(t*2)*.05);
});});
 lit(l,fx,fy,1700,f,.66);tex(l,X,Y,s);reset(c);inkstamp(c,4,24,16);const b=layer(l=>bulb(c,l,fx,fy-130,.62,(li-.42)*.3,power(t)));reset(c);c.drawImage(LY,0,0);BH(c,fx,fy,520,.8*f.b*power(t));dust(c,t,fx,fy,640);finish(c,t,.82);}
// it holds them both up
function keys(c,t,o){const [hx,hy]=sway(t,9),f=flame(t,1),s=(o.s||1.02)*1.2,x=540+hx,y=(o.y??640)+hy,r=(o.r||0)+nz(t*.35,7)*.012,li=swing(t),fx=mix(240,840,li),fy=1560;reset(c);bgd(c,B.room[1],hx*.3-40,hy*.3,1.15,.34);BH(c,fx,fy,1250,.40*f.b);
 const l=layer(l=>{body(l,x,y,s,r);head2(l,t,x,y,s,r,{mo:env2(t),...o.f});});lit(l,fx,fy,1900,f,.38);tex(l,x,y,s,.7);reset(c);inkstamp(c,7);
 const g=layer(l=>{if(o.hands)bound(l,t,{x:540+hx,y:o.hands+hy,s:.85,dx:388,pull:0,reach:o.reach||0});keyHand(l,o.lx+hx*1.3,o.ly+hy*1.3,o.ls||.86,-1,t,{sw:o.lw});keyHand(l,o.rx+hx*1.3,o.ry+hy*1.3,o.rs||.86,1,t,{sw:o.rw});});lit(g,fx,fy,1500,f,.34);tex(g,540,1100,1);reset(c);inkstamp(c,3);BH(c,fx,fy+240,700,.14*f.b);dust(c,t,fx,fy,620);
 if(o.card){finish(c,t,.7);card(c,t,o);}else finish(c,t,.8);}
function badge(c,x,y,s,ch,col){if(s<=0)return;at(c,x,y,s,0,()=>{c.fillStyle=CI;c.beginPath();c.arc(0,0,96,0,TAU);c.fill();c.fillStyle=col;c.beginPath();c.arc(0,0,82,0,TAU);c.fill();word(c,ch,0,8,118,WH,1,0);});}
function card(c,t,o){const p=(a,k=.22)=>t<a?0:.5+.5*back((t-a)/k);reset(c);badge(c,o.lx,1500,p(65.5),'A','#d8432f');badge(c,o.rx,1500,p(67.1),'B','#2f7fb8');if(t>67.75)word(c,'COMMENT A OR B',540,205,106,YE,p(67.75),0);if(t>68.6)word(c,'PART 2 TOMORROW',540,1745,80,WH,p(68.6),0);}
// things up close
function wristlock(c,t,u){const [hx,hy]=sway(t,12),f=flame(t,1),p=pulse(u,.35)+pulse(u,1.0);reset(c);bgd(c,B.room[2],hx*.3,hy*.3,1.5,.4);BH(c,260,1400,1200,.5*f.b);const l=layer(l=>bound(l,t,{x:540+hx,y:640+hy,s:1.38,pull:p}));lit(l,260,1400,1600,f,.6);tex(l,540,960,1.6);reset(c);inkstamp(c,4);dust(c,t,260,1400,620);finish(c,t,.85);}
function cagelock(c,t,u){const [hx,hy]=sway(t,13),f=flame(t,1),p=pulse(u,.5)+pulse(u,1.15);reset(c);bgd(c,B.room[2],hx*.3,hy*.3,1.5,.4);BH(c,200,700,1200,.5*f.b);const l=layer(l=>{friend(l,t,300+hx,640,1.25,{f:{look:[.9,.55],sad:1,br:.3,open:.1,lid:.02},sh:1});bars(l,120+p*5,1040+p*5,4,-60,2000,64);for(const Y of [770,1300]){at(l,426+p*5,Y,1.25,0,()=>fist(l,FR,{rim:AM}));}const pl=P1([640,760],[1100,760],[1100,1130],[640,1130]);fill(pl,lg(640,0,1100,0,'#7a6350','#31261f'));grainy(l,pl,80,'#2a150c','#d59a62');out(pl,20);lockd(l,812+p*4,1180,1.6,Math.sin(t*24)*.05*p);});lit(l,200,700,1700,f,.6);tex(l,540,960,1.5);reset(c);inkstamp(c,4);dust(c,t,200,700,620);finish(c,t,.85);}
function lampShot(c,t,u){const [hx,hy]=sway(t,15),f=flame(t,1),q=Math.sin(u*1.5)*.06,x=540+Math.sin(-q)*900+hx,y=800,p=power(t);reset(c);bgd(c,B.room[2],hx*.3,0,1.3,.55);const s=1.5,fx=760,l=layer(l=>{head2(l,t,fx+hx*.4-kf(u,[0,0],[1.5,30]),800,s,-.07,{li:.06,mo:env2(t),look:[-.45,.1]});});lit(l,x,y,1200,f,.72);reset(c);c.filter=`blur(${kf(u,[0,15],[.7,11],[1.5,6])}px)`;c.drawImage(LY,0,0);c.filter='none';BH(c,x,y+60,900,.75*p);const b=layer(l=>bulb(c,l,x,y,1.75,q,p));reset(c);c.drawImage(LY,0,0);BH(c,x,y+110,420,.85*p*f.b);dust(c,t,x,y,500);finish(c,t,.8);}
function rightKey(c,t,u){const [hx,hy]=sway(t,16),f=flame(t,1);reset(c);bgd(c,B.room[2],hx*.3,hy*.3,1.5,.36);BH(c,300,1400,1200,.5*f.b);const l=layer(l=>keyHand(l,590+hx,500+hy,1.55,1,t,{sw:-.06+.03*Math.sin(u*3)}));lit(l,300,1400,1700,f,.45);tex(l,540,900,1.6);reset(c);inkstamp(c,4);const g=sm(.35,.6,u)*(1-sm(.75,1.1,u));if(g>0){c.globalCompositeOperation='screen';glow(c,590,1000,180,.9*g,'220,245,255');reset(c);}dust(c,t,300,1400,620);finish(c,t,.85);}
function eye(c,i,t,o){const [hx,hy]=sway(t,20+i);reset(c);c.fillStyle='#000';c.fillRect(0,0,W,H);ecu(c,i,{...o,x:540+hx*.7,y:(o.y||860)+hy*.7,r:(o.r||0)+nz(t*.4,i)*.01});const f=flame(t,1);c.globalCompositeOperation='soft-light';c.fillStyle=`rgba(255,180,90,${.18+.08*f.h})`;c.fillRect(0,0,W,H);reset(c);const g=c.createRadialGradient(440,1060,240,540,960,1150);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(2,8,8,.86)');c.fillStyle=g;c.fillRect(0,0,W,H);dust(c,t,300,1500,520);finish(c,t,.5);}
function friendClose(c,t,u,o){const [hx,hy]=sway(t,23),f=flame(t,3),li=swing(t);reset(c);bgd(c,B.room[2],hx*.3,hy*.3,1.3,.5);BH(c,120,700,1100,.40*f.b);
 if(o.ap>0){const l=layer(l=>{body(l,735,480,1.0,.08);head2(l,t,735+hx*.4,mix(440,500,o.ap),1.0,.10,{li:.02,mo:0,look:[-.1,.25],still:1});});lit(l,80,900,1500,f,.66);tex(l,700,500,1);reset(c);c.globalAlpha=sm(0,.7,o.ap);c.filter='blur(3px)';c.drawImage(LY,0,0);c.filter='none';c.globalAlpha=1;}
 const X=mix(540,390,o.sh)+hx,l=layer(l=>{friend(l,t,X,1010+hy,1.02,{f:o.f,sh:1});bars(l,-20,1100,4,-60,2000,54);for(const q of [0])at(l,353,1420,1.3,0,()=>fist(l,FR,{rim:AM}));});lit(l,120,800,1500,f,.55);tex(l,540,1000,1.2);reset(c);inkstamp(c,5,22,14);dust(c,t,120,700,620);finish(c,t,.84);}
// ---------- the film
const at2=[.40,.19];// where the crying eye is
const snap=(t,T)=>{const e={};for(let i=0;i<11;i++){if(i==2)continue;const k=T+rnd(i+13)*.55;if(t>k)e[i]={look:LK[i]};}return e;};
const EP=[[-.3,-.105],[.29,-.17],[.4,.19],[-.44,.235],[.035,-.475],[-.4,-.48],[.4,-.56],[-.13,-.79],[.01,.105],[.255,-.83],[-.165,.345]],LK=EP.map(([x,y])=>{const a=at2[0]-x,b=at2[1]-y,d=Math.hypot(a,b)||1;return[a/d*.82,b/d*.72];});
const SH=[
[0,(c,t,u)=>{const wild=1-sm(1.75,1.95,t);close(c,t,{s:kf(u,[0,1.62],[1.9,1.70],[2.0,1.80],[3.95,1.92]),y:kf(u,[0,800],[3.95,770]),r:jerk(t,.16,[0,.05],[1.9,-.06]),f:{wild:wild*1,mo:t<1.9?0:0,wide:t>1.95}});}],
[3.95,(c,t,u)=>pov(c,t,u)],
[7.25,(c,t,u)=>cage(c,t,u,{z:1.02+u*.02,bx:-130,x:392,y:1010,s:.98+u*.02,w:sm(.3,.9,u)*(1-sm(2.0,2.3,u))*.72,sh:1,f:{look:u<1.7?[-.1,.1]:[-.55,-.75],sad:1,br:.5,open:u>1.9?.5:.15,mw:40}})],
[10.3,(c,t,u)=>close(c,t,{s:kf(u,[0,1.25],[.5,1.42],[3.5,1.55]),y:kf(u,[0,420],[.55,760],[3.5,790]),r:jerk(t,.2,[10.3,.16],[11.95,-.15]),f:{look:[0,.12]}})],
[13.7,(c,t,u)=>keys(c,t,{lx:225,ly:kf(u,[.05,1900],[.5,1080],[.62,1050]),rx:855,ry:kf(u,[.45,1900],[.9,1080],[1.02,1050]),f:{look:[0,.15]}})],
[15.3,(c,t,u)=>wristlock(c,t,u)],
[17.35,(c,t,u)=>cagelock(c,t,u)],
[19.3,(c,t,u)=>keys(c,t,{s:.92,y:520,r:jerk(t,.2,[19.3,0],[20.1,.12]),hands:1530,reach:sm(.5,.95,u),lx:212,ly:kf(u,[0,720],[.7,845]),ls:.72,rx:868,ry:kf(u,[0,720],[.7,845]),rs:.72,lw:.05*Math.sin(u*4),rw:-.05*Math.sin(u*4),f:{eyes:Object.fromEntries([0,3,5,7,10].map(i=>[i,{look:[-.55,.45]}]).concat([1,6,8,9].map(i=>[i,{look:[.55,.45]}])))}})],
[21.0,(c,t,u)=>lampShot(c,t,u)],
[22.75,(c,t,u)=>close(c,t,{s:1.5+u*.05,y:690,r:-.07,f:{look:[0,.05]}})],
[24.85,(c,t,u)=>t<26.1?cage(c,t,u,{z:1.1,bx:-90,x:520,y:1000,s:1.05,sh:1,f:{look:[-.9,-.5],sad:1,br:.5,open:.3,mw:40}}):close(c,t,{s:1.95+.05*(t-26.1),y:770,x:560,r:.10,f:{mo:0,still:1,wide:1,look:[0,0]}})],
[27.4,(c,t,u)=>keys(c,t,{s:1.0,y:610,lx:mix(225,262,sm(0,.5,u)),ly:mix(1050,960,sm(0,.5,u)),ls:mix(.86,1.18,sm(0,.5,u)),rx:900,ry:1180,rs:.8,f:{look:[-.45,.45]}})],
[29.45,(c,t,u)=>keys(c,t,{s:1.0,y:610,rx:mix(855,818,sm(0,.4,u)),ry:mix(1050,960,sm(0,.4,u)),rs:mix(.86,1.18,sm(0,.4,u)),lx:180,ly:1180,ls:.8,f:{look:[.45,.45]}})],
[31.95,(c,t,u)=>{const sh=t>34.72;const e={};if(sh)for(let i=0;i<11;i++)if(i!=2)e[i]={open:0,force:1};close(c,t,{s:kf(u,[0,2.3],[2.6,2.42],[2.8,1.75],[3.7,1.8]),x:kf(u,[0,620],[2.6,620],[2.8,540]),y:kf(u,[0,330],[2.6,310],[2.8,760]),r:jerk(t,.2,[31.95,.05],[32.9,-.05]),f:{eyes:e,look:[-.05,.3]}});}],
[35.65,(c,t,u)=>close(c,t,{s:1.75+u*.22,y:800,r:-.04,f:{wild:.85,mo:0}})],
[37.42,(c,t,u)=>eye(c,0,t,{y:900,z:1.42-u*.04,open:u<.14?.42:u>.75&&u<.9?0:1.25,look:[nz(t*3,1)*.14,-.05+nz(t*2.6,2)*.1],iris:1.1})],
[39.0,(c,t,u)=>eye(c,1,t,{y:900,z:1.48-u*.04,r:.1,open:u>.5&&u<.6?0:1,look:[u<.9?-.42:.05,.05]})],
[40.8,(c,t,u)=>eye(c,2,t,{z:1.34-u*.03,r:-.12,shut:1,open:.9+.1*Math.sin(t*19)*.3,look:[nz(t*4,5)*.09,.12+nz(t*3,4)*.06]})],
[42.6,(c,t,u)=>close(c,t,{s:1.7+u*.06,y:790,r:jerk(t,.2,[42.6,0],[42.75,.13]),f:{look:[0,.1]}})],
[44.35,(c,t,u)=>eye(c,11,t,{z:1.62+u*.03,y:800,open:kf(u,[.9,0],[1.0,.2],[1.6,.2],[1.7,.42],[2.1,.66],[2.7,1.25])})],
[48.45,(c,t,u)=>close(c,t,{s:1.9+u*.12,x:500,y:700,r:jerk(t,.2,[48.45,-.05],[49.4,-.16]),f:{hole:u>1.1&&u<1.2?.2:1.1,look:[0,.1],wide:1}})],
[50.35,(c,t,u)=>cage(c,t,u,{z:1.12,bx:-60,x:690,y:1000,s:1.0,pt:sm(.1,.42,u),sh:1,skip:i=>0,f:{look:[-.1,.05],sad:1,br:.5,open:.2+.2*Math.max(0,Math.sin(t*9)),mw:40}})],
[52.25,(c,t,u)=>friendClose(c,t,u,{sh:sm(.9,1.5,u),ap:cl((t-53.45)/1.3),f:{look:t<53.4?[0,.05]:[.75,-.45],sad:1,br:.35,tear:t<53.2?.02+.9*cl(u/1.1):.9,open:.12,lid:.04}})],
[55.35,(c,t,u)=>close(c,t,{s:1.66+u*.05,y:790,r:.03,f:{mo:0,still:1,eyes:{2:{look:u>1.7?[.45,.62]:[0,0]}},hole:1,wide:u>1.7}})],
[58.95,(c,t,u)=>eye(c,2,t,{z:1.36-u*.03,r:-.12,open:1,look:[sm(.15,.3,u)*.50,sm(.15,.3,u)*.42]})],
[60.25,(c,t,u)=>rightKey(c,t,u)],
[61.5,(c,t,u)=>close(c,t,{s:1.78+u*.05,y:790,r:jerk(t,.2,[61.5,.03],[62.7,-.09]),f:{mo:0,still:1,hole:1,wide:1,eyes:{...snap(t,61.75),2:t>62.72?{open:0,force:1}:{look:[.45,.62]}}}})],
[63.2,(c,t,u)=>close(c,t,{s:2.05+u*.1,y:740,r:-.09,f:{hole:1,wide:1,still:1,look:[0,.05],eyes:{2:{open:0,force:1}}}})],
[64.9,(c,t,u)=>keys(c,t,{card:1,hands:1510,reach:sm(.2,.7,u),s:.84,y:690,r:jerk(t,.2,[64.9,0],[66.95,.10]),lx:212,ly:kf(u,[0,760],[.6,830]),ls:.72,rx:868,ry:kf(u,[0,760],[.6,830]),rs:.72,lw:t<66.9?.10*Math.sin(u*5):0,rw:t>66.9?.10*Math.sin(u*5):0,f:{hole:1,look:t<66.9?[-.4,.4]:t<68?[.4,.4]:[0,.05],eyes:{2:{open:t>69?.42:0,force:1,look:[.5,.5]}}}})]
];
export const CUTS=SH.map(s=>s[0]);
export function frame(c,t){let i=SH.length-1;while(i&&t<SH[i][0]-1e-6)i--;SH[i][1](c,t,t-SH[i][0]);reset(c);}
let LN=null;export const setLines=l=>{LN=l;};const YE='#ffd21f',RD='#ff4a3d',WH='#fffdf2',CI='#140f1c';const back=(v,k=1.9)=>{v=cl(v);return 1+(k+1)*(v-1)**3+k*(v-1)**2;};
function word(c,s,x,y,z,col,sc,ro){c.save();c.translate(x,y);c.rotate(ro);c.scale(sc,sc);c.font=z+'px TO';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle=CI;c.lineWidth=z*.25;c.strokeText(s,0,0);c.fillStyle=col;c.fillText(s,0,0);c.restore();}
export function captions(c,t){if(!LN)return;const K=Object.keys(LN);K.forEach((k,n)=>{const l=LN[k],nx=LN[K[n+1]];let E=l.e+.45;if(nx)E=Math.min(E,Math.max(l.e+.05,nx.w[0][1]-.06));for(const q of CUTS)if(q>l.e-.15&&q<E)E=q;if(t<l.w[0][1]-.05||t>=E)return;const Y=l.y||1560;let Z=l.z||94;const rows=[[]];let m=0;for(const [q,s] of l.w){const u=q.replace(/'/g,'\u2019').replace(/\.\.\.$/,'\u2026').toUpperCase();if(m+u.length>(l.m||17)&&m){rows.push([]);m=0;}rows.at(-1).push([u,s,(l.hot||[]).some(h=>u.replace(/[^A-Z\u2019]/g,'')==h)]);m+=u.length+1;}
 reset(c);c.font=Z+'px TO';const wide=Math.max(...rows.map(r=>r.reduce((a,q)=>a+c.measureText(q[0]).width,0)+Z*.26*(r.length-1)));Z*=Math.min(1,880/wide);const lh=Z*1.12;rows.forEach((r,i)=>{c.font=Z+'px TO';const sp=Z*.26,ws=r.map(q=>c.measureText(q[0]).width),w=ws.reduce((a,b)=>a+b,0)+sp*(r.length-1);let x=540-w/2;r.forEach((q,j)=>{if(t>=q[1]-.05)word(c,q[0],x+ws[j]/2,Y-(rows.length-1-i)*lh,Z,q[2]?(l.red?RD:YE):l.who=='n'?WH:'#bfe8c8',.6+.4*back((t-q[1]+.05)/.16),(rnd(j+i*7+r.length)-.5)*.045);x+=ws[j]+sp;});});});reset(c);}

export function cover(c){frame(c,2.6);}

