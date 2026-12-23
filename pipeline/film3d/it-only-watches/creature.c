// "It Only Watches": the entity, sculpted as a signed distance field and meshed with surface nets. gcc -O3 -march=native -ffast-math -fopenmp creature.c -lm
// creature <head|body> <pose> <out.bin>   bin: int nv, int ni, float pos[3nv] nrm[3nv] col[3nv], int idx[ni]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
#define F static inline float
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} F len(V a){return sqrtf(dot(a,a));} F cl(float x,float a,float b){return x<a?a:x>b?b:x;} F mix(float a,float b,float t){return a+(b-a)*t;}
F ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);} F ga(float x,float s){return expf(-x*x/(2*s*s));}
F smin(float a,float b,float k){float h=cl(.5f+.5f*(b-a)/k,0,1);return mix(b,a,h)-k*h*(1-h);} F smax(float a,float b,float k){return -smin(-a,-b,k);}
F rc(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mix(r1,r2,h);}
F el(V p,V c,V r){V q=sub(p,c);V a=v(q.x/r.x,q.y/r.y,q.z/r.z),b=v(a.x/r.x,a.y/r.y,a.z/r.z);float k0=len(a),k1=len(b);return k1<1e-6f?-fminf(r.x,fminf(r.y,r.z)):k0*(k0-1)/k1;}
F h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u*3u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777215.f;}
F ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 #define H(i,j,k) h3(x+i,y+j,z+k)
 return mix(mix(mix(H(0,0,0),H(1,0,0),a),mix(H(0,1,0),H(1,1,0),a),b),mix(mix(H(0,0,1),H(1,0,1),a),mix(H(0,1,1),H(1,1,1),a),b),c);}
