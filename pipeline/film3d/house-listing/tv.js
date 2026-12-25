// An old colour television, full frame: wooden cabinet, curved tube, snow, ghosts, late colour. No scan lines on purpose (user, 2026-12-25).
// const tv=makeTV(W,H); tv.draw(broadcastCanvas,{t,snow,...,glass}) -> canvas. The tube shows the broadcast from y=56 to y=1828 of 1920.
import {THREE} from './world.js';
export const TUBE={x0:14,y0:26,x1:1066,y1:1752,top:56};
export function cabinet(W,H,toon){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),k=W/1080,hr=n=>{const v=Math.sin(n*127.1+31.7)*43758.5453;return v-Math.floor(v);};x.scale(k,k);if(toon)return cartoon(c,x);
 const g=x.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#5b3520');g.addColorStop(.9,'#4a2917');g.addColorStop(1,'#2e180d');x.fillStyle=g;x.fillRect(0,0,1080,1920);
 for(let q=0;q<900;q++){const y=1750+hr(q)*170,a=.05+.16*hr(q+7);x.strokeStyle=hr(q+3)<.55?`rgba(24,11,5,${a})`:`rgba(170,110,66,${a*.7})`;x.lineWidth=.6+1.8*hr(q+5);x.beginPath();const p=hr(q+9)*6;for(let X=0;X<=1080;X+=40)x.lineTo(X,y+5*Math.sin(X*.006+p)+2*Math.sin(X*.021+p*2));x.stroke();}
 // dark plastic around the glass
 x.fillStyle='#131110';x.beginPath();x.roundRect(4,14,1072,1752,104);x.fill();x.strokeStyle='rgba(214,170,110,.55)';x.lineWidth=2.5;x.beginPath();x.roundRect(3,13,1074,1754,105);x.stroke();
 // lower panel: speaker, name, two knobs
 x.fillStyle='rgba(12,7,4,.55)';for(let q=0;q<9;q++){x.beginPath();x.roundRect(66,1796+q*11.5,330,5.5,3);x.fill();}
 x.textAlign='center';x.textBaseline='middle';x.font='52px SK';x.fillStyle='rgba(20,9,3,.8)';x.fillText('Vigil',563,1845);const gd=x.createLinearGradient(0,1815,0,1870);gd.addColorStop(0,'#f2d79a');gd.addColorStop(.5,'#c9974a');gd.addColorStop(1,'#8a5c26');x.fillStyle=gd;x.fillText('Vigil',561,1842);
 for(const [X,l] of [[815,-.7],[960,.9]]){let q=x.createRadialGradient(X,1846,10,X,1852,62);q.addColorStop(0,'rgba(0,0,0,.75)');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(X-70,1780,140,140);q=x.createLinearGradient(X-46,1796,X+46,1888);q.addColorStop(0,'#e9dcc0');q.addColorStop(.45,'#a89370');q.addColorStop(1,'#4b3d28');x.fillStyle=q;x.beginPath();x.arc(X,1842,46,0,7);x.fill();q=x.createRadialGradient(X-12,1828,4,X,1842,36);q.addColorStop(0,'#5a5148');q.addColorStop(1,'#1d1916');x.fillStyle=q;x.beginPath();x.arc(X,1842,35,0,7);x.fill();x.strokeStyle='#f2e4c4';x.lineWidth=5;x.lineCap='round';x.beginPath();x.moveTo(X+12*Math.sin(l),1842-12*Math.cos(l));x.lineTo(X+29*Math.sin(l),1842-29*Math.cos(l));x.stroke();}
 return c;}
