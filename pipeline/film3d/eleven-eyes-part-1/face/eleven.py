# The creature: eleven eyes that don't match, a small neat mouth, no nose. Sculpted as a height map, really lit, saved as states.
# python3 face/eleven.py 1000  -> sp/{l|r}{level}.png (lit from low left / low right; level = how open eyes and mouth are), eye balls and irises
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.interpolate import PchipInterpolator as P
from face import light,sm
from mon import nz,ball,teeth,tone
# x,y,radius,tilt, upper opening, lower opening, iris colour, iris size, pupil, kind
EYES=[(-.300,-.105,.185,.05,.84,.66,(.20,.11,.05),.48,.20,'child'),(.290,-.170,.150,-.13,.66,.44,(.22,.26,.09),.42,.12,'lashes'),(.400,.190,.120,.17,.64,.48,(.17,.34,.52),.45,.11,'cry'),
(-.440,.235,.104,-.20,.40,.46,(.33,.36,.38),.42,.08,'old'),(.035,-.475,.118,-.05,.66,.52,(.13,.07,.035),.44,.13,''),(-.400,-.480,.120,.24,.60,.44,(.15,.27,.17),.42,.10,''),
(.400,-.560,.130,-.28,.72,.56,(.32,.20,.07),.42,.09,'red'),(-.130,-.790,.088,.12,.66,.54,(.26,.34,.37),.44,.11,'child'),(.010,.105,.084,1.42,.64,.60,(.15,.085,.045),.46,.13,'red'),
(.255,-.830,.066,-.25,.56,.44,(.33,.35,.37),.42,.08,'old'),(-.165,.345,.072,-.05,.70,.56,(.26,.17,.07),.48,.17,'child')]
HOLE=(.185,.425,.112,-.10,.70,.60) # the place it keeps for you
# every eye came with its own piece of skin
TONE=[(.66,.55,.43),(.58,.45,.36),(.68,.62,.57),(.55,.50,.42),(.40,.27,.19),(.63,.56,.46),(.62,.44,.36),(.68,.60,.48),(.60,.52,.43),(.52,.47,.41),(.47,.33,.24),(.62,.58,.50),(.50,.44,.37)]
MY=.765;LV=[0,.2,.42,.66,1,1.25]
def lids(x,y,e,o):
    cx,cy,r,a=e[:4];c,s=np.cos(a),np.sin(a);u=((x-cx)*c+(y-cy)*s)/r;v=(-(x-cx)*s+(y-cy)*c)/r;q=np.clip(np.abs(u)/.98,0,1);k=np.clip(1-q**2.2,0,1)
    return u,v,-e[4]*o*k**.72+.18*(1-min(o,1))*k**.8,e[5]*(.25+.75*o)*k**.85*min(1,o*3)+.18*k**.8*(1-min(1,o*3)),np.hypot(x-cx,y-cy)/r,q
