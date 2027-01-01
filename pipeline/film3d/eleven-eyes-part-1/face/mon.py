# Monster faces sculpted as a height map and really lit. Each concept is a set of wrong features.
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf
from scipy.interpolate import PchipInterpolator as P
from face import light,sm
def nz(rng,sh,s):
    a=gf(rng.standard_normal(sh).astype(np.float32),s);return a/a.std()
def ball(c,x,y,cx,cy,r,o,L,R,m,veins=1,rng=None):
    # a bare wet eyeball: huge white, tiny iris, pinprick pupil, staring straight out
    u,v=(x-cx)/r,(y-cy)/r;rr=u*u+v*v;n=np.sqrt(np.clip(1-rr,.01,1));le=np.clip(u*L[0]+v*L[1]+n*L[2],0,1);an=np.arctan2(v,u);rd=np.sqrt(rr)
    E=np.ones(x.shape+(3,))*np.array([.88,.84,.74]);E*=1-(np.clip(rd,0,1)**3)[...,None]*np.array([.18,.55,.55])
    if veins:
        w=np.zeros_like(x)
        for k in range(26):
            a0=k*2*np.pi/26+.3*np.sin(k*5.1);d=(an-a0-.16*np.sin(rd*9+k*2)-.05*np.sin(rd*31+k)+np.pi)%(2*np.pi)-np.pi;w=np.maximum(w,np.exp(-(d*rd/(.010+.012*rd))**2)*sm(.42+.2*((k*7)%5)/5,1,rd))
        E*=1-w[...,None]*np.array([.20,.72,.70])
    lx,ly=o.get('look',(0,0));a,b=u-lx,v-ly;q=np.hypot(a,b);ir,pr=o.get('ir',.30),o.get('pr',.055);an=np.arctan2(b,a)
    fib=.6+.4*np.sin(an*43+2*np.sin(an*7))*np.sin(an*17);ic=np.array(o.get('iris',(.55,.60,.50)))*(fib*(.35+.9*q/ir)*(1-.85*sm(ir*.72,ir,q)))[...,None];k=(1-sm(ir*.92,ir*1.05,q))[...,None]
    E=E*(1-k)+ic*k;E*=sm(pr*.85,pr*1.15,q)[...,None]
    I=(.10+1.05*le)*(.35+.65*R);e=E*I[...,None]*np.array([1.05,.98,.86])*o.get('ep',1.1)
    for(hx,hy,s,g)in((.22,.30,.05,1.),(-.30,-.34,.10,.10)):e+=(g*np.exp(-((u-hx)**2+(v-hy)**2)/(2*s*s)))[...,None]
    return c*(1-m[...,None])+e*m[...,None]
def teeth(c,x,y,ed,sgn,ins,o,R,rng,mw,cx=0):
    # a row of long human teeth growing from the edge ed (sgn 1 down, -1 up)
    for row in range(o.get('rows',2)-1,-1,-1):
        tw=o.get('tw',.052)*(1-.12*row);u=(x-cx)/tw+row*.5;i=np.floor(u).astype(int);a=u-i;T=rng.random(400);l=o.get('tl',.10)*(.62+.75*T[i%400])*(1+.25*row)*np.clip(1-(np.abs(x-cx)/mw)**3,.15,1)
        off=.010*T[(i*7+3)%400]-row*.006;b=((y-ed)*sgn-off)/np.maximum(l,1e-3);t=np.abs(2*a-1);ok=ins&(b>-.25)&(b<1-.20*t**3-.10*T[(i*3)%400]*a)&(t<.93);e=np.clip((1-.20*t**3-b)*l/.010,0,1)*np.clip((.93-t)*tw/.006,0,1)
        sh=(np.sqrt(np.clip(1-.85*t*t,0,1))*(.45+.55*sm(-.1,.45,b)))*(.35+.75*R)*(1-.58*row);col=np.array([.70,.60,.40])*(.85+.25*T[(i*5+1)%400])[...,None]*(1-np.array([.10,.28,.42])*(1-sm(-.1,.35,b))[...,None])
        ok=gf(ok*e,.6);gl=np.exp(-((a-.36)/.10)**2-((b-.45)/.28)**2)*.30*R;c=c*(1-ok[...,None])+(col*sh[...,None]+gl[...,None])*ok[...,None]
    return c