// the same set, drawn: flat colours and a thick line
function cartoon(c,x){const I='#1d1230',bx=(a,b,w,h,r,f,l=9)=>{x.beginPath();x.roundRect(a,b,w,h,r);x.fillStyle=f;x.fill();if(l){x.strokeStyle=I;x.lineWidth=l;x.stroke();}};x.lineCap=x.lineJoin='round';x.fillStyle='#c9702f';x.fillRect(0,0,1080,1920);x.strokeStyle='#a5521f';x.lineWidth=7;for(const [y,a,b] of [[1786,420,500],[1802,24,120],[1874,430,650],[1893,40,210],[1788,690,735],[1896,860,930]]){x.beginPath();x.moveTo(a,y);x.quadraticCurveTo((a+b)/2,y+9,b,y-3);x.stroke();}
 bx(6,14,1068,1754,112,'#3a2a55',12);for(let q=0;q<5;q++)bx(64,1794+q*20,310,9,5,'#5b2a18',0);x.textAlign='center';x.textBaseline='middle';x.font='56px SK';x.lineWidth=14;x.strokeStyle=I;x.strokeText('Vigil',555,1842);x.fillStyle='#ffd75a';x.fillText('Vigil',555,1842);
 for(const [X,l] of [[815,-.7],[960,.9]]){x.beginPath();x.arc(X,1843,45,0,7);x.fillStyle='#f6e3b8';x.fill();x.strokeStyle=I;x.lineWidth=9;x.stroke();x.beginPath();x.arc(X,1843,45,.5,2.6);x.strokeStyle='#cfae78';x.lineWidth=8;x.beginPath();x.arc(X,1843,34,.4,2.4);x.stroke();x.strokeStyle=I;x.lineWidth=10;x.beginPath();x.moveTo(X,1843);x.lineTo(X+30*Math.sin(l),1843-30*Math.cos(l));x.stroke();}return c;}
