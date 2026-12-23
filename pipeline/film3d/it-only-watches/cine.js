// Camera: the scene is rendered in linear HDR with its depth, then depth of field, glow and tone mapping in one pass. Fast moments average several sub-frames (motion blur).
import {THREE} from './world.js';
// every material writes compressed HDR, so antialiasing never leaves bright dots on the edges; T() undoes it
THREE.ShaderChunk.opaque_fragment+='\n{vec3 c_=gl_FragColor.rgb;c_=(c_.r>=0.&&c_.g>=0.&&c_.b>=0.)?min(c_,vec3(9.)):vec3(0.);gl_FragColor.rgb=c_/(1.+max(c_.r,max(c_.g,c_.b)));}\n';
export function makeCine(W,H,exposure=1.35){const out=document.getElementById('c');out.width=W;out.height=H;const o2=out.getContext('2d',{willReadFrequently:false});const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=exposure;
  const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(W,H)});
  const rt0=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:0,depthTexture:new THREE.DepthTexture(W,H)});let cur=rt;   // sub-frames of the motion blur: no antialiasing needed, they are jittered and averaged
  const m=new THREE.ShaderMaterial({uniforms:{t:{value:rt.texture},z:{value:rt.depthTexture},nf:{value:new THREE.Vector2()},foc:{value:2},ap:{value:0},px:{value:new THREE.Vector2(1/W,1/H)},glow:{value:.10}},depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
    fragmentShader:`varying vec2 u;uniform sampler2D t,z;uniform vec2 nf,px;uniform float foc,ap,glow;float dz(vec2 p){float d=texture2D(z,p).x;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
      vec3 T(vec2 p){vec3 c=texture2D(t,p).rgb;return c/max(.12,1.-max(c.r,max(c.g,c.b)));}
      float coc(float d){return clamp(abs(d-foc)/d*ap,0.,26.);}
      void main(){float d0=dz(u),c0=coc(d0);vec3 s=T(u);float w=1.;vec3 b=vec3(0.);float an=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.283;
        if(ap>0.)for(int i=0;i<20;i++){float r=sqrt((float(i)+.5)/20.),th=float(i)*2.39996+an*.35;float R=26.*r;vec2 q=u+vec2(cos(th),sin(th))*R*px;float d=dz(q),c=coc(d);c=d>d0?min(c,c0):c;float k=smoothstep(R-2.,R+2.,c);s+=T(q)*k;w+=k;}
        for(int i=0;i<9;i++){float th=float(i)*2.39996+an*.2,R=8.+6.*float(i);vec3 g=T(u+vec2(cos(th),sin(th))*R*px);b+=min(max(g-1.1,0.),vec3(1.2));}
        gl_FragColor=vec4(s/w+b*.111*glow*1.6,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`});
  const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);qs.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),m));const V=new THREE.Vector3();
  const one=(scene,cam)=>{m.uniforms.nf.value.set(cam.near,cam.far);m.uniforms.t.value=cur.texture;m.uniforms.z.value=cur.depthTexture;R.setRenderTarget(cur);R.render(scene,cam);R.setRenderTarget(null);R.render(qs,qc);};
  // blur: number of sub-frames for this t; the shutter is open for .6 of the frame
  return {R,focus:(cam,x,y,z,ap)=>{V.set(x,y,z).applyMatrix4(cam.matrixWorldInverse);m.uniforms.foc.value=Math.max(.05,-V.z);m.uniforms.ap.value=ap*W/1080;},glow:v=>m.uniforms.glow.value=v,shoot:(scene,cam,step,t,n=1)=>{if(n<2){cur=rt;cam.clearViewOffset();step(t);one(scene,cam);o2.globalAlpha=1;o2.drawImage(R.domElement,0,0);return;}cur=rt0;for(let i=0;i<n;i++){step(t+(i/n)*.6/30);cam.setViewOffset(W,H,((i*.618)%1)-.5,((i*.382+.3)%1)-.5,W,H);one(scene,cam);o2.globalAlpha=1/(i+1);o2.drawImage(R.domElement,0,0);}o2.globalAlpha=1;}};}
