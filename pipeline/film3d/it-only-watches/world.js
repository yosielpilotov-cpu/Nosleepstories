// 3D set for "One Stop Closer" (three.js, everything modelled in code; no downloaded assets).
// Metres. The man stands at the origin; your house is at +z (window on the first floor, z = 14); the block of houses is at -z.
import * as THREE from 'three';
export { THREE };
export function rng(s){ return () => (s = (s*16807)%2147483647, (s-1)/2147483646); }
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)}, ga=(x,s)=>Math.exp(-x*x/(2*s*s));
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
function noise3(){ const r=rng(77), P=new Float32Array(4096).map(()=>r()); const h=(x,y,z)=>P[((x*73856093)^(y*19349663)^(z*83492791))&4095];
  return (x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),f=t=>t*t*(3-2*t),u=f(x-X),v=f(y-Y),w=f(z-Z),L=(a,b,t)=>a+(b-a)*t;
    return L(L(L(h(X,Y,Z),h(X+1,Y,Z),u),L(h(X,Y+1,Z),h(X+1,Y+1,Z),u),v),L(L(h(X,Y,Z+1),h(X+1,Y,Z+1),u),L(h(X,Y+1,Z+1),h(X+1,Y+1,Z+1),u),v),w)} }
export const N=noise3();
function tex(w,h,draw,srgb=true){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t;}
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.85,...o});
function mesh(g,m,p,parent,sh=true){const o=new THREE.Mesh(g,m);if(p)o.position.set(...p);o.castShadow=sh;o.receiveShadow=true;parent.add(o);return o;}
const box=(w,h,d,m,p,parent,sh)=>mesh(new THREE.BoxGeometry(w,h,d),m,p,parent,sh);
let GLOW; function halo(parent,p,size,color,a){GLOW??=tex(128,128,(c)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)});
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:GLOW,color,opacity:a,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));s.position.set(...p);s.scale.setScalar(size);parent.add(s);return s;}