def mouthfront(c,x,y,up,lo,ins,mR,mc,mw,OP):
    a=dict(tl=.085*min(1,.35+OP),tw=.050,rows=2);c=teeth(c,x,y,up,1,ins,a,mR,np.random.default_rng(31),mw);c=teeth(c,x,y,lo,-1,ins,a,mR,np.random.default_rng(37),mw)
    for(xa,bn,wd,g1)in((-.235,.02,.0035,.8),(-.13,-.03,.0025,.6),(.17,.03,.003,.8),(.29,-.02,.004,.7)):
        xx=xa+bn*np.sin((y-mc)*5)+.01*np.sin(y*40+xa*30);tt=np.clip((y-up)/np.maximum(lo-up,.01),0,1);ww=wd*(1+2.5*np.abs(2*tt-1)**4);m=np.exp(-((x-xx)/ww)**2)*ins*.55;c=c*(1-m[...,None])+m[...,None]*np.array([.62,.55,.46])*(.25+.9*np.exp(-((x-xx+ww*.3)/(ww*.5))**2))[...,None]*mR[...,None]*g1
    return c
tone=lambda c,e=1.9:np.clip(1-np.exp(-np.maximum(c,0)*e),0,1)**(1/2.0)
def layered(c0,c1,back,x,y,up,lo,ins,mR,mc,mw,mask,k,S,W,H,J,w,ec,er,key,o,OP,TOP):
    e=np.exp(-((y-mc)/.008)**2)*(np.abs(x)<mw*1.04)*max(0,1-OP*12);c0=c0*(1-.85*e[...,None]);c1=c1*(1-.85*e[...,None])
    c0=mouthfront(c0,x,y,up,lo,ins,mR,mc,mw,OP);c1=mouthfront(c1,x,y,up,lo,ins,mR,mc,mw,OP);al=np.clip(1-(c1-c0).mean(-1),0,1)*gf(mask.astype(float),1.1*k);rgb=tone(c0/np.maximum(al,.02)[...,None]);u8=lambda a:(np.clip(a,0,1)*255).astype('uint8')
    F=Image.fromarray(np.dstack([u8(rgb),u8(al)]),'RGBA');B=Image.fromarray(np.dstack([u8(tone(back)),u8(gf(ins.astype(float),.8*k))]),'RGBA');return F,B,dict(x=x,y=y,S=S,W=W,H=H,J=J,k=k,w=w,T=TOP,ec=ec,er=er)
