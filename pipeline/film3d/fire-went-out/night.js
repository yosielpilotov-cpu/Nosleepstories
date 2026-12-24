// Night version of engrave.js: ink lines in moonlight, a warm zone around the fire (b channel 0..0.8), mist by depth, and eyes that can be moons (b=1).
import {THREE,rng} from './world.js';import {EU as E0,NZ} from './engrave.js';
export const EU=Object.assign(E0,{uFire:{value:new THREE.Vector4(0,.5,0,1)}});
const HAT=`uniform float uPx,uGap,uBoil,uGain;uniform vec4 uFire;varying vec3 vWp;varying vec3 vWn;varying float vDz;${NZ}
float hatch(vec3 d,vec3 n,float k,float gap,float sd,float bo){float fw=uPx*vDz*max(.16,length(d-n*dot(n,d)));float lv=log2(fw*gap),fl=floor(lv),f=lv-fl;float P=exp2(fl+1.);
 float c=dot(vWp,d)+fw*gap*.42*(en(vec2(dot(vWp,d.yzx)*2.1/P*.11+sd,bo+sd))-.5);float x=c/P;float a=abs(fract(x)-.5)*2.;float aa=2.2*fw/P;float ln=smoothstep(k-aa,k+aa,a);
 float P2=P*2.;float b=abs(fract(c/P2)-.5)*2.;float aa2=2.2*fw/P2;float ln2=smoothstep(k-aa2,k+aa2,b);return mix(ln2,ln,smoothstep(.25,.75,f));}`;
export function ink(g,o={}){const m=new THREE.MeshLambertMaterial({color:new THREE.Color(g,g,g),vertexColors:!!o.vc,side:o.side??0});m.onBeforeCompile=s=>{Object.assign(s.uniforms,EU);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;varying vec3 vWn;varying float vDz;').replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;vWn=normalize(mat3(modelMatrix)*objectNormal);vDz=-mvPosition.z;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+HAT).replace('#include <opaque_fragment>',`float L=dot(outgoingLight,vec3(.35,.5,.15))*uGain;L=pow(clamp(L,0.,4.),.5);L=clamp(L,0.,1.);
   vec3 n=normalize(vWn);vec3 fd=uFire.xyz-vWp;float wm=uFire.w*exp(-dot(fd,fd)/11.)*(.45+.55*clamp(dot(n,normalize(fd))*1.6+.3,0.,1.));
   vec3 d=abs(n.y)>.72?normalize(vec3(.25,0.,1.)):normalize(vec3(${o.dir||'.16,1.,.10'}));vec3 e=abs(n.y)>.72?normalize(vec3(1.,0.,.2)):normalize(vec3(.9,.75,.35));float bo=${o.still?'0.':'uBoil'};float gp=uGap*${(o.gap||1).toFixed(2)};
   float A=hatch(d,n,clamp(1.-L*1.22,0.,1.)*1.06-.03,gp,0.,bo),B=hatch(e,n,clamp(.86-L*1.9,0.,1.)*1.05-.03,gp,3.,bo);float v=A*B;v*=smoothstep(.015,.07,L);
   gl_FragColor=vec4(v,L,clamp(wm,0.,1.)*.8,vDz);`).replace('#include <tonemapping_fragment>','').replace('#include <colorspace_fragment>','').replace('#include <fog_fragment>','').replace('#include <dithering_fragment>','').replace('#include <premultiplied_alpha_fragment>','');};
  m.customProgramCacheKey=()=>'night'+(o.still?'s':'')+(o.dir||'')+(o.gap||1)+(o.vc?1:0);m.blending=THREE.NoBlending;return m;}
export const inkify=(g,f)=>g.traverse(o=>{if(o.isLight){o.visible=false;o.intensity=0;}if(o.isMesh){o.material=f(o);o.customDepthMaterial=undefined;}});
// eyes: uMoon 1 = a full moon, 0 = its own pale eye; uLid 0 open .. 1 closed
export const EY={uMoon:{value:0},uLid:{value:0},uBr:{value:1}};
export const eyeMat=map=>new THREE.ShaderMaterial({uniforms:{...EY,map:{value:map}},blending:THREE.NoBlending,vertexShader:'varying vec2 u;varying vec3 q;varying float z;void main(){u=uv;q=normalize(position);vec4 p=modelViewMatrix*vec4(position,1.);z=-p.z;gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 u;varying vec3 q;varying float z;uniform sampler2D map;uniform float uMoon,uLid,uBr;${NZ}
 void main(){float e=pow(dot(texture2D(map,u).rgb,vec3(.33)),.55)*1.08;vec2 p=q.xy*2.6;float m=.98-.24*smoothstep(.45,.75,.6*en(p*1.2+4.)+.4*en(p*2.6+9.));for(int i=0;i<7;i++){vec2 c=vec2(eh(vec2(float(i),3.)),eh(vec2(float(i),8.)))*1.5-.75;float r=.05+.13*eh(vec2(float(i),5.));float d=length(q.xy-c);m-=(.03+.10*uMoon)*smoothstep(.03,.0,abs(d-r));}
  float rr=length(q.xy);float pu=(1.-uMoon)*smoothstep(.125,.105,rr);float v=m*(1.-.20*(1.-uMoon)*smoothstep(.55,.95,rr));v*=1.-(1.-uMoon)*.30*smoothstep(.05,.0,abs(rr-.20));v=mix(v,.01,pu)*uBr;float lid=(1.-uLid)*1.04;float cl=smoothstep(lid-.05,lid,abs(q.y+.08*q.x*q.x));if(uLid<.01)cl=0.;gl_FragColor=cl>.5?vec4(0.,.3,0.,z):vec4(v,1.,1.,z);}`});
