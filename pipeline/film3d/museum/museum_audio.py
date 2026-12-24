# Score and effects for the museum film, all synthesized: wet fingers on glass (its own theme, C minor), low bowed drone, marble steps, one sound per room.
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TL=json.load(open('timeline.json'));D=TL['dur'];N=int(D*SR);R=np.random.default_rng(5);L={k:(v['s'],v['e']) for k,v in TL['lines'].items()}
C=[0,1.42,2.52,4.25,7.78,9.41,13.05,14.54,17.15,18.39,22.05,23.69,28.71,29.83,32.81,35.45,37.27,41.13,43.14,44.92,46.47]
bed=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2;b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
hz=lambda m:440*2**((m-69)/12);env=lambda t,a,r,d:np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def glass(m,d,a=.5,r=.9):   # rubbed wine glass: nearly pure, slow beating, a breath of friction
    t=T(d);f=hz(m)*(1+.0012*np.sin(2*np.pi*4.6*t+R.random()*6));p=2*np.pi*np.cumsum(f)/SR
    x=np.sin(p)+.5*np.sin(p*1.0035+1)+.16*np.sin(2.01*p)+.07*np.sin(3.02*p)*np.exp(-t);n=bp(R.standard_normal(len(t)),hz(m)*.985,hz(m)*1.015)*2.2
    return (x*(.86+.14*np.sin(2*np.pi*5.2*t))+n)*env(t,a,r,d)
def bow(m,d,a=1.2,r=1.2):
    t=T(d);x=0
    for q in (-.05,.04):
        ph=(hz(m+q)*t+R.random())%1;x=x+(2*ph-1)
    return lp(x*(.8+.2*lp(R.standard_normal(len(t)),6)*60),420)*env(t,a,r,d)
def step(h=1):
    t=T(.22);x=R.standard_normal(len(t));return (bp(x,180,520)*np.exp(-t*60)*2.0+bp(x,1800,4200)*np.exp(-t*160)*.8*h)
def boom(f=46,d=1.6):t=T(d);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*16))/16))*np.exp(-t*3.2)+lp(R.standard_normal(len(t)),300)*np.exp(-t*22)*.8
def squeak(f0,f1,d):   # finger dragged on a pane: stick-slip
    t=T(d);u=t/d;f=f0+(f1-f0)*u+60*np.sin(2*np.pi*7*t);ph=np.cumsum(f)/SR;x=np.sign(np.sin(2*np.pi*ph))*.4+np.sin(2*np.pi*ph);am=.5+.5*lp(R.standard_normal(len(t)),38)*18;return bp(x*np.clip(am,0,1.4),500,5000)*env(t,.05,.12,d)
def ping(f,d=1.6):t=T(d);return sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in((1,1,3),(2.32,.5,5),(4.25,.3,9),(6.6,.2,14)))
# ---- bed: drone and glass chords that change with each room; it drops out for the empty painting
rt=lp(R.standard_normal(N),220)*.9+bp(R.standard_normal(N),300,900)*.06;put(bed,rt,0,.10)
for a,b,ns in [(0,4.4,[36,43]),(4.0,9.7,[36,48]),(9.2,14.8,[34,46]),(14.3,18.6,[32,44]),(18.2,24,[31,43]),(23.5,30,[29,41]),(29.6,33.1,[31,43]),(32.8,37.5,[36,43]),(45.0,49.7,[24,36,43])]:
    for m in ns:put(bed,bow(m,b-a,.7,.8),a,.15)
for a,d,ns in [(0,4.6,[67,72]),(4.2,3.6,[72]),(7.7,2.0,[75,72]),(9.3,3.9,[74,70]),(13.0,1.9,[77,74]),(14.5,2.8,[72,68]),(17.1,1.6,[75,68]),(18.3,3.9,[71,67]),(22.0,2.0,[62,56]),(23.6,5.2,[72,65]),(28.7,1.4,[65,61]),(43.1,1.95,[55,56]),(45.0,1.7,[67,72,75]),(46.5,3.2,[72,79])]:
    for i,m in enumerate(ns):put(bed,glass(m,d,.35,.7),a,.055,(-.4,.4,0)[i%3])
# theme: four notes on glass, G Ab F# G, once per wide shot, a little higher each time
for k,t in enumerate([.55,5.3,10.4,15.2,19.4,24.9,33.6]):
    for i,m in enumerate([79,80,78,79]):put(bed,glass(m+(k>3)*0,.62,.05,.4),t+i*.42,.075,.25*(-1)**i)
# ticking pulse, faster through the rooms, stops at the guard
t=4.4;
while t<32.7:
    u=(t-4.4)/28.3;x=T(.09);put(bed,bp(R.standard_normal(len(x)),700,1500)*np.exp(-x*90),t,.20+.18*u,-.3);put(bed,np.sin(2*np.pi*52*T(.3))*np.exp(-T(.3)*14),t,.16+.22*u);t+=1.0-.52*u
# ---- effects
for c in (C[3],C[5],C[7],C[9],C[11]):
    for i in range(3):put(fx,step(),c-.50+i*.25,.42,(-.2,.2,-.1)[i])
