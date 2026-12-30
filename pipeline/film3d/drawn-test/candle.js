// "The candle", animated. Everything is a function of t. Shots: far in the corridor, at the door, at the bed, too close.
import {S,L,use,fill,clip,lg,rg,out,ink,rim,form,path,mix,rnd,cl,sm,warp,wp,turn} from './ink.js';import {limb,INK} from './man.js';import {calm,SKINS} from './calm.js';
const W=1080,H=1920,TAU=Math.PI*2;export const DUR=15.2,CUT=[0,3.3,4.5,8.3,DUR],BLOW=[10.05,11.0];
const mk=(w=W,h=H)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k;};
const nz=(t,s)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return mix(rnd(i+s*57.3),rnd(i+1+s*57.3),u)*2-1;};// smooth noise -1..1
const kf=(t,...K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return mix(K[i-1][1],K[i][1],sm(K[i-1][0],K[i][0],t));return K[K.length-1][1];};
const at=(c,x,y,s,r,f)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore();};
let BG,FG,TX,GR,LY;
export async function init(im){const p=await im('bg/b3@1.jpg');
 // the room from the bed: door frame, dirt, corridor. Two focus depths.
 const base=mk(1200,2130),c=base.getContext('2d');use(c);c.filter='brightness(1.35) contrast(1.15)';c.drawImage(p,0,0,1200,2130);c.filter='none';c.globalCompositeOperation='multiply';c.fillStyle='#a2baa8';c.fillRect(0,0,1200,2130);c.globalCompositeOperation='source-over';
 c.save();c.translate(60,105);
 const fr=(P,a,b)=>{const q=S(...P.map(p=>[p[0],p[1],1]));fill(q,lg(P[0][0],P[0][1],P[2][0],P[2][1],a,b));clip(q,()=>{for(let i=0;i<120;i++){const x=rnd(i)*W,y=rnd(i+50)*H;ink([[x,y],[x+3,y+60+140*rnd(i+9)]],1.5+4*rnd(i+3),i%3?'#04080799':'#3b574a55',.3,0);}});out(q,8);};
 fr([[-80,-120],[1160,-120],[1160,240],[-80,205]],'#07100e','#0d1814');fr([[-80,200],[175,200],[175,2040],[-80,2040]],'#070e0d','#0c1613');fr([[1024,200],[1160,200],[1160,2040],[1024,2040]],'#0b1512','#060c0b');
 fr([[170,120],[985,150],[985,272],[215,252],[170,252]],'#182b24','#12201b');fr([[170,230],[262,252],[262,2040],[170,2040]],'#10201b','#0b1613');fr([[960,262],[1030,262],[1030,2040],[960,2040]],'#182b24','#0e1b17');
 ink([[259,256],[259,1000],[259,1960]],6,'#79c9a4',.8,.2);ink([[262,254],[600,262],[960,274]],6,'#79c9a4',.5,.9);
 // a sign plate and a light switch: something ordinary on the wall
 const pl=S([62,900,1],[128,898,1],[130,1000,1],[64,1002,1]);fill(pl,'#24332c');out(pl,7);const sw=S([84,926,1],[108,925,1],[109,974,1],[85,975,1]);fill(sw,'#101a16');
 for(let i=0;i<70;i++){const x=rnd(i+5)*W,y=rnd(i*3+5)*H,r=30+rnd(i*7+5)*130;c.globalAlpha=.06+.08*rnd(i*5);c.fillStyle=rg(x,y,r,'#000','#0000');c.fillRect(x-r,y-r,2*r,2*r);}c.restore();
 BG=[1.5,4,8,13].map(b=>{const k=mk(1200,2130),x=k.getContext('2d');x.filter=`blur(${b}px)`;x.drawImage(base,-12,-20,1224,2170);return k;});
 // the end of your own bed, out of focus
 FG=mk(1300,620);{const x=FG.getContext('2d');use(x);x.filter='blur(11px)';const b=S([-60,330,1],[120,300],[300,190],[430,170],[540,270],[660,290],[780,180],[910,160],[1060,260],[1360,330,1],[1360,800,1],[-60,800,1]);fill(b,lg(0,150,0,620,'#141c1c','#070b0c'));for(const P of [[[300,200],[330,400],[280,640]],[[540,280],[560,420],[600,640]],[[800,190],[780,400],[850,640]],[[960,190],[1010,400],[1000,640]]])ink(P,26,'#030506',0,.4);ink([[250,215],[350,170],[440,172]],14,'#c98a4a',0,0);ink([[760,192],[850,160],[930,166]],14,'#c98a4a',0,0);}
 // paper and cloth texture for the figure, film grain for the frame
 TX=mk(540,960);{const x=TX.getContext('2d'),d=x.createImageData(540,960);let q=7;for(let i=0;i<d.data.length;i+=4){q=(q*16807)%2147483647;const v=q/2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=v>.5?255:0;d.data[i+3]=Math.abs(v-.5)*26;}x.putImageData(d,0,0);use(x);for(let i=0;i<150;i++){const a=rnd(i)*540,b=rnd(i+900)*960;ink([[a,b],[a+14+20*rnd(i+4),b+6*(rnd(i+8)-.5)]],1.2,i%2?'#ffffff0c':'#00000012',0,0);}}
 GR=[1,2,3,4,5].map(s=>{const k=mk(540,960),x=k.getContext('2d'),d=x.createImageData(540,960);let q=s*7919+1;for(let i=0;i<d.data.length;i+=4){q=(q*16807)%2147483647;const v=q/2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=v>.5?255:0;d.data[i+3]=Math.abs(v-.5)*26;}x.putImageData(d,0,0);return k;});LY=mk();}

