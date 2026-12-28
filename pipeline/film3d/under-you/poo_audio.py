# Score and effects for "Under You", all synthesized: water, and what moves in it. -> poo/mix.wav
import os,json,re,numpy as np,soundfile as sf
MUS=os.environ.get('MUS','none');OUT=os.environ.get('OUT','poo/mix.wav')
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('poo/timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(12);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e']
C={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'T=\{(.*?)\}',open('film/poo_film.js').read()).group(1))}
tvb=np.zeros(N+SR*2);bed=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*SR))/SR;rn=lambda n:R.standard_normal(n)
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
import sys;sys.path.insert(0,'film');from poo_map import inv,src,gone
def put(B,x,t,g=1,pan=0,raw=0,mus=0):
    if mus and MUS!='old':return
    if not raw:
        if gone(t) and len(x)<SR:return
        t=inv(t)
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    if B.ndim==1:x=x[:max(0,len(B)-i)];B[i:i+len(x)]+=x*g;return
    x=x[:max(0,N-i)];B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
hz=lambda m:440*2**((np.asarray(m)-69)/12);env=lambda t,A,r,d:np.clip(t/A,0,1)*np.clip((d-t)/r,0,1)
fade=lambda x,q=.03:x*np.clip(np.arange(len(x))/(q*SR),0,1)*np.clip((len(x)-np.arange(len(x)))/(q*SR),0,1)
def vib(m,d=1.4,g=1):t=T(d);f=hz(m);return g*(np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.45*np.sin(2*np.pi*4*f*t)*np.exp(-t*9)+.12*np.sin(2*np.pi*10*f*t)*np.exp(-t*30))*(1+.25*np.sin(2*np.pi*5.5*t))*np.clip(t/.002,0,1)*np.clip((d-t)/.03,0,1)
def ep(m,d=.5,g=1):t=T(d);f=hz(m);return g*np.sin(2*np.pi*f*t+1.6*np.exp(-t*7)*np.sin(2*np.pi*f*t))*np.exp(-t*4.5)*np.clip(t/.003,0,1)*np.clip((d-t)/.04,0,1)
def bass(m,d=.5,g=1):t=T(d);f=hz(m);return g*(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*4)*np.clip(t/.004,0,1)*np.clip((d-t)/.04,0,1)
def flute(m,d,g=1):t=T(d);f=hz(m)*(1+.006*np.sin(2*np.pi*5.2*t)*np.clip(t/.25,0,1));p=2*np.pi*np.cumsum(f)/SR;return g*(np.sin(p)+.28*np.sin(2*p)+.08*np.sin(3*p)+.06*bp(rn(len(t)),1500,5000))*env(t,.035,.07,d)
def shk(d=.06,g=1):t=T(d);return g*hp(rn(len(t)),5000)*np.exp(-t*55)
def bow(m,d,A=1.2,r=1.2,cut=420):t=T(d);x=sum(2*((hz(m+q)*t+R.random())%1)-1 for q in(-.06,.05));return lp(x*(.8+.2*lp(rn(len(t)),6)*60),cut)*env(t,A,r,d)
def glass(m,d,A=.4,r=.9):t=T(d);p=2*np.pi*hz(m)*t;return (np.sin(p+.3*np.sin(2*np.pi*4.6*t))+.5*np.sin(p*1.004+1)+.12*np.sin(2.01*p))*env(t,A,r,d)
def boom(f=44,d=1.6):t=T(d);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*16))/16))*np.exp(-t*3.2)+lp(rn(len(t)),260)*np.exp(-t*22)*.8
def click(g=1):t=T(.05);return g*(bp(rn(len(t)),1500,7000)*np.exp(-t*240)+np.sin(2*np.pi*900*t)*np.exp(-t*200)*.4)
def clunk():t=T(.16);return np.sin(2*np.pi*150*t)*np.exp(-t*38)+.7*bp(rn(len(t)),700,3800)*np.exp(-t*120)+.4*np.sin(2*np.pi*620*t)*np.exp(-t*70)
def hiss(d,lo=500,hi=7500):x=bp(rn(int(d*SR)),lo,hi,1);return x*(1+.35*lp(rn(len(x)),30)*12)
def shot(t0,d=.24,g=.5):
    x=hiss(d)*np.exp(-T(d)*(3/d));put(fx,fade(x,.004),t0,g)


