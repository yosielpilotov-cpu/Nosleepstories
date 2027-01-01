# THE UPSIDE-DOWN FACE: a long pale head, the mouth high on the forehead and two wet eyes low on the jaw, every feature turned over. Sculpted as a height map, really lit.
# python3 fc/upside.py design          -> the three concepts, face-design-*.png
# python3 fc/upside.py 1000            -> sp/ : lids (l/r side light, level), mouth steps, eyeballs, irises, big close-ups
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.interpolate import PchipInterpolator as P
from face import light,sm
from mon import nz,ball,teeth,tone
PI=np.pi
# eyes: x,y,radius,tilt (half a turn: they are upside down), upper opening, lower opening, iris colour, iris size, pupil
V={
# A: almost calm, turned over. Flat patient lips, a glare from under heavy lids
'A':dict(eyes=[(-.255,.440,.215,PI+.22,.30,.66,(.40,.44,.42),.50,.060),(.262,.420,.190,PI-.24,.28,.62,(.40,.44,.42),.50,.066)],my=-.560,mw=.360,cur=.10,wid=.90,hol=1.3,rest=0),
# B: the grin turned over, teeth shut, hanging from one side of the skull to the other
'B':dict(eyes=[(-.270,.470,.245,PI+.26,.50,.80,(.42,.45,.40),.46,.050),(.275,.435,.205,PI-.30,.42,.74,(.42,.45,.40),.47,.058)],my=-.560,mw=.500,cur=.30,wid=.94,hol=1.5,rest=.30),
# C: the grin the right way round, in the wrong place, over eyes that never blink
'C':dict(eyes=[(-.280,.455,.250,PI+.30,.48,.82,(.42,.45,.40),.45,.046),(.290,.415,.205,PI-.34,.40,.74,(.42,.45,.40),.46,.054)],my=-.420,mw=.490,cur=-.34,wid=.95,hol=1.6,rest=.30)}
LV=[0,.2,.42,.66,1,1.2];MO=[0,.03,.07,.12,.18,.25,.33,.42,.52,.63,.75,.9]
TOP=1.40;BOT=1.30
def lids(x,y,e,o):
    cx,cy,r,a=e[:4];c,s=np.cos(a),np.sin(a);u=((x-cx)*c+(y-cy)*s)/r;v=(-(x-cx)*s+(y-cy)*c)/r;q=np.clip(np.abs(u)/.98,0,1);k=np.clip(1-q**2.2,0,1);m=min(1,o*3)
    return u,v,-e[4]*o*k**.72+.18*(1-min(o,1))*k**.8,e[5]*(.25+.75*o)*k**.85*m+.18*k**.8*(1-m),np.hypot(x-cx,y-cy)/r,q