// flame height and lean. When you blow, it stops dead: not even its own flicker
function flame(t){const live=1-sm(9.75,9.85,t)*(1-sm(12.9,13.6,t));const h=(nz(t*7,1)*.5+nz(t*13,2)*.35+nz(t*2.1,3)*.5)*live,s=(nz(t*3.3,4)*.8+nz(t*9,5)*.4)*live;return{h,s,b:.92+.16*h};}
const D={l:'#8c8a78',m:'#4b5a5a',d:'#26343a',x:'#141d23'},A={l:'#e2cda4',m:'#93826c',d:'#4c4a4a'},K=SKINS.warm,CO='#6fae9a',GO='#ffb765';

// p: headX, headY, roll, yaw, pitch, look, smile, brow, breath, cake {x,y,s,r}, thumb, wind, full
function nurse(c,p,fl){const br=p.breath,B=p.cake,ca=Math.cos(B.r),sa=Math.sin(B.r),g=(x,y)=>[540+B.x+((x-540)*ca-(y-1500)*sa)*B.s,1500+B.y+((x-540)*sa+(y-1500)*ca)*B.s];
 const wd=p.wind;
 at(c,540,640,.92,0,()=>{
  const u=br*7;
  const HB=p.full?2010:1500,HA=p.full?1850:1500,WB=p.full?430:470,WA=300;
  if(p.full)for(const q of [-1,1]){const sh=S([q*120-80,1950,1],[q*120+80,1950,1],[q*120+q*20+86,2050],[q*120+q*16,2092],[q*120-88,2070]);fill(sh,'#1a1516');out(sh,16,'#000');rim(sh,[q,-.4],12,CO,13,.35);}
  const nk=S([-96,300,1],[96,300,1],[120,520-u,1],[-120,520-u,1]);fill(nk,K.m);clip(nk,()=>{fill(S([-60+fl.s*8,470-fl.h*8],[0,440-fl.h*10],[60+fl.s*8,470-fl.h*8],[80,540,1],[-80,540,1]),K.l);fill(S([-140,280,1],[140,280,1],[110,400-fl.h*10+p.headY*.5],[fl.s*8,430-fl.h*10+p.headY*.5],[-110,400-fl.h*10+p.headY*.5]),K.x);ink([[-50,390],[-34,450],[-14,520]],8,K.d,0,0);ink([[50,390],[34,450],[14,520]],8,K.d,0,0);});out(nk,16);
  const b=S([-120,470-u,1],[-260,510-u],[-420,590-u*.8],[-470-br*3,780],[-440,1100],[-WB,HB,1],[WB,HB,1],[440,1100],[470+br*3,780],[420,590-u*.8],[260,510-u],[120,470-u,1]);fill(b,lg(0,460,0,1100,D.d,D.m,D.l));clip(b,()=>{for(let i=-10;i<11;i++)ink([[i*26,480-u],[i*44,900],[i*46,HB]],7,D.d,1,1);fill(S([-500,480,1],[-330,480,1],[-350-fl.s*8,800],[-300,HB,1],[-500,HB,1]),D.x);fill(S([500,480,1],[330,480,1],[350-fl.s*8,800],[300,HB,1],[500,HB,1]),D.x);});out(b,20);rim(b,[.6,-.8],9,CO,13,.5);rim(b,[-.6,-.8],9,CO,13,.5);
  const ap=S([-190,560-u,1],[-90,540-u],[0,560-u],[90,540-u],[190,560-u,1],[240,900],[WA,HA,1],[-WA,HA,1],[-240,900]);fill(ap,lg(0,540,0,1000,A.d,A.m,A.l));clip(ap,()=>{for(const P of [[[-150,600],[-120,760],[-160,960]],[[150,600],[130,760],[170,960]],[[-60,600],[-70,720],[-50,820]],[[70,610],[84,720],[60,800]]])ink(P,P[0][0]**2>10000?10:6,INK,0,0);
   // the cake and hands keep the light off the lower apron
   const y=930+B.y;c.fillStyle=lg(0,y-60,0,y+330,'#0a0d1000','#0a0d10b0','#0a0d10d8');c.fillRect(-320,y-60,640,1300);for(const x of [-150,-40,90,190])ink([[x*.6,1150],[x,1500],[x*1.15,1900]],10,'#06080a',0,.4);});out(ap,13);
  const wv=wd*10,co=S([-150,500-u-wv,1],[-90,430-u,1],[0,540-u,1],[90,430-u,1],[150,500-u-wv,1],[80+wv,590-u-wv*2],[0,548-u,1],[-80-wv,590-u-wv*2]);fill(co,A.m);form(co,0,-16,A.d);clip(co,()=>fill(S([-100,560-u-fl.h*7],[fl.s*14,530-u-fl.h*9],[100,560-u-fl.h*7],[60,620],[-60,620]),A.l));out(co,12);
  // head: turned by warping its points over a rounded volume
  at(c,p.headX,-56+p.headY-u*.6,.98,p.roll,()=>{
   warp(turn(p.yaw,p.pitch,-.55));const bn=S([-110,-440],[-120,-540],[0,-600],[120,-540],[110,-440]);fill(bn,'#1a141c');for(const x of [-60,0,60])ink([[x,-440],[x*1.3,-520],[x*.7,-588]],6,'#0b080d',0,0);out(bn,14);rim(bn,[.6,-.8],8,CO,10,.4);
   warp(turn(p.yaw,p.pitch));
   calm(c,{skin:K,below:1,jw:.94,lid:[0,0],brow:[p.brow,p.brow+p.bq],look:p.look,mouth:{cu:[p.smile,p.smile+.12],w:60+p.smile*10},rim:GO,rim2:GO,iris:['#2a1c14','#8a5a2c'],fk:fl.h,fs:fl.s-p.yaw*1.2});
   for(const q of [1,-1]){const h=S([q*-4,-466,1],[q*130,-452],[q*232,-350],[q*272,-200],[q*268,-90],[q*244,-70,1],[q*230,-180],[q*186,-290],[q*96,-368],[q*-4,-396,1]);fill(h,'#2a2028');clip(h,()=>fill(S([q*60,-420],[q*160,-380],[q*230,-260],[q*200,-280],[q*120,-350]),'#4a3a40'));for(const P of [[[q*10,-420],[q*120,-392],[q*214,-270],[q*250,-130]],[[q*10,-446],[q*140,-420],[q*240,-280]]])ink(P,7,'#0f0b11',0,0);out(h,14);rim(h,[q,-.2],8,CO,10,.5);
    // loose hairs: the only things that answer the air
    for(let k=0;k<3;k++){const a=(k-1)*9+p.air*q*4,l=[150,118,90][k];ink([[q*(250-k*4),-84],[q*(262+k*12)+a+q*wd*34,-84+l*.55],[q*(254+k*22)+a*2.2+q*wd*(110+k*24),-84+l*1.1-wd*(60+k*22)]],5,'#17111a',.8,0,.1);}}
   const cp=S([-206,-372,1],[-240,-456,1],[-130,-494],[0,-508],[130,-494],[240,-456,1],[206,-372,1],[110,-410],[0,-422],[-110,-410]);fill(cp,A.d);clip(cp,()=>{fill(S([-240,-400-fl.h*6],[0,-446-fl.h*6],[240,-400-fl.h*6],[240,-340,1],[-240,-340,1]),A.m);ink([[-236,-436],[0,-486],[236,-436]],7,'#5f1c1c',1,1);});out(cp,13);rim(cp,[.2,-1],7,CO,10,.5);warp(null);});});
 // arms follow the plate
 for(const q of [-1,1]){const x=v=>540+q*v,e=g(x(230),1530),el=g(x(356),1540),a=limb([[x(350),1230-br*5],[x(410),1400+B.y*.4],[mix(x(356),el[0],.7),mix(1540,el[1],.7)],e],[210,190,140,112*B.s],0,1);fill(a,D.m);form(a,0,-26,D.d);clip(a,()=>{fill(S([x(470),1100,1],[x(400),1200],[x(420),1400],[x(380),1640,1],[x(560),1640,1],[x(560),1100,1]),D.x+'c0');ink([[x(400),1300],[x(360),1420],[x(400),1500]],11,INK,0,0);ink([[x(330),1260],[x(322),1350],[x(340),1430]],8,INK,0,0);});out(a,18,INK,[.7,-.5],.45,(X,Y)=>!(Y>1455&&Y<1600&&Math.abs(X-540)<345));rim(a,[q,-.6],8,CO,12,.4,(X,Y)=>Y<1400);}
 c.save();c.translate(540+B.x,1500+B.y);c.rotate(B.r);c.scale(B.s,B.s);c.translate(-540,-1500);
 for(const q of [-1,1]){const x=v=>540+q*v;const cf=S([x(262),1448,1],[x(290),1520],[x(262),1604,1],[x(214),1592,1],[x(236),1520],[x(214),1460,1]);fill(cf,A.l);form(cf,0,-22,A.m);out(cf,11);
  for(let k=3;k>=0;k--){const w=q>0&&k==0?p.thumb*8:0,f=limb([[x(236),1512+k*14],[x(170-k*4),1546+k*13+w],[x(104-k*8),1540+k*11+w*1.6]],[50,44,34]);out(f,15);fill(f,K.l);form(f,0,-14-fl.h*3,K.m);ink([[x(150-k*4),1536+k*13],[x(146-k*4),1552+k*13]],4,K.d,0,0);}
  const pm=S([x(256),1470],[x(226),1462],[x(186),1490],[x(190),1550],[x(250),1580]);fill(pm,K.m);}
 const pl=S([290,1500],[400,1462],[540,1452],[680,1462],[790,1500],[690,1546],[540,1558],[390,1546]);fill(pl,'#c9b48e');form(pl,0,-20,'#6b5c50');const pi=S([350,1500],[440,1476],[540,1470],[640,1476],[730,1500],[640,1528],[540,1536],[440,1528]);fill(pi,'#8d7a60');out(pl,15);rim(pl,[0,1],7,'#ffd08a',9,.4);
 const bs=S([392,1330,1],[688,1330,1],[684,1480],[540,1512],[396,1480]);fill(bs,lg(392,0,688,0,'#8f6a4c','#f1d3a0','#8f6a4c'));clip(bs,()=>{ink([[380,1424],[540,1450],[700,1424]],20,'#7c3b34',1,1);ink([[380,1410],[540,1436],[700,1410]],5,'#fbe3b2',1,1);for(let i=0;i<40;i++){const a=396+rnd(i)*290,b=1400+rnd(i+70)*90;c.fillStyle=i%2?'#7a563d88':'#ffe6b466';c.beginPath();c.ellipse(a,b,3+3*rnd(i+3),2.5,0,0,TAU);c.fill();}
  fill(S([380,1310,1],[700,1310,1],[700,1362],[660,1398],[630,1360],[590,1410],[556,1366],[510,1404],[474,1362],[430,1396],[380,1360]),'#fbe9c6');ink([[392,1356],[430,1388],[474,1354],[510,1396],[556,1358],[590,1402],[630,1352],[660,1390],[690,1356]],7,'#c9a878',0,0);
  fill(S([680,1300,1],[720,1300,1],[720,1520,1],[640,1520,1],[668,1420]),'#3a262466');fill(S([400,1300,1],[360,1300,1],[360,1520,1],[440,1520,1],[412,1420]),'#3a262466');});out(bs,15);
 const tp=S([392,1330],[450,1300],[540,1292],[630,1300],[688,1330],[630,1358],[540,1366],[450,1358]);fill(tp,rg(540,1326,150,'#fffbe8','#ffe9bb','#e2bd84'));clip(tp,()=>{c.fillStyle='#b98a5a70';c.beginPath();c.ellipse(540-fl.s*4,1332,30,9,0,0,TAU);c.fill();});out(tp,12);
 // piped cream around the edge
 for(let i=0;i<13;i++){const a=i/13*TAU+.2,X=540+Math.cos(a)*124,Y=1328+Math.sin(a)*25;c.fillStyle=INK;c.beginPath();c.ellipse(X,Y,17,14,0,0,TAU);c.fill();c.fillStyle='#ffedc6';c.beginPath();c.ellipse(X,Y,12,10,0,0,TAU);c.fill();c.fillStyle='#c99f6c';c.beginPath();c.ellipse(X,Y+5,8,4,0,0,TAU);c.fill();}
 for(const q of [-1,1]){const x=v=>540+q*v,l=q>0?p.thumb:0,t=limb([[x(262),1480],[x(226),1474-l*10],[x(178),1486-l*26]],[50,44,34]);out(t,15);fill(t,K.l);form(t,0,12+fl.h*3,K.m);const n=S([x(190),1474-l*24],[x(172),1476-l*26],[x(170),1490-l*26],[x(188),1492-l*24]);fill(n,'#f6d9b0');out(n,4);}
 const cd=S([527,1140,1],[553,1140,1],[555,1326,1],[525,1326,1]);fill(cd,'#e8dcc2');clip(cd,()=>{for(let i=0;i<7;i++)ink([[515,1176+i*30],[565,1154+i*30]],9,'#a23a34',1,1);c.fillStyle=lg(525,0,555,0,'#0000','#5a2a2090');c.fillRect(520,1130,40,200);c.fillStyle=lg(0,1130,0,1200,'#ffca70c0','#ffca7000');c.fillRect(520,1130,40,80);});out(cd,10);const wx=S([522,1140],[540,1132],[558,1140],[557,1158],[550,1172],[546,1156],[534,1160],[529,1180],[523,1160]);fill(wx,'#fff0cc');out(wx,5);
 ink([[540,1140],[541+fl.s*2,1122]],6,INK,1,1);c.restore();
 return g(540,1080);}