def face(kind,n=560,o={}):
    g=lambda k,d:o.get(k,d);rng=np.random.default_rng(7);OP=g('op',1);J={'eye':.03+.23*OP,'scream':.62,'flip':0}[kind];JC=.29 if kind=='eye' else J;TOP=g('top',1.28);hh=TOP+1.24+JC;W=int(n*1.5);H=int(n*hh/2.1);S=n/2.1;k=n/620
    y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x-W/2)/S;y=y/S-TOP;ax=np.abs(x);jy=lambda v:v+J*sm(.2,1.0,v)
    Y=np.array([-1.2,-1.12,-1.0,-.8,-.5,-.2,.05,.25,.45,.62,.78,.92,1.02,1.08]);Wd=[.02,.34,.49,.61,.665,.65,.645,.575,.50,.455,.42,.38,.30,.1]
    w=P([jy(v) for v in Y],Wd)(np.clip(y[:,0],-1.2,1.08+J))[:,None]*(1-.10*(kind=='scream'));yb,ye=.58+J,1.10+J;el=np.sqrt(np.clip(1-((np.clip(y[:,0],yb,ye)-yb)/(ye-yb))**2,0,1))[:,None];w=np.minimum(w,np.where(y[:,:1]>yb,.475*el**.9,9));w=gf(w[:,0],3.5*k)[:,None]*(y[:,:1]<1.10+J);r=np.clip(ax/np.maximum(w,.01),0,1.4);mask=(r<1)&(y>-1.2)&(y<1.10+J)
    z=.60*np.sqrt(np.clip(1-r**2.4,0,1))*sm(-1.3,-.7,y)**.5*(1-.32*sm(.6+J,1.12+J,y))-.010*np.exp(-((y-.80-J+.5*ax**2)/.07)**2)*np.exp(-(ax/.14)**2)-.03*np.exp(-((ax-.40-.05*np.sin(y*9))/.020)**2)*sm(.35,.5,y)*(1-sm(.75+J,.95+J,y))
    dy=np.where(x>0,.035,0);G=lambda cx,cy,sx,sy,a:a*np.exp(-((ax-cx)**2/(2*sx*sx)+(y-cy-dy*(cy<.05)*(cx>.1))**2/(2*sy*sy)))
    ex,ey=.285,-.07;z+=G(.30,-.29,.20,.06,.055)+G(0,-.26,.09,.06,.02)+G(0,-.66,.35,.25,.03)
    t=sm(-.20,.24,y);z+=np.exp(-ax**2/(2*(.048+.024*t)**2))*(.06+.10*t)*sm(-.32,-.12,y)*(1-sm(.24,.35,y))+G(0,.24,.058,.05,.05)+G(.082,.270,.034,.038,.05)-G(.046,.306,.026,.020,.16)-G(0,.33,.06,.02,.03)
    z+=G(.44,.09,.13,.065,.13)-G(.47,.40+J*.4,.085,.20+J*.3,.15)-G(.61,-.38,.10,.18,.06)+G(0,.93+J,.13,.07,.05)
    # mouth
    mc,mw,mu,ml={'eye':(.52+.08*OP,.30+.12*OP,.245*OP+.0005,.33*OP+.0005),'scream':(.90,.265,.50,.52),'flip':(.56,.37,.05,.13)}[kind];q=np.clip(ax/mw,0,1)
    if kind=='flip':ms=.56-.17*q**2;up=ms-.045*(1-q**2.4);lo=ms+.125*(1-q**2.2)
    elif kind=='eye':ms=mc-.05*q**2;up=ms-mu*(1-q**2.3)**.62;lo=ms+ml*(1-q**2.3)**.62
    else:ms=mc+0*q;up=ms-mu*(1-q**2.2)**.55;lo=ms+ml*(1-q**2.2)**.55
    ins=(y>up)&(y<lo)&(ax<mw);de=np.maximum(np.maximum(up-y,y-lo),0);de=np.where(ax<mw,de,np.hypot(ax-mw,y-(mc-(.17 if kind=='flip' else .05 if kind=='eye' else 0))));an=np.arctan2(y-mc,x)
    # skin pulled tight towards the mouth
    nr=46;rad=np.abs(np.sin(an*nr/2+1.1*np.sin(an*5)+2*nz(rng,x.shape,30*k)*.25))**.7;z-=.013*(1-rad)*np.exp(-de/.085)*(~ins)*g('pull',1);z+=.030*np.exp(-((de-.018)/.016)**2)*(~ins)
    f=np.clip((y-.25)/.42,0,1);d=ax-(.12+.30*f**.8);z-=.030*np.exp(-d**2/(2*.022**2))*sm(.22,.32,y)*(1-sm(.5+J*.3,.75+J*.3,y))
    eyes=[]
    if kind=='eye': # sockets healed over: deep hollows, the skin sucked in
        z-=G(ex,ey,.165,.150,.46);ha=np.hypot((ax-ex)/.15,(y-ey-dy)/.125);ang=np.arctan2(y-ey-dy,ax-ex);z-=.012*(1-np.abs(np.sin(ang*9+np.sin(ang*3)))**.6)*np.exp(-((ha-1.15)/.5)**2);z-=.02*np.exp(-((y-ey-dy-.015*np.sin(ax*40))/.008)**2)*(np.abs(ax-ex)<.10)
    elif kind=='scream':
        z-=G(ex,ey,.165,.150,.20);eyes=[(s*ex,ey+(.035 if s>0 else 0),.118) for s in(-1,1)]
    else:
        z-=G(ex,ey,.150,.100,.15);z+=G(ex,ey,.10,.07,.07);eyes=[(s*ex,ey+(.035 if s>0 else 0),.135) for s in(-1,1)]
    z=gf(z,1.4*k)+.00055*nz(rng,x.shape,1.2*k)+.0011*nz(rng,x.shape,7*k)+.006*nz(rng,x.shape,40*k)
    b=dict(z=np.where(ins,z-.25,z),S=S,mask=mask,n=n);key=np.array(g('key',(.42,.80,.42)),float);key/=np.linalg.norm(key)
    dd,sh,N=light(b,key,step=60);b2=dict(b,z=z);dd,_,N=light(b2,key,step=2);sh=gf(sh,2*k);d2,_,_=light(b2,g('rim',(-.96,-.2,.16)),step=2)
    ao=np.clip(1-(gf(z,24*k)-z)*8,.05,1.1)*np.clip(1-(gf(z,7*k)-z)*16,.2,1.1);R=gf(np.clip((dd+.06)/1.06,0,1)*gf(sh,4*k),2.4*k);lam=np.clip(dd,0,1)*sh;R0=np.clip(gf(np.where(mask,np.clip(dd,0,1),0),30*k)*1.5,0,1)
    fall=g('fall',.10)+(1-g('fall',.10))*sm(-1.15,.75,y)**1.2 # the light is low: the forehead sinks into the dark
    al=np.ones(x.shape+(3,))*np.array(g('skin',(.56,.55,.52)));al*=(1-.93*(1-sm(-1.0,-.84,y-.5*ax**2)))[...,None];al*=(1+.06*nz(rng,x.shape,16*k)+.05*nz(rng,x.shape,2.5*k))[...,None]
    rid=np.exp(-np.abs(nz(rng,x.shape,20*k))/.035)*sm(.3,1.3,nz(rng,x.shape,45*k)+.4);al*=1-gf(rid,.9*k)[...,None]*np.array([.42,.28,.16])
    sock=np.exp(-(((ax-ex)/.19)**2+((y-ey-dy)/.15)**2)**1.3);al*=1-sock[...,None]*np.array([.45,.62,.55]);al*=1-(np.exp(-de/.05)*(~ins))[...,None]*np.array([.22,.55,.52])
    KC=np.array(g('kc',(1.20,.98,.72)))*g('kp',.86);I=np.stack([R*.6+lam*.4,R*.3+lam*.7,lam],-1)*KC*fall[...,None]+np.array([.012,.020,.028])*ao[...,None]+np.clip(d2,0,1)[...,None]**4*np.array([.09,.17,.20])*g('rp',.5)
    hv=key+np.array([0,0,1]);hv/=np.linalg.norm(hv);sp=(np.clip(N@hv,0,1)**30*.20+np.clip(N@hv,0,1)**110*.25)*sh*fall;c=al*I*ao[...,None]+sp[...,None]*KC*.7
    c*=(1-.45*np.exp(-((ax/np.maximum(w,.01)-1)/.16)**2))[...,None]
    # inside of the mouth
    mR=np.clip(.25+.75*gf(lam,10*k)*1.3,0,1)*fall;dep=np.minimum(y-up,lo-y);fl=np.array([.34,.07,.06])*(np.exp(-dep/.05)*.9+.03)[...,None]*(.6+.5*np.abs(np.sin(an*23))[...,None]);c=np.where(ins[...,None],fl*mR[...,None]*1.1,c)
    if kind=='eye':
        er=.235;ec=mc+.045*OP
        shd=np.clip(dep/.10,0,1)*(.45+.55*gf(sh,8*k).clip(0,1))
        if g('layers',0):
            back=c*ins[...,None];c0=np.where(ins[...,None],0,c);c1=np.where(ins[...,None],(.30+.70*np.clip(shd*1.6,0,1))[...,None],c);return layered(c0,c1,back,x,y,up,lo,ins,mR,mc,mw,mask,k,S,W,H,J,w,ec,er,key,o,OP,TOP)
        m=(np.hypot(x,y-ec)<er)&ins;halo=np.exp(-((np.hypot(x,y-ec)-er)/.012)**2)*ins;c*=1-.9*halo[...,None];c=ball(c,x,y,0,ec,er,o,key,np.clip(.35+.65*gf(sh,8*k),0,1),gf(m.astype(float),.8*k),1,rng)
        shd=np.clip(dep/.10,0,1);c=np.where((m&ins)[...,None],c*(.25+.75*shd)[...,None],c)
    c=teeth(c,x,y,up,1,ins,dict(tl={'eye':.085,'scream':.13,'flip':.095}[kind],tw={'eye':.050,'scream':.044,'flip':.040}[kind],rows=2 if kind!='flip' else 1),mR,rng,mw);c=teeth(c,x,y,lo,-1,ins,dict(tl={'eye':.085,'scream':.13,'flip':.085}[kind],tw={'eye':.050,'scream':.044,'flip':.040}[kind],rows=2 if kind!='flip' else 1),mR,rng,mw)
    if kind=='eye':
        for(xa,bn,wd,g1)in((-.235,.02,.0035,.8),(-.13,-.03,.0025,.6),(.17,.03,.003,.8),(.29,-.02,.004,.7)):
            xx=xa+bn*np.sin((y-mc)*5)+.01*np.sin(y*40+xa*30);tt=np.clip((y-up)/np.maximum(lo-up,.01),0,1);ww=wd*(1+2.5*np.abs(2*tt-1)**4);m=np.exp(-((x-xx)/ww)**2)*ins*.55;c=c*(1-m[...,None])+m[...,None]*np.array([.62,.55,.46])*(.25+.9*np.exp(-((x-xx+ww*.3)/(ww*.5))**2))[...,None]*mR[...,None]*g1
    if kind=='scream': # strings of skin that never let go
        for(a0,x1,x2,wd)in((.50,-.20,.235,.010),(.66,-.25,.22,.007),(1.16,-.24,.25,.012),(1.30,-.21,.13,.006)):
            yy=a0+.05*np.sin((x-x1)/(x2-x1)*np.pi)+.06*(x-x1);ww=wd*(1+2.2*((x-(x1+x2)/2)/((x2-x1)/2))**4);m=np.exp(-((y-yy)/ww)**4)*ins;c=c*(1-m[...,None])+m[...,None]*np.array([.30,.15,.12])*(.35+.9*np.clip((y-yy)/ww+.3,0,1))[...,None]*mR[...,None]
    for(cx,cy,er)in eyes:
        oo=dict(o,ir=g('ir',.26),pr=g('pr',.05));u=(x-cx)/er
        if kind=='scream':m=np.hypot(x-cx,(y-cy)*1.0)<er*(.93+.03*np.sin(np.arctan2(y-cy,x-cx)*7+cx*9))
        else:m=(np.abs(u)<1)&(y>cy-.078*(1-np.abs(u)**2.2)**.7)&(y<cy+.056*(1-np.abs(u)**2.2)**.8)
        mm=gf(m.astype(float),.8*k);h2=np.clip(gf(m.astype(float),5*k)-mm,0,1);c*=1-.9*h2[...,None];v=np.clip(gf(m.astype(float),9*k)*1.9-.75,0,1);c=ball(c,x,y,cx,cy,er,oo,key,np.clip(.5+.5*gf(sh,8*k),0,1),mm,1,rng);c=np.where(m[...,None],c*(.25+.75*v)[...,None],c)
    c*=np.where(mask,1,0)[...,None];m=gf(mask.astype(float),1.1*k)[...,None];c=c*m
    return c,m[...,0],dict(x=x,y=y,S=S,W=W,H=H,J=J,k=k,w=w,T=TOP)