MO=[0,.03,.07,.12,.18,.25,.33,.42,.52,.63,.75,.9] # the mouth has its own steps, blended in mon.js, so it never jumps
def make(n,o,side,win=None,mop=None):
    rng=np.random.default_rng(11);TOP=1.36;mop=o if mop is None else mop;J=.16*min(mop,1.25);W=int(n*1.0);H=int(n*(TOP+1.34)/2.1);S=n/2.1;k=n/620
    y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x-W/2)/S;y=y/S-TOP
    if win:x0,y0,x1,y1=win;W,H=int((x1-x0)*S),int((y1-y0)*S);yy_,xx_=np.mgrid[0:H,0:W].astype(np.float32);x=xx_/S+x0;y=yy_/S+y0;OFF=(x0,y0)
    jy=lambda v:v+J*sm(.60,1.0,v)
    Y=np.array([-1.28,-1.0,-.8,-.6,-.3,-.05,.14,.30,.46,.62,.78,.92,1.02,1.08]);Wd=[.60,.655,.675,.675,.655,.635,.64,.60,.50,.425,.385,.35,.33,.32]
    w=P([jy(v) for v in Y],Wd)(np.clip(y[:,0],-1.28,1.08+J));w=w*(1+.012*np.sin(y[:,0]*9));yy=y[:,0];a0,b0=-.72,-1.28;w*=np.sqrt(np.clip(1-(np.clip(a0-yy,0,9)/(a0-b0))**2.3,0,1));a1,b1=.80+J,1.08+J;w*=np.sqrt(np.clip(1-(np.clip(yy-a1,0,9)/(b1-a1))**2.2,0,1));w=gf(w,2.2*k)[:,None];xs=x+.035*np.sin(y*2.2+.6);ax=np.abs(xs);r=np.clip(ax/np.maximum(w,.01),0,1.4);mask=(r<1)&(y>-1.28)&(y<1.08+J)
    G=lambda cx,cy,sx,sy,a:a*np.exp(-((x-cx)**2/(2*sx*sx)+(y-cy)**2/(2*sy*sy)))
    z=.66*np.sqrt(np.clip(1-r**2.5,0,1))*sm(-1.36,-.85,y)**.5*(1-.34*sm(.5,1.12+J,y))
    z+=G(0,.97+J,.15,.07,.06)-G(-.36,.56,.10,.19,.19)-G(.37,.60,.10,.19,.19)+G(-.52,.10,.10,.08,.08)+G(.55,.06,.10,.08,.08)-G(-.60,-.35,.09,.20,.09)-G(.60,-.33,.09,.20,.09)
    wx=x+.035*nz(rng,x.shape,26*k);wy=y+.035*nz(rng,x.shape,26*k);D=np.stack([np.hypot(wx-e[0],wy-e[1])-e[2]*.9 for e in EYES+[HOLE]]+[np.hypot((wx)*.8,wy-.86)-.10]);ix=np.argsort(D,0);own=ix[0];ds=np.sort(D,0);seam=(ds[1]-ds[0])/2
    pz=np.array([0,.012,.004,.016,-.004,.008,.014,.002,.012,.006,.0,.010,.004])[own];z+=gf(pz,1.2*k)-.030*np.exp(-(seam/.0075)**2)+.016*np.exp(-((seam-.022)/.014)**2)
    hole=np.zeros_like(mask);sock=np.zeros_like(x);LS=[];dark=np.zeros_like(mask)
    for i,e in enumerate(EYES+[HOLE]):
        oo=o if i<11 else max(0,o);u,v,up,lo,d,q=lids(x,y,e,oo);R=e[2];ins=(v>up)&(v<lo)&(np.abs(u)<.98)&(o>.01);kd=e[9] if i<11 else 'hole'
        z-=R*.46*np.exp(-((d-1.24)/.36)**2);flat=np.clip(1-(d/1.12)**2,0,1);amp={'old':.50,'child':.72,'hole':.18}.get(kd,.62);z+=R*amp*np.sqrt(flat)
        # lid edge, crease above, bag below, pulled skin in the corners
        dd=np.where(ins,0,np.maximum(np.maximum(up-v,v-lo),0));nr=(np.abs(u)<1.08)
        z+=R*.16*np.exp(-((dd-.09)/.07)**2)*nr*(~ins);z-=R*.15*np.exp(-((v-up+.30+.10*q)/.055)**2)*(np.abs(u)<1.1)*sm(1.35,.9,d)
        bags={'old':4,'cry':2,'red':2}.get(kd,1)
        for b in range(bags):z-=R*(.13 if kd=='old' else .085)*np.exp(-((v-lo-.30-.19*b-.10*u*u)/.05)**2)*np.exp(-(u/.85)**4)
        an=np.arctan2(v,np.abs(u)-.95);z-=R*.09*(1-np.abs(np.sin(an*8+i))**.6)*np.exp(-((np.hypot(np.abs(u)-.95,v)-.34)/.22)**2)*(np.abs(u)>.9)
        if o<=.01:z-=R*.22*np.exp(-((v-up)/.045)**2)*(np.abs(u)<1.0)
        sock=np.maximum(sock,np.exp(-((d-1.0)/.42)**2)*{'red':1.25,'cry':1.35,'old':1.0}.get(kd,.75));hole|=ins;LS.append((u,v,up,lo,d,q,ins))
        if i==11:dark|=ins
    # the mouth: small, neat, polite
    op=min(mop,1.25);mw=.185+.055*sm(0,.7,op);q=np.clip(np.abs(x)/mw,0,1);h=np.clip(1-q**2.3,0,1);ms=MY+.10*op-.030*q**2*(1-.6*min(op,1));up=ms-.075*op*h**.8;lo=ms+.150*op*h**.62;mi=(y>up)&(y<lo)&(np.abs(x)<mw)&(mop>.01)
    th=np.clip(1-(np.abs(x)/(mw*1.04))**2,0,1)**.6;lu=.034*th*(1-.3*np.exp(-(x/.022)**2));ll=.046*th;z+=.030*np.exp(-((y-(up-lu*.5))/.024)**2)*th+.040*np.exp(-((y-(lo+ll*.55))/.030)**2)*th
    z-=.045*max(0,1-mop/.10)*np.exp(-((y-ms)/.009)**2)*(np.abs(x)<mw*1.05)
    lips=((y>up-lu)&(y<=up)|(y>=lo)&(y<lo+ll))&(np.abs(x)<mw);dm=edt(~(lips|mi))/S;am=np.arctan2(y-ms,x);z-=.009*(1-np.abs(np.sin(am*15+.8*np.sin(am*5)))**.7)*np.exp(-dm/.075)*(~lips)*(~mi)
    z=gf(z,1.2*k)+.0005*nz(rng,x.shape,1.1*k)+.0012*nz(rng,x.shape,6*k)+.007*nz(rng,x.shape,40*k)
    allin=hole|mi;b=dict(z=np.where(allin,z-.12,z),S=S,mask=mask,n=n);key=np.array((-.52,.74,.34) if side=='l' else (.58,.70,.32));key/=np.linalg.norm(key)
    _,sh,_=light(b,key,step=60);dd,_,N=light(dict(b,z=z),key,step=2);sh=gf(sh,2*k);dr,_,_=light(dict(b,z=z),(.95*(1 if side=='l' else -1),-.25,.16),step=2)
    ao=np.clip(1-(gf(z,24*k)-z)*8,.05,1.1)*np.clip(1-(gf(z,6*k)-z)*17,.2,1.1);R=gf(np.clip((dd+.10)/1.10,0,1)*gf(sh,4*k),2.4*k);lam=np.clip(dd,0,1)*sh;fall=(.10+.90*sm(-1.20,.30,y)**1.2)*(1-.22*sm(.62,1.0,y))
    al=np.array(TONE)[own];al=np.stack([gf(al[...,c],1.6*k) for c in range(3)],-1)*.93;al*=(1-.62*np.exp(-(seam/.016)**2))[...,None];fr=np.clip(nz(rng,x.shape,2.4*k)-1.5,0,1.2)*((own==0)|(own==7));al*=1-gf(fr,.6*k)[...,None]*np.array([.30,.48,.62]);al*=(1+.07*nz(rng,x.shape,16*k)+.05*nz(rng,x.shape,2.5*k))[...,None]
    rid=np.exp(-np.abs(nz(rng,x.shape,18*k))/.035)*sm(.1,1.2,nz(rng,x.shape,45*k)+.5);al*=1-gf(rid,.9*k)[...,None]*np.array([.44,.30,.14])
    al*=1-np.clip(sock,0,1.3)[...,None]*np.array([.44,.58,.54]);al=np.where(lips[...,None],al*np.array([.86,.50,.50]),al);al=np.stack([gf(al[...,c],.9*k) for c in range(3)],-1)
    KC=np.array((1.20,1.0,.72))*.98;I=np.stack([R*.6+lam*.4,R*.32+lam*.68,lam],-1)*KC*fall[...,None]+np.array([.020,.034,.032])*ao[...,None]+np.clip(dr,0,1)[...,None]**4*np.array([.08,.20,.17])*.6
    hv=key+np.array([0,0,1]);hv/=np.linalg.norm(hv);sp=(np.clip(N@hv,0,1)**26*.16+np.clip(N@hv,0,1)**100*.24)*sh*fall;c=al*I*ao[...,None]+sp[...,None]*KC*.7
    c*=(1-.5*np.exp(-((r-1)/.15)**2))[...,None]
    # tears under the one that cries
    u,v,_,lo2,d,_q,ins=LS[2];e=EYES[2]
    for tx,wd,ln in((.02,.012,.62),(-.055,.008,.36)):
        px=e[0]+tx+.018*np.sin(y*15+tx*40)-.10*np.clip(y-e[1],0,1);m=np.exp(-((x-px)/wd)**4)*sm(e[1]+.05,e[1]+.09,y)*(1-sm(e[1]+ln*.9,e[1]+ln,y))*(~ins);c=c*(1-.38*m[...,None])+(m*np.exp(-((x-px+wd*.35)/(wd*.22))**2)*.15*fall*(.4+.6*np.abs(np.sin(y*40))))[...,None]*np.array([.95,1,1])
    # make-up that has run
    u,v,up1,lo1,d,_q,ins=LS[1];m=np.exp(-((v-up1)/.16)**2)*(np.abs(u)<1.05)*(v<up1+.02)+.8*np.exp(-((v-lo1)/.13)**2)*(np.abs(u)<1)*(v>lo1)
    for a,l in((-.45,1.5),(-.1,2.3),(.35,1.8),(.6,1.2)):m=np.maximum(m,.75*np.exp(-((u-a-.06*np.sin(v*6+a*9))/.055)**2)*(v>lo1)*(1-sm(l*.5,l,v)))
    c*=1-np.clip(m,0,1)[...,None]*.86
    # inside the mouth
    dep=np.minimum(y-up,lo-y);mR=np.clip(.35+.75*gf(lam,10*k),0,1)*fall;c=np.where(mi[...,None],np.array([.10,.025,.022])*(mR*np.exp(-np.clip(dep,0,1)/.03))[...,None],c)
    if mop>.05:
        a=dict(tl=.034*min(1,.25+1.6*op),tw=.026,rows=1);c=teeth(c,x,y,up,1,mi,a,np.clip(mR*1.25,0,1),np.random.default_rng(5),mw*1.5);c=teeth(c,x,y,lo,-1,mi,dict(a,tl=.026*min(1,.15+1.5*op)),np.clip(mR,0,1),np.random.default_rng(6),mw*1.5)
    # lid edges: dark line above, wet line below
    A=np.ones_like(x)
    for i,(u,v,up_,lo_,d,q,ins) in enumerate(LS):
        kd=EYES[i][9] if i<11 else 'hole';e1=np.exp(-((v-up_)/.055)**2)*(np.abs(u)<1)*(~ins);c*=1-.80*e1[...,None]
        if o>.01:e2=np.exp(-((v-lo_-.06)/.045)**2)*(np.abs(u)<.95)*(~ins);c=c*(1-.5*e2[...,None])+e2[...,None]*np.array([.46,.22,.18])*(R*fall)[...,None]*1.1
        if i<11:
            t=np.clip((v-up_)/.42,0,1);t2=np.clip((lo_-v)/.16,0,1);sd=.86*(1-t)**1.5+.35*(1-t2)**2+.5*q**6;A=np.where(ins,np.clip(sd,0,.94),A);c=np.where(ins[...,None],.004,c)
        else:
            dp=np.minimum(v-up_,lo_-v);c=np.where(ins[...,None],np.array([.30,.05,.045])*(np.exp(-np.clip(dp,0,9)/.10)*R*fall)[...,None]+.002,c)
    A=gf(A,.5*k)*gf(mask.astype(float),1.1*k);u8=lambda v:(np.clip(v,0,1)*255).astype('uint8');im=Image.fromarray(np.dstack([u8(tone(c,2.0)),u8(A)]),'RGBA');im=lashes(im,LS,o,S,W,H,TOP,k,stitches(seam,x,y,own,mask,w,J),win)
    return im,dict(S=S,T=TOP,W=W,H=H)
