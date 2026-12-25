# Score and effects for "The House Was Cheap", all synthesized: a cheerful shopping-channel waltz from a small TV speaker that sags, then static, then nothing but a breath that is not yours. -> house/mix.wav
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('house/timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(12);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e']
C={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'T=\{(.*?)\}',open('film/house_film.js').read()).group(1))}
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

# ---- the waltz. Beat .575 s, so every photo of the house lasts one bar
BT=.575;B0=.545;CH=[(48,(64,67,71)),(45,(64,67,72)),(50,(65,69,72)),(43,(65,69,71)),(48,(64,67,71)),(45,(61,67,69)),(50,(65,69,72)),(43,(65,68,71))]
ML=[[(0,79,1),(1,76,.5),(1.5,77,.5),(2,79,1)],[(0,84,1.5),(1.5,83,.5),(2,81,1)],[(0,81,1),(1,77,.5),(1.5,79,.5),(2,81,1)],[(0,83,1.5),(1.5,81,.5),(2,79,1)],[(0,79,1),(1,84,.5),(1.5,83,.5),(2,84,1)],[(0,85,1.5),(1.5,81,.5),(2,79,1)],[(0,77,1),(1,81,.5),(1.5,80,.5),(2,81,1)],[(0,80,3)]]
def waltz(bars,k0=0,mel=1,sh=1):
    y=np.zeros(int((bars*3+2)*BT*SR)+SR)
    def p(x,t,g):i=int(t*SR);y[i:i+len(x)]+=x[:len(y)-i]*g
    for q in range(bars):
        ro,tr=CH[(q+k0)%8];t0=q*3*BT;p(bass(ro,.55),t0,.34)
        for j in (1,2):
            for m in tr:p(ep(m,.42),t0+j*BT,.105)
        for j in range(6):
            if sh:p(shk(),t0+j*BT/2,.05 if j%2 else .085)
        if mel:
            for s,m,l in ML[(q+k0)%8]:p(flute(m,l*BT*.93),t0+s*BT,.15);p(vib(m-12 if m>84 else m,1.0),t0+s*BT,.075)
    return y
def warp(y,t,rate):  # tape speed: rate(t) sampled at output times
    pos=np.cumsum(np.interp(np.arange(int(t[-1]*SR))/SR,t,rate));pos=pos[pos<len(y)-2];i=pos.astype(int);f=pos-i;return y[i]*(1-f)+y[i+1]*f
pk=np.zeros(int(B0*SR));[pk.__setitem__(slice(int(t*SR),int(t*SR)+len(x)),pk[int(t*SR):int(t*SR)+len(x)]+x[:len(pk)-int(t*SR)]) for t,x in ((0.0,flute(76,.26)*.15),(.29,flute(77,.24)*.15))]
W=np.concatenate([pk,waltz(9)]);tt=np.arange(0,C['call']+.02,.02);wow=1+.0035*np.sin(2*np.pi*.9*tt)+.010*np.clip((tt-7.4)/6,0,1)*np.sin(2*np.pi*1.7*tt)
wow*=1-.055*np.clip((tt-11.2)/1.0,0,1)-.24*np.clip((tt-12.6)/1.7,0,1)**1.6   # the tape sags while you look at his face
put(tvb,fade(warp(W,tt,wow),.01)[:int(C['call']*SR)],0,1.0)
# till bell, wipes, numbers
def bell(f=2093,d=.9):t=T(d);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.5*t)+.3*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*6)
q=LN['1b']['w'][4][1]-.10;put(tvb,click(),q,.8);put(tvb,bell(),q+.05,.17);put(tvb,bell(2637),q+.13,.15)
def harp(ms,st,d=.7,g=1):
    y=np.zeros(int((len(ms)*st+d)*SR)+10)
    for k,m in enumerate(ms):x=vib(m,d);i=int(k*st*SR);y[i:i+len(x)]+=x*g
    return y
