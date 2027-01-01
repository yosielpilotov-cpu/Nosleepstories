# A human face sculpted as a height map and lit for real (shadows, skin light), then eyes, teeth and hair.
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
rng=np.random.default_rng(4)
def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def build(n=900,o={}):
    g=lambda k,d:o.get(k,d)
    W,H=n,int(n*1.3);y,x=np.mgrid[0:H,0:W].astype(np.float32);S=n/2.1;x=(x-W/2)/S;y=(y-H*.49)/S
    ax=np.abs(x);G=lambda cx,cy,sx,sy,a:a*np.exp(-((ax-cx)**2/(2*sx*sx)+(y-cy)**2/(2*sy*sy)))
    # outline: half width at every height
    Y=[-1.2,-1.12,-1.0,-.8,-.5,-.2,.05,.25,.45,.62,.78,.92,1.02,1.08];Wd=[.02,.28,.47,.62,.70,.69,.665,.63,.565,.485,.37,.25,.13,.02]
    from scipy.interpolate import PchipInterpolator as P
    w=P(Y,Wd)(np.clip(y[:,0],-1.2,1.08))[:,None]*g('wide',1);r=np.clip(ax/np.maximum(w,.02),0,1.4);mask=(r<1)&(y>-1.2)&(y<1.08)
    z=.62*np.sqrt(np.clip(1-r**2.3,0,1))*sm(-1.25,-.75,y)**.5*(1-.35*sm(.55,1.1,y))
    ex,ey=g('ex',.285),-.06;dy=np.where(x>0,g('asym',.03),0) # one eye sits lower
    E=lambda cx,cy,sx,sy,a:a*np.exp(-((ax-cx)**2/(2*sx*sx)+(y-cy-dy)**2/(2*sy*sy)))
    z+=G(.30,-.27,.20,.055,.050)+G(0,-.24,.09,.06,.025)+G(0,-.62,.35,.25,.03)
    z+=E(ex,ey-.01,.150,.088,-.150)+E(.13,ey-.02,.045,.07,-.045)+E(ex,ey,.098,.068,.085)
    t=sm(-.20,.26,y);z+=np.exp(-ax**2/(2*(.040+.030*t)**2))*(.075+.115*t)*sm(-.30,-.12,y)*(1-sm(.27,.37,y))
    z+=G(0,.262,.062,.055,.060)+G(.088,.292,.036,.040,.060)-G(.047,.338,.022,.013,.10)
    z+=G(.44,.10,.13,.075,.070*g('bone',1))-G(.44,.42,.10,.17,.085*g('bone',1))-G(.62,-.36,.10,.16,.05)
    z+=G(0,.54,.22,.12,.055)-G(0,.425,.016,.045,.014)-G(0,.715,.15,.035,.032)+G(0,.865,.12,.085,.06)
    sml=g('smile',0);mw=.235+.20*sml
    # folds from the nose to past the mouth corners, pushed out by the smile
    f=np.clip((y-.27)/.38,0,1);fx=.125+(.13+.16*sml)*f**.8;d=ax-fx;z+=(-.022-.03*sml)*np.exp(-d**2/(2*.016**2))*sm(.24,.34,y)*(1-sm(.56,.72,y))+(.012+.035*sml)*np.exp(-(d-.075)**2/(2*.055**2))*sm(.2,.34,y)*(1-sm(.5,.68,y))
    for k in range(3):z-=.006*g('age',1)*np.exp(-(y-dy-(ey+.115+.035*k)-.25*(ax-ex)**2)**2/(2*.008**2))*np.exp(-(ax-ex)**2/(2*.10**2))
    # mouth: middle line curves up with the smile
    my=.555-.155*sml*np.clip(ax/mw,0,1.15)**2.0;op=g('open',0);half=(1-np.clip(ax/mw,0,1)**2.4)
    up=my-op*.42*half;lo=my+op*.58*half;th=np.clip(1-(ax/(mw*1.02))**2,0,1)**.6
    lu=.036*(1-.35*sml)*th*(1-.20*np.exp(-ax**2/(2*.02**2)));ll=.048*(1-.35*sml)*th
    z+=.030*np.exp(-((y-(up-lu*.45))/(.030))**2)*th+.040*np.exp(-((y-(lo+ll*.5))/(.036))**2)*th
    gap=(y>up)&(y<lo)&(ax<mw);z-=.035*np.exp(-((y-my)/.010)**2)*(ax<mw*1.03)*(op<.01);z-=.03*np.exp(-((ax-mw)**2+(y-(.555-.155*sml))**2)/(2*.022**2))
    lips=((y>up-lu)&(y<=up)|(y<lo+ll)&(y>=lo))&(ax<mw)
    # opening of the eyes
    ew=g('ew',.118);q=(ax-ex)/ew;ou=g('eu',.062);od=g('ed',.046);c=np.clip(1-np.abs(q)**2.1,0,1);tilt=-.010*q
    eu=ey+dy+tilt-ou*c**.75;el=ey+dy+tilt+od*c**.85;eye=(np.abs(q)<1)&(y>eu)&(y<el)
    z=gf(z,1.3*n/900);z-=.10*(1-np.exp(-np.clip(up-y,0,1)*0))*0
    z+=.0016*gf(rng.standard_normal(z.shape),1.1*n/900)*1.6+.004*gf(rng.standard_normal(z.shape),5*n/900)*5
    return dict(x=x,y=y,ax=ax,z=z,mask=mask,r=r,eye=eye,eu=eu,el=el,q=q,ex=ex,ey=ey,dy=dy,ew=ew,gap=gap,lips=lips,up=up,lo=lo,mw=mw,my=my,S=S,n=n,w=w)