def vib2(m,d=1.6,g=1):t=T(d);f=hz(m);return g*(np.sin(2*np.pi*f*t)*np.exp(-t*3)+.35*np.sin(2*np.pi*3*f*t)*np.exp(-t*8))*np.clip(t/.002,0,1)*np.clip((d-t)/.05,0,1)
C={k:inv(v) for k,v in C.items()};C['off']=D
r_=np.random.default_rng(8)
z=np.arange(N)/SR;zq=np.linspace(0,D,4000);zs=np.interp(z,zq,[src(q) for q in zq])
for q in(0,1):
    w=rn(N);g=np.clip(1+lp(rn(N),.6)*260,.25,2.2);w=bp(w,180,620,1)*g+.35*bp(w,700,1500,1)*np.clip(1+lp(rn(N),.9)*200,0,2.4);bed[:,q]+=w*.050*np.interp(zs,[0,66],[.05,.05])
p=2*np.pi*52*z;m=np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p+.5)
if MUS=='old':bed+=(lp(m,190)*.036*np.interp(zs,[0,2.3,9.7,13,14,17.5,17.65,20,24,29.6,32,35,35.4,38.8,39.2,42.3,43.8,43.95,46.1,50.9,55.9,56.3,60.3,60.5,64,66],[.9,.6,.8,.35,.5,.9,1.6,1.1,1.0,1.2,1.5,1.6,.10,.08,.5,.9,1.0,1.7,2.0,1.5,1.3,.05,.03,.40,.9,1.1]))[:,None]
def creak(t0,g,f=520,d=.55,pan=0):t=T(d);u=t/d;ph=np.cumsum(f*(1+.35*np.sin(np.pi*u))+30*np.sin(2*np.pi*17*t))/SR;x=(2*(ph%1)-1);x=bp(x,500,2600)*(.5+.5*np.sign(np.sin(2*np.pi*(38+20*u)*t)))*np.sin(np.pi*u)**1.2;put(fx,lp(x,3000),t0,g,pan)
def swell(t1,d=.4,g=.4):t=T(d);put(bed,lp(rn(len(t)),1000)*(t/d)**3,t1-d,g)
def buzz(t0,g=1):
    for o in(0,.30):t=T(.21);x=np.tanh(2.2*np.sin(2*np.pi*158*t)+.8*np.sin(2*np.pi*316*t))*env(t,.008,.03,.21);put(fx,lp(x,1400),t0+o,.34*g)
    put(fx,vib2(88,.5),t0+.02,.13*g);put(fx,vib2(93,.7),t0+.12,.13*g)
def breath(t0,d,g):t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1300)*.45;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.80*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
def heart(a0,b0,st,g=1):
    q=inv(a0);b0=inv(b0)
    while q<b0:
        for o,h in((0,.45),(.16,.30)):t=T(.2);put(fx,np.sin(2*np.pi*(58*t+3*(1-np.exp(-t*30))/3))*np.exp(-t*20),q+o,h*g,0,1)
        q+=st
# the alarm: the same two notes, every .74 s, from the first frame until the moment it stops
def beep(m=81,d=.40):t=T(d);f=hz(m);x=np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.30*np.sin(6*np.pi*f*t);return np.tanh(x*1.2)*np.clip(t/.004,0,1)*np.clip((d-t)/.02,0,1)
def step(t0,g=.3,f=95,pan=0):t=T(.16);put(fx,np.sin(2*np.pi*f*t)*np.exp(-t*34)+.35*bp(rn(len(t)),300,2400)*np.exp(-t*70),t0,g,pan)
def ding(t0,g=.3):put(fx,vib2(84,1.6),t0,g);put(fx,vib2(80,1.8),t0+.28,g*.9)
def slide(t0,d,g=.2):x=bp(rn(int(d*SR)),180,1500,1);put(fx,fade(x*(1+.3*np.sin(2*np.pi*13*T(d))),.08),t0,g);put(fx,clunk(),t0+d-.03,g*1.3)
# water: small slaps against the edge, for as long as you are in it
for q in(0,1):
    w=bp(rn(N),260,1500,1)*np.clip(1+lp(rn(N),1.1)*230,0,2.6);bed[:,q]+=w*.030*np.interp(zs,[0,35.2,35.6,56.8,58,60.3,60.6,66],[1,1,.35,.30,.95,.95,.30,.25])
def bows(L,g=.070):
    for a0,b0,ms in L:
        for i,m in enumerate(ms):put(bed,bow(m,inv(b0)-inv(a0)+.2,min(.35,(inv(b0)-inv(a0))/4),.25,420),a0,g,(-.4,.4,0,.2)[i%4],mus=1)