def stitches(seam,x,y,own,mask,w,J):
    # a big thread stitch every so often along the seams, across them. Skipped near the mouth so that it doesn't jump when it talks
    sg=gf(seam,2);gy,gx=np.gradient(sg);C=np.argwhere((seam<.004)&mask&(np.abs(x)<w*.86)&(y<.60)&(y>-1.1));rng=np.random.default_rng(8);rng.shuffle(C);P_=[];o=[]
    for a,b in C:
        px,py=float(x[a,b]),float(y[a,b])
        if any(np.hypot(px-e[0],py-e[1])<e[2]*1.18 for e in EYES+[HOLE]) or any((px-q[0])**2+(py-q[1])**2<.062**2 for q in P_):continue
        x0,x1=max(0,b-5),b+6;y0,y1=max(0,a-5),a+6;v=np.array([[np.mean(gx[y0:y1,x0:x1]**2),np.mean((gx*gy)[y0:y1,x0:x1])],[0,np.mean(gy[y0:y1,x0:x1]**2)]]);v[1,0]=v[0,1];n=np.linalg.eigh(v)[1][:,1];a_=rng.normal(0,.22);n=(n[0]*np.cos(a_)-n[1]*np.sin(a_),n[0]*np.sin(a_)+n[1]*np.cos(a_));P_.append((px,py));o.append((px,py,n[0],n[1],.026+.008*rng.random()))
    return o