def hair(img,i,seed=3,n=1700,inv=0):
    # wet strands glued to the skull, some of them across the face
    S,W,H,k=i['S'],i['W'],i['H'],i['k'];rng=np.random.default_rng(seed);Q=2;wy=i['w'][:,0]
    hw=lambda y:float(np.interp(y,i['y'][:,0],wy));out=[]
    for dark in(0,1):
        L=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(L)
        for j in range(n if not dark else 46):
            s=1 if rng.random()<.5 else -1;a=rng.random()**(.55 if not dark else 1.0);x0=s*.05*rng.random();y0=-1.235+.05*rng.random();ln=1.2+1.6*rng.random()*(.5+.5*a);wv=rng.random()*6;p=[];am=.012+.03*rng.random();f=(.74+.42*a) if not dark else (.16+.60*a)
            for t in np.linspace(0,1,34):
                yy=y0+ln*t-.05*np.sin(min(1,t*5)*np.pi)*a;h=max(hw(max(-1.0,min(yy,.35))),.44);xx=x0+s*h*f*min(1,(t*ln/.34))**.62+am*np.sin(t*9+wv)*t*1.6+s*.10*max(0,yy-.4)*(a-.6)*1.5;
                if inv:
                    if t==0:a2=rng.random()**.8;y0=-1.0+.62*a2**2.2-.22*rng.random()**2+(.10*rng.random() if dark else 0);q0=s*hw(max(-1.1,y0))*a2*1.03;ln=.5+1.0*rng.random()
                    yy=y0-ln*.95*t;xx=q0*(1-.30*min(1,t*1.5))+am*np.sin(t*8+wv)*t*2.2
                p.append(((xx*S+W/2)*Q,(yy+i['T'])*S*Q))
            v=int(3+13*rng.random()**2);wd=(1.0+2.4*rng.random())*k*Q
            for q in range(0,33,3):d.line(p[q:q+4],fill=(v+1,v+1,v+3,240),width=max(1,int(wd*(1-.75*q/33))),joint='curve')
            if rng.random()>.80:
                q=rng.integers(3,20);d.line(p[q:q+7],fill=(88,92,92,70),width=max(1,int(.8*k*Q)))
        L=L.resize((W,H),Image.LANCZOS);sh=L.split()[3].filter(ImageFilter.GaussianBlur(7*k)).point(lambda v:int(v*.75));o=Image.new('RGBA',(W,H),(0,0,0,255));o.putalpha(sh);t2=Image.new('RGBA',(W,H));t2.paste(o,(int(-5*k),int((7 if inv else -7)*k)));img=img if img.mode=='RGBA' else img.convert('RGBA');base=img.split()[3].point(lambda v:255 if v>0 else 0) if dark else None;img=Image.alpha_composite(img,t2 if dark else Image.new('RGBA',(W,H)));img=Image.alpha_composite(img,L)
    return img
