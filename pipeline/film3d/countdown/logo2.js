// Two name candidates, same hand as logo.js. drawName(ctx,'onlooker'|'linger',centreX,topY,width,{blink,look})
import {loadLogo} from '/film/logo.js';export {loadLogo};
const INK='#120b1c',CREAM='#fff1cf',SK='#8b91ad',SD='#6b7090';
const DEF={onlooker:{w:'ONLOOKER',sm:'THE',sp:{3:'O',4:'O',0:'o'},pre:[-395,212]},linger:{w:'LINGER',sm:'MR.',sp:{1:'I'},pre:[-412,180],ps:.80}};
export function drawName(x,n,cx,top,W,o={}){const D=DEF[n],k=W/1000,sh='#d8344a';x.save();x.translate(cx,top);x.scale(k,k);x.lineJoin='round';x.textBaseline='alphabetic';x.textAlign='center';
 const L=[...D.w],Z=430,CAP=Z*.725,Y=1.16,gap=10,base=600,OW=212,IW=172;x.font=Z+'px LG';const w=L.map((c,i)=>D.sp[i]=='O'?OW:D.sp[i]=='I'?IW:x.measureText(c).width),tot=w.reduce((a,b)=>a+b)+gap*(L.length-1),f=1000/tot,m=(L.length-1)/2;
 const R=[-.035,.02,-.015,0,0,.016,-.018,.03];
 const each=fn=>{let X=-tot/2;L.forEach((c,i)=>{x.save();const u=(i-m)/m;x.translate((X+w[i]/2)*f,base+14*u*u);x.rotate(R[i]);x.scale(f,f*Y);fn(c,i);x.restore();X+=w[i]+gap;});};
 const ring=()=>{x.beginPath();x.ellipse(0,-CAP/2,OW/2-6,CAP/2+6,0,0,2*Math.PI);x.closePath();x.moveTo(OW/2-50,-CAP/2);x.ellipse(0,-CAP/2,OW/2-50,CAP/2-38,0,0,2*Math.PI,true);x.closePath();};
 const put=(c,i,q)=>{if(D.sp[i]=='I')return;if(D.sp[i]=='O'){ring();q=='s'?x.stroke():x.fill('evenodd');return;}q=='s'?x.strokeText(c,0,0):x.fillText(c,0,0);};
 const op=1-(o.blink||0),[lx,ly]=o.look||[0,0];
 const eye=(ex,ey,a,b,p)=>{x.fillStyle=INK;x.beginPath();x.ellipse(ex,ey,a+7,(b+7)*Math.max(op,.12),0,0,7);x.fill();if(op>.1){x.fillStyle='#fffbe9';x.beginPath();x.ellipse(ex,ey,a,b*op,0,0,7);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(ex+lx*a*.4,ey+ly*b*.4,p,p*op,0,0,7);x.fill();}};
 if(n=='onlooker'){ // his head behind the word: the two O's are his eyes
  const hx=(-tot/2+w.slice(0,4).reduce((a,b)=>a+b)+gap*3.5)*f,rx=OW*f*1.10,head=(dx,g,c)=>{x.fillStyle=c;x.beginPath();x.moveTo(hx-rx-g+dx,base-CAP*f*Y*.45);x.bezierCurveTo(hx-rx*1.08-g+dx,base-CAP*f*Y-430-g,hx+rx*1.08+g+dx,base-CAP*f*Y-430-g,hx+rx+g+dx,base-CAP*f*Y*.45);x.bezierCurveTo(hx+rx*.95+g+dx,base+120+g,hx-rx*.95-g+dx,base+120+g,hx-rx-g+dx,base-CAP*f*Y*.45);x.fill();};
  head(0,13,INK);head(0,0,SD);x.save();x.beginPath();x.rect(-600,-600,1200,1500);head(0,0,SD);x.clip();x.restore();x.save();x.translate(hx,0);x.scale(.90,.965);x.translate(-hx-14,10);head(0,0,SK);x.restore();}
 x.strokeStyle=x.fillStyle=INK;x.lineWidth=46;each((c,i)=>{put(c,i,'s');x.save();x.translate(0,20);put(c,i,'s');x.restore();});
 x.fillStyle=sh;x.strokeStyle=sh;x.lineWidth=5;each((c,i)=>{x.translate(7,17);put(c,i,'s');put(c,i,'f');});
 x.strokeStyle=INK;x.lineWidth=16;each((c,i)=>put(c,i,'s'));x.fillStyle=CREAM;each((c,i)=>put(c,i,'f'));
 if(n=='onlooker')each((c,i)=>{if(D.sp[i]!='O')return;const a=OW/2-50,b=CAP/2-38;x.fillStyle=INK;x.beginPath();x.ellipse(0,-CAP/2,a+4,b+4,0,0,7);x.fill();if(op>.1){x.fillStyle='#fffbe9';x.beginPath();x.ellipse(0,-CAP/2,a-5,(b-5)*op,0,0,7);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(lx*20,-CAP/2+ly*30,16,16/Y*op,0,0,7);x.fill();}});
 else each((c,i)=>{if(D.sp[i]!='I')return;x.scale(1,1/Y);const h=CAP*Y,H=h+235; // him, standing where the I should be
  const body=(g,c)=>{x.strokeStyle=x.fillStyle=c;x.lineCap='round';x.beginPath();x.ellipse(0,-H+105,47+g,108+g,0,0,7);x.fill();x.beginPath();x.moveTo(-13-g,-H+190);x.bezierCurveTo(-16-g,-H+235,-44-g,-H+232,-48-g,-H+262);x.lineTo(-19-g,-h*.42);x.lineTo(-21-g,g);x.lineTo(-3+g*.6,g);x.lineTo(0,-h*.34);x.lineTo(3-g*.6,g);x.lineTo(21+g,g);x.lineTo(19+g,-h*.42);x.lineTo(48+g,-H+262);x.bezierCurveTo(44+g,-H+232,16+g,-H+235,13+g,-H+190);x.closePath();x.fill();for(const q of [-1,1]){x.lineWidth=13+2*g;x.beginPath();x.moveTo(q*42,-H+266);x.quadraticCurveTo(q*60,-h*.62,q*55,-h*.36);x.stroke();}};
  body(12,INK);body(0,SK);for(const q of [-1,1]){x.strokeStyle=INK;x.lineCap='round';for(const [d,l] of [[-8,54],[0,68],[8,56]]){x.lineWidth=8;x.beginPath();x.moveTo(q*55+d*.5,-h*.37);x.lineTo(q*53+d,-h*.37+l);x.stroke();}}
  x.fillStyle=SD;x.beginPath();x.save();x.ellipse(0,-H+105,47,108,0,0,7);x.clip();x.beginPath();x.rect(-60,-H-10,120,240);x.ellipse(-13,-H+100,48,112,0,0,2*Math.PI,true);x.fill('evenodd');x.restore();for(const q of [-1,1])eye(q*20,-H+122,16,22,5.5);});
 x.font='150px LG';x.save();x.translate(...D.pre);x.rotate(-.05);x.scale(1.15*(D.ps||1),D.ps||1);x.letterSpacing='14px';x.strokeStyle=INK;x.lineWidth=34;x.strokeText(D.sm,0,0);x.strokeText(D.sm,4,9);x.fillStyle=sh;x.fillText(D.sm,4,8);x.fillStyle=CREAM;x.fillText(D.sm,0,0);x.restore();x.restore();}
