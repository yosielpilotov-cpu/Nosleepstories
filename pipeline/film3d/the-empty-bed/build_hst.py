s=open('film/hq.html').read();h=s[:s.index('// ---------- the head')];p=s[s.index('// post: depth'):s.index('window.draw=async')]
h=h.replace('// Quality test: one 5 s shot of the thing on the chair.','// "The Empty Bed": the whole film in one page.').replace('.05,120)','.02,60)')
def r(a,b):
    global p
    assert p.count(a)==1,(a,p.count(a));p=p.replace(a,b)
r('n:{value:.05},r:{value:120}','n:{value:.02},r:{value:60}')
r('T:{value:0},e:{value:1.25}','T:{value:0},e:{value:1.25},lid:{value:0},fl:{value:0},gl:{value:new THREE.Vector3()}')
r('uniform float T,e;','uniform float T,e,lid,fl;uniform vec3 gl;')
r('k=aces(k);','''k+=vec3(1.0,.72,.38)*fl*(1.9*exp(-dot(c*vec2(1.,1.7),c*vec2(1.,1.7))*9.)+.25);
 if(lid>.001){vec2 q=c*vec2(1.,1.);float b=(1.-lid)*.62,sh=q.x*q.x*.34*(1.-lid*.7);float up=q.y-(b-sh),lo=-q.y-(b*.80-sh);float ed=max(up,lo),ls=.5+.5*sin(q.x*190.+4.*sin(q.x*21.));float m=smoothstep(-.060,.012,ed)*(1.-.0*ls);m=max(m,step(0.,up+.040*ls*(1.-lid))*.85*(1.-smoothstep(.985,1.,lid)));if(lid>.995)m=1.;
  float ve=pow(1.-abs(2.*h2(q*vec2(5.,8.))-1.),7.);vec3 sk=gl*(1.25*exp(-dot(q*vec2(1.1,1.35),q*vec2(1.1,1.35))*3.2)+.12)*(1.-.45*ve)*(.85+.3*h2(q*3.+T*.25))+vec3(.010,.003,.003);k=mix(k,sk,m);}
 k=aces(k);''')
r('float h(vec2 p)','float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}float h2(vec2 p){return .55*vn(p)+.30*vn(p*2.1+3.)+.15*vn(p*4.3+7.);}float h(vec2 p)')
open('film/hst.html','w').write(h+open('film/hst_a.js').read()+open('film/hst_b.js').read()+p+open('film/hst_c.js').read()+'</script>\n')
