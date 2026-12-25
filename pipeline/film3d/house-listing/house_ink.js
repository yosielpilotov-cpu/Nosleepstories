// Hand-coloured engraving for "The House Was Cheap": every mesh carries three materials (ink hatching, flat colour wash, normal+id) and the post joins them.
// Day = dark ink on tinted paper; night = pale cuts on black, tinted by the lamps. Contract of the ink pass: (line value, light, warmth or 1 for eyes, depth).
import {THREE} from './world.js';import {NZ} from './engrave.js';
export const U={uPx:{value:.001},uGap:{value:7},uBoil:{value:0},uGain:{value:1}};
const PL=`float l1(float c,float P,float w){float f=max(fwidth(c),1e-6);float a=abs(fract(c/P+.5)-.5)*P;return (1.-smoothstep(w*f*.5,w*f*.5+f,a))*smoothstep(3.,8.,P/f);}
vec2 plq(vec3 p,vec3 n){n=abs(n);return n.y>.7?p.xz:(n.x>.7?p.zy:p.xy);}`;
// patterns: LN = drawn line, MX = second colour. q = position on the face, in metres
export const PT={none:'',clap:'if(abs(vLn.y)<.7)LN=l1(vLp.y,.18,1.7);',louver:'LN=.8*l1(vLp.y,.07,1.4);',
 shingle:'{float r=floor(vLp.x/.30);LN=max(l1(vLp.x,.30,1.6),.8*l1(vLp.z+mod(r,2.)*.14,.28,1.3)*step(.5,abs(vLn.y)));}',
 tile:'LN=.85*max(l1(q.x,.15,1.4),l1(q.y,.15,1.4));',tiny:'{vec2 t=floor(q/.10);MX=step(.5,mod(t.x+t.y,2.));LN=.5*max(l1(q.x,.10,1.),l1(q.y,.10,1.));}',
 check:'{vec2 t=floor(q/.42);MX=step(.5,mod(t.x+t.y,2.));LN=max(l1(q.x,.42,1.4),l1(q.y,.42,1.4));}',
 ging:'{vec2 t=step(.5,fract(vUv*vec2(14.,8.)));MX=(t.x+t.y)*.5;}',
 planks:'{float r=floor(q.x/.15);LN=max(l1(q.x,.15,1.5),l1(q.y+fract(r*.371)*1.9,1.9,1.5)*step(abs(q.x/.15-r-.5),.49));MX=.75*fract(r*.618);}',
 plankx:'{float r=floor(q.y/.15);LN=max(l1(q.y,.15,1.5),l1(q.x+fract(r*.371)*1.9,1.9,1.5));MX=.75*fract(r*.618);}',
 stripe:'MX=smoothstep(.49,.51,abs(fract(q.x/.24)-.5)*2.);LN=.35*l1(q.x-.06,.12,1.);',
 dots:'{vec2 t=fract(vUv*vec2(16.,20.)+vec2(.5*step(.5,fract(vUv.y*10.)),0.))-.5;MX=1.-smoothstep(.20,.24,length(t));}',
 paper:'{vec2 k=q/.34;float o=mod(floor(k.y),2.);vec2 t=fract(vec2(k.x+o*.5,k.y))-.5;float a=atan(t.y,t.x),r=length(t);MX=1.-smoothstep(.13+.07*cos(a*5.),.15+.07*cos(a*5.),r);MX=max(MX,(1.-smoothstep(.015,.03,abs(t.x)))*step(t.y,-.1));}',
 quilt:'{vec2 k=q/.27;vec2 f=fract(k)-.5;float h=eh(floor(k)+3.);MX=mod(floor(h*3.),3.)*.5;MX=mix(MX,1.-MX,step(abs(f.x)+abs(f.y),.34));LN=max(max(l1(q.x,.27,1.4),l1(q.y,.27,1.4)),.7*(1.-smoothstep(.0,.02,abs(abs(f.x)+abs(f.y)-.34))));}',
 flag:'{float r=floor(q.y/.55);float cx=q.x+.33*mod(r,2.)+.1*eh(vec2(r,2.));LN=max(l1(q.y+.03*sin(q.x*7.),.55,2.),l1(cx+.03*sin(q.y*9.),.62,2.));MX=.8*eh(vec2(floor(cx/.62+.5),r));}',
 leaf:'{vec3 k=vLp*7.;float a=en(k.xy+k.z*.7),b=en(k.zy*1.3+k.x*.6+9.);float w=a-b;float f=max(fwidth(w),1e-5);LN=(1.-smoothstep(1.1*f,2.2*f,abs(w)))*smoothstep(.50,.62,en(k.xz*.9+k.y+3.))*smoothstep(.20,.06,f);}',
 grass:'{vec2 k=q/vec2(.36,.46);vec2 c=floor(k);vec2 f=fract(k)-vec2(.28+.44*eh(c),.20+.4*eh(c+7.));float e=9.;for(int j=-1;j<2;j++){float x=f.x-float(j)*(.05+.22*max(0.,f.y));e=min(e,max(abs(x)/.020,abs(f.y-.09)/.13));}float w=max(fwidth(q.x)/.36/.020,.05);LN=(1.-smoothstep(1.,1.+w,e))*step(.42,eh(c+3.))*smoothstep(.030,.012,fwidth(q.x));MX=.5*en(q*1.3);}',
 slab:'LN=max(l1(q.y,1.2,2.2),0.);MX=.4*eh(vec2(3.,floor(q.y/1.2+.5)));',
 asph:'LN=.0;MX=step(.90,eh(floor(vLp.xz*24.)))*.6;',carpet:'LN=.6*l1(abs(q.x)-.30,9.,2.5);MX=step(.30,abs(q.x));'};