def make(n,o,side,mop,D,win=None):
    rng=np.random.default_rng(11);S=n/2.1;k=n/620;W=int(n*1.0);H=int(n*(TOP+BOT)/2.1);op=min(mop,1.);E=D['eyes'];MW=D['mw'];cur=D['cur']
    y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x-W/2)/S;y=y/S-TOP
    if win:x0,y0,x1,y1=win;W,H=int((x1-x0)*S),int((y1-y0)*S);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x=xx/S+x0;y=yy/S+y0
    # long head: heavy jaw that carries the eyes, a narrow waist where the nose should be, a swollen brow round the mouth
    U=0;T0=-1.24-U;B0=1.06;Y=np.array([-1.24-U,-1.05-U,-.85,-.6,-.35,-.08,.14,.36,.56,.76,.92,1.06]);Wd=np.array([.50,.57,.600,.612,.600,.575,.566,.572,.560,.500,.43,.38])*D['wid']
    yc=y[:,0];w=P(Y,Wd)(np.clip(yc,T0,B0));w=w*np.sqrt(np.clip(1-(np.clip(-.70-yc,0,9)/(-.70-T0))**2.0,0,1))*np.sqrt(np.clip(1-(np.clip(yc-.66,0,9)/(B0-.66))**2.3,0,1));w=gf(w,2*k)[:,None]
    xs=x+.03*np.sin(y*1.9+.5);ax=np.abs(xs);r=np.clip(ax/np.maximum(w,.01),0,1.4);mask=(r<1)&(y>T0)&(y<B0)
    G=lambda cx,cy,sx,sy,a:a*np.exp(-((x-cx)**2/(2*sx*sx)+(y-cy)**2/(2*sy*sy)))
    z=.70*np.sqrt(np.clip(1-r**2.4,0,1))*(1-.30*sm(-.75,-1.25,y))*(1-.25*sm(.80,1.1,y));h=D['hol']
    # cheekbones above the eyes, hollows beside the waist, a blank plate with a ridge under it where a nose never grew
    for q in(-1,1):z+=G(q*.38,.14,.13,.040,.090)-G(q*.42,-.06,.075,.17,.16*h)-G(q*.46,-.98,.10,.15,.09)+G(q*.50,-.55,.04,.22,.03)-G(q*.30,.80,.07,.11,.08*h)
    z+=G(0,-.06,.042,.22,.060)+G(0,-1.02-U,.17,.08,.05)-G(0,.50,.055,.20,.11)+G(0,.90,.17,.07,.06)
    Md=D['my'];hole=np.zeros_like(mask);sock=np.zeros_like(x);LS=[]
    for i,e in enumerate(E):
        u,v,up,lo,d,q=lids(x,y,e,o);R=e[2];ins=(v>up)&(v<lo)&(np.abs(u)<.98)&(o>.01)
        z-=R*.72*np.exp(-((d-1.10)/.52)**2);z+=R*.60*np.sqrt(np.clip(1-(d/1.14)**2,0,1));dd=np.where(ins,0,np.maximum(np.maximum(up-v,v-lo),0));nr=np.abs(u)<1.08
        z+=R*.15*np.exp(-((dd-.09)/.07)**2)*nr*(~ins);z-=R*.14*np.exp(-((v-up+.30+.10*q)/.055)**2)*(np.abs(u)<1.1)*sm(1.35,.9,d);z-=R*.07*np.exp(-((v-up+.50+.10*q)/.05)**2)*(np.abs(u)<1.0)
        for b in range(4):z-=R*(.12-.02*b)*np.exp(-((v-lo-.28-.17*b-.10*u*u)/.05)**2)*np.exp(-(u/.85)**4)
        an=np.arctan2(v,np.abs(u)-.95);z-=R*.08*(1-np.abs(np.sin(an*8+i))**.6)*np.exp(-((np.hypot(np.abs(u)-.95,v)-.34)/.22)**2)*(np.abs(u)>.9)
        if o<=.01:z-=R*.22*np.exp(-((v-up)/.045)**2)*(np.abs(u)<1.0)
        sock=np.maximum(sock,np.exp(-(np.maximum(d-.80,0)/.52)**2)*1.20);hole|=ins;LS.append((u,v,up,lo,d,q,ins))
    # the mouth, upside down: full lip on top, thin lip below, corners hanging towards the eyes. It opens downward, slowly
    mw=MW*(1+.10*op);q=np.clip(np.abs(x)/mw,0,1);hh=np.clip(1-q**2.4,0,1);ms=Md+cur*q**2-.02*np.sin(x*9);up=ms-.085*op*hh**.75;lo=ms+.44*op*hh**.60;mi=(y>up)&(y<lo)&(np.abs(x)<mw)&(mop>.01)
    th=np.clip(1-(np.abs(x)/(mw*1.03))**2.4,0,1)**.6;lu=.040*th;ll=.026*th*(1+.35*np.exp(-((np.abs(x)-.05)/.04)**2)-.3*np.exp(-(x/.022)**2))
    z+=.052*np.exp(-((y-(up-lu*.55))/.036)**2)*th+.034*np.exp(-((y-(lo+ll*.5))/.024)**2)*th;z-=.055*max(0,1-mop/.10)*np.exp(-((y-ms)/.010)**2)*(np.abs(x)<mw*1.06)
    lips=((y>up-lu)&(y<=up)|(y>=lo)&(y<lo+ll))&(np.abs(x)<mw);dm=edt(~(lips|mi))/S;am=np.arctan2((y-ms)*2.2,x);z-=.013*(1-np.abs(np.sin(am*17+.9*np.sin(am*5)))**.7)*np.exp(-dm/.085)*(~lips)*(~mi)
    for s in(-1,1):z-=.075*np.exp(-(((x-s*(mw+.02))/.035)**2+((y-(Md+cur))/.05)**2))
    # philtrum runs down from the thin lip into nothing; skin stretched between the mouth and the eyes
    z-=.022*np.exp(-(x/.020)**2)*sm(Md+.04,Md+.09,y-.44*op)*sm(-.10,-.28,y);st=np.abs(np.sin(x*38+2.2*np.sin(y*3)+nz(rng,x.shape,30*k)*.5));z-=.006*(1-st**.6)*np.exp(-((y+.12)/.24)**2)*(ax<.34)*(.6+op)
    for b in range(4):yy0=T0+.24+b*.085+.05*np.sin(x*5+b)+.012*nz(rng,x.shape,22*k);z-=.012*np.exp(-((y-yy0)/.010)**2)*np.exp(-((x-.06*b+.08)/.26)**4)
    z=gf(z,1.2*k)+.0005*nz(rng,x.shape,1.1*k)+.0011*nz(rng,x.shape,6*k)+.006*nz(rng,x.shape,40*k);allin=hole|mi;b=dict(z=np.where(allin,z-.12,z),S=S,mask=mask,n=n)
    key=np.array((-.50,.80,.34) if side=='l' else (.54,.78,.33));key/=np.linalg.norm(key);_,sh,_=light(b,key,step=60);dd,_,N=light(dict(b,z=z),key,step=2);sh=gf(sh,2*k);dr,_,_=light(dict(b,z=z),(.95*(1 if side=='l' else -1),-.30,.16),step=2)
    ao=np.clip(1-(gf(z,24*k)-z)*8,.05,1.1)*np.clip(1-(gf(z,6*k)-z)*17,.2,1.1);R=gf(np.clip((dd+.10)/1.10,0,1)*gf(sh,4*k),2.4*k);lam=np.clip(dd,0,1)*sh;fall=.13+.87*sm(-1.35,.35,y)**1.15
    al=np.ones(x.shape+(3,))*np.array([.64,.625,.575]);al*=(1+.06*nz(rng,x.shape,16*k)+.04*nz(rng,x.shape,2.5*k))[...,None]
    rid=np.exp(-np.abs(nz(rng,x.shape,20*k))/.030)*sm(.0,1.1,nz(rng,x.shape,45*k)+.5);al*=1-gf(rid,.9*k)[...,None]*np.array([.44,.34,.20]);fr=np.clip(nz(rng,x.shape,2.2*k)-1.9,0,1.2);al*=1-gf(fr,.6*k)[...,None]*np.array([.30,.42,.5])
    al*=1-np.clip(sock,0,1.2)[...,None]*np.array([.80,.80,.74]);al*=1-(.25*np.exp(-(dm/.05)**2))[...,None]*np.array([.4,.8,.7]);al*=1-(.30*sm(.55,1.0,r))[...,None];al=np.where(lips[...,None],al*np.array([.50,.34,.33]),al);al=np.stack([gf(al[...,c],.9*k) for c in range(3)],-1)
    KC=np.array((1.22,1.0,.70))*1.02;I=np.stack([R*.6+lam*.4,R*.32+lam*.68,lam],-1)*KC*fall[...,None]+np.array([.018,.026,.046])*ao[...,None]+np.clip(dr,0,1)[...,None]**3*np.array([.09,.15,.30])*.7
    hv=key+np.array([0,0,1]);hv/=np.linalg.norm(hv);sp=(np.clip(N@hv,0,1)**26*.15+np.clip(N@hv,0,1)**100*.30)*sh*fall;c=al*I*ao[...,None]+sp[...,None]*KC*.7;c*=(1-.5*np.exp(-((r-1)/.15)**2))[...,None]
    # wet tracks: its eyes never close, so they run, and they run towards the chin
    for (i,tx,wd,ln) in((0,.05,.012,.34),(0,-.10,.008,.24),(1,-.03,.010,.36)):
        e=E[i];t0=e[1]+e[2]*.86;px=e[0]+tx+.014*np.sin(y*17+tx*40);m=np.exp(-((x-px)/wd)**4)*sm(t0,t0+.05,y)*(1-sm(t0+ln*.8,t0+ln,y))*(~hole);c=c*(1-.35*m[...,None])+(m*np.exp(-((x-px+wd*.35)/(wd*.25))**2)*.22*fall)[...,None]*np.array([1,.96,.9])
    dep=np.minimum(y-up,lo-y);mR=np.clip(.30+.75*gf(lam,10*k),0,1)*fall;c=np.where(mi[...,None],np.array([.10,.022,.022])*(mR*np.exp(-np.clip(dep,0,1)/.035))[...,None],c)
    if mop>.02:
        g=min(1,.15+2.2*op);a=dict(tl=min(.085,.27*op+.004),tw=.033,rows=1);c=teeth(c,x,y,up,1,mi,a,np.clip(mR*1.2,0,1),np.random.default_rng(5),mw*1.25);c=teeth(c,x,y,lo,-1,mi,dict(a,tl=min(.100,.30*op+.004),tw=.030),np.clip(mR*1.35,0,1),np.random.default_rng(6),mw*1.25)
    A=np.ones_like(x)
    for (u,v,up_,lo_,d,q,ins) in LS:
        e1=np.exp(-((v-up_)/.055)**2)*(np.abs(u)<1)*(~ins);c*=1-.80*e1[...,None]
        if o>.01:e2=np.exp(-((v-lo_-.06)/.045)**2)*(np.abs(u)<.95)*(~ins);c=c*(1-.5*e2[...,None])+e2[...,None]*np.array([.34,.13,.11])*(R*fall)[...,None]*1.1
        t=np.clip((v-up_)/.30,0,1);t2=np.clip((lo_-v)/.16,0,1);sd=.62*(1-t)**1.6+.45*(1-t2)**2+.62*q**4;A=np.where(ins,np.clip(sd,0,.94),A);c=np.where(ins[...,None],.004,c)
    A=gf(A,.5*k)*gf(mask.astype(float),1.1*k);u8=lambda v:(np.clip(v,0,1)*255).astype('uint8');im=Image.fromarray(np.dstack([u8(tone(c,2.0)),u8(A)]),'RGBA');return lashes(im,E,o,S,W,H,win),dict(S=S,T=TOP,W=W,H=H)