put(tvb,harp([72,76,79,84,88,91,96],.036),C['k']-.02,.13);put(tvb,bp(rn(int(.3*SR)),900,4200)*np.sin(np.pi*T(.3)/.3)**2,C['l'],.35);put(tvb,harp([84,88,91],.05),C['b'],.16);put(tvb,harp([79,78,77,76,75,74,73],.045),C['d'],.12)
for c in ('k','l','b','d'):put(tvb,click(),C[c]+.20,.35)
put(tvb,click(),2.62,.35)
# the opening: a hit under his face, and the air of the camera pulling back
put(fx,boom(46,.9),.0,.55)
for i,m in enumerate((50,51,57)):put(bed,bow(m,2.0,.02,1.4,900),.0,.045,(-.5,.5,0)[i])
t=T(.50);put(fx,bp(rn(len(t)),300,2600)*np.sin(np.pi*t/.5)**2,C['p0']-.03,.20)
# the snap zoom
t=T(.40);put(bed,lp(rn(len(t)),900)*(t/.40)**3,C['zoom']-.36,.40);put(fx,boom(48,.8),C['zoom']+.08,.50)
for i,m in enumerate((50,51,57)):put(bed,bow(m,1.5,.02,1.2,900),C['zoom']+.06,.05,(-.5,.5,0)[i])
for i,m in enumerate((38,39)):put(bed,bow(m,C['call']-12.0,1.8,.04,420),12.0,.085,(-.4,.4)[i])
put(bed,glass(87,2.0,1.8,.05),C['call']-2.0,.016)

# ---- the call
shot(C['call']-.03,.16,.40)
def ring(d):t=T(d);return fade(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t),.02)
put(tvb,ring(1.30),C['call']+.10,.16);put(fx,click(),C['grid']-.28,.40,.3);put(fx,clunk(),C['grid']-.26,.20,.3)
for m in(26,33):put(bed,bow(m,C['grid']-C['call']+.3,.4,.3,260),C['call'],.055)
# ---- the five photos
shot(C['grid']-.03,.14,.36)
for k,(t0,m) in enumerate(zip((16.36,16.66,16.94,17.22,17.55),(72,76,79,83,84))):put(tvb,vib(m,.9),t0,.24);put(fx,click(),t0,.16,-.3+.15*k)
for k in range(5):put(fx,boom(46,.45),16.9+k*.86,.18+.03*k);put(fx,boom(42,.4),17.14+k*.86,.12+.02*k)
for i,m in enumerate((38,45)):put(bed,bow(m,C['st']-C['grid'],1.2,.05,330),C['grid'],.06,(-.3,.3)[i])
x=hiss(C['six']-18.95+.1);u=np.linspace(0,1,len(x));put(fx,fade(x*(.35+.65*u),.01),18.95,.085)   # the sixth cell is on, and empty
put(fx,boom(40,1.4),LN['6c']['w'][5][1]-.02,.70);t=T(C['st']-C['six']+.02);u=t/t[-1];put(fx,bp(rn(len(t)),200,2600)*u**2.2,C['six'],.42)
# ---- tonight: one more layer in every photo
def heart(t0,t1,r0,r1,g):
    t=t0
    while t<t1:put(fx,boom(47,.42),t,g);put(fx,boom(42,.36),t+.20,g*.62);t+=60/np.interp(t,[t0,t1],[r0,r1])
heart(C['st']+.30,C['yo']-.1,74,112,.30)
z=T(C['yo']-C['st']);put(fx,fade(hiss(len(z)/SR,300,5200)[:len(z)]*np.interp(z+C['st'],[C['st'],C['yo']],[.35,1]),.02),C['st'],.036);put(bed,fade(np.sin(2*np.pi*60*z)+.5*np.sin(2*np.pi*120*z)+.2*np.sin(2*np.pi*180*z),.03),C['st'],.035)
for k,(c,nx,ms,f,g) in enumerate((('st','dr',(38,50),40,.80),('dr','sr',(38,51,57),37,.90),('sr','yo',(38,51,57,58),34,1.0))):
    d=C[nx]-C[c];put(fx,boom(f,1.9),C[c],g);shot(C[c]-.05,.30,.55)
    for i,m in enumerate(ms):put(bed,fade(bow(m,d+.2,.06,.18,420+260*k),.01),C[c],.080,(-.5,.5,-.2,.3)[i])