for c in (C[1],C[2]):put(fx,boom(60,.6),c,.45);put(fx,step(2),c,.4)
put(fx,boom(44),0,.55)
for c in (C[4],C[6],C[8],C[10],C[12]):put(fx,boom(50,.9),c,.42);put(fx,squeak(1250,1500,.16),c,.05)
for i,q in enumerate((0,.52,1.02,1.50,1.94)):put(fx,boom(42+4*i,.8),C[13]+q,.40+.09*i);put(fx,ping(700+130*i,.6),C[13]+q,.05+.015*i)
def crackle(d,r,lo,hi):
    x=np.zeros(int(d*SR));
    for i in R.integers(0,len(x)-900,int(d*r)):n=int(R.integers(90,800));x[i:i+n]+=R.standard_normal(n)*np.exp(-np.arange(n)/n*6)*R.random()**2
    return bp(x,lo,hi)
def zone(x,a):n=int(.3*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
d=C[5]-C[3];put(fx,zone(crackle(d,12,500,4000)*.5+lp(R.standard_normal(int(d*SR)),260)*.5,0),C[3],.30)                          # torch
d=C[7]-C[5];put(fx,zone(bp(R.standard_normal(int(d*SR)),250,700)*(1+.6*np.sin(2*np.pi*.4*T(d)[:int(d*SR)])),0),C[5],.05)         # air in the tomb
for i in range(5):x=T(.34);put(fx,bp(R.standard_normal(len(x)),1500,5200)*np.sin(np.pi*x/.34)**2*(.5+.5*np.sin(x*170)),C[7]+.25+i*.52,.10,.3)  # quill
d=C[11]-C[9];put(fx,zone(crackle(d,55,500,6000)*1.0+lp(R.standard_normal(int(d*SR)),340)*.8,0),C[9],.34)                          # fire
for i in range(14):put(fx,step(.3),C[9]+.3+i*.24+R.random()*.08,.16,R.uniform(-.8,.8))
x=T(.7);put(fx,(lp(R.standard_normal(len(x)),2600)*np.exp(-x*7))*1.0,C[11]+.02,.42);put(fx,step(3),C[11]+3.2,.3)                 # flash powder, shutter
# the glass door
t0=C[16]+.36;put(fx,step(3),t0,.55,-.4)
x=T(1.6);cr=np.zeros(len(x));i=0
while i<len(x)-500:n=300;cr[i:i+n]+=R.standard_normal(n)*np.exp(-np.arange(n)/40);i+=int(SR*(.012+.022*abs(np.sin(i/SR*2.4))+R.random()*.006))
put(fx,bp(cr,420,1900)*env(x,.1,.3,1.6),t0+.05,.55,-.3);put(fx,squeak(900,1400,.5),t0+.25,.05,-.3);put(fx,ping(1240,2.2),t0+1.55,.10,-.3)
# reflection, behind you, your screen
put(fx,boom(40,2.0),C[18],.62);put(fx,ping(1865,1.7),C[18],.05)
x=T(1.0);put(fx,bp(R.standard_normal(len(x)),300,2400)*(x/1.0)**3,C[19]-1.02,.20);put(fx,boom(36,2.2),C[19],.85);
for m in (60,61,67,73):put(fx,glass(m-12,1.5,.02,1.0),C[19],.05)
for i in range(4):put(fx,boom(48,.35),C[20]+.15+i*.72,.45);put(fx,boom(44,.3),C[20]+.34+i*.72,.30)
for q,g in((0,.7),(.16,.5)):put(fx,ping(2100,.25)*.6,C[20]+1.36+q,.16*g)
put(fx,boom(38,1.6),C[20]+1.36,.6);put(fx,squeak(1050,1700,.55),C[20]+2.35,.06,.2)
# hall reverb
n=int(2.2*SR);ir=np.stack([lp(R.standard_normal(n),4200)*np.exp(-np.arange(n)/SR*3.1) for _ in (0,1)],1);ir/=np.sqrt((ir**2).sum(0));ir[:int(.012*SR)]=0
wet=lambda b,g:b+g*np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
bed=wet(bed,.55);fx=wet(fx,.30)
v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=hp(v,75);v*=.115/np.sqrt((v[np.abs(v)>.01]**2).mean());vr=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(np.convolve(v**2,np.ones(int(.12*SR))/int(.12*SR),'same'));duck=1-.74*np.clip(e/.035,0,1);k=int(.18*SR);duck=np.convolve(duck,np.ones(k)/k,'same')
g=np.ones(N)
def dip(a,b,q,s=.18):
    for i0,i1,x0,x1 in((a-s,a,1,q),(a,b,q,q),(b,b+s,q,1)):i,j=int(i0*SR),min(N,int(i1*SR));g[i:j]=np.minimum(g[i:j],np.linspace(x0,x1,max(0,j-i)))
dip(38.95,43.0,.30);dip(44.45,44.80,.12)
bed*=.72*(duck*g)[:,None];fx*=.62*(.12+.88*duck)[:,None]
mix=bed+fx+v[:,None]+vr*.06;n=int(.25*SR);mix[-n:]*=np.linspace(1,.25,n)[:,None]
mix=np.tanh(mix*1.25)/1.25;mix*=.89/np.abs(mix).max();sf.write('mix.wav',mix,SR)
B=lambda x:bp(x,300,4000);b2=bed.mean(1)+fx.mean(1)
for kk,(s,e2) in L.items():
    i,j=int(s*SR),int(e2*SR);print(kk,'voice-bed dB',round(20*np.log10(np.sqrt((B(v)[i:j]**2).mean())/np.sqrt((B(b2)[i:j]**2).mean())),1),end=' | ')