// the fire: flat tongues of colour, redrawn 8 times a second
export const fireMat=(s=0)=>new THREE.ShaderMaterial({uniforms:{T:{value:0},S:{value:s}},side:2,blending:THREE.NoBlending,vertexShader:'varying vec2 u;varying float z;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);z=-p.z;gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 u;varying float z;uniform float T,S;${NZ}void main(){float y=u.y,x=(u.x-.5)*2.;float w=(en(vec2(x*2.2+S*9.,y*2.6-T*2.4))-.5)*.9*y+(en(vec2(x*6.+S,y*6.-T*4.))-.5)*.35*y;x+=w;float r=.62*sqrt(max(0.,sin(min(1.,y*1.08+.09)*3.1416)))*pow(1.-y,.55)+.02;r*=.72+.55*en(vec2(x*3.+S*4.,T*1.7));float k=abs(x)/max(r,.001)+.15*y;
  if(k>1.)discard;vec3 c=k>.86?vec3(.10,.03,.02):k>.60?vec3(.86,.25,.07):k>.32?vec3(.98,.55,.12):vec3(1.,.90,.58);gl_FragColor=vec4(c,-z);}`});
export function makePost(W,H){return new THREE.ShaderMaterial({uniforms:{t:{value:null},px:{value:new THREE.Vector2(1/W,1/H)},s:{value:W/1080},T:{value:0},vig:{value:1},uFog:{value:26},uSk:{value:0},uGl:{value:new THREE.Vector4(.5,.5,.5,1)},uFl:{value:new THREE.Vector4(.5,.5,.3,0)},uNight:{value:1},uStar:{value:1}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D t;uniform vec2 px;uniform float s,T,vig,uFog,uSk,uNight,uStar;uniform vec4 uGl,uFl;${NZ}
 void main(){vec4 c=texture2D(t,u);float z=abs(c.a);vec2 q=u/px/s;float ar=px.x/px.y;vec3 ik=vec3(.020,.028,.040);
  // sky and mist: long wavy cuts, thicker where the glow is
  vec2 gd=(u-uGl.xy)*vec2(1.,1./ar);float gl=uGl.w*exp(-dot(gd,gd)/(uGl.z*uGl.z));float br=clamp(.10+gl,0.,1.);
  float yy=(u.y+uSk)*1920.;float wv=yy+26.*en(vec2(q.x*.0042+3.,yy*.006))+9.*en(vec2(q.x*.013,yy*.02+7.));float ln=abs(fract(wv/15.)-.5)*2.;float cut=smoothstep(1.-br*.95-.16,1.-br*.95+.16,ln);
  vec3 sky=mix(vec3(.030,.050,.072),mix(vec3(.15,.27,.33),vec3(.52,.68,.68),gl),cut*(.35+.65*br));vec2 sc=floor(vec2(q.x,yy)/46.);float sh=eh(sc);vec2 sp=(fract(vec2(q.x,yy)/46.)-.5)*46.-vec2(eh(sc+3.)-.5,eh(sc+9.)-.5)*26.;sky=mix(sky,vec3(.80,.88,.86),uStar*step(.86,sh)*smoothstep(1.4+2.4*fract(sh*37.),.4,length(sp)));
  sky=mix(ik,sky,uNight);float pr=.5*en(q*.9)+.5*eh(floor(q));vec3 o;
  float e=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 d=vec2(cos(a),sin(a))*px*s*2.1;vec4 y4=texture2D(t,u+d);float y=y4.a;if(c.a*y>0.)e=max(e,(z-abs(y))/max(.05,min(z,abs(y))));}
  float ed=smoothstep(.035,.075,abs(e));float f=z>900.?1.:1.-exp(-pow(z/uFog,2.2));
  if(c.a<0.){o=c.rgb;}else if(c.b>.9){o=vec3(.985,.965,.86)*c.r;}
  else{float v=c.r;v=mix(v,c.g>.42?0.:.34,ed*(1.-f));v*=1.-.16*pr*step(.3,v);float w=c.b/.8;vec3 pa=mix(vec3(.36,.52,.57),vec3(.86,.88,.80),smoothstep(.35,.85,c.g));pa=mix(pa,mix(vec3(.80,.30,.10),vec3(1.,.76,.42),smoothstep(.25,.8,c.g)),clamp(w*1.7,0.,1.));o=mix(ik+vec3(.05,.012,.0)*w,pa,clamp(v,0.,1.));o=mix(o,sky,f);}
  vec2 fd=(u-uFl.xy)*vec2(1.,1./ar);float fl=uFl.w*smoothstep(uFl.z,uFl.z*.25,length(fd));if(!(c.b>.9&&c.a>0.))o+=fl*vec3(.17,.18,.15)*(.55+.45*en(q*.012+T));
  vec2 vg=u-.5;o*=1.-vig*.55*smoothstep(.28,.78,length(vg*vec2(.92,1.)));o+=(eh(q+T)-.5)*.022;gl_FragColor=vec4(o,1.);}`});}