for i,(m,rs) in enumerate(((69,1.0),(70,2.0),(81,3.0))):t=T(C['yo']-C['sr']);u=t/t[-1];ph=np.cumsum(hz(m)*2**(rs*u**1.5/12))/SR;put(bed,np.sin(2*np.pi*ph)*u**1.6*np.clip((t[-1]-t)/.03,0,1),C['sr'],.030,(-.6,.6,0)[i])
gh=waltz(3,1,1,0);gh=lp(warp(gh,np.array([0,7.2]),np.array([.47,.40])),1500);put(bed,fade(gh[:int((C['yo']-C['st']-.1)*SR)],.3),C['st']+.1,.10,.4)   # the waltz, half as fast, from another room
# ---- photo nine: static, then the sound of your own room
yb=LN['8a']['w'][2][1];x=hiss(yb+.12-C['yo']);put(fx,fade(x,.02)*np.interp(T(len(x)/SR)+C['yo'],[C['yo'],28.2,28.85,yb+.12],[1,.42,.34,.0]),C['yo'],.27);put(fx,boom(31,2.2),yb-.02,1.0)
z=T(C['off']-yb);put(bed,fade(np.sin(2*np.pi*60*z)+.45*np.sin(2*np.pi*120*z)+.25*np.sin(2*np.pi*240*z),.04),yb,.040);put(bed,fade(bp(rn(len(z)),150,900),.05),yb,.018)
for k in range(12):
    q=yb+.45+k*.62
    if q<C['off']-.1 and not C['look']<q<C['wide']:put(fx,click(),q,.10 if k%2 else .13,.5)   # a clock in the room