def pic(kind,n=560,o={},hr=True):
    global O;O=o
    c,m,i=face(kind,n,o);a=np.clip(1-np.exp(-c*o.get('ex',1.9)),0,1)**(1/2.0);im=Image.fromarray((a*255).astype('uint8'))
    if kind=='flip': # eyes and mouth keep their own way up while the head hangs upside down
        S,W,H,k=i['S'],i['W'],i['H'],i['k']
        for(cx,cy,rx,ry)in((-.285,-.065,.20,.135),(.285,-.03,.20,.135),(0,.55,.44,.19)):
            bx=[int(cx*S+W/2-rx*S),int((cy+i['T'])*S-ry*S),int(cx*S+W/2+rx*S),int((cy+i['T'])*S+ry*S)];q=im.crop(bx).transpose(Image.FLIP_TOP_BOTTOM);h=np.hypot(*np.meshgrid(np.linspace(-1,1,q.size[0]),np.linspace(-1,1,q.size[1])));im.paste(q,bx[:2],Image.fromarray((np.clip((1-h)/.22,0,1)*255).astype('uint8')))
    if hr:im=hair(im,i)
    return im,i
LV=[0,.04,.10,.18,.28,.40,.54,.68,.84,1]
def spr(a):
    v,j,n=a;o=dict(op=LV[j],layers=1,**({} if v=='u' else dict(key=(.66,-.50,.46),fall=.85,top=2.2)));F,B,i=face('eye',n,o);F=hair(F,i,inv=v=='i');F.save(f'af/sp/{v}{j}.png');B.save(f'af/sp/{v}{j}b.png');return v,j,dict(S=i['S'],T=i['T'],W=i['W'],ec=float(i['ec']),er=i['er'],J=i['J'])