export function makeTV(W,H,opt={}){const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.outputColorSpace=THREE.LinearSRGBColorSpace;const sc=new THREE.Scene(),cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
 const tx=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=false;t.minFilter=t.magFilter=THREE.LinearFilter;return t;};
 const bl=document.createElement('canvas');bl.width=W>>3;bl.height=H>>3;const bx=bl.getContext('2d'),tB=tx(bl),tC=tx(cabinet(W,H,opt.toon));let tS=null,tG=null;const X=TUBE,cx=(X.x0+X.x1)/2/1080,cy=1-(X.y0+X.y1)/2/1920,hx=(X.x1-X.x0)/2/1080,hy=(X.y1-X.y0)/2/1920,vis=(X.y1-X.y0)/((X.x1-X.x0)/1080)/1920;
 const D={t:0,snow:.10,bw:0,jit:.35,tear:0,roll:0,gh:.10,gain:1,refl:0,pic:1,hue:0,burst:0,bars:0,amb:.42,soft:1};const U={flat_:{value:opt.toon?1:0},S:{value:null},B:{value:tB},C:{value:tC},G:{value:null},r:{value:new THREE.Vector2(W,H)},ln:{value:new THREE.Vector4()},dt:{value:new THREE.Vector4()},sq:{value:new THREE.Vector2(1,1)},tc:{value:new THREE.Vector4(cx,cy,hx,hy)},src:{value:new THREE.Vector2(1-(X.top/1920+vis/2),vis)}};for(const k in D)U[k]={value:D[k]};
 const m=new THREE.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`varying vec2 u;uniform sampler2D S,B,C,G;uniform vec2 r,sq,src;uniform float t,snow,bw,jit,tear,roll,gh,gain,refl,pic,hue,burst,bars,amb,soft;uniform vec4 ln,dt,tc;uniform float flat_;
  float h1(float n){return fract(sin(n*12.9898)*43758.5453);}float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  const vec3 LU=vec3(.299,.587,.114);vec3 yiq(vec3 c){return vec3(dot(c,LU),dot(c,vec3(.596,-.274,-.322)),dot(c,vec3(.211,-.523,.312)));}vec3 rgb(vec3 c){return vec3(c.x+.956*c.y+.621*c.z,c.x-.272*c.y-.647*c.z,c.x-1.106*c.y+1.703*c.z);}
  vec2 toS(vec2 p){return vec2(p.x,src.x+(p.y-.5)*src.y);}
  void main(){vec2 q=(u-tc.xy)/tc.zw;float asp=tc.z*r.x/(tc.w*r.y);float r2=q.x*q.x*.55+q.y*q.y;vec2 g=q*(1.+.022*r2+.010*r2*r2)*1.004;vec2 p=g*.5+.5;
   vec2 e=abs(g)*vec2(asp,1.);float cr=.100;vec2 d=max(e-vec2(asp-cr,1.-cr),0.);float ed=length(d)-cr;float in_=smoothstep(.0030,-.0030,ed);
   float lin=floor(p.y*480.),tk=floor(t*30.);vec2 pq=(p-.5)/sq+.5;float ins=step(0.,pq.x)*step(pq.x,1.)*step(0.,pq.y)*step(pq.y,1.);
   float yy=fract(pq.y+roll);float x=pq.x;x+=(h1(lin+tk*7.)-.5)*.0014*jit;x+=.0010*jit*sin(p.y*9.+t*2.1)+.0005*jit*sin(p.y*41.-t*7.);
   float band=smoothstep(.045,.0,abs(p.y-fract(.93-t*.045)));x+=band*tear*(vn(vec2(p.y*160.,tk))-.5)*.10;x+=tear*.05*(vn(vec2(p.y*7.+t*3.,tk*.5))-.5);
   float gl=step(.985-.14*burst,h1(floor(p.y*22.)+tk*3.))*(burst+tear*.4);x+=gl*(h1(floor(p.y*22.)+tk)-.5)*.16;
   vec2 v=toS(vec2(x,yy));float o=1./1080.;
   float Y=0.,w=0.;for(int i=-2;i<=2;i++){float k=exp(-float(i*i)/2.6);Y+=k*dot(texture2D(S,v+vec2(float(i)*o*1.25,0.)).rgb,LU);w+=k;}Y/=w;
   float Yw=.5*(dot(texture2D(S,v+vec2(-7.*o,0.)).rgb,LU)+dot(texture2D(S,v+vec2(-11.*o,0.)).rgb,LU));Y+=clamp(Y-Yw,-.35,.35)*.16;
   vec3 Cc=vec3(0.);w=0.;for(int i=-4;i<=4;i++){float k=exp(-float(i*i)/8.);Cc+=k*yiq(texture2D(S,v+vec2((float(i)*3.1+4.)*o*soft,0.)).rgb);w+=k;}Cc/=w;
   Y=mix(Y,dot(texture2D(S,v-vec2(26.*o,0.)).rgb,LU),gh);
   float cn=vn(vec2(p.x*26.,p.y*120.+tk*17.))-.5,cm=vn(vec2(p.x*20.+9.,p.y*110.-tk*13.))-.5;vec2 ch=Cc.yz*(1.-bw)*.98;ch+=vec2(cn,cm)*.050*(1.-bw)*(.4+2.*snow);float a=hue+.045*sin(t*.7+p.y*2.);ch=mat2(cos(a),-sin(a),sin(a),cos(a))*ch;
   vec3 bb=texture2D(B,v).rgb;Y+=dot(bb,LU)*.10;ch+=yiq(bb).yz*.10*(1.-bw);
   float n1=h2(floor(vec2(p.x*430.,p.y*760.))+tk*vec2(13.,7.)),n2=vn(vec2(p.x*210.+tk*31.,p.y*620.+tk*17.));float n=mix(n2,n1,.55);float st=step(.9999-.008*snow-.01*burst,h2(vec2(floor(p.x*9.+h1(lin)*9.),lin+tk*11.)));
   Y+=(n-.5)*snow*(.70+.6*(1.-Y))+st*(.20+snow)*.8*n1;float bk=clamp(burst,0.,1.)*(.55+.45*step(.35,vn(vec2(p.y*9.,tk))));Y=mix(Y,pow(n1,1.6)*.95+.04,bk);ch*=1.-.8*burst;
   Y=mix(Y,Y*.55+.25*n1,band*(.25+tear));Y*=1.+.035*sin(6.283*(p.y*1.1+t*.23));Y*=1.+.018*(h1(tk)-.5);
   vec3 c=rgb(vec3((Y-.030)*1.04*gain+.030,ch*gain));c=mix(c,c*vec3(1.02,1.0,.95),.6);c=max(c,0.)*pic*ins*(1.+1.8*(1.-sq.y));
   float bar=smoothstep(.035,.0,abs(fract(pq.y+roll+.5)-.5))*step(.002,abs(fract(roll+.5)-.5));c*=1.-.92*bar;
   if(ln.w>0.){float ly=abs(p.y-ln.x),lx=abs(p.x-.5);float L=exp(-pow(ly/max(ln.z,1e-4),2.))*smoothstep(ln.y+.03,ln.y,lx);c+=vec3(.86,.95,1.)*L*ln.w;c+=vec3(.5,.65,.8)*exp(-ly*22.)*smoothstep(ln.y+.25,ln.y,lx)*ln.w*.30;}
   if(dt.w>0.){vec2 dd=(p-dt.xy)*vec2(1.,1./asp);float l=length(dd);c+=vec3(.93,.98,1.)*(smoothstep(dt.z*1.4,dt.z*.8,l)+.55*exp(-l*60.)+.12*exp(-l*8.))*dt.w;}
   c*=1.-.38*smoothstep(.55,1.75,r2);
   // what the glass gives back: the dark room, and a pale window in the corner
   if(refl>0.){vec2 rp=toS(p);vec3 G0=texture2D(G,rp).rgb*.6+.1*(texture2D(G,rp+vec2(2.*o,0.)).rgb+texture2D(G,rp-vec2(2.*o,0.)).rgb+texture2D(G,rp+vec2(0.,1.2*o)).rgb+texture2D(G,rp-vec2(0.,1.2*o)).rgb);float gy=dot(G0,LU);G0=mix(vec3(gy)*vec3(.90,1.0,1.02),G0,.74);c+=G0*refl*(1.-.45*smoothstep(.35,1.7,r2))*(1.-.75*min(1.,dot(c,LU)*1.6));}
   vec2 wq=(p-vec2(.185,.915))*mat2(.97,-.20,.20,.97);float wd=smoothstep(.105,.085,abs(wq.x))*smoothstep(.040,.033,abs(wq.y))*(1.-.9*smoothstep(.005,.0025,abs(wq.x)));c+=vec3(.75,.85,1.)*wd*.030;
   c+=(h2(u*r+tk)-.5)*.012;
   // the cabinet, lit by the picture
   vec2 np=clamp(p,vec2(.02),vec2(.98)),nq=(np-.5)/sq+.5;float ib=step(0.,nq.x)*step(nq.x,1.)*step(0.,nq.y)*step(nq.y,1.);vec3 gw=texture2D(B,toS(np)).rgb*pic*ib*gain+vec3(.55)*burst*pic;if(flat_>0.)gw=vec3(.30+.45*dot(texture2D(B,vec2(.5,.5)).rgb,LU))*pic*ib;float far=max(ed,0.);vec3 cab=texture2D(C,u).rgb;cab=flat_>0.?cab*(amb*1.35+gw*1.1):cab*(amb*1.35+gw*(1.15*exp(-far*6.)+.20))+gw*gw*.06*exp(-far*42.)*step(0.,ed);
   c=mix(cab,c*mix(.45,1.,smoothstep(.0,-.030,ed)),in_);gl_FragColor=vec4(clamp(c,0.,1.),1.);}`});
 sc.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),m));
 return {canvas:R.domElement,U,draw(s,o={}){if(!tS){tS=tx(s);U.S.value=tS;}tS.needsUpdate=true;bx.filter='blur(5px)';bx.drawImage(s,0,0,bl.width,bl.height);tB.needsUpdate=true;if(o.glass){if(!tG){tG=tx(o.glass);U.G.value=tG;}tG.needsUpdate=true;}
  for(const k in D)U[k].value=o[k]??D[k];if(!o.glass)U.refl.value=0;U.ln.value.set(...(o.line||[0,0,0,0]));U.dt.value.set(...(o.dot||[.5,.5,0,0]));U.sq.value.set(...(o.sq||[1,1]));R.render(sc,cam);return R.domElement;}};}
