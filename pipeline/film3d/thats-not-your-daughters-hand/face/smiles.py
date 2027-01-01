# The monster: three mouths and no eyes, kept as images the film picks from. python3 face/smiles.py 1000  (writes sp/)
# p: the main mouth (0 shut grin, 1 wide open, 1.4 stretched), e: the mouths in the sockets, v: u lit from below, i hanging upside down, yaw: head turned
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from scipy.interpolate import PchipInterpolator as P
from face import light,sm
from mon import nz,ball,teeth,hair,tone
def mouth(x,y,cx,mc,mw,rise,mu,ml,pw=1.8):
    # a grin: the middle hangs low, the corners climb
    q=np.clip(np.abs(x-cx)/mw,0,1);ms=mc-rise*q**pw;up=ms-mu*(1-q**2.4)**.7;lo=ms+ml*(1-q**2.4)**.62
    return up,lo,(y>up)&(y<lo)&(np.abs(x-cx)<mw)
def make(n,p,e,v):
    D='B';eo=e;op=min(p,1);wd=op**.55+max(0,p-1)*.9;rng=np.random.default_rng(7);J=.07+.27*op+.06*max(0,p-1);TOP=1.28 if v=='u' else 2.2;W=int(n*1.06);H=int(n*(TOP+1.24+.40)/2.1);S=n/2.1;k=n/620
    y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x-W/2)/S;y=y/S-TOP;ax=np.abs(x);jy=lambda v:v+J*sm(.3,1.0,v)
    Y=np.array([-1.2,-1.12,-1.0,-.8,-.5,-.2,.02,.20,.40,.60,.78,.92,1.02,1.08]);Wd=[.02,.34,.49,.61,.665,.665,.715,.725,.655,.545,.45,.38,.28,.1]
    w=P([jy(v) for v in Y],Wd)(np.clip(y[:,0],-1.2,1.08+J))[:,None];yb,ye=.62+J,1.10+J;el=np.sqrt(np.clip(1-((np.clip(y[:,0],yb,ye)-yb)/(ye-yb))**2,0,1))[:,None]
    w=np.minimum(w,np.where(y[:,:1]>yb,.53*el**.9,9));w=gf(w[:,0],3.5*k)[:,None]*(y[:,:1]<1.10+J);r=np.clip(ax/np.maximum(w,.01),0,1.4);mask=(r<1)&(y>-1.2)&(y<1.10+J)
    dy=np.where(x>0,.035,0);G=lambda cx,cy,sx,sy,a:a*np.exp(-((ax-cx)**2/(2*sx*sx)+(y-cy-dy*(cy<.05)*(cx>.1))**2/(2*sy*sy)))
    z=.60*np.sqrt(np.clip(1-r**2.6,0,1))*sm(-1.3,-.7,y)**.5*(1-.30*sm(.6+J,1.12+J,y))
    ex,ey=.285,-.10;z+=G(.30,-.40 if D=='B' else -.34,.20,.05,.05)+G(0,-.28,.09,.06,.02)+G(0,-.66,.35,.25,.03)
    t=sm(-.20,.24,y);z+=np.exp(-ax**2/(2*(.052+.026*t)**2))*(.05+.09*t)*sm(-.34,-.10,y)*(1-sm(.22,.32,y))+G(0,.22,.060,.048,.05)+G(.086,.245,.036,.036,.05)-G(.048,.280,.027,.019,.16)
    z+=G(0,.97+J,.14,.07,.06)
    mm=max(.014,op);M=[(0,.53+.07*op,.49+.11*min(wd,1)+.07*max(0,wd-1),.37+.23*min(wd,1)+.10*max(0,wd-1),.24*mm**.9,.36*mm,.115*min(1,.45+op),.040,2)]
    q=max(.045,e);f=.5*min(q,1)+.5*min(q,1)**.5;M+=[(s*.300,-.085+.035*(s>0),.205+.057*f+.06*max(0,q-1),.105+.07*f+.10*max(0,q-1),.070*q,.165*q,.058*min(1,.5+q*.6),.027,1) for s in(-1,1)]
    L=[mouth(x,y,*m[:6]) for m in M];ins=np.zeros_like(mask)
    for l in L:ins|=l[2]
    d1=edt(~L[0][2])/S;de=edt(~ins)/S;an=np.arctan2(y-.5,x)
    side=sm(.16,.42,ax)
    # cheeks bunched up under the sockets, and folds pushed out by the corners
    z+=G(.42,.045,.115,.075,.21)*(D=='A')+G(.50,.10,.10,.07,.12)*(D=='B');z+=.030*np.exp(-((d1-.022)/.018)**2)*(~ins)
    for dd_,a,b in((.085,.050,.018),(.150,.030,.016),(.205,.018,.014)):z-=a*(.45+.55*min(wd,1.3))*np.exp(-((d1-dd_-.012*np.sin(an*7+dd_*40))/b)**2)*side*sm(-.06,.06,y)*(1-sm(.75,1.05,y))
    z+=.035*np.exp(-((d1-.118)/.026)**2)*side*sm(-.02,.10,y)*(1-sm(.7,1.0,y))
    nr=54;rad=np.abs(np.sin(an*nr/2+1.1*np.sin(an*5)+.5*nz(rng,x.shape,30*k)))**.7;z-=.012*(1-rad)*np.exp(-d1/.075)*(~ins)
    for s in(-1,1): # crow's feet, pulled by the grin
        a=np.arctan2(y-ey,s*x-.50);z-=.014*(1-np.abs(np.sin(a*9))**.6)*np.exp(-((np.hypot(s*x-.50,y-ey)-.10)/.06)**2)*(s*x>.46)
    if D=='A': # healed sockets squeezed into arches by the cheeks: they smile too
        arc=y-dy-(ey-.085+2.3*(ax-ex)**2);z-=.36*np.exp(-(arc/np.where(arc<0,.060,.095))**2)*np.exp(-(np.abs(ax-ex)/.185)**4);z-=.025*np.exp(-((arc-.035)/.009)**2)*(np.abs(ax-ex)<.135)
        sock=np.exp(-(arc/.11)**2)*np.exp(-(np.abs(ax-ex)/.20)**4)
    else:
        d2=np.minimum(edt(~L[1][2]),edt(~L[2][2]))/S;z-=G(ex,ey+.03,.22,.17,.07);z+=.026*np.exp(-((d2-.018)/.014)**2)*(~ins);z-=.016*np.exp(-((d2-.058)/.016)**2)*sm(-.10,.02,y)
        a2=np.arctan2(y-ey,ax-ex);z-=.010*(1-np.abs(np.sin(a2*13+np.sin(a2*3)))**.6)*np.exp(-d2/.05)*(~ins);sock=.75*np.exp(-d2/.055)
    z=gf(z,1.4*k)+.00055*nz(rng,x.shape,1.2*k)+.0011*nz(rng,x.shape,7*k)+.006*nz(rng,x.shape,40*k)
    z0=z;b=dict(z=np.where(ins,z-.25,z),S=S,mask=mask,n=n);key=np.array((.42,.80,.42) if v=='u' else (-.66,-.50,.46));key/=np.linalg.norm(key)
    dd,sh,N=light(b,key,step=60);dd,_,N=light(dict(b,z=z),key,step=2);sh=gf(sh,2*k);dr,_,_=light(dict(b,z=z),(-.96,-.2,.16),step=2)
    ao=np.clip(1-(gf(z,24*k)-z)*8,.05,1.1)*np.clip(1-(gf(z,7*k)-z)*16,.2,1.1);R=gf(np.clip((dd+.06)/1.06,0,1)*gf(sh,4*k),2.4*k);lam=np.clip(dd,0,1)*sh;fall=.14+.86*sm(-1.10,.45,y)**1.1 if v=='u' else .85+.15*sm(-1.1,.4,y)
    al=np.ones(x.shape+(3,))*np.array((.56,.55,.52));al*=(1-.93*(1-sm(-1.0,-.84,y-.5*ax**2)))[...,None];al*=(1+.06*nz(rng,x.shape,16*k)+.05*nz(rng,x.shape,2.5*k))[...,None]
    rid=np.exp(-np.abs(nz(rng,x.shape,20*k))/.035)*sm(.3,1.3,nz(rng,x.shape,45*k)+.4);al*=1-gf(rid,.9*k)[...,None]*np.array([.42,.28,.16])
    al*=1-sock[...,None]*np.array([.45,.62,.55]);al*=1-(np.exp(-d1/.045)*(~ins))[...,None]*np.array([.22,.58,.55])
    KC=np.array((1.20,.98,.72))*.86;I=np.stack([R*.6+lam*.4,R*.3+lam*.7,lam],-1)*KC*fall[...,None]+np.array([.018,.028,.036])*ao[...,None]+np.clip(dr,0,1)[...,None]**4*np.array([.09,.17,.20])*.5
    hv=key+np.array([0,0,1]);hv/=np.linalg.norm(hv);sp=(np.clip(N@hv,0,1)**30*.20+np.clip(N@hv,0,1)**110*.25)*sh*fall;c=al*I*ao[...,None]+sp[...,None]*KC*.7;c*=(1-.45*np.exp(-((ax/np.maximum(w,.01)-1)/.16)**2))[...,None]
    for i,(m,(up,lo,ii)) in enumerate(zip(M,L)):
        cx,mc,mw=m[:3];mR=np.clip((.25 if i==0 else .80)+.75*gf(lam,10*k)*1.3,0,1)*(fall if i==0 else np.maximum(fall,.72));dep=edt(ii)/S;rr=np.random.default_rng(31+i)
        fl=np.array([.34,.07,.06])*(np.exp(-dep/.045)*.9+.03)[...,None]*(.6+.5*np.abs(np.sin(an*23))[...,None]);c=np.where(ii[...,None],fl*mR[...,None]*1.1,c)
        if i==0 and D=='A':
            er=.232;ec=.615;q=(np.hypot(x,y-ec)<er)&ii;h=np.exp(-((np.hypot(x,y-ec)-er)/.012)**2)*ii;c*=1-.9*h[...,None];c=ball(c,x,y,0,ec,er,dict(ir=.30,pr=.055,iris=(.30,.34,.27),ep=1.45),key,np.clip(.45+.65*gf(sh,8*k),0,1),gf(q.astype(float),.8*k),1,rng);c=np.where(q[...,None],c*(.30+.70*np.clip(dep/.07,0,1))[...,None],c)
        for e,s in((up,1),(lo,-1)):c=teeth(c,x,y,e,s,ii,dict(tl=m[6],tw=m[7],rows=m[8]),mR,rr,mw*1.18,cx)
        if i==0:
            for xa,bn,wd in((-.30,.02,.0035),(-.24,-.03,.0025),(.26,.03,.003),(.34,-.02,.004)):
                xx=xa+bn*np.sin((y-mc)*5)+.01*np.sin(y*40+xa*30);tt=np.clip((y-up)/np.maximum(lo-up,.01),0,1);ww=wd*(1+2.5*np.abs(2*tt-1)**4);q=np.exp(-((x-xx)/ww)**2)*ii*.5;c=c*(1-q[...,None])+q[...,None]*np.array([.62,.55,.46])*(.25+.9*np.exp(-((x-xx+ww*.3)/(ww*.5))**2))[...,None]*mR[...,None]
    for (m,(up,lo,ii)),g in zip(zip(M,L),(op,eo,eo)):
        dl=edt(~ii)/S;c=c*(1-.9*np.exp(-(dl/.007)**2)*np.clip(1-g*5,0,1))[...,None]
    a=gf(mask.astype(float),1.1*k);u8=lambda v:(np.clip(v,0,1)*255).astype('uint8');im=Image.fromarray(np.dstack([u8(tone(c)),u8(a)]),'RGBA')
    im=hair(im,dict(S=S,W=W,H=H,k=k,y=y,w=w*(1.22 if v=='u' else 1.0),T=TOP),seed=3,inv=v=='i');return im,gf(np.where(mask,z0,0),4*k),dict(S=S,T=TOP,W=W,H=H)