def drip(t0,g=.2,f=700,pan=0):t=T(.13);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.1*t/.13))/SR)*np.exp(-t*30)*np.clip(t/.004,0,1),t0,g,pan)
def splash(t0,g=.4,d=.6,pan=0):
    t=T(d);put(fx,bp(rn(len(t)),350,5200,1)*np.exp(-t*(4.2/d))*np.clip(t/.02,0,1),t0,g,pan)
    for k in range(5):drip(t0+.10+.09*k+.03*R.random(),g*.25,500+500*R.random(),pan)
def under(t0,d,g):t=T(d);u=t/d;put(fx,lp(rn(len(t)),230)*3*np.sin(np.pi*u)**1.4+.5*np.sin(2*np.pi*np.cumsum(46+16*np.sin(np.pi*u))/SR)*np.sin(np.pi*u),t0,g)
put(fx,boom(40,1.6),0,.9);put(fx,vib2(88,.9),0.02,.10,mus=1)
for q in np.arange(.6,34,1.17):drip(q+.3*R.random(),.045,450+500*R.random(),R.uniform(-.6,.6))
bows([(0,2.35,(38,45,50)),(2.35,5,(38,44)),(5,7,(39,45)),(7,9.7,(36,43,44))])
splash(5.35,.10,.4);creak(7.75,.05,240,.6);breath(8.5,.7,.16)
bows([(9.7,11.9,(38,45,51))],.05)
for i,m in enumerate((50,57,62)):put(bed,glass(m,2.2,.3,1.0),12.0,.022,(-.4,.4,0)[i],mus=1)
splash(14.65,.22,.6);bows([(14.2,17.5,(40,46))],.06);heart(15.6,17.4,.85,.8)
# it does what it likes
put(fx,boom(34,2.2),17.6,1.35);under(17.5,2.3,.75)
for i,m in enumerate((50,51,56,57,63)):put(bed,bow(m,2.4,.12,.5,1700),17.6,.040,(-.6,.6,-.2,.3,0)[i],mus=1)
for k in range(9):creak(17.75+k*.17,.045,420-k*20,.2,(-.5,.5)[k%2])
bows([(20,24.4,(38,44)),(24.4,29.6,(39,45,51))],.06);heart(21.4,29.4,.78,.75)
breath(25.6,1.0,.26);splash(27.55,.20,.5,.3);drip(27.9,.16,600,.3)
under(30.0,2.2,.55);put(fx,boom(36,1.6),30.15,.8);bows([(29.6,32.6,(41,47,53,54))])
heart(30.0,35.1,.42,.85)
for k in range(7):splash(32.72+k*.37,.28,.45,(-.35,.35)[k%2])
under(33.2,2.1,.7)
for i,m in enumerate((51,57,63)):put(bed,bow(m,2.6,1.9,.12,1500),32.7,.050,(-.5,.5,0)[i],mus=1)
splash(35.2,.65,.9);breath(35.5,1.0,.42);breath(36.6,1.1,.30)
for k in range(9):drip(35.6+k*.36,.10,500+300*R.random(),R.uniform(-.4,.4))
for i,m in enumerate((50,57,62,66)):put(bed,glass(m,2.6,.5,1.2),36.6,.020,(-.4,.4,-.1,.2)[i],mus=1)
bows([(39.0,42.4,(38,44,45)),(42.4,43.85,(38,44))],.06);heart(40.6,43.8,.85,.75)
put(fx,boom(33,2.4),43.9,1.35);under(43.8,2.2,.6)
for i,m in enumerate((50,51,56,57,63)):put(bed,bow(m,3.5,.12,.1,1700),43.9,.036,(-.6,.6,-.2,.3,0)[i],mus=1)
for k in range(12):creak(44.0+k*.17,.05,430-k*18,.2,(-.5,.5)[k%2])
put(fx,boom(30,1.6),46.12,1.5);put(fx,vib2(94,.9),46.12,.12,mus=1);heart(44.6,54.6,.44,.75)
def step(t0,g=.3,f=95,pan=0):t=T(.16);put(fx,np.sin(2*np.pi*f*t)*np.exp(-t*34)+.35*bp(rn(len(t)),300,2400)*np.exp(-t*70),t0,g,pan)
bows([(47.2,50.6,(39,45,51)),(50.6,52.6,(41,47,53,54)),(52.6,55.9,(38,44,50))])
t=T(.75);put(fx,bp(rn(len(t)),300,1800)*(t/.75)**2*np.clip((.75-t)/.05,0,1),51.0,.40);under(51.1,1.6,.6);step(51.75,.6,80,.3);step(51.9,.4,90,.3);breath(52.1,.8,.30)
for k in range(14):creak(52.5+k*.23,.04,460-k*14,.2,(-.5,.1)[k%2])   # it scratches at the edge of the shade
t=T(1.5);u=t/1.5;put(fx,bp(rn(len(t)),500,6000,1)*np.sin(np.pi*u**.6)**2*(.6+.4*np.sign(np.sin(2*np.pi*(30-14*u)*t))),55.85,.32);put(fx,boom(38,1.4),55.9,.8)
for k,m in enumerate((74,71,67,62)):put(fx,vib2(m,1.2),56.0+k*.13,.05,mus=1)
# the pool comes back: birds, water, a major chord
def chirp(t0,g,f=3200,pan=0):
    for k in range(3):t=T(.09);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*t/.09)))/SR)*np.sin(np.pi*t/.09)**2,t0+k*.13,g,pan)