for i in(0,1):put(tvb,fade(np.sin(2*np.pi*1000*T(.075)),.006),C['live']+i*.13,.20)
t=T(C['look']-C['live']);u=t/t[-1]   # the picture sees itself: feedback
for i,(f0,r) in enumerate(((523,1.0),(526.5,1.6),(1046,2.2))):ph=np.cumsum(f0*2**(r*u/12))/SR;put(bed,np.sin(2*np.pi*ph)*u**1.4*np.clip((t[-1]-t)/.05,0,1),C['live'],(.040,.040,.016)[i],(-.5,.5,0)[i])
t=T(.75);put(fx,bp(rn(len(t)),500,3200)*np.sin(np.pi*t/.75)**2*(.6+.4*np.sin(2*np.pi*9*t)),30.95,.060,.3)   # your sleeve
for k in range(3):q=C['look']+k*.60;t=T(.20);put(fx,bp(np.sign(np.sin(2*np.pi*(180+420*t/.2)*t)),200,3000)*np.sin(np.pi*t/.2),q,.075,(-.6,.6,.4)[k]);put(fx,click(),q+.18,.40,(-.6,.6,.4)[k]);shot(q+.02,.10,.15)
shot(C['wide']-.03,.18,.30)
for i,m in enumerate((26,38,39)):put(bed,bow(m,C['off']-C['wide']-.1,1.2,.03,380),C['wide']+.1,.075,(0,-.4,.4)[i])
for k,j in enumerate(('j1','j2','j3')):shot(C[j]-.05,.26,.55+.10*k);put(fx,boom(44-4*k,1.0),C[j],.60+.16*k);put(bed,fade(bow(50+3*k,C['off']-C[j],.02,.02,1500),.01),C[j],.055+.02*k,(-.5,.5,0)[k])
heart(C['wide']+.55,C['off']-.05,104,150,.26)
# ---- off
t=T(.62);ph=np.cumsum(60+7600*np.exp(-t*15))/SR;put(fx,clunk(),C['off']-.03,.95);put(fx,np.sin(2*np.pi*ph)*np.exp(-t*5.5),C['off'],.22);put(fx,boom(52,.6),C['off'],.75)
t0=C['off']+.35;d=C['on']-t0;t=T(d);put(bed,fade(lp(rn(len(t)),180),.2),t0,.030)
for q in np.cumsum(np.array([.10,.13,.09,.22,.31,.18,.52,.44,.83])):put(fx,click(),t0+q,.10*float(np.exp(-q*.6)),.2)   # the glass cools
def breath(t0,d,g):t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1300)*.45;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.80*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
breath(37.78,1.55,.26);breath(39.42,1.55,.42)
for m in(24,31):put(bed,bow(m,C['on']-38.6,1.0,.05,200),38.6,.11)
put(bed,glass(80,C['on']-38.7,.9,.04),38.7,.012,-.5);put(bed,glass(81,C['on']-38.7,1.1,.04),38.7,.012,.5)
# ---- and on again, by itself
put(fx,clunk(),C['on']-.10,.85);put(fx,boom(58,.5),C['on']+.05,.55);x=hiss(.50);put(fx,fade(x*np.linspace(1,.0,len(x))**1.2,.01),C['on']+.06,.42)
bar1=D+B0-3*BT;y=waltz(3,2);k0=3*BT-(bar1-(C['on']+.24));put(tvb,fade(y[int(k0*SR):],.02)[:int((D-C['on']-.24)*SR)],C['on']+.24,1.0);put(tvb,harp([72,76,79,84,88,91,96],.036),C['on']+.62,.13);put(tvb,bell(),C['on']+.72,.15);put(tvb,bell(2637),C['on']+.80,.13)
t=T(.36);put(bed,lp(rn(len(t)),900)*(t/.36)**3,C['win']-.26,.30);put(fx,boom(46,.9),C['win']+.12,.55)
for i,m in enumerate((50,51,57)):put(bed,bow(m,1.2,.02,.9,900),C['win']+.10,.06,(-.5,.5,0)[i])
# ---- the small speaker, the room, the voice
tv=tvb[:N];tv=bp(tv,230,4600);tv=np.tanh(tv*1.7)/1.7;tv+=.22*bp(tv,900,1500);hum=fade(np.sin(2*np.pi*120*T(C['call']))*.010+bp(rn(int(C['call']*SR)),800,6000)*.0045,.01);tv[:len(hum)]+=hum
n=int(1.5*SR);ir=np.stack([lp(rn(n),3400)*np.exp(-np.arange(n)/SR*4.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.016*SR)]=0
wet=lambda B,g:B+g*np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
tv2=wet(np.stack([tv,tv],1),.10);bed=wet(bed,.35);fx=wet(fx,.20)
# ---- the old microphone (user, 2026-12-25). In this film ALL the voice comes out of the television, and the set wears out: WEAR = how old each line sounds. KEY = the moments you realize something: narrower, dirtier, and the last word hangs in the speaker
from scipy.signal import sosfiltfilt
R2=np.random.default_rng(77)
WEAR={'1a':.25,'1b':.28,'1c':.62,'2a':.32,'3a':.34,'4a':.36,'5a':.45,'6a':.40,'6b':.42,'6c':.78,'7a':.50,'7b':.56,'7c':.62,'8a':.85,'8b':.80,'9a':.55,'10a':.90};KEY={'1c':.20,'6c':.24,'8a':.26,'8b':.26,'10a':.26};SOFT={'9a':2.5,'10a':3.0}   # whispered lines: a whisper is nearly noise, so it keeps more treble, gets less dirt and a few dB more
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
v,_=sf.read('house/voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean());
v0=v.copy();v=np.zeros(N);om=np.zeros(N);ok=np.zeros(N);off=int(C['off']*SR);lv=np.sqrt((v0[np.abs(v0)>.01]**2).mean());old=[(0,.25)]
for ln,w in WEAR.items():
    i=max(0,int((a(ln)-.05)*SR));j=int((b(ln)+.07)*SR);seg=v0[i:j].copy();y=fade(oldmic(np.pad(seg,(0,int(.05*SR))),w,int(ln in SOFT))[:len(seg)],.006);p,q=int(.05*SR),len(seg)-int(.07*SR);y*=kw(seg[p:q])/kw(y[p:q])*10**(SOFT.get(ln,1.0 if ln in KEY else .5)/20);v[i:j]+=y
    old+=[(a(ln)-.08,w),(b(ln)+.10,w)];om[i:j]=1
    if ln in KEY:
        ok[i:j]=1;lw=b(ln)-a(ln)-.05
        for r in(1,2,3):o=int(.145*r*SR);L=min(len(y),off-i-o);v[i+o:i+o+L]+=bp(y,600,2400)[:L]*KEY[ln]*.55**(r-1)*np.clip((np.arange(L)/SR-lw)/.05,0,1)*np.clip((L-np.arange(L))/(.003*SR),0,1)
        tk=T(.03);tk=bp(R2.standard_normal(len(tk)),900,3000)*np.exp(-tk*300);k=i-int(.03*SR);v[k:k+len(tk)]+=tk*.012
# the open microphone: hiss, crackle and a little mains hum, from the first frame until the set is switched off
tt=np.arange(N)/SR;wr=np.interp(tt,*zip(*sorted(old)));k=int(.10*SR);sm=lambda x:np.convolve(x,np.ones(k)/k,'same');om=sm(om);ok=sm(ok)
qt=np.interp(tt,*zip(*sorted(q for ln in WEAR for g in [.45 if ln in SOFT else 1] for q in((a(ln)-.25,1),(a(ln)-.08,g),(b(ln)+.02,g),(b(ln)+.25,1)))))   # and the crackle steps back while it whispers
i=np.zeros(N);h=R2.random(N)<(10+34*wr)/SR;i[h]=R2.standard_normal(h.sum())*(1+2.2*(R2.random(h.sum())<.12));h=bp(R2.standard_normal(N),420,3300,1);h/=np.sqrt((h**2).mean())
mic=(bp(i,700,3200,1)*2.4+h*.030+.016*np.sin(2*np.pi*120*tt))*lv*(.30+.70*wr)*(.45+.30*om+.35*ok)*qt;mic[off:]=0
vr=np.stack([fftconvolve(v*(1-.5*ok),ir[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));duck=1-np.clip(e/.035,0,1)*.70;k=int(.16*SR);duck=np.convolve(duck,np.ones(k)/k,'same')
from scipy.ndimage import maximum_filter1d
pr=maximum_filter1d(np.clip(e/.030,0,1),int(.34*SR));k=int(.20*SR);pr=np.convolve(pr,np.ones(k)/k,'same')   # the voice is talking (held through the little gaps, so the music does not pump)
tv2*=.62*(1-.80*pr)[:,None];bed*=.80*(1-.72*pr)[:,None]
tight=np.convolve(np.clip(e/.030,0,1),np.ones(int(.07*SR))/int(.07*SR),'same');fx*=.66*(1-.62*tight)[:,None]
# a pocket in the background, only where the voice lives (300-4200 Hz): the low hits stay
mid=lambda B:np.stack([sosfiltfilt(butter(1,[300,4200],'band',fs=SR,output='sos'),B[:,c]) for c in(0,1)],1);pk=(.34*om+.18*ok)[:,None]
tv2*=(1-.18*om-.36*ok)[:,None];bed-=mid(bed)*pk;fx-=mid(fx)*pk
mix=tv2+bed+fx+v[:,None]+vr*.05+mic[:,None]
mix=np.tanh(mix*1.25)/1.25;f=int(.004*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix*=.89/np.abs(mix).max();sf.write('house/mix.wav',mix,SR)
P=lambda x:bp(x,300,4000);b2=(tv2+bed+fx).mean(1)+mic;sf.write('house/v_clean.wav',v0,SR);sf.write('house/v_mic.wav',v+mic,SR);print('voice over bed, dB:')
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((P(v)[i:j]**2).mean())/np.sqrt((P(b2)[i:j]**2).mean())),1),end=' | ')
cs=sorted(C.items(),key=lambda q:q[1]);print();print('level per part dB',{k:round(20*np.log10(np.sqrt((mix[int(t*SR):int((cs+[('',D)])[i+1][1]*SR)]**2).mean()+1e-12))) for i,(k,t) in enumerate(cs) if (cs+[('',D)])[i+1][1]-t>.05})
