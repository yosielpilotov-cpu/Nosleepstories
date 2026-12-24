# Score and effects for "Two Moons", all synthesized: a campfire guitar (A minor) that keeps getting cut off, crickets that go quiet when he is near, fire, flashlight, and a slow climb. mix.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(8);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e'];mo=LN['7a']['w'][4][1]-.04
NM=['hk','f1','si','fl','tr','la','f2','mv','sw','jt','f3','f4','mo','bl','cb','fc','rn','st','cr','c2','rd']
C=dict(zip(NM,[0,a('1b')-.10,a('2a')+.42,a('3a')-.06,a('3b')+.86,a('3c')-.06,a('4a')-.10,a('4b')+.30,a('5a')-.05,a('5b')-.12,a('6a')-.10,a('6b')-.10,mo,mo+1.35,mo+3.05,mo+6.35,a('9a')-.10,a('9b')-.12,a('0a')-.22,a('0b')-.06,b('0b')+.10]))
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
# ---- fire and crickets: loud = safe. Crickets stop when he is there
for s,e,g in(('hk','si',.40),('fl','la',.12),('la','mv',.40),('mv','jt',.10),('jt','f4',.40),('f4','mo',.30),('cb','fc',.12),('rn','st',.20),('st','cr',.16)):
    d=span(s,e);zone(fx,crackle(d,46,700,7000)*1.2+lp(rn(int(d*SR)),240)*.55,C[s],g,0,.03)
def crick(d,f,rate,ph):
    t=T(d);c=(t*rate+ph)%1;g=np.zeros(len(t))
    for q in(0,.10,.20):g+=np.exp(-((c-.1-q)/.026)**2)
    return np.sin(2*np.pi*f*t)*g+.3*np.sin(2*np.pi*f*1.98*t)*g
for s,e,g in(('hk','si',1),('la','f2',.8),('jt','f3',.5)):
    d=span(s,e)
    for i,(f,r,p)in enumerate(((4150,1.5,.1),(4620,1.23,.55),(3890,1.75,.3))):zone(fx,crick(d,f,r,p),C[s],.022*g,(-.7,.7,.1)[i],.04)
# ---- guitar: friendly, and each time it breaks off sooner
G=[57,64,69,72,76,72,69,64]
def gtr(t0,t1,seq=G,st=.21,g=.17,det=0,k0=0):
    t=t0;k=k0
    while t<t1-.02:put(bed,pluck(seq[k%len(seq)]+det,min(1.9,t1-t+.05)),t,g*(1 if k%4==0 else .75),.25*(-1)**k);t+=st;k+=1
gtr(0,C['f1']+.46);x=T(.22);put(fx,bp(rn(len(x)),300,2600)*np.exp(-x*26)*np.sin(2*np.pi*190*x),C['f1']+.46,.5,.3)   # hand on the strings
gtr(C['la'],C['f2']-.02,[53,60,65,69,72,69],.17,.17);gtr(C['jt']+.25,C['f3']-.15,G,.24,.10)
# ---- under it
for t0,t1,ns,g in(('f1','si',[33,45],.13),('fl','la',[33,40],.13),('f2','mv',[32,44],.13),('sw','jt',[33,45],.13),('f3','f4',[29,41],.12),('f4','mo',[28,40,41],.14)):
    for m in ns:zone(bed,bow(m,span(t0,t1)+.3,.3,.3),C[t0],g,0)
for s,d,ns in(('f3',2.4,[69,70]),('f4',1.9,[70,71])):
    for i,m in enumerate(ns):put(bed,glass(m,d,.05 if s in('si','mv')else .6,.8),C[s]+(.45 if s=='mv' else 0),.045 if s in('si','mv') else .026,(-.4,.4,0)[i])
put(fx,boom(46,.5),C['si'],.55);put(fx,boom(42,1.6),b('4b')-.02,.85)
def breath(t0,d,g):   # one breath of something enormous, far above
    t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1100)*.35;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.75*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
def still(t0,d,g=1):   # the forest holds its breath
    t=T(d);q=fade((np.sin(2*np.pi*31*t)+.6*np.sin(2*np.pi*32.3*t))*.9,.04);put(bed,q,t0,.13*g);put(bed,fade(np.sin(2*np.pi*7040*t)*(.5+.5*np.sin(2*np.pi*.4*t)),.04),t0,.006*g,.4);put(bed,fade(bp(rn(len(t)),120,300),.04),t0,.035*g)
still(C['si'],span('si','fl'));still(C['mv'],span('mv','sw'));breath(C['mv']+.35,span('mv','sw')-.25,.16)
for s in('fl','sw'):put(fx,click(),C[s]+.03,.55,.2)
for s in('fl','sw'):
    d=span(s,'tr'if s=='fl'else'jt');z=T(d);zone(fx,bp(rn(len(z)),250,1100)*(.4+.6*np.abs(np.sin(2*np.pi*1.4*z))),C[s],.07)