def turn(im,z,S,W,an,d):
    # turn the head for real: every point moves by its own depth, the near side hides the far side
    a=np.asarray(im).astype(np.float32);a=np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]]);X=np.arange(W);x=(X-W/2)/S;o=np.zeros_like(a);s=np.sin(an);co=np.cos(an)
    for r in range(a.shape[0]):
        if not a[r,:,3].any():continue
        q=(x*co+d*(z[r]-.22)*s)*S+W/2;q=np.maximum.accumulate(q)+X*1e-4 if d>0 else np.minimum.accumulate(q[::-1])[::-1]+X*1e-4
        for c in range(4):o[r,:,c]=np.interp(X,q,a[r,:,c],0,0)
    g=np.clip(1-.30*s*np.clip(-d*x,0,1),0,1)[None,:,None];A=o[...,3:];return Image.fromarray(np.dstack([np.clip(o[...,:3]*g*255/np.maximum(A,1),0,255),A]).astype('uint8'),'RGBA')
LV=[0,.08,.17,.28,.40,.54,.70,.85,1,1.13,1.26,1.4];EV=[0,.5,1,1.3];YV=[0,14,28,42]
def job(a):
    v,j,e,n=a;im,z,i=make(n,LV[j],EV[e],v);im.save(f'sp/{v}{j}_{e}_0.png')
    if (v=='i' and e in(1,2)) or (v=='u' and j<3 and e<2):
        for y in(1,2,3):turn(im,z,i['S'],i['W'],np.radians(YV[y]),1 if v=='u' else -1).save(f'sp/{v}{j}_{e}_{y}.png')
    return v,i
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as PE
    n=int(sys.argv[1]);os.makedirs('sp',exist_ok=True);T=[('u',j,e,n) for j in range(12) for e in range(4)]+[('i',j,e,n) for j in range(8) for e in range(3)]
    if len(sys.argv)>2:T=[(t[0],int(t[1:].split('_')[0]),int(t.split('_')[1]),n) for t in sys.argv[2].split(',')]
    with PE(4) as p:r=dict(p.map(job,T))
    f=sorted(x[:-4] for x in os.listdir('sp') if x.endswith('.png'));json.dump(dict(lv=LV,ev=EV,m=r,f=f),open('sp/meta.json','w'))
