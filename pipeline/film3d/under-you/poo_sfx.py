# Realistic effects for "Under You" (user, 12-27: the synthesized ones sound odd): few, and only where something is seen. -> poo/amb.wav (bed) + poo/fxr.wav (hits)
import sys,os,numpy as np,soundfile as sf
sys.path.insert(0,'film');from poo_map import inv,DUR
from scipy.signal import resample
SR=48000;N=int(DUR*SR);z=np.arange(N)/SR
S={n[:-4]:sf.read('poo/sfx/'+n)[0] for n in os.listdir('poo/sfx') if n.endswith('.wav')}
pk=lambda n:int(np.abs(S[n]).max(1).argmax())/SR
amb=np.zeros((N,2));fx=np.zeros((N,2))
def put(B,n,t,g,a=0,b=None,at=None,rate=1,fi=.01,fo=.08,pan=0):   # g = peak; at='pk' puts the loudest instant on t (film time)
    x=S[n][int(a*SR):None if b is None else int(b*SR)].copy();x=x/np.abs(x).max()*g
    if rate!=1:x=resample(x,int(len(x)/rate))
    t=inv(t)
    if at:t-=np.abs(x).max(1).argmax()/SR
    k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None]*np.array([1-max(0,pan),1+min(0,pan)])
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:N-i];B[i:i+len(x)]+=x
def loop(n,rms,pts):
    x=S[n];k=int(.5*SR);w=np.linspace(0,1,k)[:,None];y=x[:-k].copy();y[:k]=y[:k]*np.sqrt(w)+x[-k:]*np.sqrt(1-w);y=np.tile(y,(N//len(y)+1,1))[:N];y/=np.sqrt((y**2).mean());return y*rms*np.interp(z,[inv(a) for a,_ in pts],[b for _,b in pts])[:,None]
amb+=loop('water',.013,[(0,1),(35.2,1),(35.7,.45),(67.3,.45),(69.7,.45),(70.0,.0),(78.4,0)])
amb+=loop('pool',.040,[(0,0),(66.9,0),(67.7,1),(69.6,.9),(70.0,0),(78.4,0)])
amb+=loop('night',.014,[(0,0),(69.6,0),(70.2,1),(78.4,1)])
put(fx,'swim',14.7,.10,0,.9,fo=.4)                       # you lift your arm
put(fx,'under',17.75,.40,at='pk');put(fx,'hit',17.6,1.4)     # it opens its arms
put(fx,'swim',27.6,.14,0,.9,fo=.4,pan=.4)                 # you push the ball
put(fx,'under',30.4,.60,at='pk')                           # it goes after it
for t,r,g in((32.68,1,.42),(33.4,.93,.40),(34.35,1.06,.44)):put(fx,'swim',t,g,0,1.25,rate=r,fo=.45)
put(fx,'under',34.6,.55,at='pk',rate=.9)
if 'out' in S:put(fx,'out',35.25,.38,fo=.5)
put(fx,'hit',43.9,1.6);put(fx,'under',44.6,.35,at='pk',rate=.85);put(fx,'hit',46.12,.95)
def heart(a,b,g):d=inv(b)-inv(a);put(fx,'heart',a,g,0,min(d,7.0 if d<=7 else 12),fi=.3,fo=.5)
heart(29.9,35.1,.30);heart(46.9,56.9,.42);heart(59.3,65.5,.46)
put(fx,'land',51.78,.50,at='pk')
d=len(S['nails'])/SR;e=inv(55.75);i0=max(0,d-(e-inv(52.6)));put(fx,'nails',52.6,.20,i0,None,fi=.3,fo=.05)
put(fx,'nails',60.9,.17,0,2.1,fi=.4,fo=.1);put(fx,'under',65.2,.50,at='pk',rate=.8);put(fx,'ash',65.6,.22,at='pk')
# the steps, one by one, on the feet of the last shot
x=S['steps'];m=np.abs(x).max(1);on=[];i=0
while i<len(m):
    if m[i]>.35*m.max()*.5:on.append(max(0,i-int(.02*SR)));i+=int(.35*SR)
    else:i+=1
for k in range(4):
    t=70.25+k*.604
    if 1:a=on[k%len(on)]/SR;put(fx,'steps',t,.26,a,a+.32,fo=.1)
put(fx,'hit',72.4,.35,rate=.85);put(fx,'under',76.2,.35,at='pk',rate=.8);put(fx,'hit',76.78,1.6)
sf.write('poo/amb.wav',amb,SR);sf.write('poo/fxr.wav',fx,SR)
print('steps found',len(on),'| fx level',[round(20*np.log10(np.sqrt((fx[i*SR:(i+1)*SR]**2).mean())+1e-4)) for i in range(int(DUR))])
