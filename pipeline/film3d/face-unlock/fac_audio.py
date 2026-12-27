# Score and effects for "Face Unlock", all synthesized: wind, a cable that ticks over its wheels, and a drone that climbs until the top, then turns. -> fac/mix.wav
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('fac/timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(12);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e']
C={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'T=\{(.*?)\}',open('film/fac_film.js').read()).group(1))}
tvb=np.zeros(N+SR*2);bed=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*SR))/SR;rn=lambda n:R.standard_normal(n)
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(B,x,t,g=1,pan=0):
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
C['off']=C['end']
r_=np.random.default_rng(8)
z=np.arange(N)/SR
for q in(0,1):
    w=rn(N);g=np.clip(1+lp(rn(N),.6)*260,.25,2.2);w=bp(w,180,620,1)*g+.35*bp(w,700,1500,1)*np.clip(1+lp(rn(N),.9)*200,0,2.4);bed[:,q]+=w*.050*np.interp(z,[0,9.3,11.5,11.7,D],[.16,.16,.10,.22,.3])
p=2*np.pi*52*z;m=np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p+.5);bed+=(lp(m,190)*.036*np.interp(z,[0,5.3,9.3,11.4,11.5,11.7,D],[.7,.8,.9,1.2,.1,1.2,1.4]))[:,None]
def creak(t0,g,f=520,d=.55,pan=0):t=T(d);u=t/d;ph=np.cumsum(f*(1+.35*np.sin(np.pi*u))+30*np.sin(2*np.pi*17*t))/SR;x=(2*(ph%1)-1);x=bp(x,500,2600)*(.5+.5*np.sign(np.sin(2*np.pi*(38+20*u)*t)))*np.sin(np.pi*u)**1.2;put(fx,lp(x,3000),t0,g,pan)
def swell(t1,d=.4,g=.4):t=T(d);put(bed,lp(rn(len(t)),1000)*(t/d)**3,t1-d,g)
def buzz(t0,g=1):
    for o in(0,.30):t=T(.21);x=np.tanh(2.2*np.sin(2*np.pi*158*t)+.8*np.sin(2*np.pi*316*t))*env(t,.008,.03,.21);put(fx,lp(x,1400),t0+o,.34*g)
    put(fx,vib2(88,.5),t0+.02,.13*g);put(fx,vib2(93,.7),t0+.12,.13*g)
def breath(t0,d,g):t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1300)*.45;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.80*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
def heart(a0,b0,st,g=1):
    q=a0
    while q<b0:
        for o,h in((0,.45),(.16,.30)):t=T(.2);put(fx,np.sin(2*np.pi*(58*t+3*(1-np.exp(-t*30))/3))*np.exp(-t*20),q+o,h*g)
        q+=st
def unlock(t0,g=1):put(fx,click(),t0,.5*g);put(fx,vib2(88,.6),t0+.03,.20*g);put(fx,vib2(95,.8),t0+.12,.20*g)
unlock(.02,1.1);buzz(.24,.6);put(fx,boom(40,1.6),.02,.9)
for q in np.arange(0,11.4,1.0):t=T(.03);put(fx,bp(rn(len(t)),1800,5200)*np.exp(-t*260),q+.5,.16,.35);put(fx,bp(rn(len(t)),1200,3600)*np.exp(-t*260),q+1.0,.10,.35)
st=[(0,C['eyes'],(38,45)),(C['eyes'],C['top'],(38,44,50)),(C['top'],C['look'],(39,45,46)),(C['look'],11.45,(40,46,52,53))]
for a0,b0,ms in st:
    for i,m in enumerate(ms):put(bed,bow(m,b0-a0+.25,.25,.30,420),a0,.075,(-.4,.4,0,.2)[i])