function drawFlame(c,x,y,s,fl){const h=1+fl.h*.13,b=fl.s*13;at(c,x,y,s,0,()=>{const T=(P)=>S(...P.map(([a,d,k])=>[a+b*cl(-d/60,0,1)**1.5,44+(d-44)*h,k]));const F=T([[0,-68,1],[26,-14],[22,26],[0,44],[-22,26],[-26,-14]]);out(F,10,'#7a3208');fill(F,lg(0,-68,0,44,'#ff8a24','#ffb83f','#ffc861'));fill(T([[0,-30,1],[14,4],[10,30],[0,38],[-10,30],[-14,4]]),'#fff8da');c.globalAlpha=.8;fill(T([[-13,20],[0,30],[13,20],[12,36],[0,43],[-12,36]]),lg(0,20,0,43,'#6d86c800','#5a74c8'));c.globalAlpha=1;});}

export function pose(t){const sh=CUT.findIndex((x,i)=>i<4&&t<CUT[i+1]),u=t-CUT[sh],wind=sm(10.2,10.5,t)*(1-sm(10.95,11.6,t));
 const P={sh,u,wind:wind*(1+.25*nz(t*14,9)),air:nz(t*.9,20),breath:Math.sin(t*1.15)*.5+.5,full:sh<2,bq:0,thumb:0,smile:.10,brow:.5,look:[nz(t*1.3,30)*.035,nz(t*1.1,31)*.03],yaw:nz(t*.33,32)*.03,pitch:nz(t*.29,33)*.02,roll:nz(t*.25,34)*.012,headX:nz(t*.3,35)*3,headY:0,cake:{x:nz(t*.8,36)*3,y:nz(t*.7,37)*4,s:[.96,.98,1,1.13][sh],r:nz(t*.6,38)*.006}};
 // small starts at uneven moments: a real eye never glides
 const j=(a,b,x,y)=>{const k=sm(a,a+.07,t)*(1-sm(b,b+.07,t));P.look[0]+=x*k;P.look[1]+=y*k;};
 if(sh==0){P.roll+=.02+kf(t,[1.7,0],[2.05,.10]);P.yaw+=kf(t,[1.7,0],[2.05,-.08]);j(2.6,9,.0,.05);}
 if(sh==1){P.roll-=.13;P.yaw+=.16;P.look[0]-=.30;P.pitch-=.04;}
 if(sh==2){P.roll+=kf(t,[4.5,.12],[5.35,.12],[7.2,-.05]);P.yaw+=kf(t,[4.5,-.04],[5.9,.10],[7.4,.0]);// eyes: you, the cake, you
  j(5.55,6.35,.0,.95);P.pitch+=kf(t,[5.5,0],[5.75,.05],[6.4,.05],[6.7,0]);P.bq=kf(t,[6.9,0],[7.15,.42],[8,.42]);P.thumb=kf(t,[7.2,0],[7.36,1],[7.5,.1],[7.58,.8],[7.72,0]);P.cake.y+=kf(t,[6.4,0],[6.9,-16]);}
 if(sh==3){P.cake.y+=-6;P.cake.s+=kf(t,[8.3,0],[9.9,.03]);P.brow=kf(t,[8.3,.5],[9.2,.75],[11.4,.75],[12.4,.35]);j(8.85,9.35,.0,.8);j(9.5,9.7,.14,0);
  // you blow. nothing. then, late, one nod: the eyes do not leave you
  P.pitch+=kf(t,[8.3,-.02],[11.95,-.05],[12.5,.30],[12.72,.30],[13.35,.03]);P.headY=kf(t,[11.95,0],[12.5,30],[12.72,30],[13.35,4]);P.look[1]+=-kf(t,[11.95,0],[12.5,.62],[12.72,.62],[13.35,.05]);
  P.smile=kf(t,[12.3,.10],[13.5,.40]);P.roll+=kf(t,[8.3,.03],[9.6,.055],[13.5,.02]);
  // and then something behind you is more interesting
  j(14.25,99,.62,-.30);P.roll+=kf(t,[14.5,0],[15.2,-.035]);}
 return P;}