F fbm(V p,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*ns(p);p=mul(p,2.07f);p.x+=3.1f;a*=.5f;}return s;}
F ridge(V p){return 1-fabsf(2*ns(p)-1);}
static V ms(V p){p.x=fabsf(p.x);return p;}
// ---------------- head: origin = base of the skull, faces +z, ~.40 m tall
static int OPEN=0;   // 0 = closed smile, 1 = teeth
#define AM 1.02f
F mouthY(float a){float t=fabsf(a)/AM;return -.0815f+.0375f*powf(t,1.9f);}   // corners pulled up towards the cheekbones
static const float NL[6][2]={{.0200f,-.0235f},{.0370f,-.0330f},{.0570f,-.0420f},{.0710f,-.0560f},{.0725f,-.0780f},{.0610f,-.1010f}};   // smile line: nose wing -> around the corner -> chin
F pl(float x,float y,float off){float m=9;for(int i=0;i<5;i++){float ax=NL[i][0]+off*(.35f+.13f*i),ay=NL[i][1]+off*(.30f-.10f*i),bx=NL[i+1][0]+off*(.35f+.13f*(i+1)),by=NL[i+1][1]+off*(.30f-.10f*(i+1));float dx=bx-ax,dy=by-ay,t=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy),0,1);m=fminf(m,hypotf(x-ax-dx*t,y-ay-dy*t));}return m;}
F head0(V P){V p=ms(P);
 float d=el(p,v(0,.080f,-.038f),v(.089f,.108f,.128f));
 d=smin(d,el(p,v(0,.005f,.028f),v(.073f,.122f,.082f)),.045f);                                 // long face
 d=smin(d,rc(p,v(.066f,-.030f,.005f),v(.046f,-.118f,.034f),.0175f,.0150f),.040f);               // jaw
 d=smin(d,rc(p,v(.046f,-.118f,.034f),v(.012f,-.154f,.082f),.0150f,.0160f),.030f);d=smin(d,len(sub(p,v(0,-.151f,.086f)))-.0185f,.024f);   // narrow chin
 d=smin(d,el(p,v(0,-.080f,.046f),v(.056f,.058f,.049f)),.040f);
 d=smin(d,rc(p,v(.010f,.055f,.105f),v(.058f,.064f,.082f),.0085f,.0075f),.026f);               // brow
 d=smin(d,rc(p,v(.052f,-.004f,.086f),v(.080f,.004f,.030f),.0110f,.0105f),.034f);              // cheekbone
 d=smin(d,el(p,v(.0470f,-.0205f,.0790f),v(.0220f,.0160f,.0140f)),.034f);                      // cheek pushed up by the smile
 d=smax(d,-el(p,v(.100f,-.066f,.040f),v(.030f,.042f,.052f)),.040f);                           // gaunt under it
 d=smax(d,-el(p,v(.110f,.070f,.040f),v(.018f,.050f,.050f)),.050f);                            // temples
 d=smin(d,rc(p,v(0,.046f,.104f),v(0,-.020f,.134f),.0085f,.0105f),.016f);d=smin(d,len(sub(p,v(0,-.0245f,.1345f)))-.0135f,.008f);d=smin(d,el(p,v(.0145f,-.0275f,.1225f),v(.0088f,.0080f,.0120f)),.007f);   // nose
 d=smax(d,-el(p,v(.0078f,-.0385f,.1290f),v(.0046f,.0050f,.0080f)),.004f);
 d=smax(d,-(len(sub(p,v(.0405f,.0290f,.1190f)))-.0265f),.016f);{V e=v(.0400f,.0290f,.0800f);float sh=len(sub(p,e))-.0262f;V q=sub(p,e);float up=q.y>.001f?.0148f:.0128f;sh=smax(sh,-el(p,add(e,v(.0005f,.001f,.026f)),v(.0218f,up,.030f)),.003f);d=smin(d,sh,.006f);}
 {V q=sub(p,v(.0845f,.010f,-.018f));float c=cosf(.45f),n=sinf(.45f);V r=v(q.x*c-q.z*n,q.y,q.x*n+q.z*c);float ea=el(r,v(.006f,.004f,-.012f),v(.0075f,.036f,.0205f));ea=smax(ea,-el(r,v(.0125f,.006f,-.010f),v(.0080f,.026f,.0130f)),.004f);ea=smin(ea,rc(r,v(.0035f,-.006f,.004f),v(.0045f,-.020f,-.004f),.0050f,.0055f),.005f);d=smin(d,ea,.008f);}   // ear
 d=smin(d,rc(p,v(.030f,-.12f,-.035f),v(.028f,-.02f,-.055f),.040f,.048f),.03f);
 float f=ss(.018f,.056f,p.z);
 float a=atan2f(p.x,p.z-.005f),my=mouthY(a),in=ss(AM+.02f,AM-.10f,a),dy=p.y-my;
 // smile creases: the main fold, then echoes of it across the cheek, bags and crow's feet
 float n1=pl(p.x,p.y,0),n2=pl(p.x,p.y,.030f),n3=pl(p.x,p.y,.056f);
 d+=f*(.0021f*ga(n1,.0048f)+.0012f*ga(n1,.0016f))*(1-.35f*ss(-.040f,-.022f,p.y));d-=f*.0013f*ga(n1-.0095f,.0055f)*ss(.0f,.004f,p.x-.012f);float f2=ss(.036f,.060f,p.z);d+=f2*(.0017f*ga(n2,.0028f)*ss(-.032f,-.046f,p.y)*ss(-.106f,-.088f,p.y)+.0011f*ga(n3,.0024f)*ss(-.036f,-.050f,p.y)*ss(-.100f,-.084f,p.y));
 {float ex=p.x-.0660f,ey=p.y-.0290f,r=hypotf(ex,ey),th=atan2f(ey,ex);float cr=0;for(int i=-2;i<=2;i++)cr+=ga(th-i*.36f-.05f,.085f);d+=.0012f*f*cr*ss(.004f,.012f,r)*ss(.032f,.016f,r)*ss(0,.004f,ex);}
 {float r=hypotf(p.x-.040f,(p.y-.0275f)*1.18f);d+=f*(.0015f*ga(r-.0300f,.0026f)+.0010f*ga(r-.0365f,.0024f))*ss(.012f,-.004f,p.y-.014f);}
 // lips
 float lw=.0052f*in,op=OPEN?.0098f*powf(cl(1-powf(a/AM,2.6f),0,1),.8f):0;
 d-=f*.0027f*in*(ga(dy-op-.0062f,.0042f)+1.10f*ga(dy+op+.0070f,.0048f));(void)lw;
 if(OPEN){float slab=fmaxf(fabsf(dy)-op,fmaxf(.050f-hypotf(p.x,p.z-.005f),(a-AM)*.08f));d=smax(d,-slab,.0035f);}else d+=f*.0052f*in*ga(dy,.0025f);
 d+=f*.0014f*ga(p.x,.0038f)*ss(-.040f,-.048f,p.y)*ss(-.078f,-.070f,p.y);d+=f*.0022f*ga(p.y+.118f,.0055f)*ga(p.x,.026f);
 {V c=v(sinf(AM+.03f)*.094f,mouthY(AM)+.001f,.005f+cosf(AM+.03f)*.094f);float q=hypotf(a-(AM+.015f),(p.y-c.y)*9);d+=f*.0048f*ga(q,.070f);d-=f*.0008f*ga(q-.20f,.07f);}   // dimples at the ends
 return d;}
F head(V p){float d=head0(p);if(d>.03f||d<-.03f)return d;
 d-=.0018f*(fbm(mul(p,20),2)-.45f); d+=.0011f*powf(ridge(v(p.x*9,p.y*62+2.2f*ns(mul(p,14)),p.z*9)),5)*ss(.066f,.080f,p.y)*ss(.150f,.120f,p.y)*ss(.02f,.05f,p.z);   // forehead lines
 d-=.0004f*(fbm(mul(p,140),2)-.4f);return d;}