put(fx,boom(44,1.2),C['eyes'],.55);breath(3.0,1.0,.34);breath(4.5,.8,.30);put(fx,clunk(),C['top'],.35)
for q in np.arange(5.5,7.0,.375):put(fx,vib2(100,.09),q,.05)
unlock(7.08,1.0);creak(8.95,.11,300,.7,.2);creak(10.3,.15,240,.9,.1);heart(9.4,11.4,.55)
# the ceiling: everything holds its breath, then a cluster
swell(11.5,.6,.35);put(fx,boom(34,2.2),C['ceil'],1.25)
for i,m in enumerate((38,44,45,56,57,62,63)):put(bed,bow(m,C['end']-C['ceil'],.02,.05,1900),C['ceil'],.040,(-.6,.6,-.2,.3,0,.2,-.3)[i])
put(bed,glass(86,2.4,.05,.6),C['ceil'],.018);put(bed,glass(87,2.4,.05,.6),C['ceil'],.016)
for q in np.arange(12.95,13.35,.05):t=T(.045);put(fx,(bp(rn(len(t)),500,4600)*np.exp(-t*170)+.8*np.sin(2*np.pi*r_.uniform(170,420)*t)*np.exp(-t*120)),q,.26,.1)
swell(14.5,.42,1.2);t=T(.34);x=np.sin(2*np.pi*np.cumsum(300+1500*(t/.34)**2)/SR)+.6*bp(rn(len(t)),900,5000);put(fx,x*(t/.34)**2,14.17,.45);put(fx,boom(34,.12),14.46,1.2)
n=int(1.5*SR);ir=np.stack([lp(rn(n),3400)*np.exp(-np.arange(n)/SR*4.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.016*SR)]=0
def wet(B,g,cuts=()):
    y=np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
    for q in cuts:k=int(q*SR);y[k:k+int(.6*SR)]*=np.linspace(0,1,int(.6*SR))[:len(y)-k,None]
    return B+g*y
bed=wet(bed,.35);fx=wet(fx,.28)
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

WEAR={'4a':.60,'4b':.60};SOFT={'4a':2,'4b':2.5};KEY={'4b':.16}
v,_=sf.read('fac/voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean())
v0=v.copy();om=np.zeros(N);ok=np.zeros(N);off=int(C['off']*SR)
for ln,w in WEAR.items():
    i=max(0,int(a(ln)*SR));j=int(b(ln)*SR);seg=v0[i:j].copy();y=fade(oldmic(np.pad(seg,(0,int(.05*SR))),w,int(ln in SOFT))[:len(seg)],.006);y*=kw(seg)/kw(y)*10**(SOFT.get(ln,.8)/20);v[i:j]=y;om[i:j]=1
    if ln in KEY:
        ok[i:j]=1
        for r_ in(1,2,3):o=int(.145*r_*SR);L=min(len(y),off-i-o);v[i+o:i+o+L]+=bp(y,600,2400)[:L]*KEY[ln]*.55**(r_-1)
k=int(.10*SR);sm=lambda x:np.convolve(x,np.ones(k)/k,'same');om=sm(om);ok=sm(ok)
for ln in('1',):i,j=int(a(ln)*SR),int(b(ln)*SR);v[i:j]*=10**(2/20)
i=np.zeros(N);h=R.random(N)<30/SR;i[h]=R.standard_normal(h.sum());h=bp(R.standard_normal(N),420,3300,1);h/=np.sqrt((h**2).mean());lv=np.sqrt((v0[np.abs(v0)>.01]**2).mean());mic=(bp(i,700,3200,1)*2.4+h*.030)*lv*.6*om
vr=np.stack([fftconvolve(v*(1-.5*ok),ir[:,c])[:N] for c in(0,1)],1)
from scipy.signal import sosfiltfilt
from scipy.ndimage import maximum_filter1d
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));pr=maximum_filter1d(np.clip(e/.030,0,1),int(.34*SR));k=int(.20*SR);pr=np.convolve(pr,np.ones(k)/k,'same');tight=np.convolve(np.clip(e/.030,0,1),np.ones(int(.07*SR))/int(.07*SR),'same')
bed*=.80*(1-.70*pr)[:,None];fx*=.66*(1-.60*tight)[:,None]
mid=lambda B:np.stack([sosfiltfilt(butter(1,[300,4200],'band',fs=SR,output='sos'),B[:,c]) for c in(0,1)],1);pk=(.40*pr)[:,None]
for B in(bed,fx):B-=mid(B)*pk
mix=bed+fx+v[:,None]+vr*.05+mic[:,None];mix=np.tanh(mix*1.25)/1.25;f=int(.004*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix*=.89/np.abs(mix).max();sf.write('fac/mix.wav',mix,SR);sf.write('fac/v_clean.wav',v0,SR);sf.write('fac/v_mic.wav',v+mic,SR)
P=lambda x:bp(x,300,4000);b2=(bed+fx).mean(1)+mic;print('voice over bed, dB:')
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((P(v)[i:j]**2).mean())/np.sqrt((P(b2)[i:j]**2).mean())),1),end=' | ')
cs=sorted(C.items(),key=lambda q:q[1]);print();print('level per part dB',{k:round(20*np.log10(np.sqrt((mix[int(t*SR):int((cs+[('',D)])[i+1][1]*SR)]**2).mean()+1e-12))) for i,(k,t) in enumerate(cs) if (cs+[('',D)])[i+1][1]-t>.05})