def lashes(im,LS,o,S,W,H,TOP,k,ST,win=None):
    from PIL import ImageDraw
    Q=3;L=Image.new('RGBA',(W*Q,H*Q),(0,0,0,0));d=ImageDraw.Draw(L);rng=np.random.default_rng(3)
    for (px,py,nx,ny,l) in ST:
        X,Y=(px*S+W/2)*Q,(py+TOP)*S*Q;X,Y=((px-win[0])*S*Q,(py-win[1])*S*Q) if win else (X,Y);a=(X-nx*l*S*Q,Y-ny*l*S*Q);b=(X+nx*l*S*Q,Y+ny*l*S*Q);wd=int(.0085*S*Q)
        for q in(a,b):d.ellipse([q[0]-wd*.95,q[1]-wd*.95,q[0]+wd*.95,q[1]+wd*.95],fill=(40,14,12,215))
        d.line([a[0]+2*Q,a[1]+2*Q,b[0]+2*Q,b[1]+2*Q],fill=(0,0,0,110),width=wd);d.line([a,b],fill=(17,13,12,255),width=wd);d.line([(a[0],a[1]-wd*.28),(b[0],b[1]-wd*.28)],fill=(88,76,62,150),width=max(1,wd//4))
    for i,e in enumerate(EYES):
        cx,cy,r,a=e[:4];c,s=np.cos(a),np.sin(a);big=e[9]=='lashes';N=26 if big else 15;ln=.52 if big else .26
        if e[9]=='old':N,ln=7,.20
        for lowr in(0,1):
            for j in range(N if not lowr else N//2):
                u=-.88+1.76*(j+.3*rng.random())/(N if not lowr else N//2);q=abs(u)/.98;K=max(0,1-q**2.2);up=-e[4]*o*K**.72+.18*(1-min(o,1))*K**.8;lo=(e[5]*(.25+.75*o)*K**.85*min(1,o*3)+.18*K**.8*(1-min(1,o*3)));v=lo+.03 if lowr else up;l=ln*(.7+.5*rng.random())*(.5 if lowr else 1);dr=1 if lowr or o<.15 else -1;p=[]
                for t in np.linspace(0,1,7):uu=u+u*.55*l*t;vv=v+dr*l*(t-.25*t*t);X_,Y_=cx+(uu*c-vv*s)*r,cy+(uu*s+vv*c)*r;p.append(((X_-win[0])*S,(Y_-win[1])*S) if win else (X_*S+W/2,(Y_+TOP)*S))
                wd=r*S*(.040 if big else .022)
                for t in range(6):d.line([(p[t][0]*Q,p[t][1]*Q),(p[t+1][0]*Q,p[t+1][1]*Q)],fill=(6,5,6,235),width=max(1,int(wd*Q*(1-t/6.5))))
    return Image.alpha_composite(im,L.resize((W,H),Image.LANCZOS))
def balls(n,pre='',only=None):
    u8=lambda a:(np.clip(a,0,1)*255).astype('uint8');S=n/2.1
    for i,e in enumerate(EYES):
        if only and i not in only:continue
        r=e[2]*1.06;Rp=int(r*S)+2;Q=2;y,x=np.mgrid[-Rp*Q:Rp*Q+1,-Rp*Q:Rp*Q+1].astype(float)/(S*Q);rng=np.random.default_rng(i);d=np.hypot(x,y)/r
        for v,key in(('l',(-.35,.55,.75)),('r',(.38,.52,.76))):
            L=np.array(key)/np.linalg.norm(key);o=dict(ir=1e-4,pr=1e-5,ep=1.25);c=ball(np.zeros(x.shape+(3,)),x,y,0,0,r,o,L,np.full_like(x,.85),np.ones_like(x),1,rng);kd=e[9]
            c*=np.array({'red':(1.0,.60,.52),'cry':(1.04,.76,.70),'old':(.90,.80,.56)}.get(kd,(.98,.92,.86)))*(1-.55*np.clip(d,0,1)**3)[...,None];Image.fromarray(np.dstack([u8(tone(c)),u8(1-sm(.97,1,d))]),'RGBA').resize((2*Rp+1,)*2,Image.LANCZOS).save(f'sp/{pre}b{i}{v}.png')
        ir=e[7];q=d/ir;an=np.arctan2(y,x);fib=.62+.38*np.sin(an*41+2*np.sin(an*7))*np.sin(an*17+i);c=np.array(e[6])*(fib*(.40+.95*np.clip(q,0,1)**1.3)*(1-.88*sm(.76,1,q))*(1.0+.40*y/r/ir))[...,None]*2.0;c*=sm(e[8]/ir*.88,e[8]/ir*1.10,q)[...,None]
        Image.fromarray(np.dstack([u8(tone(c,2.1)),u8(1-sm(.93,1.04,q))]),'RGBA').resize((2*Rp+1,)*2,Image.LANCZOS).save(f'sp/{pre}i{i}.png')
BIG={0:.66,1:.62,2:.56,11:.56} # eye -> size of its window
def big(a):
    i,j,n=a;e=(EYES+[HOLE])[i];h=BIG[i]/2;im,_=make(n,LV[j],'l',(e[0]-h,e[1]-h*1.5,e[0]+h,e[1]+h*1.5));im.save(f'sp/x{i}_{j}.png')
def mouth(a):
    s,j,n=a;im,_=make(n,0,s,None,MO[j]);im.save(f'sp/m{s}{j}.png')
def job(a):
    s,j,n=a;im,i=make(n,LV[j],s);im.save(f'sp/{s}{j}.png');return i
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    n=int(sys.argv[1]);os.makedirs('sp',exist_ok=True);balls(n);T=[(s,j,n) for s in 'lr' for j in range(len(LV))]
    if len(sys.argv)>2:T=[(t[0],int(t[1:]),n) for t in sys.argv[2].split(',')]
    with PE(4) as p:r=list(p.map(job,T))
    N=2500;balls(N,'x',(0,1,2))
    with PE(4) as p:list(p.map(mouth,[(s,j,n) for s in 'lr' for j in range(len(MO))]))
    with PE(4) as p:list(p.map(big,[(i,j,N) for i in BIG for j in range(len(LV))]))
    json.dump(dict(big=BIG,bigS=N/2.1,mo=MO,lv=LV,m=r[0],eyes=[[float(v) for v in e[:4]] for e in EYES],hole=HOLE[:4],my=MY),open('sp/meta.json','w'))