// ---- woods. L = [[x,z,r,h,branchStart]...] merged into one trunk mesh and one foliage mesh
export function woods(L,scene,seed=7){const r=rng(seed),P=[],I=[],FP=[],FI=[];const push=(p)=>P.push(...p);
  for(const [x,z,R0,h,bs=.42] of L){const nu=14,nv=26,b0=P.length/3,lx=(r()-.5)*.03*h,lz=(r()-.5)*.02*h,ph=r()*9;for(let j=0;j<=nv;j++){const t=j/nv,y=h*Math.pow(t,1.25)-.1,rr=R0*(1-.72*t)*(1+.7*Math.exp(-t*30));for(let i=0;i<nu;i++){const a=i/nu*6.2832,k=1+.10*Math.sin(a*5+y*1.3+ph)+.07*Math.sin(a*3-y*2.1)+.05*(r()-.5);push([x+lx*t*t+rr*k*Math.cos(a),y,z+lz*t*t+rr*k*Math.sin(a)]);}}
    for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=b0+j*nu+i,b=b0+j*nu+(i+1)%nu;I.push(a,a+nu,b,b,a+nu,b+nu);}
    for(let k=0;k<11;k++){const t=.16+.6*r(),y=h*t,a=r()*6.283,l=(.5+r()*1.1)*(t<bs?.55:1.2),w=.03+.02*r(),c0=P.length/3,rx=x+lx*t*t+R0*(1-.72*t)*.6*Math.cos(a),rz=z+lz*t*t+R0*(1-.72*t)*.6*Math.sin(a);for(let q=0;q<4;q++){const u=q/3,yy=y-.10*l*u+.22*l*u*u*(r()-.2),ww=w*(1-.9*u);for(let m=0;m<4;m++){const b=m*1.5708;push([rx+Math.cos(a)*l*u-Math.sin(a)*ww*Math.cos(b),yy+ww*Math.sin(b),rz+Math.sin(a)*l*u+Math.cos(a)*ww*Math.cos(b)]);}}for(let q=0;q<3;q++)for(let m=0;m<4;m++){const A=c0+q*4+m,B=c0+q*4+(m+1)%4;I.push(A,B,A+4,B,B+4,A+4);}}
    const nl=bs>1?0:7;for(let k=0;k<nl;k++){const t=k/(nl-1),y=h*(bs+(1.02-bs)*t),R=(1.9*(1-.80*t))*(.75+.4*r())*(h/16),n=22,c0=FP.length/3;FP.push(x+lx*t,y+h*.10,z);for(let i=0;i<n;i++){const a=i/n*6.283,q=(i%2?1:.52)*(.8+.4*r());FP.push(x+lx*t+R*q*Math.cos(a),y-R*.32*q-.2*r(),z+R*q*Math.sin(a));}for(let i=0;i<n;i++)FI.push(c0,c0+1+(i+1)%n,c0+1+i);}}
  const mk=(p,i,m)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(i);g.computeVertexNormals();const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;scene.add(o);return o;};
  return [mk(P,I,ink(.55,{dir:'.9,.05,.45',gap:1.1})),mk(FP,FI,ink(.30,{side:2,gap:1.1}))];}
export function grass(n,f,scene,seed=3){const r=rng(seed),P=[],I=[];for(let k=0;k<n;k++){const p=f(r);if(!p)continue;const [x,z]=p,h=.05+.16*r()*r()+.03,a=r()*6.283,w=.010+.008*r(),bx=(r()-.5)*.12,b=P.length/3;P.push(x-w*Math.cos(a),0,z-w*Math.sin(a),x+w*Math.cos(a),0,z+w*Math.sin(a),x+bx,h,z+(r()-.5)*.1);I.push(b,b+1,b+2);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(P.map((_,i)=>i%3==1?1:0),3));g.setIndex(I);const o=new THREE.Mesh(g,ink(.5,{side:2}));scene.add(o);return o;}
