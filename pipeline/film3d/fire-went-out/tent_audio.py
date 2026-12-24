# Score and effects for "The Fire Went Out", all synthesized. The sound thins out: guitar, crickets, fire, then only the hum of the flashlight and one breath. mix.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(8);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e']
NM=['hk','f1','si','ta','sz','lo','cl','ye','cw','fk','ca','sh','zi','w7','w8','re','gu','wa','tu','rv']
C=dict(zip(NM,[0,a('1b')-.12,a('2a')+.40,a('3a')-.10,a('3a')+.72,a('4a')-.12,a('4b')-.10,a('5a')-.08,a('5b')-.05,a('5c')-.15,b('5c')+1.05,a('6a')-.08,b('6a')+.12,a('7a')-.45,a('7b')-.12,a('8a')-.30,a('9a')-.45,b('9a')+.12,b('10b')+.28,b('10b')+1.95]))
bed=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*SR))/SR;rn=lambda n:R.standard_normal(n)
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(B,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
hz=lambda m:440*2**((m-69)/12);env=lambda t,A,r,d:np.clip(t/A,0,1)*np.clip((d-t)/r,0,1)
def pluck(m,d=1.8,br=.55):   # Karplus-Strong steel string
    f=hz(m);P=SR/f;n=int(d*SR);L=int(P);y=np.zeros(n+L+2);e=lp(rn(L),1200+4200*br,1);e-=np.convolve(e,np.ones(9)/9,'same')*.3;y[1:L+1]=e/np.abs(e).max();fr=P-L;dec=.996
    for k in range(L+1,n,L-1):
        j=np.arange(k,min(k+L-1,n));y[j]=dec*(.5*(1-fr)*y[j-L]+.5*y[j-L]*fr+.5*y[j-L-1])
    x=y[:n];return (x+.35*bp(x,90,240))*np.clip((n-np.arange(n))/(.05*SR),0,1)
def bow(m,d,A=1.2,r=1.2,cut=420):
    t=T(d);x=sum(2*((hz(m+q)*t+R.random())%1)-1 for q in(-.06,.05));return lp(x*(.8+.2*lp(rn(len(t)),6)*60),cut)*env(t,A,r,d)
def glass(m,d,A=.4,r=.9):t=T(d);p=2*np.pi*hz(m)*t;return (np.sin(p+.3*np.sin(2*np.pi*4.6*t))+.5*np.sin(p*1.004+1)+.12*np.sin(2.01*p))*env(t,A,r,d)
def boom(f=44,d=1.6):t=T(d);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*16))/16))*np.exp(-t*3.2)+lp(rn(len(t)),260)*np.exp(-t*22)*.8
def click():t=T(.05);return bp(rn(len(t)),1500,7000)*np.exp(-t*240)+np.sin(2*np.pi*900*t)*np.exp(-t*200)*.4
def crackle(d,r,lo,hi):
    x=np.zeros(int(d*SR))
    for i in R.integers(0,len(x)-900,int(d*r)):n=int(R.integers(60,700));x[i:i+n]+=rn(n)*np.exp(-np.arange(n)/n*6)*R.random()**3
    return bp(x,lo,hi)
fade=lambda x,q=.08:x*np.clip(np.arange(len(x))/(q*SR),0,1)*np.clip((len(x)-np.arange(len(x)))/(q*SR),0,1)
def zone(B,x,t0,g,pan=0,q=.08):put(B,fade(x,q),t0,g,pan)
def span(s,e):return e-C[s] if isinstance(e,float) else C[e]-C[s]

# ---- fire and crickets
def fire(t0,d,g,muf=0,out=0):
    x=crackle(d,46,700,7000)*1.2+lp(rn(int(d*SR)),240)*.55
    if muf:x=lp(x,420)*1.8
    if out:x*=np.linspace(1,0,len(x))**1.3
    zone(fx,x,t0,g,0,.03)