const HAT=`uniform float uPx,uGap,uBoil,uGain;varying vec3 vWp;varying vec3 vWn;varying vec3 vLp;varying vec3 vLn;varying float vDz;varying vec2 vUw;${NZ}${PL}
float hatch(vec3 d,vec3 n,float k,float gap,float sd,float bo){float fw=uPx*vDz*max(.16,length(d-n*dot(n,d)));float lv=log2(fw*gap),fl=floor(lv),f=lv-fl;float P=exp2(fl+1.);
 float c=dot(vWp,d)+fw*gap*.42*(en(vec2(dot(vWp,d.yzx)*2.1/P*.11+sd,bo+sd))-.5);float x=c/P;float a=abs(fract(x)-.5)*2.;float aa=2.2*fw/P;float ln=smoothstep(k-aa,k+aa,a);
 float P2=P*2.;float b=abs(fract(c/P2)-.5)*2.;float aa2=2.2*fw/P2;float ln2=smoothstep(k-aa2,k+aa2,b);return mix(ln2,ln,smoothstep(.25,.75,f));}`;
const cache={};
export function ink(g=1,o={}){const key=['h',g,o.pat||'',o.dir||'',o.gap||1,o.vc?1:0,o.still?1:0,o.side||0,o.em||'',o.k??1,o.map?o.map.id:''].join('|');if(cache[key])return cache[key];
 const m=new THREE.MeshLambertMaterial({color:new THREE.Color(g,g,g),vertexColors:!!o.vc,side:o.side??0});if(o.em)m.emissive=new THREE.Color(...o.em);
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U,{tM:{value:o.map||null}});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;varying vec3 vWn;varying vec3 vLp;varying vec3 vLn;varying float vDz;varying vec2 vUw;').replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;vWn=normalize(mat3(modelMatrix)*objectNormal);vLp=transformed;vLn=objectNormal;vDz=-mvPosition.z;vUw=uv;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D tM;\n'+HAT).replace('#include <opaque_fragment>',`vec2 vUv=vUw;float L=dot(outgoingLight,vec3(.35,.5,.15))*uGain;L=pow(clamp(L,0.,4.),.5);L=clamp(L,0.,1.);float wm=clamp((outgoingLight.r-outgoingLight.b)/(outgoingLight.r+outgoingLight.b+1e-4)*1.7,0.,1.)*.8;
   vec3 n=normalize(vWn)*(gl_FrontFacing?1.:-1.);vec3 d=abs(n.y)>.72?normalize(vec3(.25,0.,1.)):normalize(vec3(${o.dir||'.16,1.,.10'}));vec3 e=abs(n.y)>.72?normalize(vec3(1.,0.,.2)):normalize(vec3(.9,.75,.35));float bo=${o.still?'0.':'uBoil'};float gp=uGap*${(o.gap||1).toFixed(2)};
   float A=hatch(d,n,clamp(1.-L*1.22,0.,1.)*1.06-.03,gp,0.,bo),B=hatch(e,n,clamp(.86-L*1.9,0.,1.)*1.05-.03,gp,3.,bo);float v=A*B;v*=smoothstep(.015,.07,L);
   vec2 q=plq(vLp,vLn);float LN=0.,MX=0.;${PT[o.pat||'none']}v*=1.-LN*.85;${o.map?'v*=.25+.75*smoothstep(.05,.45,dot(texture2D(tM,vUw).rgb,vec3(.33)));':''}
   gl_FragColor=vec4(v,L,wm,vDz);`).replace('#include <tonemapping_fragment>','').replace('#include <colorspace_fragment>','').replace('#include <fog_fragment>','').replace('#include <dithering_fragment>','').replace('#include <premultiplied_alpha_fragment>','');};
 m.customProgramCacheKey=()=>key;m.blending=THREE.NoBlending;return cache[key]=m;}