def lashes(im,E,o,S,W,H,win=None):
    Q=3;L=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(L);rng=np.random.default_rng(3)
    for e in E:
        cx,cy,r,a=e[:4];c,s=np.cos(a),np.sin(a);N=17
        for j in range(N):
            u=-.88+1.76*(j+.4*rng.random())/N;q=abs(u)/.98;K=max(0,1-q**2.2);v=-e[4]*o*K**.72+.18*(1-min(o,1))*K**.8;l=.24*(.6+.6*rng.random());dr=1 if o<.15 else -1;p=[]
            for t in np.linspace(0,1,7):uu=u+u*.5*l*t;vv=v+dr*l*(t-.25*t*t);X=cx+(uu*c-vv*s)*r;Y=cy+(uu*s+vv*c)*r;p.append(((X-win[0])*S,(Y-win[1])*S) if win else (X*S+W/2,(Y+TOP)*S))
            wd=r*S*.020
            for t in range(6):d.line([(p[t][0]*Q,p[t][1]*Q),(p[t+1][0]*Q,p[t+1][1]*Q)],fill=(8,7,9,230),width=max(1,int(wd*Q*(1-t/6.5))))
    return Image.alpha_composite(im,L.resize((W,H),Image.LANCZOS))
def balls(n,D,pre='',out='sp'):
    u8=lambda a:(np.clip(a,0,1)*255).astype('uint8');S=n/2.1
    for i,e in enumerate(D['eyes']):
        r=e[2]*1.06;Rp=int(r*S)+2;Q=2;y,x=np.mgrid[-Rp*Q:Rp*Q+1,-Rp*Q:Rp*Q+1].astype(float)/(S*Q);rng=np.random.default_rng(i);d=np.hypot(x,y)/r;an=np.arctan2(y,x)
        for s,key in(('l',(-.35,.60,.75)),('r',(.38,.58,.76))):
            c=ball(np.zeros(x.shape+(3,)),x,y,0,0,r,dict(ir=1e-4,pr=1e-5,ep=1.25),np.array(key)/np.linalg.norm(key),np.full_like(x,.9),np.ones_like(x),1,rng);ve=np.zeros_like(x)
            for q in range(15):a0=q*.42+rng.random()*.3;ve=np.maximum(ve,np.exp(-((((an-a0-.10*np.sin(d*14+q*2)+PI)%(2*PI))-PI)*d/.016)**2)*sm(.55+.2*rng.random(),1,d))
            c*=(np.array([.90,.84,.74])*(1-.5*np.clip(d,0,1)**3)[...,None])*(1-ve[...,None]*np.array([.15,.62,.62]));Image.fromarray(np.dstack([u8(tone(c)),u8(1-sm(.97,1,d))]),'RGBA').resize((2*Rp+1,)*2,Image.LANCZOS).save(f'{out}/{pre}b{i}{s}.png')
        ir=e[7];q=d/ir;fib=.80+.16*np.sin(an*41+2*np.sin(an*7))*np.sin(an*17+i)+.12*np.sin(an*5+d*9);c=np.array(e[6])*(fib*(.45+.95*np.clip(q,0,1)**1.3)*(1-.97*sm(.66,.95,q))*(1.0+.40*y/r/ir))[...,None]*2.0;c*=sm(e[8]/ir*.88,e[8]/ir*1.10,q)[...,None]
        Image.fromarray(np.dstack([u8(tone(c,2.1)),u8(1-sm(.93,1.04,q))]),'RGBA').resize((2*Rp+1,)*2,Image.LANCZOS).save(f'{out}/{pre}i{i}.png')