fire(0,C['si'],.40);fire(C['si'],span('si','ta'),.10);fire(C['ta'],span('ta','sz'),.32);fire(C['sz'],span('sz','lo'),.08);fire(C['lo'],span('lo','cl'),.55);fire(C['cl'],span('cl','fk'),.10);fire(C['ca'],span('ca','w7')-.25,.50)
fire(C['w7']-.25,C['re']-C['w7']+.25,.55,1,1)   # behind the canvas, dying: gone before she says it
def crick(d,f,rate,ph):
    t=T(d);c=(t*rate+ph)%1;g=np.zeros(len(t))
    for q in(0,.10,.20):g+=np.exp(-((c-.1-q)/.026)**2)
    return np.sin(2*np.pi*f*t)*g+.3*np.sin(2*np.pi*f*1.98*t)*g
for i,(f,r,p)in enumerate(((4150,1.5,.1),(4620,1.23,.55),(3890,1.75,.3))):
    zone(fx,crick(C['si'],f,r,p),0,.022,(-.7,.7,.1)[i],.04)
    if i<2:zone(fx,crick(span('ta','sz'),f,r,p),C['ta'],.012,(-.7,.7)[i],.04)
G=[57,64,69,72,76,72,69,64]
def gtr(t0,t1,seq=G,st=.21,g=.17,det=0,k0=0):
    t=t0;k=k0
    while t<t1-.02:put(bed,pluck(seq[k%len(seq)]+det,min(1.9,t1-t+.05)),t,g*(1 if k%4==0 else .75),.25*(-1)**k);t+=st;k+=1
gtr(0,C['f1']+.42);x=T(.22);put(fx,bp(rn(len(x)),300,2600)*np.exp(-x*26)*np.sin(2*np.pi*190*x),C['f1']+.42,.5,.3)
def click():t=T(.05);return bp(rn(len(t)),1500,7000)*np.exp(-t*240)+np.sin(2*np.pi*900*t)*np.exp(-t*200)*.4
def breath(t0,d,g):   # one breath of something enormous, far above
    t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1100)*.35;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.75*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
def still(t0,d,g=1):   # the forest holds its breath
    t=T(d);q=fade((np.sin(2*np.pi*31*t)+.6*np.sin(2*np.pi*32.3*t))*.9,.04);put(bed,q,t0,.13*g);put(bed,fade(np.sin(2*np.pi*7040*t)*(.5+.5*np.sin(2*np.pi*.4*t)),.04),t0,.006*g,.4);put(bed,fade(bp(rn(len(t)),120,300),.04),t0,.035*g)

# ---- he comes closer: each time the low note climbs a little
for s0,s1,ns,gg in(('f1','si',[33,45],.10),('si','ta',[28,40],.10),('ta','sz',[33,45],.12),('sz','lo',[29,41],.12),('lo','cl',[32,44,45],.12),('cl','cw',[30,42],.13),('cw','fk',[31,43,44],.14)):
    for m in ns:zone(bed,bow(m,span(s0,s1)+.25,.35,.2),C[s0],gg)
still(C['si'],span('si','ta'),.8);still(C['sz'],span('sz','lo'),.9);still(C['cl'],span('cl','fk'),1)
put(fx,boom(46,.5),C['si'],.5);put(fx,boom(44,.7),C['sz'],.55);put(fx,boom(42,1.2),C['cl'],.85);breath(C['cw'],1.5,.045)
# ---- the flashlight fails
T0=b('5c')-a('5c')+.15;h=lambda n:(lambda v:v-np.floor(v))(np.sin(n*127.1+31.7)*43758.5453)
on=lambda u:1 if u<LN['5c']['w'][3][1]-C['fk'] else((1 if h(np.floor(u*15))>.45 else 0) if u<T0+.10 else(1 if T0+.42<u<T0+.56 else 0))
z=T(span('fk','ca'));st=np.array([on(q) for q in np.arange(0,span('fk','ca'),.005)]);p=0
for i,v in enumerate(st):
    if v!=p:put(fx,click(),C['fk']+i*.005,.45,.2)
    p=v
buzz=lambda t:(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t)+.35*np.sin(2*np.pi*600*t)+.2*np.sign(np.sin(2*np.pi*120*t)))
gate=np.interp(z,np.arange(len(st))*.005,st);zone(fx,bp(buzz(z),90,2500)*gate,C['fk'],.045,.2,.005)
put(fx,bp(rn(int(.3*SR)),200,900)*np.sin(np.pi*T(.3)/.3)**2,C['fk']+T0+.60,.20,-.3)   # grass, one step
# ---- beside them
t0=C['ca'];put(fx,boom(36,2.2),t0,1.0)
for i,m in enumerate((33,39,45,51,57,58)):zone(bed,bow(m,span('ca','zi')+.3,.03,.35,1300),t0,.085,(-.6,.6,-.2,.2,0,.3)[i],.01)
def zipr(d):
    t=T(d);u=t/d;ph=np.cumsum(70+150*u)/SR;return bp(rn(len(t)),900+0,5200)*(.35+.65*(np.sin(2*np.pi*ph)>.2))*np.sin(np.pi*np.clip(u*1.02,0,1))**.4