// ---------------- body: origin on the floor, faces +z
typedef struct{V hip,sh,elb,wr,palm;V fd,fs;float curl;V knee,ank,ball;}Pose;   // mirrored limbs (right side); fd = finger direction, fs = spread axis
static Pose PS={{.105f,1.03f,-.02f},{.262f,1.80f,-.03f},{.435f,1.335f,-.150f},{.400f,.905f,.085f},{.405f,.800f,.130f},{.06f,-.96f,.26f},{.80f,.10f,.60f},.55f,{.175f,.630f,.150f},{.165f,.300f,-.115f},{.185f,.045f,.045f}};
static Pose PL={{.105f,1.03f,-.02f},{.285f,1.835f,.030f},{.560f,1.900f,.120f},{.415f,1.640f,.470f},{.390f,1.565f,.555f},{-.26f,-.60f,.60f},{-.80f,.05f,-.42f},.42f,{.175f,.630f,.150f},{.165f,.300f,-.115f},{.185f,.045f,.045f}};   // loom: open claws around whoever stands in front, elbows high
static inline V nrm(V a){return mul(a,1/len(a));} static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static float claws(V p,Pose*s,float*fing){V fd=nrm(s->fd),sp=nrm(s->fs),in=nrm(cross(fd,sp));float dc=9,df=9;
 for(int i=0;i<4;i++){float o=(i-1.5f);V a=add(s->palm,mul(sp,o*.033f));V d0=nrm(add(fd,mul(sp,o*.20f)));float L=(i==0||i==3)?.105f:.125f;
  V b=add(a,mul(d0,L)),d1=nrm(add(d0,mul(in,s->curl*.55f))),c=add(b,mul(d1,L*.86f)),d2=nrm(add(d1,mul(in,s->curl*.5f)));
  df=smin(df,rc(p,a,b,.0170f,.0135f),.012f);df=smin(df,rc(p,b,c,.0150f,.0110f),.008f);df=smin(df,len(sub(p,b))-.0180f,.008f);
  V q=c;V dd=d2;float r=.0135f;for(int k=0;k<4;k++){V n=add(q,mul(dd,.056f));dc=fminf(dc,rc(p,q,n,r,r*.70f-(k==3?.004f:0)));q=n;r=r*.70f;dd=nrm(add(dd,mul(in,.17f)));}}
 {V a=add(s->palm,mul(sp,.040f));a=add(a,mul(fd,-.055f));V d0=nrm(add(add(fd,mul(sp,.75f)),mul(in,.25f))),b=add(a,mul(d0,.075f)),q=add(b,mul(nrm(add(d0,mul(in,.4f))),.055f));df=smin(df,rc(p,a,b,.016f,.012f),.012f);df=smin(df,rc(p,b,q,.0125f,.0095f),.008f);V dd=nrm(add(d0,mul(in,.6f)));float r=.0105f;for(int k=0;k<3;k++){V n=add(q,mul(dd,.045f));dc=fminf(dc,rc(p,q,n,r,r*.65f-(k==2?.003f:0)));q=n;r*=.65f;dd=nrm(add(dd,mul(in,.18f)));}}
 *fing=df;return dc;}
static float body0(V P,Pose*s,int*mat){V p=ms(P);
 float t=el(p,v(0,1.60f,-.035f),v(.165f,.270f,.120f));
 t=smin(t,rc(p,v(0,1.42f,-.03f),v(0,1.10f,-.02f),.086f,.066f),.10f);                // starved waist
 t=smin(t,rc(p,v(.02f,1.04f,-.02f),s->hip,.082f,.080f),.05f);
 t=smax(t,-el(p,v(0,1.27f,.115f),v(.085f,.13f,.060f)),.06f);                        // sunken belly
 if(p.y>1.30f&&p.y<1.82f){float yy=p.y+.30f*(p.z+.05f)-.10f*p.x;float rb=powf(.5f+.5f*cosf(6.2832f*yy/.056f),1.5f);t-=.0088f*rb*ss(1.34f,1.42f,p.y)*ss(1.81f,1.76f,p.y)*ss(.012f,.060f,p.x);}
 t=smin(t,rc(p,v(0,1.76f,.066f),v(0,1.56f,.078f),.012f,.010f),.030f);                  // chest
 t=smin(t,rc(p,v(.018f,1.800f,.070f),v(.225f,1.852f,-.010f),.0135f,.0150f),.018f);  // collarbone
 t=smin(t,rc(p,v(0,1.80f,-.06f),v(.20f,1.835f,-.05f),.070f,.050f),.06f);             // trapezius
 t=smin(t,rc(p,v(0,1.80f,-.03f),v(0,1.985f,.085f),.050f,.044f),.05f);               // neck, pushed forward
 t=smin(t,rc(p,v(.014f,1.800f,.050f),v(.036f,1.985f,.108f),.0080f,.0080f),.022f);   // neck tendons
 t=smin(t,rc(p,v(.075f,1.830f,.010f),v(.042f,1.990f,.062f),.0100f,.0090f),.030f);
 // arm
 float a=el(p,add(s->sh,v(.012f,-.018f,0)),v(.047f,.056f,.047f));
 a=smin(a,rc(p,s->sh,s->elb,.042f,.028f),.03f); {V bn=sub(s->elb,s->sh),A=add(s->sh,mul(bn,.24f)),Bq=add(s->sh,mul(bn,.60f)),C2=add(s->sh,mul(bn,.88f)),o1=v(0,.006f,.020f),o2=v(.006f,.0f,-.024f);a=smin(a,rc(p,add(A,o1),add(Bq,o1),.025f,.028f),.018f);a=smin(a,rc(p,add(Bq,o1),C2,.028f,.017f),.018f);a=smin(a,rc(p,add(A,o2),add(Bq,o2),.027f,.025f),.018f);a=smin(a,rc(p,add(Bq,o2),C2,.025f,.017f),.018f);}
 a=smin(a,len(sub(p,s->elb))-.0335f,.016f); V f1=add(mul(s->elb,.72f),mul(s->wr,.28f));a=smin(a,rc(p,s->elb,s->wr,.029f,.020f),.02f);{V bn=sub(s->wr,s->elb);a=smin(a,rc(p,add(s->elb,mul(bn,.12f)),f1,.026f,.031f),.018f);a=smin(a,rc(p,f1,add(s->elb,mul(bn,.72f)),.031f,.019f),.018f);}
 a=smin(a,rc(p,s->wr,s->palm,.0225f,.0255f),.02f);V sp=nrm(s->fs);a=smin(a,rc(p,add(s->palm,mul(sp,-.042f)),add(s->palm,mul(sp,.042f)),.023f,.023f),.020f);
 float df,dc=claws(p,s,&df);a=smin(a,df,.010f);
 // leg, bent the wrong way
 float l=rc(p,s->hip,s->knee,.068f,.040f);V q=add(mul(s->hip,.6f),mul(s->knee,.4f));l=smin(l,el(p,add(q,v(.012f,0,.018f)),v(.052f,.140f,.056f)),.03f);l=smin(l,len(sub(p,s->knee))-.045f,.02f);
 l=smin(l,rc(p,s->knee,s->ank,.048f,.027f),.02f);q=add(mul(s->knee,.68f),mul(s->ank,.32f));l=smin(l,el(p,add(q,v(0,0,-.022f)),v(.046f,.095f,.050f)),.02f);l=smin(l,rc(p,s->ank,s->ball,.029f,.033f),.02f);
 for(int i=-1;i<2;i++){V b=add(s->ball,v(i*.030f,-.008f,.035f)),c=add(b,v(i*.018f,-.004f,.085f));l=smin(l,rc(p,b,c,.020f,.014f),.012f);V k=add(c,v(i*.006f,-.012f,.055f));float z=rc(p,c,k,.0120f,.0025f);dc=fminf(dc,z);}
 float d=smin(t,a,.045f);d=smin(d,l,.040f);
 if(mat)*mat=dc<d; return fminf(d,dc);}