def balls(n):
    R=int(.235*n/2.1*1.06);y,x=np.mgrid[-R:R+1,-R:R+1].astype(float)/(n/2.1);rng=np.random.default_rng(1);u8=lambda a:(np.clip(a,0,1)*255).astype('uint8')
    for v,key in(('u',(.42,.80,.42)),('i',(.66,-.50,.46))):
        L=np.array(key)/np.linalg.norm(key);m=1-sm(.229,.235,np.hypot(x,y));c=ball(np.zeros(x.shape+(3,)),x,y,0,0,.235,dict(ir=1e-4,pr=1e-5),L,np.full_like(x,.75),np.ones_like(x),1,rng);Image.fromarray(np.dstack([u8(tone(c)),u8(m)]),'RGBA').save(f'af/sp/ball_{v}.png')
    c=ball(np.zeros(x.shape+(3,)),x,y,0,0,.235,dict(ir=.30,pr=.055),np.array([.3,.3,.9]),np.full_like(x,.85),np.ones_like(x),0,rng);q=np.hypot(x,y)/.235;Image.fromarray(np.dstack([u8(tone(c)),u8(1-sm(.28,.315,q))]),'RGBA').save('af/sp/iris.png')
if __name__=='__main__':
    import os,json,sys;from concurrent.futures import ProcessPoolExecutor as PE
    n=int(sys.argv[1]) if len(sys.argv)>1 else 1000;os.makedirs('af/sp',exist_ok=True);balls(n)
    with PE(4) as p:r=list(p.map(spr,[(v,j,n) for v in 'ui' for j in (range(10) if len(sys.argv)<3 else map(int,sys.argv[2].split(',')))]))
    json.dump({'lv':LV,'m':{f'{v}{j}':d for v,j,d in r}},open('af/sp/meta.json','w'))