const CAM=[{x:606,y:1000,s:.365,f:0,z:1},{x:574,y:1130,s:.63,f:1,z:1.01},{x:540,y:1000,s:1,f:2,z:1.02},{x:536,y:1050,s:1.27,f:3,z:1.03}];
export function frame(c,t){const P=pose(t),fl=flame(t),C=CAM[P.sh],k=P.sh;const hx=nz(t*.45,50)*9+nz(t*1.3,51)*2,hy=nz(t*.4,52)*10+Math.sin(t*1.5)*2,lean=k==3?kf(t,[9.35,0],[9.95,-1],[10.35,1],[11.1,.75],[12.4,0]):0;// draw breath, lean in, blow
 const z=C.z+P.u*.004,fs=C.s*(1+P.u*.006+lean*.018),W2=W/2;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';
 // corridor light: an old tube that hiccups
 const tube=1-.38*(sm(.55,.58,t)-sm(.66,.70,t))-.5*(sm(2.98,3.0,t)-sm(3.12,3.2,t))-.3*(sm(7.62,7.64,t)-sm(7.75,7.8,t));
 {const s=z+lean*.006,w=1200*s,h=2130*s;c.drawImage(BG[C.f],W2-w/2+hx*.35,960-h/2+hy*.35,w,h);c.fillStyle=`rgba(1,4,4,${1-tube*[1,.86,.62,.5][k]})`;c.fillRect(0,0,W,H);}
 // figure on its own layer
 const L2=LY.getContext('2d');L2.setTransform(1,0,0,1,0,0);L2.globalCompositeOperation='source-over';L2.clearRect(0,0,W,H);use(L2);const ox=C.x+hx*(.5+C.s*.5),oy=C.y+hy*(.5+C.s*.5)-lean*10;
 L2.setTransform(fs,0,0,fs,ox-540*fs,oy-1000*fs);const q=nurse(L2,P,fl);const fx=ox+(q[0]-540)*fs,fy=oy+(q[1]-1000)*fs;L2.setTransform(1,0,0,1,0,0);
 L2.globalCompositeOperation='source-atop';// candlelight falls off with distance, warm near, cold far
 const R=1050*fs*(1+fl.h*.07);let gr=L2.createRadialGradient(fx+fl.s*10,fy,40*fs,fx,fy,R);gr.addColorStop(0,'rgba(255,190,100,.10)');gr.addColorStop(.42,`rgba(30,16,10,${.10-fl.h*.07})`);gr.addColorStop(.72,`rgba(8,10,14,${.46-fl.h*.10})`);gr.addColorStop(1,'rgba(3,7,9,.86)');L2.fillStyle=gr;L2.fillRect(0,0,W,H);
 L2.globalCompositeOperation='soft-light';gr=L2.createRadialGradient(fx,fy,0,fx,fy,620*fs);gr.addColorStop(0,`rgba(255,200,110,${.55*fl.b})`);gr.addColorStop(1,'rgba(255,160,60,0)');L2.globalCompositeOperation='source-atop';L2.save();L2.globalAlpha=.35;L2.fillStyle=gr;L2.fillRect(0,0,W,H);L2.restore();
 L2.globalAlpha=.9;{const s=Math.max(.6,fs);L2.setTransform(2*s,0,0,2*s,ox-540*s,oy-960*s);L2.drawImage(TX,0,0);L2.setTransform(1,0,0,1,0,0);}L2.globalAlpha=1;
 // warm spill on the wall, her shadow in it, then her
 use(c);c.globalCompositeOperation='screen';const wg=(x,y,r,a,rgb)=>{const e=c.createRadialGradient(x,y,0,x,y,r);e.addColorStop(0,`rgba(${rgb},${a})`);e.addColorStop(.5,`rgba(${rgb},${a*.3})`);e.addColorStop(1,`rgba(${rgb},0)`);c.fillStyle=e;c.fillRect(x-r,y-r,2*r,2*r);};
 wg(fx,fy,1250*fs+120,.34*fl.b,'140,66,16');c.globalCompositeOperation='source-over';
 if(k==0){c.save();c.globalAlpha=.8;c.filter='blur(9px)';c.fillStyle='#010302';c.beginPath();c.ellipse(ox,1566+hy*.7,150,20,0,0,TAU);c.fill();c.restore();}
 c.save();c.globalAlpha=.42;c.filter='blur(22px) brightness(0)';c.drawImage(LY,fl.s*7+16*fs,-34*fs-fl.h*8);c.restore();
 c.drawImage(LY,0,0);
 // glow and flame
 c.globalCompositeOperation='screen';wg(fx,fy,430*fs*(1+fl.h*.08),.62*fl.b,'190,96,26');wg(fx,fy,150*fs*(1+fl.h*.06),.85*fl.b,'255,180,84');c.globalCompositeOperation='source-over';use(c);drawFlame(c,fx,fy,fs*P.cake.s,fl);
 // your breath, visible in the cold: it parts around the flame
 if(t>10.0&&t<12.2)for(let i=0;i<44;i++){const t0=10.06+i*.018,a=(t-t0)/.95;if(a<=0||a>=1)continue;const e=1-(1-a)**2.2,sd=(i%2?1:-1)*rnd(i),y=mix(H+90,fy-330,e),pw=1-Math.min(1,Math.abs(y-fy)/420),x=540+sd*(60+260*e)+Math.sign(sd||1)*pw*120,r=(60+190*e)*(.7+.6*rnd(i+5));c.fillStyle=(()=>{const g=c.createRadialGradient(x,y,0,x,y,r);const A=.17*Math.sin(a*Math.PI)**.8;g.addColorStop(0,`rgba(214,222,212,${A})`);g.addColorStop(1,'rgba(214,222,212,0)');return g;})();c.fillRect(x-r,y-r,2*r,2*r);}
 // dust: far behind, near in front. The breath throws it aside
 const push=t>10.15?1-Math.exp(-(t-10.15)*2.6):0;for(let i=0;i<64;i++){const d=rnd(i+3),near=d>.86,sx=rnd(i)*1200-60,sy=rnd(i+40)*2000-40;let x=(sx+nz(t*.25+i,60)*40+t*(6+8*d)+hx*d*2)%1200-40,y=((sy-t*(5+16*d)+nz(t*.3+i,61)*30)%1980+1980)%1980-30;if(push){const a=Math.atan2(y-1500,x-540),r=Math.hypot(x-540,y-1500);const m=push*260*Math.exp(-r/800);x+=Math.cos(a)*m;y+=Math.sin(a)*m-push*70;}const r=near?7+9*d*rnd(i+8):1+2.4*d,l=Math.exp(-Math.hypot(x-fx,y-fy)/(520*fs+160));c.globalAlpha=near?.05+.10*l:.10+.55*l;c.fillStyle=l>.25?'#ffd59a':'#a8d8c6';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();}c.globalAlpha=1;
 if(k<3){const y=[1610,1640,1740][k];c.drawImage(FG,-110+hx*1.9,y+hy*2.2);}
 const v=c.createRadialGradient(W2,900,520,W2,960,1240);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,2,3,.80)');c.fillStyle=v;c.fillRect(0,0,W,H);
 c.save();c.scale(2,2);c.drawImage(GR[Math.floor(t*24)%5],0,0);c.restore();}