const hex=c=>{const v=parseInt(c.slice(1),16);return new THREE.Vector3((v>>16&255)/255,(v>>8&255)/255,(v&255)/255);};
const ORIG=typeof location!='undefined'&&new URLSearchParams(location.search).get('toon')=='1';const FV=(ORIG?'attribute vec3 orig;':'')+'varying vec3 vLp;varying vec3 vLn;varying vec2 vUv;varying vec3 vC;void main(){vLp='+(ORIG?'orig':'position')+';vLn=normal;vUv=uv;vC=vec3(1.);\n#ifdef VC\nvC=color;\n#endif\ngl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
export function flat(c,o={}){const key=['f',c,o.c2||'',o.pat||'',o.vc?1:0,o.side||0,o.map?o.map.id:''].join('|');if(cache[key])return cache[key];
 return cache[key]=new THREE.ShaderMaterial({uniforms:{a:{value:hex(c)},b:{value:hex(o.c2||c)},tM:{value:o.map||null}},vertexColors:!!o.vc,defines:o.vc?{VC:1}:{},side:o.side??0,blending:THREE.NoBlending,vertexShader:FV,
  fragmentShader:`varying vec3 vLp;varying vec3 vLn;varying vec2 vUv;varying vec3 vC;uniform vec3 a,b;uniform sampler2D tM;${NZ}${PL}void main(){vec2 q=plq(vLp,vLn);float LN=0.,MX=0.;${PT[o.pat||'none']}vec3 c=mix(a,b,MX);${o.map?'c=texture2D(tM,vUv).rgb;':''}${o.vc?'float l=dot(vC,vec3(.33));c*=mix(.10,1.,smoothstep(.02,.34,l));':''}gl_FragColor=vec4(c,1.);}`});}