put(fx,boom(60,.5),C['tr'],.35)
# ---- two moons: everything stops
t0=C['mo'];put(fx,boom(34,2.4),t0,.28);put(bed,glass(88,2.9,.5,1.2),t0,.018);put(bed,glass(89,2.9,.9,1.2),t0,.013,.4);zone(bed,bow(24,2.9,1.4,.2,160),t0,.05)
def lid(g,t):   # a very large, soft, wet blink
    q=T(.34);put(fx,lp(rn(len(q)),420)*np.sin(np.pi*q/.34)**3,t,.9*g);put(fx,boom(38,.7),t+.12,.55*g);put(fx,bp(rn(2600),900,3200)*np.exp(-np.arange(2600)/500),t+.20,.10*g)
lid(1,mo+1.45);still(C['mo'],span('mo','cb'),.8)
# ---- the climb: rising strings, a pulse that gets quicker, cut to one chord at the face
t0=C['cb'];d=C['fc']-t0;t=T(d);u=t/d;put(fx,click(),t0+.03,.6,.2)
for k,(m,rise) in enumerate(((33,12),(40,12),(45,13),(52,13),(57,14),(58,14))):
    f=hz(m)*2**(rise*u**1.4/12);ph=np.cumsum(f)/SR;s=2*(ph%1)-1;s=lp(s,1500);put(bed,s*(.12+.88*u**1.6)*np.clip((d-t)/.03,0,1)*(.75+.25*np.sin(2*np.pi*(5+3*u)*t+k)),t0,.050,(-.6,.6,-.3,.3,-.1,.1)[k])
p=0
while p<d-.1:put(fx,boom(50+10*p/d,.4),t0+p,.35+.45*p/d);p+=.62-.36*p/d
z=rn(len(t));put(bed,bp(z,300,1400)*u**2,t0,.10)
t0=C['fc'];d=span('fc','rn');put(fx,boom(36,.35),t0,.5);still(t0,d,1.1);breath(t0+.45,d-.5,.22)   # the climb is cut off: nothing, and its face
# ---- run
t0=C['rn'];e=C['st']
i=0;t=t0
while t<e+.55:
    q=T(.09);put(fx,(bp(rn(len(q)),150,900)*np.exp(-q*48)+bp(rn(len(q)),2000,6000)*np.exp(-q*70)*.35),t,.55 if t<e else .55*max(0,1-(t-e)/.55),(-.5,.4,.1,-.2)[i%4]);t+=.085+.02*R.random();i+=1
for k in range(5):put(fx,boom(58,.3),t0+k*.2,.4)
# ---- he stays: wide, low and almost sad
t0=C['st'];d=C['cr']-t0
still(t0,d,1);breath(t0+.2,2.6,.10);put(fx,boom(40,.5),a('9c')-.05,.5)
# ---- car
t0=C['cr'];d=C['rd']+2.55-t0;z=T(d);en=sum(np.sin(2*np.pi*47*h*z+.5*np.sin(2*np.pi*.7*z))/h for h in(1,2,3,4));ty=bp(rn(len(z)),90,650);ins=0
zone(fx,lp(en,260)*.10+ty*.22,t0,.55,0,.05);gtr(t0+.10,C['c2']-.10,G,.27,.095)
for i in range(9):
    q=t0+.2+i*.62
    if q<C['rd']:w=T(.4);put(fx,bp(rn(len(w)),300,1500)*np.sin(np.pi*w/.4)**3,q,.10,.5)
t0=C['c2']
for i,m in enumerate((33,45,69,70)):zone(bed,(bow(m,C['rd']-t0+.1,.7,.1)if m<60 else glass(m,C['rd']-t0+.1,.8,.1)*.35),t0+.2,.12,0)
t0=C['rd'];put(fx,boom(33,1.8),t0,.55);d=2.55
for i,m in enumerate((33,39,45,51,57)):zone(bed,bow(m,d,1.6,.01,900),t0,.10,(-.5,.5,-.2,.2,0)[i],.02)
still(t0+2.55,D-t0-2.55,1.2);put(fx,boom(36,.4),t0+2.55,.5)
0    # the guitar starts again: the loop
# ---- space
n=int(1.7*SR);ir=np.stack([lp(rn(n),3600)*np.exp(-np.arange(n)/SR*4.2) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.018*SR)]=0
wet=lambda B,g:B+g*np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
bed=wet(bed,.35);fx=wet(fx,.22)
v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean());vr=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));duck=1-.72*np.clip(e/.035,0,1);k=int(.16*SR);duck=np.convolve(duck,np.ones(k)/k,'same')
bed*=.80*duck[:,None];fx*=.66*(.15+.85*duck)[:,None];mix=bed+fx+v[:,None]+vr*.05
mix=np.tanh(mix*1.25)/1.25;mix*=.89/np.abs(mix).max();sf.write('mix.wav',mix,SR)
B=lambda x:bp(x,300,4000);b2=bed.mean(1)+fx.mean(1)
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((B(v)[i:j]**2).mean())/np.sqrt((B(b2)[i:j]**2).mean())),1),end=' | ')
print();print('level per shot dB',{k:round(20*np.log10(np.sqrt((mix[int(C[k]*SR):int((list(C.values())+[D])[i+1]*SR)]**2).mean())+1e-9)) for i,k in enumerate(C)})