def light(b,L,rng_=.9,step=70):
    # shadow along the light direction over the height map
    z=b['z'];S=b['S'];L=np.array(L,float);L/=np.linalg.norm(L);gy,gx=np.gradient(z*S);N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    d=N@L;sh=np.ones_like(z);H,W=z.shape;zz=np.where(b['mask'],z,-1);h=np.hypot(L[0],L[1])
    for i in range(1,step):
        s=rng_*i/step;dx,dy=L[0]/h*s*S,L[1]/h*s*S;q=np.full_like(z,-1);xi,yi=int(round(dx)),int(round(dy))
        a=zz[max(0,yi):H+min(0,yi),max(0,xi):W+min(0,xi)];q[max(0,-yi):H-max(0,yi),max(0,-xi):W-max(0,xi)]=a
        sh=np.minimum(sh,np.clip(1-(q-(z+s*L[2]/h))*(9/(.25+s*2.2)),0,1))
    return d,sh,N
def shade(b,o={}):
    g=lambda k,d:o.get(k,d);n=b['n'];k=n/900;mask=b['mask'];x,y,ax=b['x'],b['y'],b['ax']
    key=g('key',(.45,.80,.55));d,sh,N=light(b,key);sh=gf(sh,2.2*k);d2,_,_=light(b,g('rim',(-.95,-.15,.25)),step=2)
    ao=np.clip(1-(gf(b['z'],22*k)-b['z'])*9,0.15,1.15)*np.clip(1-(gf(b['z'],7*k)-b['z'])*14,.3,1.1)
    lam=np.clip(d,0,1)*sh;R=gf(np.clip((d+.12)/1.12,0,1)*gf(sh,5*k),3*k);col=np.array(g('skin',(.80,.755,.69)))
    mot=1+.10*gf(rng.standard_normal(x.shape),14*k)*14*k*.9+.05*gf(rng.standard_normal(x.shape),3*k)*3*k
    a=np.ones(x.shape+(3,))*col*mot[...,None]
    red=np.exp(-((ax-.02)**2/(.13**2)+(y-.28)**2/(.10**2)))*.5+np.exp(-((ax-b['ex'])**2/(.17**2)+(y-b['ey']-b['dy']-.05)**2/(.12**2)))*1.0
    a*=1-red[...,None]*np.array([.20,.36,.30])*g('tired',1)
    a=np.where(b['lips'][...,None],a*np.array(g('lip',(.70,.47,.46))),a);a=np.stack([gf(a[...,c],1.2*k) for c in range(3)],-1)
    KC=np.array(g('kc',(1.15,.95,.72)))*g('kp',1.55);amb=np.array(g('amb',(.030,.045,.060)))
    I=np.stack([R*.55+lam*.45,R*.25+lam*.75,lam],-1)*KC+amb*ao[...,None]+np.clip(d2,0,1)[...,None]**1.6*np.array(g('rc',(.10,.17,.22)))*g('rp',.9)
    hv=np.array(key)/np.linalg.norm(key)+np.array([0,0,1]);hv/=np.linalg.norm(hv);sp=np.clip(N@hv,0,1)**26*sh*.22+np.clip(N@hv,0,1)**90*sh*.18*g('wet',1)
    c=a*I*np.clip(ao,0,1)[...,None]**.9+sp[...,None]*KC*.8
    # eyes
    for s in(-1,1):
        cx=s*b['ex'];cy=b['ey']+(g('asym',.03) if s>0 else 0);m=b['eye']&(x*s>0);u=(x-cx)/.135;v=(y-cy)/.135;rr=u*u+v*v;nz=np.sqrt(np.clip(1-rr,0.02,1));Le=np.array(key)/np.linalg.norm(key);le=np.clip(u*Le[0]+v*Le[1]+nz*Le[2],0,1)
        lid=sm(0,.030,y-b['eu'])*.75+.25;lid*=sm(-.002,.012,b['el']-y)*.4+.6;sc=np.array(g('sclera',(.93,.90,.84)))
        E=np.ones(x.shape+(3,))*sc;ed=np.clip(np.abs(b['q']),0,1)**4;E*=1-ed[...,None]*np.array([.15,.55,.5])
        lx,ly=g('look',(0,0));ix,iy=cx+lx*.03,cy-.006+ly*.02;rd=np.hypot(x-ix,y-iy);an=np.arctan2(y-iy,x-ix);ir=g('ir',.034);pr=g('pr',.0085)
        fib=.75+.25*np.sin(an*37+3*np.sin(an*5))*np.cos(an*11);ic=np.array(g('iris',(.50,.56,.56)))*fib[...,None]*(.55+.75*(rd/ir))[...,None];ri=1-sm(ir*.90,ir*1.04,rd);ic*=(1-.75*sm(ir*.74,ir,rd))[...,None]
        E=E*(1-ri[...,None])+ic*ri[...,None];E*=(1-(1-sm(pr*.85,pr*1.15,rd)))[...,None]
        if g('black',0):E=np.ones_like(E)*.012
        ew=(.20+.95*le*(.45+.55*np.clip(gf(sh,9*k),0,1)))*lid*g('ep',1.15);e=E*ew[...,None]*np.array([1.05,1,.92])
        hl=np.exp(-((x-cx-.020)**2+(y-cy-.016)**2)/(2*.0042**2))*g('hl',.9);e+=hl[...,None];mm=gf(m.astype(float),.7*k)[...,None];c=c*(1-mm)+e*mm
        # lid edges, wet line, short lashes
        rim=np.exp(-((y-b['eu'])/.0075)**2)*(np.abs(b['q'])<1.02)*(x*s>0);c*=1-.85*rim[...,None];lo=np.exp(-((y-b['el']-.004)/.006)**2)*(np.abs(b['q'])<1)*(x*s>0);c=c*(1-.35*lo[...,None])+lo[...,None]*np.array([.30,.14,.12])*.35*np.clip(R,0,1)[...,None]*1.5
        cr=np.exp(-((y-b['eu']+.026+.012*np.abs(b['q']))/.007)**2)*(np.abs(b['q'])<1.15)*(x*s>0);c*=1-.5*cr[...,None]
    # teeth: small, even, too many
    if b['gap'].any():
        m=b['gap'];up,lo,my=b['up'],b['lo'],b['my'];tw=g('tw',.030);u=x/np.sqrt(np.clip(1-(x/.62)**2,.2,1));ph=(u/tw)%1;mid=up+(lo-up)*g('bite',.56);T=np.ones(x.shape+(3,))*np.array(g('tooth',(.86,.80,.66)));sid=np.minimum(ph,1-ph);T*=(.28+.72*sm(.0,.16,sid))[...,None]
        tip=mid-.006*(1-np.abs(ph*2-1)**2.5)*-1;T*=(.12+.88*sm(.001,.008,np.abs(y-mid)))[...,None];gum=sm(.014,.0,y-up)*g('gum',.6)+sm(.010,.0,lo-y)*.5;T=T*(1-gum[...,None])+np.array([.42,.15,.14])*gum[...,None]
        sha=sm(0,.030,y-up)*.65+.35;edge=np.clip(1-(ax/b['mw'])**2,0,1)**.55;c=np.where(m[...,None],T*(np.clip(R,0,1)*1.1+.08)[...,None]*(sha*edge)[...,None]*KC*.85,c)
    else:c*=1-.8*(np.exp(-((y-b['my'])/.0065)**2)*(ax<b['mw']))[...,None]
    br=np.zeros_like(x)
    return c,mask,dict(R=R,sh=sh,d=d)
def strokes(c,b,o={}):
    import cairo