export const nid=(id,side=0)=>new THREE.ShaderMaterial({uniforms:{i:{value:id/1024}},side,blending:THREE.NoBlending,vertexShader:'varying vec3 n;void main(){n=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 n;uniform float i;void main(){gl_FragColor=vec4(normalize(n)*(gl_FrontFacing?1.:-1.)*.5+.5,i);}'});
export function makePost(){return new THREE.ShaderMaterial({uniforms:{tI:{value:null},tF:{value:null},tN:{value:null},px:{value:new THREE.Vector2()},s:{value:1},K:{value:0},night:{value:0},skA:{value:new THREE.Vector3(.60,.76,.80)},skB:{value:new THREE.Vector3(.97,.90,.76)},hor:{value:.5},him:{value:0},fog:{value:1e4},vig:{value:1},ex:{value:1},stars:{value:0},gl:{value:new THREE.Vector4(.5,.5,.4,0)},loc:{value:.5},blk:{value:0}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`varying vec2 u;uniform sampler2D tI,tF,tN;uniform vec2 px;uniform float s,K,night,hor,him,fog,vig,ex,stars,loc,blk;uniform vec3 skA,skB;uniform vec4 gl;${NZ}
 void main(){vec2 q=u/px/s;vec2 uu=u;if(abs(texture2D(tN,u).a-him)>.0004)uu+=(vec2(en(q*.021+K*7.3),en(q*.021+50.+K*5.1))-.5)*2.6*px*s;
  vec4 c=texture2D(tI,uu),f=texture2D(tF,uu),n=texture2D(tN,uu);float z=abs(c.a);vec3 nn=n.xyz*2.-1.;
  float eo=0.,ec=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 d=vec2(cos(a),sin(a))*px*s;vec4 ci=texture2D(tI,uu+d*1.9),ni=texture2D(tN,uu+d*1.9),n2=texture2D(tN,uu+d*1.2);float dz=abs(abs(ci.a)-z)/max(.05,min(z,abs(ci.a)));eo=max(eo,smoothstep(.035,.07,dz));eo=max(eo,smoothstep(.0002,.0005,abs(ni.a-n.a))*.95);ec=max(ec,smoothstep(.10,.32,1.-dot(n2.xyz*2.-1.,nn)));}
  float far=clamp(1.-(z-14.)/40.,.25,1.);float ed=max(eo,ec*.8)*(z>900.?eo:far);float pr=.5*en(q*.9)+.5*eh(floor(q));float gr=.6*en(q*.05)+.4*en(q*.35);vec3 o;
  bool sky=z>900.;bool eye=c.b>.9&&!sky;
  if(night<.5){vec3 ik=vec3(.085,.070,.080);
   if(sky){float y=u.y;vec3 w=mix(skB,skA,smoothstep(hor,1.02,y));float cl=smoothstep(.52,.70,.6*en(vec2(q.x*.0031+3.,q.y*.0085))+.3*en(vec2(q.x*.009,q.y*.022))+.1*en(q*.05))*smoothstep(hor+.02,hor+.2,y);w=mix(w,vec3(.99,.955,.87),cl*.9);float ln=abs(fract((q.y+7.*en(vec2(q.x*.008,q.y*.02+K)))/13.)-.5)*2.;float k=.10+.26*smoothstep(hor,1.,y)*(1.-cl);o=w*(1.-.16*smoothstep(1.-k,1.-k+.16,ln));o=mix(o,ik,ed*.9);}
   else{vec3 w=f.rgb;float sh=smoothstep(.16,.60,c.g);w*=mix(vec3(.60,.60,.72),vec3(1.05,1.03,.99),sh);w=mix(w,vec3(1.,.96,.86)*dot(w,vec3(.4)),.10);w*=.93+.12*gr;float v=mix(1.,c.r,.80);v*=1.-.10*pr;o=mix(ik,w,v);o=mix(o,ik,ed*.93);}
   if(eye)o=mix(ik,vec3(1.,.985,.93),c.r);o=mix(o,o*vec3(1.02,.985,.93),.6);}
  else{vec3 ik=vec3(.020,.026,.040);
   vec2 gd=(u-gl.xy)*vec2(1.,px.x/px.y);float g=gl.w*exp(-dot(gd,gd)/(gl.z*gl.z));float br=clamp(.10+g,0.,1.);float wv=q.y+22.*en(vec2(q.x*.0042+3.,q.y*.006))+8.*en(vec2(q.x*.013,q.y*.02+7.+K));float ln=abs(fract(wv/15.)-.5)*2.;float cut=smoothstep(1.-br*.95-.16,1.-br*.95+.16,ln);
   vec3 sk=mix(vec3(.026,.040,.066),mix(vec3(.13,.22,.31),vec3(.62,.66,.58),g),cut*(.35+.65*br));vec2 sc=floor(q/46.);float shh=eh(sc);vec2 sp=(fract(q/46.)-.5)*46.-vec2(eh(sc+3.)-.5,eh(sc+9.)-.5)*26.;sk=mix(sk,vec3(.80,.88,.90),stars*step(.84,shh)*smoothstep(1.4+2.4*fract(shh*37.),.4,length(sp)));
   if(sky)o=mix(mix(sk,ik,ed*.6),vec3(.006,.008,.012),blk);
   else{float fo=1.-exp(-pow(z/fog,2.2));float v=mix(c.r,c.g>.42?0.:.30,ed*(1.-fo));v*=1.-.16*pr*step(.3,v);float w=c.b/.8;vec3 pa=mix(vec3(.30,.45,.58),vec3(.86,.90,.88),smoothstep(.30,.85,c.g));pa=mix(pa,mix(vec3(.72,.34,.12),vec3(1.,.80,.46),smoothstep(.25,.8,c.g)),clamp(w*1.4,0.,1.));vec3 lc=f.rgb/max(.18,dot(f.rgb,vec3(.36,.5,.14)));pa*=mix(vec3(1.),clamp(lc,0.,1.9),loc);o=mix(ik+f.rgb*c.g*.11,pa,clamp(v,0.,1.));o=mix(o,sk,fo);}
   if(eye)o=vec3(.985,.975,.90)*c.r;}
  vec2 vg=u-.5;o*=1.-vig*mix(.20,.50,night)*smoothstep(.30,.80,length(vg*vec2(.92,1.)));o*=ex;o+=(eh(q+K)-.5)*.018;gl_FragColor=vec4(o,1.);}`});}