def design(a):
    k,o,mo=a;D=V[k];n=900;os.makedirs('dz/'+k,exist_ok=True);balls(n,D,out='dz/'+k);im,m=make(n,o,'l',mo,D);bg=Image.new('RGBA',im.size,(7,10,18,255))
    for i,e in enumerate(D['eyes']):
        X,Y=e[0]*m['S']+m['W']/2,(e[1]+TOP)*m['S'];b=Image.open(f'dz/{k}/b{i}l.png');ir=Image.open(f'dz/{k}/i{i}.png');bg.alpha_composite(b,(int(X-b.width/2),int(Y-b.height/2)));bg.alpha_composite(ir,(int(X-ir.width/2),int(Y-ir.height/2-e[2]*m['S']*.05)));d=ImageDraw.Draw(bg);q=e[2]*m['S']*.075;d.ellipse([X-e[2]*m['S']*.2-q,Y+e[2]*m['S']*.2-q,X-e[2]*m['S']*.2+q,Y+e[2]*m['S']*.2+q],fill=(255,250,232,255))
    bg.alpha_composite(im);bg=bg.convert('RGB');bg.save(f'dz/{k}_{mo}.png');return k
BIG=[.74,.58]
def j_lid(a):
    s,j,n,D=a;im,m=make(n,LV[j],s,0,D);im.save(f'sp/{s}{j}.png');return m
