// Engraving look: every 3D material is turned into ink lines that wrap the form; art.js canvases keep their colours. Alpha carries view depth (negative = keep colours).
import {THREE} from './world.js';
export const EU={uPx:{value:.001},uGap:{value:7.5},uBoil:{value:0},uGain:{value:1}};
const NZ=`float eh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float en(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(eh(i),eh(i+vec2(1,0)),f.x),mix(eh(i+vec2(0,1)),eh(i+vec2(1,1)),f.x),f.y);}`;
const HAT=`uniform float uPx,uGap,uBoil,uGain;varying vec3 vWp;varying vec3 vWn;varying float vDz;${NZ}
float hatch(vec3 d,vec3 n,float k,float gap,float sd){float fw=uPx*vDz*max(.16,length(d-n*dot(n,d)));float lv=log2(fw*gap),fl=floor(lv),f=lv-fl;float P=exp2(fl+1.);
 float c=dot(vWp,d)+fw*gap*.42*(en(vec2(dot(vWp,d.yzx)*2.1/P*.11+sd,uBoil+sd))-.5);float x=c/P;float a=abs(fract(x)-.5)*2.;float odd=abs(fract(x*.5)-.5)*2.;
 float a2=abs(fract(x+.5)-.5)*2.;float aa=2.2*fw/P;float w1=1.-smoothstep(k-aa,k+aa,1.-a);float th=k*(1.-0.);float ln=smoothstep(th-aa,th+aa,a);
 float k2=k;float P2=P*2.;float x2=c/P2;float b=abs(fract(x2)-.5)*2.;float aa2=2.2*fw/P2;float ln2=smoothstep(k2-aa2,k2+aa2,b);return mix(ln2,ln,smoothstep(.25,.75,f));}`;
export function ink(g,o={}){const m=new THREE.MeshLambertMaterial({color:new THREE.Color(g,g,g),vertexColors:!!o.vc,side:o.side??0});m.onBeforeCompile=s=>{Object.assign(s.uniforms,EU);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;varying vec3 vWn;varying float vDz;').replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;vWn=normalize(mat3(modelMatrix)*objectNormal);vDz=-mvPosition.z;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+HAT).replace('#include <opaque_fragment>',`float L=dot(outgoingLight,vec3(.35,.5,.15))*uGain;L=pow(clamp(L,0.,4.),.5);L=clamp(L,0.,1.);${o.flat?`float v=${o.flat};L=v;`:`
   vec3 n=normalize(vWn);vec3 d=abs(n.y)>.72?normalize(vec3(.25,0.,1.)):normalize(vec3(${o.dir||'.16,1.,.10'}));vec3 e=abs(n.y)>.72?normalize(vec3(1.,0.,.2)):normalize(vec3(.9,.75,.35));
   float A=hatch(d,n,clamp(1.-L*1.22,0.,1.)*1.06-.03,uGap,0.),B=hatch(e,n,clamp(.86-L*1.9,0.,1.)*1.05-.03,uGap,3.);float v=A*B;v*=smoothstep(.015,.07,L);`}
   gl_FragColor=vec4(v,L,0.,vDz);`).replace('#include <tonemapping_fragment>','').replace('#include <colorspace_fragment>','').replace('#include <fog_fragment>','').replace('#include <dithering_fragment>','').replace('#include <premultiplied_alpha_fragment>','');};
  m.customProgramCacheKey=()=>'ink'+(o.flat||'')+(o.dir||'')+(o.vc?1:0);m.blending=THREE.NoBlending;return m;}
export const inkify=(g,f)=>g.traverse(o=>{if(o.isLight){o.visible=false;o.intensity=0;}if(o.isMesh){const c=o.material.color,q=c?(c.r*.35+c.g*.5+c.b*.15):.5;o.material=f?f(o,q):ink(q,{vc:!!o.geometry.attributes.color});o.customDepthMaterial=undefined;}});
export const VS='varying vec2 u;varying float vDz;varying vec3 vW;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);vDz=-p.z;vW=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*p;}';
export {NZ};
export function makePost(W,H){return new THREE.ShaderMaterial({uniforms:{t:{value:null},px:{value:new THREE.Vector2(1/W,1/H)},s:{value:W/1080},T:{value:0},fade:{value:1},vig:{value:1}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D t;uniform vec2 px;uniform float s,T,fade,vig;${NZ}
 void main(){vec4 c=texture2D(t,u);float z=abs(c.a);vec3 ik=vec3(.045,.038,.040),pa=vec3(.925,.880,.775);vec2 q=u/px/s;
  float gr=.6*en(q*.05)+.4*en(q*.35),pr=.5*en(q*.9)+.5*eh(floor(q));vec3 o;
  float e=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 d=vec2(cos(a),sin(a))*px*s*2.1;float y=texture2D(t,u+d).a;if(c.a*y>0.)e=max(e,(z-abs(y))/max(.05,min(z,abs(y))));else e=max(e,.0);}
  float ed=smoothstep(.035,.075,abs(e));
  if(c.a<0.){o=c.rgb;}else{float v=c.r;v=mix(v,c.g>.42?0.:.62,ed*(1.-step(.9,c.b)));v*=1.-.16*pr*step(.3,v);v=clamp(v,0.,1.);o=mix(ik*(1.+.5*gr),pa*(.90+.13*gr),v);o=mix(o,vec3(.86,.97,1.)*max(c.r,.02),step(.9,c.b));}
  vec2 w=u-.5;o*=1.-vig*.55*smoothstep(.28,.78,length(w*vec2(.92,1.)));o*=fade;o+=(eh(q+T)-.5)*.022;gl_FragColor=vec4(o,1.);}`});}