for q,f,p_ in((57.9,3100,-.6),(58.7,3700,.5),(59.4,2900,-.3),(59.9,3500,.7)):chirp(q,.045,f,p_)
splash(58.3,.16,.7,-.6);splash(59.5,.14,.7,.6)
for i,m in enumerate((50,57,62,66,69)):put(bed,glass(m,3.0,.5,1.0),57.5,.022,(-.4,.4,-.1,.2,0)[i],mus=1)
# evening: crickets, your steps, and nothing beside them
t=T(5.2);put(bed,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*17*t)>0)*(np.sin(2*np.pi*1.4*t)>-.1)*env(t,.5,.3,5.2),60.4,.010)
for k in range(6):step(60.75+k*.604,.32,95,(-.1,.1)[k%2])
bows([(60.4,65.5,(38,45,50))],.055);bows([(63.9,65.5,(51,56))],.05);put(fx,boom(33,1.6),64.3,1.1)
for i,m in enumerate((62,68)):put(bed,glass(m,1.6,.1,.6),64.3,.03,(-.4,.4)[i],mus=1)
n=int(1.5*SR);ir=np.stack([lp(rn(n),3400)*np.exp(-np.arange(n)/SR*4.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.016*SR)]=0
def wet(B,g,cuts=()):
    y=np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
    for q in cuts:k=int(q*SR);y[k:k+int(.6*SR)]*=np.linspace(0,1,int(.6*SR))[:len(y)-k,None]
    return B+g*y
bed=wet(bed,.35);fx=wet(fx,.28)
if os.environ.get('FX','real')=='real':   # recorded effects from poo_sfx.py
    bed=sf.read('poo/amb.wav')[0][:N];fx=sf.read('poo/fxr.wav')[0][:N];bed=np.pad(bed,((0,N-len(bed)),(0,0)))*1.25;fx=np.pad(fx,((0,N-len(fx)),(0,0)));fx=fx+.12*np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
mu=np.zeros((N,2))
if MUS.endswith('.wav'):
    x,_=sf.read(MUS);x=x if x.ndim==2 else np.stack([x,x],1);x=x[:N];mu[:len(x)]=x;mu/=np.sqrt((mu**2).mean());mu*=float(os.environ.get('MG','.05'))
# ---- the voice: clean, and through the old microphone only when something is realized
def kw(x):   # loudness as the ear weighs it (BS.1770)
    s1=[[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585],[1,-2,1,1,-1.99004745483398,.99007225036621]];return np.sqrt((sosfilt(np.array(s1),x)**2).mean()+1e-12)
def oldmic(x,w,soft=0):   # the words stay clear because the dirt goes UNDER the filtered voice, band by band; drive over the whole voice made half the words unreadable
    x=x/(np.sqrt((x[np.abs(x)>.25*np.abs(x).max()]**2).mean())+1e-9);n=len(x);t=np.arange(n)/SR;x=np.interp(t+.0006*np.sin(2*np.pi*.9*t)+.00006*np.sin(2*np.pi*6.3*t),t,x)
    e=np.sqrt(np.maximum(lp(x**2,20),0))+1e-5;x=x*np.minimum(e**-(.10+.12*w),2.6)*np.clip((e-.006)/.010,0,1)   # an old microphone has little loud and little soft
    lo,hi=270+180*w-60*soft,4100-1400*w+900*soft;y=bp(x,lo,hi,2);q=lo;dirt=0
    for f in(900,1900,hi):b=bp(y,q,f,2);r=np.sqrt((b**2).mean())+1e-9;d=1+1.2*w;dirt=dirt+(np.tanh(d*b/r+.25)-np.tanh(.25))*r/np.tanh(d)*.8;q=f
    m=(.20+.25*w)*(1-.6*soft);y=bp((1-m)*y+m*dirt,lo*.95,hi*1.06,2);y=y+(.45+.40*w)*bp(y,950,1500,1)+.35*bp(y,2100,2700,1)
    for dl,g in((.0021,.34),(.0047,-.20)):k=int(dl*SR);y[k:]+=g*y[:-k]   # the small wooden box round the speaker
    return y

WEAR={'8':.42,'10':.25,'18':.48,'20':.22,'30':.45};SOFT={'8':2,'10':2,'18':2.5,'20':2,'30':2.5};KEY={'18':.14}
v,_=sf.read('poo/voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean())
v0=v.copy();om=np.zeros(N);ok=np.zeros(N);off=int(C['off']*SR)
for ln,w in WEAR.items():
    i=max(0,int(a(ln)*SR));j=int(b(ln)*SR);seg=v0[i:j].copy();y=fade(oldmic(np.pad(seg,(0,int(.05*SR))),w,int(ln in SOFT))[:len(seg)],.006);y*=kw(seg)/kw(y)*10**(SOFT.get(ln,.8)/20);v[i:j]=y;om[i:j]=1
    if ln in KEY:
        ok[i:j]=1
        for r_ in(1,2,3):o=int(.145*r_*SR);L=max(0,min(len(y),off-i-o,N-i-o));v[i+o:i+o+L]+=bp(y,600,2400)[:L]*KEY[ln]*.55**(r_-1)
k=int(.10*SR);sm=lambda x:np.convolve(x,np.ones(k)/k,'same');om=sm(om);ok=sm(ok)
for ln in('1','13','14'):i,j=int(a(ln)*SR),int(b(ln)*SR);v[i:j]*=10**(2/20)
i=np.zeros(N);h=R.random(N)<30/SR;i[h]=R.standard_normal(h.sum());h=bp(R.standard_normal(N),420,3300,1);h/=np.sqrt((h**2).mean());lv=np.sqrt((v0[np.abs(v0)>.01]**2).mean());mic=(bp(i,700,3200,1)*2.4+h*.030)*lv*.6*om
vr=np.stack([fftconvolve(v*(1-.5*ok),ir[:,c])[:N] for c in(0,1)],1)
from scipy.signal import sosfiltfilt
from scipy.ndimage import maximum_filter1d
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));pr=maximum_filter1d(np.clip(e/.030,0,1),int(.34*SR));k=int(.20*SR);pr=np.convolve(pr,np.ones(k)/k,'same');tight=np.convolve(np.clip(e/.030,0,1),np.ones(int(.07*SR))/int(.07*SR),'same')
bed*=.80*(1-.70*pr)[:,None];fx*=.66*(1-.60*tight)[:,None]
mid=lambda B:np.stack([sosfiltfilt(butter(1,[300,4200],'band',fs=SR,output='sos'),B[:,c]) for c in(0,1)],1);pk=(.40*pr)[:,None]
for B in(bed,fx):B-=mid(B)*pk
mu*=(1-.45*pr)[:,None];mu-=mid(mu)*pk
mix=bed+fx+mu+v[:,None]+vr*.05+mic[:,None];mix=np.tanh(mix*1.25)/1.25;f=int(.004*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix*=.89/np.abs(mix).max();sf.write(OUT,mix,SR);sf.write('poo/v_clean.wav',v0,SR);sf.write('poo/v_mic.wav',v+mic,SR)
P=lambda x:bp(x,300,4000);b2=(bed+fx+mu).mean(1)+mic;print('voice over bed, dB:')
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((P(v)[i:j]**2).mean())/np.sqrt((P(b2)[i:j]**2).mean())),1),end=' | ')
cs=sorted(C.items(),key=lambda q:q[1]);print();print('level per part dB',{k:round(20*np.log10(np.sqrt((mix[int(t*SR):int((cs+[('',D)])[i+1][1]*SR)]**2).mean()+1e-12))) for i,(k,t) in enumerate(cs) if (cs+[('',D)])[i+1][1]-t>.05})