static Pose*G;
F rag(V p){float ax=fabsf(p.x);if(ax>.30f)return 0;float hem=.60f+.10f*(fbm(v(p.x*22+(p.x>0?7:0),3,p.z*22),2)-.45f)*2;return ss(1.125f,1.105f,p.y)*ss(hem-.006f,hem+.006f,p.y)*ss(.30f,.27f,ax);}   // torn trousers
static float body(V p){int m;float d=body0(p,G,&m);if(d>.05f||d<-.05f||m)return d;
 {float w=rag(p);if(w>.001f){float fo=.006f*sinf(p.y*34+9*fbm(mul(p,7),2)+p.x*10)+.012f*(fbm(v(p.x*13,p.y*6,p.z*13),3)-.4f);d-=w*(.014f+fo);return d;}}
 d-=.0036f*(fbm(mul(p,13),3)-.45f);d+=.0007f*powf(ridge(v(p.x*20,p.y*55+5*ns(mul(p,9)),p.z*20)),4);float ax=fabsf(p.x);float lim=ss(.25f,.33f,ax);d-=.0026f*powf(ridge(v(p.x*17+3,p.y*6+1,p.z*17)),12)*(.35f+.65f*lim);d-=.0012f*(ns(mul(p,120))-.5f);return d;}
static V rotx(V p,V c,float a){V q=sub(p,c);float s=sinf(a),k=cosf(a);return add(c,v(q.x,q.y*k-q.z*s,q.y*s+q.z*k));}
static int MP_=0; static float HPT=-.30f;   // man pose: 0 phone in both hands, 1 arms down
// ---------------- your head: an ordinary tired face. same units as the entity's head, drawn at .68. SHK: 0 looking down at the phone, 1 has just seen it
static int SHK=0;
F mY(float a){return -.0835f-.0045f*powf(cl(fabsf(a)/.40f,0,1.4f),2)-(SHK?.006f:0);}
static float hum0(V P,int*mat){V p=ms(P);
 float d=el(p,v(0,.072f,-.032f),v(.103f,.106f,.128f)); d=smin(d,el(p,v(0,.002f,.028f),v(.087f,.118f,.080f)),.045f);
 d=smin(d,rc(p,v(.080f,-.030f,.000f),v(.060f,-.112f,.030f),.0200f,.0180f),.035f);d=smin(d,rc(p,v(.060f,-.112f,.030f),v(.016f,-.146f,.082f),.0180f,.0190f),.030f);d=smin(d,len(sub(p,v(0,-.144f,.086f)))-.0205f,.024f);
 d=smin(d,el(p,v(0,-.082f,.048f),v(.054f,.050f,.052f)),.034f); d=smin(d,rc(p,v(.010f,.054f,.104f),v(.062f,.060f,.084f),.0090f,.0090f),.022f);
 d=smin(d,rc(p,v(.054f,-.010f,.084f),v(.088f,.002f,.026f),.0120f,.0115f),.032f); d=smax(d,-el(p,v(.110f,-.064f,.046f),v(.024f,.036f,.046f)),.045f);
 d=smin(d,rc(p,v(0,.040f,.104f),v(0,-.022f,.130f),.0085f,.0110f),.016f);d=smin(d,len(sub(p,v(0,-.0265f,.1300f)))-.0135f,.009f);d=smin(d,el(p,v(.0150f,-.0290f,.1175f),v(.0090f,.0080f,.0120f)),.008f);d=smax(d,-el(p,v(.0078f,-.0395f,.1240f),v(.0044f,.0044f,.0075f)),.004f);
 d=smax(d,-(len(sub(p,v(.0415f,.0260f,.1200f)))-.0250f),.018f);{V e=v(.0415f,.0265f,.0800f);float sh=len(sub(p,e))-.0262f;V q=sub(p,e);float cy=SHK?.0005f:-.0068f,up=q.y>cy?(SHK?.0135f:.0050f):(SHK?.0110f:.0060f);sh=smax(sh,-el(p,add(e,v(.0003f,cy,.026f)),v(.0205f,up,.030f)),.0028f);d=smin(d,sh,.006f);}
 float f=ss(.015f,.050f,p.z),a=atan2f(p.x,p.z),my=mY(a),in=ss(.47f,.20f,a),dy=p.y-my,op=SHK?.0105f*powf(cl(1-powf(a/.34f,2),0,1),.6f):0;
 d-=f*in*(.0042f*ga(dy-op-.0062f,.0042f)+.0056f*ga(dy+op+.0074f,.0050f)); if(SHK){float sl=fmaxf(fabsf(dy)-op,fmaxf(.055f-hypotf(p.x,p.z),(a-.35f)*.08f));d=smax(d,-sl,.003f);}else d+=f*.0042f*in*ga(dy,.0022f);
 d+=f*.0014f*ga(p.x,.0038f)*ss(-.042f,-.050f,p.y)*ss(-.080f,-.072f,p.y);d+=f*.0020f*ga(p.y+.114f,.0060f)*ga(p.x,.028f);
 {float r=hypotf(p.x-.0415f,(p.y-.0235f)*1.2f);d+=f*.0013f*ga(r-.0310f,.0030f)*ss(.010f,-.006f,p.y-.012f);} {float n=hypotf((p.x-.045f)*.8f+(p.y+.055f)*.6f,0);d+=f*.0010f*ga(n,.0040f)*ss(-.100f,-.080f,p.y)*ss(-.028f,-.040f,p.y)*ss(.02f,.03f,p.x);}
 float hl=.098f+.012f*ns(v(p.x*60,1,2))-.055f*ss(.055f,.100f,p.x),st=.0035f*ridge(v(P.x*95+5*ns(mul(P,30)),p.y*16,p.z*26))+.0060f*fbm(mul(P,26),2);
 float hr=el(p,v(0,.076f,-.036f),v(.108f,.110f,.134f))-st;hr=smax(hr,(p.z>-.02f?hl-p.y:-.06f-p.y),.010f); int m=0; if(hr<d){d=hr;m=1;} if(mat)*mat=m; return d;}