def j_mo(a):
    s,j,n,D=a;im,_=make(n,0,s,MO[j],D);im.save(f'sp/m{s}{j}.png')
def j_big(a):
    i,j,n,D=a;e=D['eyes'][i];h=BIG[i]/2;im,_=make(n,LV[j],'l',0,D,(e[0]-h,e[1]-h*1.5,e[0]+h,e[1]+h*1.5));im.save(f'sp/x{i}_{j}.png')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    if sys.argv[1]=='design':
        T=[(k,1,m) for k in (sys.argv[2] if len(sys.argv)>2 else 'ABC') for m in(V[k]['rest'],.62)]
        with PE(4) as p:print(list(p.map(design,T)))
    else:
        n=int(sys.argv[1]);D=V[sys.argv[2]];os.makedirs('sp',exist_ok=True);balls(n,D);N=2400;balls(N,D,'x')
        with PE(4) as p:
            m=list(p.map(j_lid,[(s,j,n,D) for s in 'lr' for j in range(len(LV))]));list(p.map(j_mo,[(s,j,n,D) for s in 'lr' for j in range(len(MO))]));list(p.map(j_big,[(i,j,N,D) for i in(0,1) for j in range(len(LV))]))
        json.dump(dict(big=BIG,bigS=N/2.1,mo=MO,lv=LV,m=m[0],eyes=[[float(v) for v in e[:4]] for e in D['eyes']],my=D['my'],mw=D['mw']),open('sp/meta.json','w'));print('BAKED')
