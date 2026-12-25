# Score and effects for "The Countdown", all synthesized: a street party, a clock that hurries, then silence. -> nye/mix.wav
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('nye/timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(12);LN=TL['lines'];a=lambda k:LN[k]['s'];b=lambda k:LN[k]['e']
C={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'T=\{(.*?)\}',open('film/nye_film.js').read()).group(1))}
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
out=np.zeros((N,2))   # everything that happens in the street: it goes behind a wall when you are inside
def puto(x,t,g=1,pan=0):put(out,x,t,g,pan)
# fireworks: the same instants as in the picture (nye_rooms.js, sky(): one every .44 s)
for q in range(8,80):
    t0=q*.44-4+.05
    if not 0<=t0<C['mid']-.2:continue
    r=np.random.default_rng(q);k=1.7 if t0>C['party']-.1 else 1;x=boom(52+r.random()*14,.9)*.5+0;puto(lp(x,700),t0,.20*k,r.uniform(-.7,.7));n=int(.9*SR);cr=np.zeros(n);h=r.random(n)<90/SR;cr[h]=r.standard_normal(h.sum());puto(bp(cr,1800,7000)*np.exp(-T(.9)[:n]*3.5),t0+.10,.35*k,r.uniform(-.8,.8))
# the crowd: many small voices (a vowel each), murmuring, then shouting the new year in
def voice(f0,d,F,r,br=.10):
    t=T(d);f=f0*(1+.012*np.sin(2*np.pi*(4.5+r.random())*t+r.random()*6)+.03*np.sin(2*np.pi*.7*t+r.random()*6));p=np.cumsum(f)/SR;x=2*(p%1)-1+br*3*r.standard_normal(len(t));return sum(bp(x,a*.90,a*1.10,1)*g for a,g in F)
A_=[(760,1),(1250,.6),(2600,.25)];O_=[(480,1),(850,.6),(2500,.12)];E_=[(420,.8),(1950,.5),(2600,.3)]
r=np.random.default_rng(5);mur=np.zeros((N,2))
for k in range(34):
    t0=r.uniform(0,C['mid']-.9);d=r.uniform(.25,.7);x=voice(r.choice([115,135,190,225,260])*r.uniform(.9,1.1),d,[A_,O_,E_][k%3],r)*env(T(d),.06,.15,d);put(mur,x,t0,.05,r.uniform(-.9,.9))
z=T(C['mid']);am=1+.4*lp(rn(len(z)),3)*40;put(mur,fade(bp(rn(len(z)),250,1800,1)*np.clip(am,.3,2),.2),0,.020)
out+=mur
d=C['mid']-C['party']
for k in range(46):
    a0=r.uniform(0,.22);L=d-a0;f0=r.choice([150,180,230,290,340])*r.uniform(.9,1.15);x=voice(f0,L,A_ if k%3 else E_,r,.2);u=T(L)/L;puto(x*np.clip(u/.12,0,1)*(1-.25*u),C['party']+a0,.042,r.uniform(-.9,.9))
for k in range(9):   # party horns
    t=T(.45);f=r.uniform(330,520);x=np.tanh(3*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*31*t)))*env(t,.02,.12,.45);puto(lp(x,2600),C['party']+r.uniform(.05,.95),.045,r.uniform(-.9,.9))
puto(boom(50,1.2),C['party'],.7)
t_=np.arange(N)/SR;ins=np.interp(t_,[0,17.24,17.34,C['party']-.04,C['party']+.02,D],[0,0,1,1,.0,.0])[:,None]   # the bolt: the street goes behind the door; at midnight you hear it all
o2=np.stack([lp(out[:,c],380,3) for c in(0,1)],1)*1.1;out=out*(1-ins)+o2*ins;cutk=int((C['mid']+.0)*SR);out[cutk-240:cutk]*=np.linspace(1,0,240)[:,None];out[cutk:]=0   # and then it stops, all at once
# the clock: faster and faster
def tick(k):t=T(.06);return (np.sin(2*np.pi*(2100 if k%2 else 1650)*t)*np.exp(-t*130)+.5*bp(rn(len(t)),1500,6000)*np.exp(-t*200))
q=.30;k=0
while q<C['party']-.15:
    put(fx,tick(k),q,.15+.10*q/C['party'],.25 if k%2 else -.25);q+=np.interp(q,[0,C['yell'],C['st'],C['party']],[.62,.50,.42,.20]);k+=1
# the drone under everything, a step higher after each number
st=[('s',0,C['win'],(38,45)),('a',C['win'],C['side'],(38,46)),('b',C['side'],C['door'],(39,46)),('c',C['door'],C['yell'],(40,47)),('d',C['yell'],C['lock'],(41,47,53)),('e',C['lock'],C['st'],(41,48)),('f',C['st'],C['mir'],(42,49,55)),('g',C['mir'],C['party'],(43,49,56))]
for _,a0,b0,ms in st:
    for i,m in enumerate(ms):put(bed,bow(m,b0-a0+.35,.25,.35,360),a0,.075,(-.4,.4,0)[i])