static float man0(V P,int*mat){V p=ms(P);V h=rotx(p,v(0,1.44f,-.01f),HPT);
 float c=el(p,v(0,1.12f,-.005f),v(.205f,.345f,.140f));c=smax(c,.845f-p.y,.02f);c=smin(c,rc(p,v(0,1.395f,-.02f),v(.165f,1.385f,-.01f),.075f,.072f),.05f);
 c=smin(c,rc(p,v(.03f,.875f,0),v(.10f,.875f,0),.118f,.105f),.03f);c=smax(c,.835f-p.y,.012f);
 V EL=MP_==2?v(.262f,1.640f,.070f):MP_?v(.262f,1.110f,-.030f):v(.268f,1.105f,-.015f),WR=MP_==2?v(.074f,1.850f,.020f):MP_?v(.262f,.880f,.070f):v(.092f,1.145f,.235f);V dw=mul(sub(WR,EL),1/len(sub(WR,EL)));
 float a=rc(p,v(.195f,1.375f,-.01f),EL,.070f,.060f);a=smin(a,rc(p,EL,WR,.060f,.047f),.028f);a=smin(a,rc(p,sub(WR,mul(dw,.006f)),add(WR,mul(dw,.018f)),.050f,.046f),.006f);
 c=smin(c,a,.035f);
 float ho=el(h,v(0,1.585f,-.016f),v(.136f,.166f,.156f));ho=smin(ho,rc(h,v(0,1.47f,-.04f),v(0,1.44f,.05f),.105f,.090f),.05f);
 float in=el(h,v(0,1.578f,.006f),v(.101f,.137f,.128f));in=fminf(in,el(h,v(0,1.572f,.135f),v(.084f,.122f,.12f)));ho=smax(ho,-in,.012f);
 float rim=fabsf(el(h,v(0,1.572f,.105f),v(.094f,.131f,.115f)))-.015f;rim=smax(rim,fabsf(h.z-.075f)-.036f,.012f);ho=smin(ho,rim,.014f);
 c=smin(c,ho,.035f);c=smax(c,-fmaxf(in,1.462f-h.y),.012f);
 {V q=mul(p,1);float w=.009f*sinf(q.y*62+7*fbm(mul(q,7),2)+q.x*14)*(ga(q.y-.93f,.07f)+.75f*ga(len(sub(q,v(.262f,1.115f,.0f))),.09f)+.5f*ga(q.y-1.43f,.04f))+.010f*(fbm(v(q.x*9,q.y*5,q.z*9),3)-.45f);c-=w;}
 float f=rc(p,v(0,1.40f,-.01f),v(0,1.50f,.012f),.052f,.048f);
 float hd;if(MP_==2){hd=el(p,v(.030f,1.900f,.012f),v(.024f,.046f,.036f));for(int i=0;i<4;i++){float y=1.872f+i*.019f;hd=smin(hd,rc(p,v(.034f,y,.040f),v(.004f,y+.003f,.046f),.0098f,.0088f),.005f);}}else if(MP_){V q=add(WR,mul(dw,.055f));hd=el(p,q,v(.022f,.048f,.034f));for(int i=0;i<4;i++){V b=add(q,v(-.004f,-.030f,.024f-i*.016f)),c1=add(b,v(-.004f,-.040f,.004f)),c2=add(c1,v(-.014f,-.030f,-.002f));hd=smin(hd,rc(p,b,c1,.0095f,.0088f),.006f);hd=smin(hd,rc(p,c1,c2,.0088f,.0075f),.005f);}hd=smin(hd,rc(p,add(q,v(-.004f,.010f,.030f)),add(q,v(-.012f,-.034f,.046f)),.0110f,.0090f),.010f);}else{hd=el(p,v(.066f,1.150f,.272f),v(.026f,.044f,.034f));for(int i=0;i<4;i++){float y=1.183f-i*.021f;hd=smin(hd,rc(p,v(.072f,y,.292f),v(.052f,y+.004f,.318f),.0100f,.0092f),.006f);hd=smin(hd,rc(p,v(.052f,y+.004f,.318f),v(.022f,y+.006f,.322f),.0092f,.0078f),.005f);}hd=smin(hd,rc(p,v(.070f,1.175f,.262f),v(.040f,1.205f,.276f),.0125f,.0100f),.010f);}
 float l=rc(p,v(.092f,.90f,-.005f),v(.108f,.48f,.015f),.098f,.072f);l=smin(l,rc(p,v(.108f,.48f,.015f),v(.110f,.10f,-.015f),.072f,.062f),.03f);l-=.010f*sinf(p.y*48+6*fbm(mul(p,8),2))*(ga(p.y-.50f,.07f)+.9f*ga(p.y-.14f,.06f))+.008f*(fbm(v(p.x*8,p.y*4,p.z*8),2)-.4f);
 l=smax(l,p.y-.86f,.02f); float sh=el(p,v(.115f,.045f,.055f),v(.052f,.052f,.140f));sh=smax(sh,.004f-p.y,.006f);sh=smin(sh,el(p,v(.115f,.075f,-.02f),v(.047f,.055f,.062f)),.02f);
 float d=c;int m=0;if(f<d){d=f;m=1;}if(hd<d){d=hd;m=1;}if(l<d){d=l;m=2;}if(sh<d){d=sh;m=3;}if(mat)*mat=m;return d;}