// ---------------------------------------------------------------- the man
export function makeHead(o={}){
  const g=new THREE.Group(), nu=440, nv=360, pos=[],col=[],idx=[];
  const pl=!!o.plain, yg=o.young?1:0, HC=o.hairC??[.030,.027,.026], SK=o.skin??[[.52,.43,.38],[.60,.49,.43]], grin=pl?(o.grin??0.12):(o.grin??1), C=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
  const mouthY=x=>-.485+.60*x*x*grin, mw=pl?.27:.62;
  for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){
    const th=Math.PI*j/nv, ph=-Math.PI+2*Math.PI*i/nu;
    const x=Math.sin(th)*Math.sin(ph), y=Math.cos(th), z=Math.sin(th)*Math.cos(ph), f=ss(.0,.35,z), ax=Math.abs(x);
    let rx=.079, ry=.122, rz=.099, d=0;
    const jaw=ss(0,1,-y); rx*=1-(yg?.17:.27)*jaw; rz*=1-.10*jaw; if(y>0) rx*=1+.05*ss(.2,.9,y);
    d+=f*(-.0135*ga(ax-.40,.135)*ga(y-.13,.12));                          // eye sockets
    d+=f*(.006*ga(y-.33,.07)*ga(ax-.33,.25));                              // brow ridge
    d+=f*(.0075*ga(ax-.60,.13)*ga(y+.10,.12));                             // cheekbones
    d-=f*(yg?.0045:.010)*ga(ax-.66,.14)*ga(y+.44,.17); if(yg)d+=f*.0055*ga(ax-.52,.17)*ga(y+.70,.15);                              // hollow cheeks
    d+=f*(.006*ga(x,.30)*ga(y+.84,.18));                                   // chin
    const nb=ss(.26,-.19,y)*ss(-.40,-.225,y); d+=f*(.024*nb*ga(x,.075+.050*nb)); d+=f*(.0065*ga(ax-.135,.05)*ga(y+.215,.06));   // nose + wings
    const my=mouthY(x), op=(pl?.0:.066)*(1-Math.pow(cl(ax/mw),3.2)), dm=y-my, inM=!pl&&f>.4&&ax<mw?ss(op,op-.022,Math.abs(dm)):0;
    d-=.017*inM; d+=f*.0045*ga(Math.abs(dm)-op-.025,.022)*ss(mw+.06,mw-.05,ax);      // mouth cavity + lips
    d-=f*.004*ga(ax-mw-.03,.03)*ga(y-mouthY(mw),.09);                                  // creases at the corners
    d-=f*(yg?.0009:.0022)*ga(ax-(.20+.50*ss(-.18,-.40,y)),.035)*ss(-.50,-.36,y)*ss(-.12,-.22,y);    // nasolabial folds
    if(!yg&&y>.36&&f>.2) d-=f*.0009*(1+Math.sin(y*85))*ss(.36,.42,y)*ss(.68,.6,y)*ss(.6,.3,ax);    // forehead wrinkles
    const n=N(x*9+5,y*9,z*9); d+=(n-.5)*.0012+(N(x*60,y*60,z*60)-.5)*.00022*ss(1,.7,ax);
    // hair: combed back, high hairline
    const hl=yg?.52-.10*ga(x-.22,.22)-.05*N(x*9+3,1,5):.60-.10*ga(ax-.42,.14)+.05*ga(x,.12); const hair=cl(Math.max(ss(hl-.02,hl+.05,y), ss(.0,-.10,z+.10+.55*ss(.05,-.55,y))*ss(-.62,-.34,y)*(.35+.65*ss(-.5,.1,y))+ss(.30,.42,y+.25*ss(.45,-.1,z)-.12*ss(.0,.5,z))*ss(.25,.0,z)));
    d+=yg?hair*(.0050+.0120*N(x*5+3,y*5,z*5)+.0050*N(x*34+4*N(z*4,y*4,1),y*5,z*6)+.0016*N(x*110,y*9,z*11)):hair*(.0055+.0026*N(ph*46,y*3,2)+.0012*N(ph*130,y*6,7));
    const rr=[x*(rx+d), y*(ry+d)+(y<0?-.004*jaw:0), z*(rz+d)]; pos.push(...rr);
    let c=C(SK[0],SK[1],n); c=C(c,[.50,.27,.24],.30*f*(ga(x,.12)*ga(y+.18,.1)+.6*ga(ax-.58,.14)*ga(y+.13,.13)));
    c=C(c,[.20,.12,.13],(o.bruise??(pl?.35:.86))*f*ga(ax-.40,.17)*ga(y-.10,.16));                 // bruised sockets
    for(const q of [-1,1]) c=C(c,[.05,.02,.02],.7*f*ga(x-q*.085,.028)*ga(y+.285,.022));   // nostrils
    c=C(c,[.27,.22,.21],(yg?.05:.20)*f*ss(-.28,-.6,y)*ss(.35,.8,N(x*150,y*150,z*150))); // stubble
    c=C(c,[.33,.11,.10],.8*f*ga(Math.abs(dm)-op-.022,.024)*ss(mw+.02,mw-.06,ax));
    c=C(c,[.012,.004,.004],inM); c=C(c,HC.map(v=>v*(.6+1.1*N(ph*90,y*5,4))),hair);
    const br=f*ga(y-(.345+.05*Math.sin(cl((ax-.16)/.44)*3)),yg?.030:.022)*ss(.15,.2,ax)*ss(.62,.52,ax); c=C(c,[.05,.04,.035],br*.95);
    col.push(...c);
  }
  for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+nu+1;idx.push(a,b,a+1,b,b+1,a+1);}
  const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));geo.setAttribute('color',new THREE.Float32BufferAttribute(col,3));geo.setIndex(idx);geo.computeVertexNormals();
  const skin=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.60,clearcoat:.18,clearcoatRoughness:.5,sheen:.3,sheenColor:new THREE.Color(.5,.2,.15)});
  mesh(geo,skin,null,g);
  // eyes: wide open, whites all around a pale iris
  const it=tex(512,512,(c)=>{c.fillStyle='#dcd6cc';c.fillRect(0,0,512,512);const r=rng(5);c.strokeStyle='rgba(150,40,35,.45)';for(let k=0;k<46;k++){const a=r()*6.28;c.lineWidth=.6+r()*1.1;c.beginPath();let R=235,A=a;c.moveTo(256+R*Math.cos(A),256+R*Math.sin(A));while(R>105+r()*50){R-=14;A+=(r()-.5)*.12;c.lineTo(256+R*Math.cos(A),256+R*Math.sin(A));}c.stroke();}
    let q=c.createRadialGradient(256,256,14,256,256,74);(o.iris??['#9aa59a','#7f8b84','#3c4644','#1d2322']).forEach((h,i)=>q.addColorStop([0,.55,.9,1][i],h));c.fillStyle=q;c.beginPath();c.arc(256,256,74,0,7);c.fill();
    c.strokeStyle='rgba(230,235,220,.35)';c.lineWidth=1.4;for(let k=0;k<90;k++){const a=k/90*6.283;c.beginPath();c.moveTo(256+20*Math.cos(a),256+20*Math.sin(a));c.lineTo(256+(50+r()*18)*Math.cos(a),256+(50+r()*18)*Math.sin(a));c.stroke();}
    c.fillStyle='#020202';c.beginPath();c.arc(256,256,o.pupil??17,0,7);c.fill();});
  g.eyes=[];const eo=pl?(yg?.80:1.02):.66, el=pl?(yg?.88:1.16):.74, es=pl?(yg?.88:.84):1;
  for(const sd of [-1,1]){const e=new THREE.Group();e.position.set(sd*.0325,.0155,.0722+(pl?.0015:0));e.scale.setScalar(es);g.add(e);
    const eg=new THREE.SphereGeometry(.0196,48,36);const P=eg.attributes.position,U=eg.attributes.uv;for(let k=0;k<P.count;k++){const x=P.getX(k)/.0196,y=P.getY(k)/.0196,z=P.getZ(k)/.0196;const a=Math.acos(cl(z,-1,1))/1.9,l=Math.hypot(x,y)||1;U.setXY(k,.5+.5*a*x/l,.5+.5*a*y/l);}
    const ball=mesh(eg,new THREE.MeshPhysicalMaterial({map:it,roughness:.12,clearcoat:1,clearcoatRoughness:.03}),null,e,false);g.eyes.push(ball);
    const lm=new THREE.MeshPhysicalMaterial({color:yg?new THREE.Color(.43,.30,.26):new THREE.Color(.25,.165,.16),roughness:.55,side:THREE.DoubleSide});
    const up=mesh(new THREE.SphereGeometry(.0210,48,18,0,6.2832,0,eo),lm,null,e);up.rotation.x=.18;   // upper lid pulled right back
    const lo=mesh(new THREE.SphereGeometry(.0208,48,18,0,6.2832,Math.PI-el,el),lm,null,e);lo.rotation.x=-.12;
  }
  // teeth: two rows, a few too many
  const tm=new THREE.MeshPhysicalMaterial({color:new THREE.Color(.74,.67,.50),roughness:.28,clearcoat:.6}), r=rng(9);
  if(!pl)for(const row of [1,-1])for(let k=-13;k<=13;k++){const x=k*.044; if(Math.abs(x)>.57)continue; const y=mouthY(x)+row*.028*(1-Math.pow(Math.abs(x)/.64,3)), zz=Math.sqrt(Math.max(.05,1-x*x-y*y)), jw=1-.27*ss(0,1,-y);
    const t=mesh(new THREE.CapsuleGeometry(.00168,.0044*(1-.5*Math.abs(x)/.6),4,8),tm,[x*.079*jw*.94,y*.122-.0015,zz*.099*.955-.0075],g,false);t.scale.set(1,1,.8);t.rotation.set(0,Math.atan2(x*.079,zz*.12)*1.1,(r()-.5)*.14+ .9*x);}
  for(const sd of [-1,1]){const em=new THREE.MeshPhysicalMaterial({color:new THREE.Color(.56,.36,.30),roughness:.55});const e=mesh(new THREE.SphereGeometry(.024,28,24),em,[sd*.080,.002,-.008],g);e.scale.set(.34,1.18,.72);e.rotation.set(-.15,sd*.35,sd*-.12);
    const rim=mesh(new THREE.TorusGeometry(.0205,.0036,10,36),em,[sd*.0865,.002,-.004],g);rim.scale.set(.75,1.22,1);rim.rotation.y=sd*1.18;}
  return g;
}
export function makeMan(){
  const g=new THREE.Group();   // body FACES -z: from the street side (+z) you see his back
  const wool=tex(256,256,(c)=>{const r=rng(3);c.fillStyle='#808080';c.fillRect(0,0,256,256);for(let k=0;k<26000;k++){const v=90+r()*90|0;c.fillStyle=`rgba(${v},${v},${v},.5)`;c.fillRect(r()*256,r()*256,1+r()*2,1);}for(let k=0;k<256;k+=4){c.fillStyle='rgba(60,60,60,.18)';c.save();c.translate(k,0);c.transform(1,0,.5,1,0,0);c.fillRect(-130,0,1.5,256);c.restore();}},false);wool.repeat.set(7,9);
  const coatM=new THREE.MeshPhysicalMaterial({color:0x4b4c4e,roughness:.97,bumpMap:wool,bumpScale:1.6,sheen:.5,sheenRoughness:.7,sheenColor:new THREE.Color(.25,.25,.27),side:THREE.DoubleSide});
  const dark=new THREE.MeshStandardMaterial({color:0x17181b,roughness:.9}), shoeM=new THREE.MeshPhysicalMaterial({color:0x0b0a0a,roughness:.3,clearcoat:.6});
  const skinM=new THREE.MeshPhysicalMaterial({color:new THREE.Color(.56,.42,.36),roughness:.5,clearcoat:.2});
  // coat: lofted rings
  const prof=[[.50,.262],[.62,.246],[.80,.222],[.98,.196],[1.10,.184],[1.22,.192],[1.34,.206],[1.42,.212],[1.475,.196],[1.515,.140],[1.54,.092],[1.555,.070]];
  const R=y=>{for(let k=1;k<prof.length;k++)if(y<=prof[k][0]){const a=prof[k-1],b=prof[k],t=ss(0,1,(y-a[0])/(b[0]-a[0]));return a[1]+(b[1]-a[1])*t}return .075};
  const nu=200,nv=110,P=[],U=[],I=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const y=.50+1.045*j/nv,ph=-Math.PI+2*Math.PI*i/nu,low=ss(1.12,.55,y);let r=R(y);
    r+=low*(.010*Math.sin(ph*7+1.3*Math.sin(y*3))+.006*Math.sin(ph*13+y*4));r-=.006*ga(y-1.09,.02);r+=.010*(N(ph*2.2+9,y*6,3)-.5)*2*.6;
    const back=ga(ph,.018); r-=.006*back*ss(.6,1.0,y); if(y<.86) r-=.030*ga(ph,.035)*ss(.88,.7,y); r+=.012*ga(Math.abs(ph)-.55,.28)*ga(y-1.36,.08);   // back seam, vent, shoulder blades
    const sx=Math.sin(ph),cz=Math.cos(ph),sq=1/Math.pow(Math.pow(Math.abs(sx),2.15)+Math.pow(Math.abs(cz),2.15),1/2.15);P.push(r*sx*sq,y-(y>1.40?.03*Math.pow(Math.abs(sx),2)*ss(1.40,1.50,y):0),r*cz*sq*(.60+.04*low));U.push(i/nu,y/1.05);}
  for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+nu+1;I.push(a,a+1,b,b,a+1,b+1);}
  const cg=new THREE.BufferGeometry();cg.setAttribute('position',new THREE.Float32BufferAttribute(P,3));cg.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));cg.setIndex(I);cg.computeVertexNormals();mesh(cg,coatM,null,g);
  // half belt with two buttons: the back of a coat, no doubt about it
  const bz=0, belt=mesh(new THREE.CylinderGeometry(.191,.191,.05,48,1,true,-.80,1.60),coatM.clone(),[0,1.10,0],g);belt.scale.z=.665;belt.material.color.set(0x3b3933);
  for(const sd of [-1,1]){const b=mesh(new THREE.CylinderGeometry(.013,.013,.006,24),new THREE.MeshPhysicalMaterial({color:0x14110e,roughness:.3,clearcoat:.5}),[sd*.098,1.10,.114],g);b.rotation.x=Math.PI/2;b.rotation.z=-sd*.35;}
  const colr=mesh(new THREE.CylinderGeometry(.071,.094,.055,64,3,true),coatM,[0,1.535,.002],g);colr.scale.z=.86;colr.rotation.x=.06;
  // arms folded behind him, hands clasped in the small of the back
  for(const sd of [-1,1]){const cv=new THREE.CatmullRomCurve3([V(sd*.070,1.440,.0),V(sd*.150,1.446,.0),V(sd*.214,1.385,.0),V(sd*.238,1.28,.010),V(sd*.258,1.15,.035),V(sd*.222,1.02,.10),V(sd*.120,.965,.150),V(sd*.052,.952,.160)]);
    const tg=new THREE.TubeGeometry(cv,70,.056,22),q=tg.attributes.position,c=V();for(let k=0;k<=70;k++){cv.getPointAt(k/70,c);const t=k/70,s=(1.08-.22*t)*(1+.05*Math.sin(t*38)*ss(.25,.6,t)*ss(1,.8,t));for(let m=0;m<=22;m++){const n=k*23+m;q.setXYZ(n,c.x+(q.getX(n)-c.x)*s,c.y+(q.getY(n)-c.y)*s,c.z+(q.getZ(n)-c.z)*s);}}tg.computeVertexNormals();mesh(tg,coatM,null,g);
    const s=mesh(new THREE.SphereGeometry(.063,28,20),coatM,[sd*.170,1.428,0],g);s.scale.set(1,1.02,.95);}
  const h=new THREE.Group();h.position.set(0,.950,.176);h.scale.setScalar(1.12);g.add(h);
  const palm=mesh(new THREE.SphereGeometry(.040,28,20),skinM,[.012,0,0],h);palm.scale.set(1.15,.85,.45);const p2=mesh(new THREE.SphereGeometry(.038,28,20),skinM,[-.022,-.012,.016],h);p2.scale.set(1.2,.8,.45);
  for(let k=0;k<4;k++){const f=mesh(new THREE.CapsuleGeometry(.0082,.050,6,12),skinM,[.022,.018-k*.0165,.031-.002*k],h);f.rotation.z=Math.PI/2+.10-.05*k;f.rotation.y=-.25;const f2=mesh(new THREE.CapsuleGeometry(.0078,.030,6,12),skinM,[-.030+.016*k,-.044-.003*k,.020],h);f2.rotation.z=.16-.05*k;}
  const thb=mesh(new THREE.CapsuleGeometry(.0092,.036,6,12),skinM,[-.004,.036,.026],h);thb.rotation.z=1.05;
  for(const sd of [-1,1]){const l=mesh(new THREE.CylinderGeometry(.078,.060,.56,28),dark,[sd*.088,.33,0],g);l.scale.z=1.05;const sh=mesh(new THREE.SphereGeometry(.06,28,18),shoeM,[sd*.092,.045,-.055],g);sh.scale.set(.85,.75,2.25);box(.085,.035,.07,shoeM,[sd*.092,.017,.055],g);}
  // neck wrung like a wet towel
  const ng=new THREE.CylinderGeometry(.056,.063,.17,90,70,true),q=ng.attributes.position;for(let k=0;k<q.count;k++){const x=q.getX(k),y=q.getY(k),z=q.getZ(k),a=Math.atan2(x,z),s=1+.085*Math.sin(a*7+y*62)*ss(.07,.02,Math.abs(y))-.10*ga(y,.035)-.42*ss(.030,.075,y);q.setX(k,x*s);q.setZ(k,z*s);}ng.computeVertexNormals();
  const np=new THREE.Group();np.position.set(0,1.50,0);g.add(np);mesh(ng,skinM,[0,.065,0],np);g.neck=np;
  const hp=new THREE.Group();hp.position.set(0,.085,0);np.add(hp);const hd=makeHead();hd.position.set(0,.112,.012);hd.scale.setScalar(1.17);hp.add(hd);g.headPivot=hp;g.head=hd;
  return g;
}
// ---------------------------------------------------------------- the street
function sidingTex(c0){return tex(256,256,(c)=>{c.fillStyle=c0;c.fillRect(0,0,256,256);const r=rng(8);for(let y=0;y<256;y+=16){c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,y,256,2);c.fillStyle='rgba(255,255,255,.07)';c.fillRect(0,y+2,256,2);for(let k=0;k<10;k++){c.fillStyle=`rgba(0,0,0,${r()*.09})`;c.fillRect(r()*256,y+3,20+r()*60,12);}}});}
function winTex(on,seed){return tex(128,192,(c)=>{const r=rng(seed+3);if(on){const g=c.createRadialGradient(64,80,5,64,96,120);g.addColorStop(0,'#ffe2a0');g.addColorStop(1,'#b06a2a');c.fillStyle=g;c.fillRect(0,0,128,192);c.fillStyle='rgba(120,55,30,.65)';for(const s of [0,1])for(let k=0;k<4;k++){c.fillRect(s?128-9*k-9:9*k,0,6,192);}if(r()<.4){c.fillStyle='rgba(60,30,15,.6)';c.fillRect(40,120,46,72);}}else{const g=c.createLinearGradient(0,0,60,192);g.addColorStop(0,'#46566a');g.addColorStop(.5,'#1b232d');g.addColorStop(1,'#0c1015');c.fillStyle=g;c.fillRect(0,0,128,192);c.fillStyle='rgba(200,215,235,.10)';c.beginPath();c.moveTo(0,130);c.lineTo(90,0);c.lineTo(120,0);c.lineTo(0,175);c.fill();}});}
export function makeStreet(scene,seed=41,ci=0){
  const st=new THREE.Group();scene.add(st);const trim=M(0xb9b6ac),roofM=M(0x1d1c1e,{roughness:.95});
  const cols=['#5b6672','#6b5f55','#4f5b57','#6f6b66','#5a4c4a','#4d5866','#64625a'];let x=-42,r=rng(seed),k=0;
  while(x<42){const w=6.2+r()*1.8,h=5.6+r()*1.1,z=-9.5-r()*.8,m=M(0xffffff,{map:sidingTex(cols[(k*(ci?3:1)+ci)%7])});m.map.repeat.set(3,3);const cx=x+w/2;box(w,h,7,m,[cx,h/2,z-3.5],st);
    const sh=new THREE.Shape();sh.moveTo(-w/2-.4,0);sh.lineTo(0,w*.40);sh.lineTo(w/2+.4,0);sh.closePath();mesh(new THREE.ExtrudeGeometry(sh,{depth:7.6,bevelEnabled:false}),roofM,[cx,h-.02,z-7.3],st);
    for(const s of [-1,1]){const b=box(Math.hypot(w/2+.45,w*.40)+.1,.16,.12,trim,[cx+s*(w/4+.1),h+w*.2,z+.34],st);b.rotation.z=-s*Math.atan2(w*.4,w/2+.4);}
    box(.7,1.9,.7,M(0x4a2f28),[cx+w*.24,h+w*.30,z-3],st);
    for(let a=0;a<2;a++)for(let b=0;b<3;b++){if(a==0&&b==1)continue;const on=r()<.36,wx=cx+(b-1)*w*.31,wy=a?h-1.35:1.75;box(1.16,1.62,.1,trim,[wx,wy,z+.03],st);
      const mt=on?new THREE.MeshBasicMaterial({map:winTex(1,k*7+b+a*3),color:0xd9b98a}):new THREE.MeshPhysicalMaterial({map:winTex(0,1),roughness:.12});mesh(new THREE.PlaneGeometry(.96,1.42),mt,[wx,wy,z+.085],st,false);box(.05,1.42,.03,trim,[wx,wy,z+.1],st,false);box(.96,.05,.03,trim,[wx,wy,z+.1],st,false);if(on)halo(st,[wx,wy,z+.4],3.2,0xffa850,.17);}
    box(1.05,2.15,.1,M([0x4a1514,0x152338,0x121212][k%3]),[cx,1.45,z+.06],st);box(1.7,.36,1.1,M(0x55555a),[cx,.18,z+.6],st);box(2,.12,1.4,roofM,[cx,2.75,z+.7],st);for(const s of [-1,1])box(.1,2.5,.1,trim,[cx+s*.9,1.5,z+1.25],st);
    if(k%2==0){mesh(new THREE.SphereGeometry(.09,12,10),new THREE.MeshBasicMaterial({color:0xffdf9e}),[cx+.75,2.25,z+.2],st,false);halo(st,[cx+.75,2.25,z+.5],2.6,0xffb860,.4);}
    for(let f=0;f<7;f++)box(.09,.95,.03,trim,[x-.95+f*.15,.5,z+.6],st);
    x+=w+1.1+r()*.5;k++;}
  // bare trees
  const bark=M(0x14110f,{roughness:1});function tree(tx,tz,H,seed){const q=rng(seed);(function br(p,d,l,rad,n){const e=p.clone().addScaledVector(d,l),c=mesh(new THREE.CylinderGeometry(rad*.68,rad,l,n>3?9:5),bark,null,st,n>2);c.position.copy(p).lerp(e,.5);c.quaternion.setFromUnitVectors(V(0,1,0),d);if(!n)return;const m=n>3?3:2+(q()>.6);for(let i=0;i<m;i++){const nd=d.clone().add(V((q()-.5)*1.25,(q()-.25)*.6,(q()-.5)*1.0)).normalize();br(e,nd,l*(.62+q()*.2),rad*.62,n-1);}})(V(tx,0,tz),V((q()-.5)*.1,1,0).normalize(),H*.3,H*.026,6);}
  tree(-4.6,-3.6,8.5,12);tree(6.6,-4.2,9,25);tree(-14,-3.8,8,33);tree(16,-4,8.6,44);tree(-25,-4,9,51);
  // power poles + cables
  for(const px of [-28,-12.5,3.6,19.5]){mesh(new THREE.CylinderGeometry(.12,.16,8.6,12),bark,[px,4.3,-2.9],st);box(2.2,.14,.14,bark,[px,7.9,-2.9],st);if(px<19)for(const o of [-.9,0,.9]){const cv=new THREE.QuadraticBezierCurve3(V(px+o*.1,8,-2.9+o*.4),V(px+8,6.7,-2.9+o*.4),V(px+16,8,-2.9+o*.4));mesh(new THREE.TubeGeometry(cv,30,.016,5),bark,null,st,false);}}
  // sidewalk, curb, lawn
  const conc=tex(512,512,(c)=>{const q=rng(2);c.fillStyle='#6a6b6e';c.fillRect(0,0,512,512);for(let i=0;i<9000;i++){const v=70+q()*70|0;c.fillStyle=`rgba(${v},${v},${v+3},.25)`;c.fillRect(q()*512,q()*512,2,2);}c.fillStyle='rgba(20,20,24,.7)';c.fillRect(0,0,512,5);c.fillRect(0,0,5,512);});conc.repeat.set(48,2);
  box(96,.16,3.6,new THREE.MeshPhysicalMaterial({map:conc,roughness:.42,clearcoat:.35,clearcoatRoughness:.35}),[0,-.08,-.3],st);box(96,.18,.22,M(0x85868a,{roughness:.5}),[0,-.085,1.6],st);box(96,.1,12,M(0x20261f,{roughness:1}),[0,-.1,-8],st);
  // shelter
  const met=new THREE.MeshStandardMaterial({color:0x24272b,metalness:.7,roughness:.4}),gl=new THREE.MeshPhysicalMaterial({color:0x9fb4c4,transparent:true,opacity:.14,roughness:.06,metalness:.1});
  for(const px of [-1.75,1.75])for(const pz of [-1.85,-.75])box(.07,2.55,.07,met,[px,1.27,pz],st);box(3.9,.12,1.6,met,[0,2.58,-1.25],st);box(3.4,2,.02,gl,[0,1.35,-1.85],st,false);box(.02,2,1,gl,[-1.75,1.35,-1.3],st,false);
  for(let i=0;i<3;i++)box(2.1,.035,.10,M(0x4d3a28,{roughness:.5}),[-.45,.5,-1.62+i*.13],st);for(const bx of [-1.3,.4])box(.06,.5,.3,met,[bx,.25,-1.5],st);
  const ad=tex(256,420,(c)=>{const g=c.createLinearGradient(0,0,0,420);g.addColorStop(0,'#dfe9ef');g.addColorStop(1,'#a9bccb');c.fillStyle=g;c.fillRect(0,0,256,420);c.fillStyle='#51606d';c.beginPath();c.ellipse(128,150,46,60,0,0,7);c.fill();c.fillRect(66,220,124,100);c.fillStyle='#39444e';c.font='bold 30px sans-serif';c.textAlign='center';c.fillText('MISSING',128,60);c.fillRect(50,345,156,8);c.fillRect(70,365,116,8);});
  box(1.15,2,.14,met,[1.12,1.32,-1.72],st);mesh(new THREE.PlaneGeometry(1.0,1.8),new THREE.MeshBasicMaterial({map:ad,color:0x9aacb9}),[1.12,1.32,-1.64],st,false);halo(st,[1.12,1.4,-1.3],4.2,0x9cc4e6,.22);
  const pl=new THREE.PointLight(0xa9cdee,3,6,1.8);pl.position.set(1.0,1.5,-1.2);st.add(pl);
  mesh(new THREE.CylinderGeometry(.035,.035,3,12),met,[-2.5,1.5,.5],st);const bs=tex(256,340,(c)=>{c.fillStyle='#14508c';c.fillRect(0,0,256,340);c.fillStyle='#fff';c.beginPath();c.arc(128,128,86,0,7);c.fill();c.fillStyle='#14508c';c.font='bold 130px sans-serif';c.textAlign='center';c.fillText('9',128,174);c.fillStyle='#fff';c.font='bold 60px sans-serif';c.fillText('BUS',128,300);});box(.52,.7,.04,new THREE.MeshStandardMaterial({map:bs,roughness:.4}),[-2.5,2.75,.54],st);
  // street lamps
  for(const [lx,on] of [[-8.6,1],[8.8,1],[-23,1]]){mesh(new THREE.CylinderGeometry(.06,.1,6,12),met,[lx,3,1.1],st);const a=box(1.6,.09,.12,met,[lx+.75,6,1.1],st);a.rotation.z=.06;box(.62,.1,.26,met,[lx+1.5,6.02,1.1],st);mesh(new THREE.PlaneGeometry(.5,.2),new THREE.MeshBasicMaterial({color:0xffe9b8,side:2}),[lx+1.5,5.96,1.1],st,false).rotation.x=Math.PI/2;halo(st,[lx+1.5,5.9,1.25],6,0xffbe6a,.42);const s=new THREE.PointLight(0xffb765,26,15,1.7);s.position.set(lx+1.5,5.7,1.3);st.add(s);}
  // parked cars
  function car(cx,color,flip){const g=new THREE.Group();g.position.set(cx,0,2.75);if(flip)g.rotation.y=Math.PI;st.add(g);const s=new THREE.Shape();s.moveTo(-2.15,.32);s.lineTo(-2.2,.72);s.quadraticCurveTo(-2.1,.93,-1.55,.95);s.lineTo(-1.2,.98);s.quadraticCurveTo(-.85,1.42,-.45,1.45);s.lineTo(.45,1.44);s.quadraticCurveTo(.9,1.36,1.25,.98);s.quadraticCurveTo(2.0,.92,2.18,.72);s.lineTo(2.18,.32);s.closePath();
    const b=mesh(new THREE.ExtrudeGeometry(s,{depth:1.5,bevelEnabled:true,bevelSize:.07,bevelThickness:.09,bevelSegments:4}),new THREE.MeshPhysicalMaterial({color,metalness:.35,roughness:.32,clearcoat:1,clearcoatRoughness:.12}),[0,0,-.75],g);
    const w=new THREE.Shape();w.moveTo(-1.08,.99);w.quadraticCurveTo(-.8,1.33,-.45,1.37);w.lineTo(.4,1.36);w.quadraticCurveTo(.8,1.28,1.08,.99);w.closePath();const wm=new THREE.MeshPhysicalMaterial({color:0x0c1117,roughness:.08,clearcoat:1});for(const z of [.845,-.86]){const q=mesh(new THREE.ShapeGeometry(w),wm,[0,0,z],g,false);if(z<0)q.material=wm.clone(),q.material.side=2;}box(.06,.4,.02,M(0x111111),[0,1.17,.85],g,false);
    for(const wx of [-1.35,1.35])for(const z of [.72,-.72]){const t=mesh(new THREE.CylinderGeometry(.33,.33,.22,28),M(0x0a0a0b,{roughness:.8}),[wx,.33,z],g);t.rotation.x=Math.PI/2;const hb=mesh(new THREE.CylinderGeometry(.19,.19,.24,20),new THREE.MeshStandardMaterial({color:0x8b8d90,metalness:.8,roughness:.3}),[wx,.33,z],g);hb.rotation.x=Math.PI/2;}
    box(.04,.12,.34,new THREE.MeshBasicMaterial({color:0x5a0806}),[-2.27,.72,.5],g,false);}
  car(-6.2,0x3a1414,0);car(-11.4,0x26313f,1);car(6.4,0x4b4d50,1);car(12.6,0x1d2a24,0);car(-17.5,0x595548,0);
  return st;
}
// wet asphalt: real planar reflection, blurred by the roughness of the road
export function makeRoad(scene,renderer,W,H){
  const rt=new THREE.WebGLRenderTarget(W/3|0,H/3|0,{type:THREE.HalfFloatType}),vc=new THREE.PerspectiveCamera(),mtx=new THREE.Matrix4();
  const mat=new THREE.ShaderMaterial({uniforms:{t:{value:rt.texture},m:{value:mtx},time:{value:0},fogC:{value:new THREE.Color()},fogD:{value:.02},px:{value:new THREE.Vector2(3/W,3/H)}},
    vertexShader:`uniform mat4 m;varying vec4 u;varying vec3 w;varying float d;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;u=m*p;vec4 v=viewMatrix*p;d=-v.z;gl_Position=projectionMatrix*v;}`,
    fragmentShader:`uniform sampler2D t;uniform float time,fogD;uniform vec3 fogC;uniform vec2 px;varying vec4 u;varying vec3 w;varying float d;
    float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
    float ring(vec2 p){float s=0.;for(int k=0;k<2;k++){vec2 q=p*(1.6+float(k)*.7)+float(k)*7.3;vec2 c=floor(q);float a=h(c+3.),ph=fract(time*1.3+a);vec2 o=fract(q)-.5-(vec2(h(c),h(c+9.))-.5)*.5;float r=length(o);s+=sin((r-ph*.42)*70.)*smoothstep(.06,.0,abs(r-ph*.42))*(1.-ph);}return s;}
    void main(){vec2 uv=u.xy/u.w;float g=n(w.xz*38.)*.5+n(w.xz*90.)*.5;float pud=smoothstep(.50,.66,n(w.xz*vec2(.42,.9)+3.1)*.7+n(w.xz*1.7)*.3);float rg=ring(w.xz)*pud;
      float bl=mix(9.,1.2,pud);vec3 c=vec3(0.);float tw=0.;for(int i=-3;i<=3;i++)for(int j=-1;j<=1;j++){float wt=1./(1.+float(i*i)*.25+float(j*j));vec2 o=vec2(float(j)*bl*.45,float(i)*bl*1.25)*px+(g-.5)*vec2(.006,.016)*(1.-pud)+rg*vec2(.004,.008);c+=min(texture2D(t,uv+o).rgb,vec3(3.))*wt;tw+=wt;}c/=tw;
      vec3 vd=normalize(cameraPosition-w);float fr=.10+.9*pow(1.-max(vd.y,0.),3.2);vec3 base=vec3(.021,.023,.027)*(.6+.9*g);
      float line=smoothstep(.09,.07,abs(w.z-5.6))*step(.42,fract(w.x/3.2));base=mix(base,vec3(.21,.16,.05)*(.5+g*.7),line*.8);
      vec3 o=base+c*fr*mix(.62,1.05,pud);float f=1.-exp(-fogD*fogD*d*d);gl_FragColor=vec4(mix(o,fogC,f),1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`});
  const road=new THREE.Mesh(new THREE.PlaneGeometry(96,9.4),mat);road.rotation.x=-Math.PI/2;road.position.set(0,-.17,6.4);scene.add(road);
  road.reflect=(cam)=>{road.visible=false;const y0=-.17,p=cam.position,d=cam.getWorldDirection(V(0,0,0));vc.projectionMatrix.copy(cam.projectionMatrix);vc.position.set(p.x,2*y0-p.y,p.z);vc.up.set(0,-1,0);vc.lookAt(vc.position.x+d.x,vc.position.y-d.y,vc.position.z+d.z);vc.updateMatrixWorld();vc.matrixWorldInverse.copy(vc.matrixWorld).invert();
    // mirrored view (flip x) so the image is a true reflection
    mtx.set(-.5,0,0,.5, 0,.5,0,.5, 0,0,.5,.5, 0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);
    const pl=new THREE.Plane(V(0,1,0),-y0+.0);renderer.clippingPlanes=[pl];const tm=renderer.toneMapping;renderer.toneMapping=THREE.NoToneMapping;renderer.setRenderTarget(rt);renderer.clear();const sm=renderer.shadowMap.autoUpdate;renderer.render(scene,vc);renderer.setRenderTarget(null);renderer.toneMapping=tm;renderer.clippingPlanes=[];road.visible=true;};
  road.mat=mat;return road;
}
export function makeRain(scene,n=2600){const r=rng(19),g=new THREE.BufferGeometry(),p=new Float32Array(n*6),s=[];for(let i=0;i<n;i++)s.push([r(),r(),r(),.8+r()*.5]);g.setAttribute('position',new THREE.BufferAttribute(p,3));
  const m=new THREE.LineBasicMaterial({color:0xb9c8d8,transparent:true,opacity:.20,fog:false});const l=new THREE.LineSegments(g,m);l.frustumCulled=false;scene.add(l);
  l.step=(t,c,zmax)=>{for(let i=0;i<n;i++){const q=s[i],x=c.x+(q[0]-.5)*14,z=Math.min(zmax-.05,c.z-(q[2]*16)),y=c.y+4-((q[1]*9+t*9*q[3])%9);p.set([x,y,z,x-.012,y+.22*q[3],z],i*6);}g.attributes.position.needsUpdate=true;};return l;}