d=span('zi','w7');put(fx,zipr(d-.42),C['zi']+.13,.42);put(fx,boom(60,.35),C['w7']-.27,.5);put(fx,boom(34,1.4),C['w7'],.5)
# ---- hours: a very slow pulse, and the wind on the canvas
t0=C['w7'];d=C['re']-t0;t=T(d);zone(bed,bp(rn(len(t)),90,520)*(.5+.5*np.sin(2*np.pi*.23*t)**2),t0,.12,0,.4)
for k in range(int(d/1.25)):put(fx,boom(44,.5),t0+.6+k*1.25,.26);put(fx,boom(40,.4),t0+.86+k*1.25,.17)
for m in(33,40):zone(bed,bow(m,d,1.2,1.6,300),t0,.08)
for i,m in enumerate((60,64)):put(bed,glass(m,span('re','gu')+.5,.7,.7),C['re'],.028,(-.4,.4)[i])   # one warm chord: it is outside
# ---- the fire went out: nothing but the hum of the flashlight, which comes from behind
t0=C['gu'];d=D-.10-t0;t=T(d);gr=np.interp(t+t0,[C['gu'],C['wa'],C['tu'],C['rv'],C['rv']+.4,D],[.25,.6,1,1.6,1.1,1.1])
zone(bed,bp(buzz(t),90,3000)*gr*(1-.25*(np.sin(2*np.pi*7*t)>.97)),t0,.026,0,.05)
for i,m in enumerate((81,82)):put(bed,glass(m,span('wa','tu')+.2,2.0,.3),C['wa'],.020,(-.5,.5)[i])
zone(bed,bow(26,span('wa','rv')+.1,2.5,.05,220),C['wa'],.12)
t0=C['tu'];d=span('tu','rv');t=T(d);u=t/d
for i,(m,rs) in enumerate(((45,7),(46,7),(57,8),(58,9))):
    ph=np.cumsum(hz(m)*2**(rs*u**1.6/12))/SR;put(bed,lp(2*(ph%1)-1,1100)*u**2.2*np.clip((d-t)/.02,0,1),t0,.075,(-.6,.6,-.2,.2)[i])
put(fx,bp(rn(int(.8*SR)),150,700)*np.sin(np.pi*T(.8)/.8)**3*(.6+.4*np.sin(2*np.pi*23*T(.8))),t0+.2,.20,.3)   # canvas creaking
t0=C['rv'];d=D-.10-t0;put(fx,boom(33,1.0),t0,.8);still(t0,d,1.1);breath(t0+.35,d-.4,.34)
# ---- space
n=int(1.7*SR);ir=np.stack([lp(rn(n),3600)*np.exp(-np.arange(n)/SR*4.2) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.018*SR)]=0
wet=lambda B,g:B+g*np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
bed=wet(bed,.35);fx=wet(fx,.22)
v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean());vr=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));duck=1-.72*np.clip(e/.035,0,1);k=int(.16*SR);duck=np.convolve(duck,np.ones(k)/k,'same')
bed*=.80*duck[:,None];fx*=.66*(.15+.85*duck)[:,None];mix=bed+fx+v[:,None]+vr*.05
mix=np.tanh(mix*1.25)/1.25;mix[int((D-.10)*SR):]=0;mix*=.89/np.abs(mix).max();sf.write('mix.wav',mix,SR)
B=lambda x:bp(x,300,4000);b2=bed.mean(1)+fx.mean(1)
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((B(v)[i:j]**2).mean())/np.sqrt((B(b2)[i:j]**2).mean())),1),end=' | ')
print();print('level per shot dB',{k:round(20*np.log10(np.sqrt((mix[int(C[k]*SR):int((list(C.values())+[D])[i+1]*SR)]**2).mean())+1e-9)) for i,k in enumerate(C)})