put(fx,boom(46,.9),0,.60)
for i,m in enumerate((50,51,57)):put(bed,bow(m,2.0,.02,1.4,900),0,.05,(-.5,.5,0)[i])
t=T(.30);put(bed,lp(rn(len(t)),900)*(t/.30)**3,C['hit']-.26,.35);put(fx,boom(44,1.1),C['hit']+.06,.75)
for i,m in enumerate((50,51,57)):put(bed,bow(m,1.5,.02,1.2,900),C['hit']+.06,.055,(-.5,.5,0)[i])
# the numbers: a hit, a bell and the bulbs buzzing on
for n_,(ln,c0,c1,m) in enumerate((('2a','win','side',74),('3a','side','door',75),('4a','door','yell',76),('7a','st','mir',78),('8b','mir','party',80))):
    w=a(ln)+.10 if ln!='8b' else LN['8b']['w'][0][1]-.03;w=LN[ln]['w'][0][1]-.03;put(fx,boom(46-2*n_,1.5),w,.62+.06*n_);put(fx,vib2(m,1.8),w,.10);put(fx,vib2(m+1,1.8),w,.07,.3)
    x=np.sign(np.sin(2*np.pi*120*T(C[c1]-w)));x=bp(x,900,4200)*(.35+.65*(R.random(len(x)//2400+1).repeat(2400)[:len(x)]>.12));x*=np.interp(T(len(x)/SR),[0,.5,.8],[1,.6,.25]);put(fx,fade(x,.006),w,.020)
    put(fx,click(),C[c0],.35);t=T(.22);put(fx,bp(rn(len(t)),400,3500)*np.sin(np.pi*t/.22)**2,C[c0]-.10,.16)
# steps, the slam and the bolt
for k,q in enumerate((15.80,16.02,16.24,16.46)):t=T(.12);put(fx,(np.sin(2*np.pi*95*t)*np.exp(-t*40)+.4*bp(rn(len(t)),300,2500)*np.exp(-t*60)),q,.45,(-.3,.3)[k%2])
put(fx,boom(70,.5),16.78,.75);put(fx,clunk(),16.78,.5);t=T(.17);put(fx,bp(rn(len(t)),900,4000)*(t/.17),17.09,.22);put(fx,clunk(),17.26,1.0)
# finger on the wet glass
t=T(.50);ph=np.cumsum(880+320*np.sin(np.pi*t/.5)+60*np.sin(2*np.pi*23*t))/SR;put(fx,np.sin(2*np.pi*ph)*np.sin(np.pi*t/.5)*.6+.5*bp(rn(len(t)),1500,5000)*np.sin(np.pi*t/.5),22.95,.035,-.3)
def breath(t0,d,g):t=T(d);u=t/d;x=bp(rn(len(t)),110,420)*1.6+bp(rn(len(t)),500,1300)*.45;put(bed,x*(np.sin(np.pi*np.clip(u/.45,0,1))**2+.80*np.sin(np.pi*np.clip((u-.52)/.48,0,1))**1.5),t0,g)
# ---- after midnight: nothing. One bulb hums, and somebody breathes
z=T(C['off']-C['mid']);put(bed,fade(lp(rn(len(z)),160)*1.0+.10*np.sin(2*np.pi*60*z),.25),C['mid'],.035);put(fx,lp(boom(38,2.0),200),C['mid'],.5)
put(bed,glass(88,C['look']-C['mid']-.3,1.6,.6),C['mid']+.6,.010)
for i in range(18):   # the turn: eighteen pairs of shoes at the same instant
    t=T(.10);put(fx,(np.sin(2*np.pi*r.uniform(80,120)*t)*np.exp(-t*50)+.5*bp(rn(len(t)),400,2800)*np.exp(-t*70)),C['turn']+r.uniform(-.012,.012),.13,r.uniform(-.9,.9))
put(fx,boom(40,1.8),C['turn'],.95)
for i,m in enumerate((38,50,51,56,57)):put(bed,bow(m,C['off']-C['turn'],.02,.05,900),C['turn'],.050,(0,-.5,.5,-.3,.3)[i])
breath(33.95,.95,.30);breath(35.0,.70,.28)
t=T(.42);put(bed,lp(rn(len(t)),1100)*(t/.42)**3,C['beh']-.40,.50);put(fx,boom(34,1.4),C['beh']+.02,1.1)
for i,m in enumerate((62,63,69,70,75)):put(bed,fade(bow(m,C['off']-C['beh'],.02,.02,2200),.01),C['beh'],.060,(-.6,.6,-.2,.3,0)[i])
fk=int(C['off']*SR);
for B in(bed,fx):B[fk-200:fk]*=np.linspace(1,0,200)[:,None];B[fk:]=0
# the logo: three notes on a music box, and he blinks
L0=C['off']+.42;put(fx,boom(56,.5),L0,.40)
for k,m in enumerate((76,79,75)):put(fx,vib2(m,1.3),L0+.05+.20*k,.20)
for q in(L0+.95,L0+1.10):put(fx,click(),q,.35)
n=int(1.5*SR);ir=np.stack([lp(rn(n),3400)*np.exp(-np.arange(n)/SR*4.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.016*SR)]=0
def wet(B,g,cuts=()):
    y=np.stack([fftconvolve(B[:,c],ir[:,c])[:N] for c in(0,1)],1)
    for q in cuts:k=int(q*SR);y[k:k+int(.6*SR)]*=np.linspace(0,1,int(.6*SR))[:len(y)-k,None]
    return B+g*y
out=wet(out,.25);k=int(C['mid']*SR);L=int(.35*SR);out[k:k+L]*=np.linspace(1,0,L)[:,None]**2;out[k+L:]=0
bed=wet(bed,.35);fx=wet(fx,.20);k=fk;L=int((.42)*SR);bed[k:k+L]*=np.linspace(.6,0,L)[:,None]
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

WEAR={'1b':.45,'8b':.75,'10a':.55,'11a':.65,'11b':.85};SOFT={'8b':2.5,'11a':1.5,'11b':2.5};KEY={'1b':.16,'8b':.24,'10a':.18,'11b':.26}
v,_=sf.read('nye/voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean())
v0=v.copy();om=np.zeros(N);ok=np.zeros(N);off=int(C['off']*SR)
for ln,w in WEAR.items():
    i=max(0,int(a(ln)*SR));j=int(b(ln)*SR);seg=v0[i:j].copy();y=fade(oldmic(np.pad(seg,(0,int(.05*SR))),w,int(ln in SOFT))[:len(seg)],.006);y*=kw(seg)/kw(y)*10**(SOFT.get(ln,.8)/20);v[i:j]=y;om[i:j]=1
    if ln in KEY:
        ok[i:j]=1
        for r_ in(1,2,3):o=int(.145*r_*SR);L=min(len(y),off-i-o);v[i+o:i+o+L]+=bp(y,600,2400)[:L]*KEY[ln]*.55**(r_-1)
v[off-200:off]*=np.linspace(1,0,200);v[off:]=0;k=int(.10*SR);sm=lambda x:np.convolve(x,np.ones(k)/k,'same');om=sm(om);ok=sm(ok)
for ln in('8a',):i,j=int(a(ln)*SR),int(b(ln)*SR);v[i:j]*=10**(2/20)
i=np.zeros(N);h=R.random(N)<30/SR;i[h]=R.standard_normal(h.sum());h=bp(R.standard_normal(N),420,3300,1);h/=np.sqrt((h**2).mean());lv=np.sqrt((v0[np.abs(v0)>.01]**2).mean());mic=(bp(i,700,3200,1)*2.4+h*.030)*lv*.6*om
vr=np.stack([fftconvolve(v*(1-.5*ok),ir[:,c])[:N] for c in(0,1)],1)
from scipy.signal import sosfiltfilt
from scipy.ndimage import maximum_filter1d
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));pr=maximum_filter1d(np.clip(e/.030,0,1),int(.34*SR));k=int(.20*SR);pr=np.convolve(pr,np.ones(k)/k,'same');tight=np.convolve(np.clip(e/.030,0,1),np.ones(int(.07*SR))/int(.07*SR),'same')
bed*=.80*(1-.70*pr)[:,None];out*=.80*(1-.74*pr)[:,None];fx*=.66*(1-.60*tight)[:,None]
mid=lambda B:np.stack([sosfiltfilt(butter(1,[300,4200],'band',fs=SR,output='sos'),B[:,c]) for c in(0,1)],1);pk=(.40*pr)[:,None]
for B in(bed,fx,out):B-=mid(B)*pk
mix=bed+fx+out+v[:,None]+vr*.05+mic[:,None];mix=np.tanh(mix*1.25)/1.25;f=int(.004*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix*=.89/np.abs(mix).max();sf.write('nye/mix.wav',mix,SR);sf.write('nye/v_clean.wav',v0,SR);sf.write('nye/v_mic.wav',v+mic,SR)
P=lambda x:bp(x,300,4000);b2=(bed+fx+out).mean(1)+mic;print('voice over bed, dB:')
for kk in LN:i,j=int(a(kk)*SR),int(b(kk)*SR);print(kk,round(20*np.log10(np.sqrt((P(v)[i:j]**2).mean())/np.sqrt((P(b2)[i:j]**2).mean())),1),end=' | ')
cs=sorted(C.items(),key=lambda q:q[1]);print();print('level per part dB',{k:round(20*np.log10(np.sqrt((mix[int(t*SR):int((cs+[('',D)])[i+1][1]*SR)]**2).mean()+1e-12))) for i,(k,t) in enumerate(cs) if (cs+[('',D)])[i+1][1]-t>.05})