// your bedroom: window with one meeting rail, curtains, sill (z = 14)
export function makeRoom(scene){const g=new THREE.Group();scene.add(g);const wall=M(0x15131a),wood=new THREE.MeshPhysicalMaterial({color:0xb7b2a6,roughness:.45,clearcoat:.3}),Z=14,x0=.50,y0=3.42,y1=5.30;
  box(6,8,.16,wall,[-3-x0,4,Z],g);box(6,8,.16,wall,[3+x0,4,Z],g);box(2*x0,6,.16,wall,[0,y1+3,Z],g);box(2*x0,4,.16,wall,[0,y0-2,Z],g);
  for(const s of [-1,1])box(.07,y1-y0+.1,.12,wood,[s*(x0-.02),(y0+y1)/2,Z+.06],g);box(2*x0+.1,.08,.12,wood,[0,y1,Z+.06],g);box(2*x0+.24,.05,.26,wood,[0,y0-.01,Z+.14],g);box(2*x0,.055,.07,wood,[0,4.42,Z+.04],g);box(.07,.03,.05,new THREE.MeshStandardMaterial({color:0x8a7440,metalness:.8,roughness:.35}),[0,4.46,Z+.09],g);
  const cm=new THREE.MeshPhysicalMaterial({color:0x5a1417,roughness:.9,sheen:.6,sheenColor:new THREE.Color(.5,.1,.1),side:2});for(const s of [-1,1]){const q=new THREE.PlaneGeometry(.62,2.7,90,20),P=q.attributes.position;for(let k=0;k<P.count;k++){const x=P.getX(k),y=P.getY(k);P.setZ(k,.035*Math.sin(x*62)+.012*Math.sin(x*23+y*3));P.setX(k,x*(1-.12*ga(y+.2,.5)));}q.computeVertexNormals();mesh(q,cm,[s*(x0+.22),4.35,Z+.36],g);}
  const rod=mesh(new THREE.CylinderGeometry(.018,.018,2.4,12),new THREE.MeshStandardMaterial({color:0x3b3022,metalness:.6,roughness:.4}),[0,5.62,Z+.26],g);rod.rotation.z=Math.PI/2;
  const lamp=new THREE.PointLight(0xffb070,4,6,1.8);lamp.position.set(1.4,4.2,Z+2.6);g.add(lamp);return g;}
export function lights(scene){scene.add(new THREE.HemisphereLight(0x8fa3ba,0x23242a,1.15));const d=new THREE.DirectionalLight(0xb4c6dc,1.55);d.position.set(-5,9,8);d.castShadow=true;d.shadow.mapSize.set(2048,2048);Object.assign(d.shadow.camera,{left:-6,right:6,top:6,bottom:-4,near:.5,far:30});d.shadow.bias=-.0006;d.shadow.normalBias=.012;d.shadow.radius=5;scene.add(d);
  const w=new THREE.SpotLight(0xffb877,6,8,.6,.8,1.6);w.position.set(2.6,3.1,2.0);w.target.position.set(0,1.45,0);scene.add(w,w.target);}