static int H_;static float sdf(V p){if(H_==3){float d=hum0(p,0);if(d>.03f||d<-.03f)return d;return d-.0012f*(fbm(mul(p,26),2)-.45f)-.0003f*(fbm(mul(p,150),2)-.4f);}return H_==1?head(p):H_==2?man0(p,0)-.0006f*(ns(mul(p,240))-.5f):body(p);}
int main(int c,char**a){OPEN=!strcmp(a[2],"open");H_=!strcmp(a[1],"head")?1:!strcmp(a[1],"man")?2:!strcmp(a[1],"hum")?3:0;SHK=!strcmp(a[2],"shock");MP_=!strcmp(a[2],"down")?1:!strcmp(a[2],"swing")?2:0;if(MP_)HPT=-.02f;G=!strcmp(a[2],"loom")?&PL:&PS;float h=H_==1||H_==3?.00135f:H_==2?.0029f:.0042f;V lo=H_==1||H_==3?v(-.135f,-.205f,-.215f):H_==2?v(-.36f,-.02f,-.24f):v(-.68f,-.03f,-.36f),hi=H_==1||H_==3?v(.135f,.235f,.165f):H_==2?v(.36f,MP_==2?1.99f:1.79f,.40f):v(.68f,2.06f,G==&PL?1.06f:.42f);
 int nx=(hi.x-lo.x)/h+2,ny=(hi.y-lo.y)/h+2,nz=(hi.z-lo.z)/h+2;long N=(long)nx*ny*nz;float*D=malloc(N*4);int*I=malloc(N*4);
 #define ID(i,j,k) ((long)(k)*nx*ny+(long)(j)*nx+(i))
 const int B=8;
 #pragma omp parallel for collapse(2) schedule(dynamic)
 for(int k0=0;k0<nz;k0+=B)for(int j0=0;j0<ny;j0+=B)for(int i0=0;i0<nx;i0+=B){float m=sdf(v(lo.x+(i0+B*.5f)*h,lo.y+(j0+B*.5f)*h,lo.z+(k0+B*.5f)*h));int far=fabsf(m)>B*h*1.8f+.012f;
  for(int k=k0;k<k0+B&&k<nz;k++)for(int j=j0;j<j0+B&&j<ny;j++)for(int i=i0;i<i0+B&&i<nx;i++)D[ID(i,j,k)]=far?m:sdf(v(lo.x+i*h,lo.y+j*h,lo.z+k*h));}
 long nv=0;V*P=malloc(sizeof(V)*6000000);memset(I,255,N*4);
 for(int k=0;k<nz-1;k++)for(int j=0;j<ny-1;j++)for(int i=0;i<nx-1;i++){float e[8];int s=0;for(int q=0;q<8;q++){e[q]=D[ID(i+(q&1),j+((q>>1)&1),k+(q>>2))];s+=e[q]<0;}if(!s||s==8)continue;V u=v(0,0,0);int n=0;
  static const int E[12][2]={{0,1},{2,3},{4,5},{6,7},{0,2},{1,3},{4,6},{5,7},{0,4},{1,5},{2,6},{3,7}};for(int q=0;q<12;q++){int A=E[q][0],C=E[q][1];if((e[A]<0)!=(e[C]<0)){float t=e[A]/(e[A]-e[C]);u=add(u,v(mix(A&1,C&1,t),mix((A>>1)&1,(C>>1)&1,t),mix(A>>2,C>>2,t)));n++;}}
  u=mul(u,1.f/n);I[ID(i,j,k)]=nv;P[nv++]=v(lo.x+(i+u.x)*h,lo.y+(j+u.y)*h,lo.z+(k+u.z)*h);}
 int*T=malloc(4*6*nv*2);long nt=0;
 for(int k=1;k<nz-1;k++)for(int j=1;j<ny-1;j++)for(int i=1;i<nx-1;i++){float d0=D[ID(i,j,k)];for(int x=0;x<3;x++){float d1=D[ID(i+(x==0),j+(x==1),k+(x==2))];if((d0<0)==(d1<0))continue;int A,Bb,C,E;
   if(x==0){A=I[ID(i,j-1,k-1)];Bb=I[ID(i,j,k-1)];C=I[ID(i,j,k)];E=I[ID(i,j-1,k)];}else if(x==1){A=I[ID(i-1,j,k-1)];Bb=I[ID(i-1,j,k)];C=I[ID(i,j,k)];E=I[ID(i,j,k-1)];}else{A=I[ID(i-1,j-1,k)];Bb=I[ID(i,j-1,k)];C=I[ID(i,j,k)];E=I[ID(i-1,j,k)];}
   if((A|Bb|C|E)<0)continue;if(d0<0){int t[6]={A,Bb,C,A,C,E};memcpy(T+nt,t,24);}else{int t[6]={A,C,Bb,A,E,C};memcpy(T+nt,t,24);}nt+=6;}}
 V*Q=malloc(sizeof(V)*nv),*K=malloc(sizeof(V)*nv);
 #pragma omp parallel for
 for(long n=0;n<nv;n++){V p=P[n];float e=h*.6f;V g=nrm(v(sdf(v(p.x+e,p.y,p.z))-sdf(v(p.x-e,p.y,p.z)),sdf(v(p.x,p.y+e,p.z))-sdf(v(p.x,p.y-e,p.z)),sdf(v(p.x,p.y,p.z+e))-sdf(v(p.x,p.y,p.z-e))));Q[n]=g;
  float ao=0,w=1,st=H_==1||H_==3?.007f:.014f;for(int q=1;q<=5;q++){float s=st*q;float r=H_==3?hum0(add(p,mul(g,s)),0):H_==1?head0(add(p,mul(g,s))):H_==2?man0(add(p,mul(g,s)),0):body0(add(p,mul(g,s)),G,0);ao+=w*fmaxf(0,s-r)/s;w*=.72f;}ao=cl(1-ao/2.9f*(H_==1||H_==3?1.15f:1.45f),.04f,1);if(H_!=1&&H_!=3)ao=powf(ao,1.2f);
  float ax=fabsf(p.x),n1=fbm(mul(p,H_?26:9),4),n2=fbm(add(mul(p,H_?70:26),v(9,2,5)),3);V base=v(.500f,.430f,.400f),dk=v(.27f,.120f,.105f),br=v(.45f,.285f,.250f);float mt=ss(.42f,.62f,n1);V col=v(mix(base.x,br.x,mt*.55f),mix(base.y,br.y,mt*.55f),mix(base.z,br.z,mt*.55f));float sp=ss(.56f,.66f,n2);col=mul(col,1-.10f*sp);
  float D2=0;int m=0;
  if(H_==3){hum0(p,&m);float ax=fabsf(p.x),fr=ss(.02f,.06f,p.z),n1=fbm(mul(p,26),4);if(m){float t=.6f+.8f*ns(v(p.x*160,p.y*20,p.z*40));K[n]=mul(v(.050f,.030f,.020f),t*ao);continue;}V c=v(.52f,.375f,.305f);float a=atan2f(ax,p.z),dy=p.y-mY(a),op=SHK?.0105f*powf(cl(1-powf(a/.34f,2),0,1),.6f):0;
    #define MX(R_,G_,B_,T_) {float t_=cl(T_,0,1);c=v(mix(c.x,R_,t_),mix(c.y,G_,t_),mix(c.z,B_,t_));}
    MX(.50f,.24f,.20f,.38f*fr*(ga(hypotf(ax,p.y+.028f)-.004f,.016f)+.6f*ga(hypotf(ax-.056f,p.y+.024f),.020f))+.12f*n1) MX(.28f,.15f,.14f,.55f*fr*ga(hypotf(ax-.0415f,(p.y-.0225f)*1.15f)-.0225f,.0085f))
    float br=fr*ga(p.y-(.0555f+.010f*sinf(cl((ax-.016f)/.052f,0,1)*2.6f)),.0052f)*ss(.012f,.020f,ax)*ss(.074f,.060f,ax);MX(.055f,.032f,.022f,.92f*br*(.65f+.6f*ns(v(p.x*420,p.y*160,3))))
    float lip=fr*ss(.44f,.32f,a)*(ga(dy-op-.0058f,.0046f)+ga(dy+op+.0072f,.0054f));MX(.44f,.19f,.17f,.70f*lip) if(SHK)MX(.07f,.015f,.015f,ss(.40f,.32f,a)*ss(op+.003f,op-.001f,fabsf(dy))*ss(.106f,.098f,hypotf(p.x,p.z)))
    MX(.22f,.155f,.135f,.32f*fr*ss(-.045f,-.070f,p.y)*(1-lip)*ns(mul(p,460)))
    float ls=fr*ss(.0015f,-.0015f,len(sub(ms(p),v(.0415f,.0265f,.0800f)))-.0290f)*ss(.0190f,.0215f,p.z-.080f);MX(.10f,.055f,.05f,.55f*ls) K[n]=mul(c,ao);continue;}
  if(H_==2){man0(p,&m);static const float C[4][3]={{.135f,.021f,.024f},{.44f,.30f,.24f},{.050f,.058f,.085f},{.42f,.41f,.39f}};V k=v(C[m][0],C[m][1],C[m][2]);float w=.86f+.28f*n1;K[n]=mul(k,w*ao);continue;}
  if(H_){float am=atan2f(ax,p.z-.005f),dy=p.y-mouthY(am),fr=ss(.02f,.06f,p.z),in=ss(AM+.03f,AM-.06f,am);float red=.55f*ga(hypotf(ax,p.y+.026f)-.004f,.016f)*fr+.42f*ga(hypotf(ax-.054f,p.y+.024f),.018f)*fr+.50f*ss(.080f,.092f,ax)*ga(p.y-.01f,.04f);
    float lip=in*fr*(ga(dy-(OPEN?.0145f:.0060f),.0050f)+ga(dy+(OPEN?.0155f:.0070f),.0055f));lip=cl(lip,0,1);float gum=OPEN?in*fr*ss(.0125f,.0070f,fabsf(dy)):0;
    col=v(mix(col.x,.56f,red*.6f),mix(col.y,.25f,red*.6f),mix(col.z,.21f,red*.6f));col=v(mix(col.x,.33f,lip*.80f),mix(col.y,.165f,lip*.80f),mix(col.z,.155f,lip*.80f));col=v(mix(col.x,.13f,gum),mix(col.y,.028f,gum),mix(col.z,.030f,gum));
    float so=.84f*ga(hypotf(ax-.040f,(p.y-.026f)*1.1f)-.024f,.0095f)*fr;col=v(mix(col.x,.15f,so),mix(col.y,.068f,so),mix(col.z,.080f,so));float cr=.45f*fr*ga(pl(ax,p.y,0),.0035f);col=v(mix(col.x,.33f,cr),mix(col.y,.16f,cr),mix(col.z,.135f,cr));
    float ve=.22f*powf(ridge(add(mul(p,15),v(4,1,2))),12)*ss(.03f,.09f,p.y);col=v(mix(col.x,.30f,ve),mix(col.y,.30f,ve),mix(col.z,.38f,ve));}
  else{body0(p,G,&m);{float al=len(sub(ms(p),G->palm));D2=.80f*ss(.22f,.12f,al+.05f*(n1-.5f))*0+.75f*ss(.13f,.19f,al);if(al>.30f)D2=0;}D2=fmaxf(D2,.55f*ss(.30f,.05f,p.y+.12f*(n1-.5f)));}
  col=v(mix(col.x,dk.x,D2),mix(col.y,dk.y,D2),mix(col.z,dk.z,D2));if(m){float k=.40f+.75f*ns(v(p.x*60,p.y*14,p.z*60));col=mul(v(.300f,.205f,.135f),k);}{float w=rag(p);col=v(mix(col.x,.034f,w),mix(col.y,.033f,w),mix(col.z,.038f,w));col=mul(col,1-.35f*w*sp);}K[n]=mul(col,ao);}
 FILE*f=fopen(a[3],"wb");int hd[2]={nv,nt};fwrite(hd,4,2,f);fwrite(P,12,nv,f);fwrite(Q,12,nv,f);fwrite(K,12,nv,f);fwrite(T,4,nt,f);fclose(f);printf("%s nv %ld tri %ld grid %dx%dx%d\n",a[1],nv,nt/3,nx,ny,nz);}
