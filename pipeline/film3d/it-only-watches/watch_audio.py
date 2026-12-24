# Mix for "It Only Watches": voice + its own score (a breathing low organ and bowed glass in F# minor; nothing shared with the other series) + natural SFX. A layer comes in at every turn; silence just before the selfie reveal (P).
import json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
TL=json.load(open("timeline.json")); L=TL["lines"]; D=TL["scenes"]; SR=44100; off={}; acc=0
for s in D: off[s]=acc; acc+=round(D[s]*30)/30
T=acc; N=int(SR*T); rng=np.random.default_rng(11); g=lambda k:off[k[:2]]+L[k][0]; ge=lambda k:g(k)+L[k][1]
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,btype='high',fs=SR,output='sos'),x)
nz=lambda x:x/(np.max(np.abs(x))+1e-9); W=lambda d:rng.standard_normal(int(d*SR)); tt=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def add(b,at,s,v=1.0):
    i=int(at*SR); j=min(N,i+len(s))
    if 0<=i<N: b[i:j]+=v*s[:j-i]
def env(x,a,r): x=x.copy(); n=max(1,int(a*SR)); m=max(1,int(r*SR)); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def fire(d):   # small fire: a soft rumble and dry, irregular pops
    o=lp(W(d),240)*.5+bp(W(d),300,900)*.10; at=0
    while at<d-.06: l=.02+rng.random()*.03; m=tt(l); c=bp(W(l),900,6500)*np.exp(-m*rng.uniform(120,320)); i=int(at*SR); o[i:i+len(c)]+=c*rng.uniform(.4,2.2)**2*.5; at+=rng.exponential(.09)+.01
    return env(nz(o),.05,.12)
wind=lambda d:env(nz(bp(W(d),180,620)*(.55+.45*np.sin(2*np.pi*.31*tt(d)+1))),.05,.25)
def tap(): m=tt(.10); return nz(bp(W(.10),1500,5200)*np.exp(-m*130)+.7*bp(W(.10),260,700)*np.exp(-m*60))   # a nail on the window
beep=lambda:env(np.sin(2*np.pi*880*tt(.13))+.18*np.sin(2*np.pi*1760*tt(.13)),.006,.05)
# --- score
def organ(ms,d,a=.8,r=.8,br=.23): x=tt(d); s=sum(sum(np.sin(2*np.pi*hz(m)*h*x*(1+q)+h*m)/h**1.15*(1 if h in (1,2,3,4,6,8) else .15) for h in range(1,9)) for m in ms for q in (-.0016,.0013)); return env(nz(lp(s,900)*(.62+.38*np.sin(2*np.pi*br*x-1.2))),a,r)
def glass(m,d=2.8,det=0): x=tt(d); f=hz(m)*(1+det)*(1+.0022*np.sin(2*np.pi*4.6*x)*np.clip(x/1.2,0,1)); p=2*np.pi*np.cumsum(f)/SR; s=np.sin(p)+.30*np.sin(2.76*p)*np.exp(-x*1.4)+.10*np.sin(5.4*p)*np.exp(-x*3); return env(nz(s+.05*bp(W(d),3000,8000)[:len(s)]*np.exp(-x*2)),.16,d*.55)
def bowed(ms,d,a,r): x=tt(d); s=sum(sum(np.sin(2*np.pi*hz(m)*h*x*(1+q)+h+m)/h**1.3 for h in range(1,8)) for m in ms for q in (-.004,.003)); return env(nz(bp(s,180,3800)*(.8+.2*np.sin(2*np.pi*5.2*x))),a,r)
# --- sounds
boom=lambda:nz(np.sin(2*np.pi*(36+34*np.exp(-tt(1.8)*13))*tt(1.8))*np.exp(-tt(1.8)*2.6)+.5*lp(W(1.8),200)*np.exp(-tt(1.8)*8))
beat=lambda:nz(np.sin(2*np.pi*48*tt(.28)*(1-tt(.28)))*np.exp(-tt(.28)*16)); cloth=lambda d=.3:nz(bp(W(d),400,2800)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**2)
def breath(d,inn=True): x=np.linspace(0,1,int(d*SR)); e=np.sin(np.pi*x**(.7 if inn else 1.4))**1.6; return nz((bp(W(d),500 if inn else 260,2600 if inn else 1300)+.5*bp(W(d),160,420))*e*(1+.25*np.sin(2*np.pi*23*tt(d))))
def creak(d=.7,f0=170): x=tt(d); f=f0*(1+.35*np.sin(2*np.pi*.9*x)+.12*x); ph=np.cumsum(f)/SR; s=(np.mod(ph,1)<.06).astype(float); s=bp(s,300,2600)+.6*bp(s,90,300); return env(nz(s*(.4+.6*np.abs(np.sin(2*np.pi*2.3*x+.6)))),.05,.2)
def snap():
    o=np.zeros(int(.6*SR)); 
    for at,v,l in ((0,1,.09),(.018,.8,.07),(.041,.55,.05),(.085,.3,.04)): m=tt(l); s=(bp(W(l),700,6500)*np.exp(-m*70)+1.2*bp(W(l),140,520)*np.exp(-m*45)); i=int(at*SR); o[i:i+len(s)]+=v*s
    return nz(o)
def clack(lo=400,hi=2600,k=90): m=tt(.12); return nz(bp(W(.12),lo,hi)*np.exp(-m*k))
def lock(): o=np.zeros(int(.3*SR)); a=nz(bp(W(.02),2200,8000)*np.exp(-tt(.02)*260)); b=nz(bp(W(.12),180,1400)*np.exp(-tt(.12)*60)); o[:len(a)]+=.6*a; i=int(.035*SR); o[i:i+len(b)]+=b; i=int(.05*SR); o[i:i+len(a)]+=.5*a; return nz(o)
def chain(d=.5):
    o=np.zeros(int(d*SR)); at=0
    while at<d-.05: a=bp(W(.03),2600,9000)*np.exp(-tt(.03)*200); i=int(at*SR); o[i:i+len(a)]+=a*rng.uniform(.3,1); at+=rng.uniform(.012,.05)
    return nz(o)
whoosh=lambda d,lo=250,hi=1800:nz(bp(W(d),lo,hi)*np.sin(np.pi*np.linspace(0,1,int(d*SR))**1.6)**2)
def blade(d=1.1): x=tt(d); s=bp(W(d),3800,9500)*(.5+.5*np.sin(2*np.pi*61*x))*np.sin(np.pi*x/d)**1.5; return nz(s)
def buzz(d): x=tt(d); s=np.sign(np.sin(2*np.pi*120*x))*.4+W(d)*.25; return env(nz(bp(s,300,3800)),.005,.02)
def joints(n=6,span=.9):   # finger joints: dry, soft clicks
    o=np.zeros(int((span+.1)*SR)); at=0
    for k in range(n): l=.035; m=tt(l); s=bp(W(l),900,4200)*np.exp(-m*230)+.5*bp(W(l),220,700)*np.exp(-m*120); i=int(at*SR); o[i:i+len(s)]+=s*rng.uniform(.35,1); at+=span/n*rng.uniform(.5,1.4); at=min(at,span)
    return nz(o)
sting=lambda:env(nz(sum(np.sin(2*np.pi*f*tt(2.4)*(1+.002*i)) for i,f in enumerate((hz(66),hz(67),hz(72),hz(79),hz(85))))*.25+bp(W(2.4),800,6000)*.35*np.exp(-tt(2.4)*5)),.004,1.7)
voice=np.zeros(N)
def level(x): e=np.convolve(x**2,np.ones(2205)/2205,'same'); r=np.sqrt(np.mean(x[e>e.max()*.02]**2)+1e-9); return x*np.clip(.085/r,.4,2.6)
for k in L: add(voice,g(k),level(sf.read(f"n_{k}.wav")[0]))
voice=nz(np.tanh(voice*1.6)/1.6)*.9; mus=np.zeros(N); fx=np.zeros(N); P=off["s6"]+2.86
# layer 1: the organ breathes with it, from the first frame
add(mus,0,organ([30,37],off["s6"]+2.6,.02,.25),.30)
for k,(at,m) in enumerate(((.02,73),(1.32,74),(2.42,69))): add(mus,at,glass(m,2.6),.20)
add(fx,0,wind(3.9),.06); add(fx,0,boom(),.80); add(fx,.02,sting(),.14); add(fx,.70,creak(.35,210),.24); add(fx,.72,beat(),.7); add(fx,1.24,whoosh(.35),.20); add(fx,1.32,beat(),.9); add(fx,2.30,whoosh(.3,300,2400),.20); add(fx,2.42,boom(),.55); add(mus,2.4,bowed([61,62],1.5,.4,.5),.13)
[add(fx,x,tap(),v) for x,v in ((2.62,.34),(2.74,.24),(2.83,.18),(3.02,.28))]; add(fx,2.62,breath(1.0,False),.42)
# it tries to hide: the street, the hallway door, the wardrobe
a=off["s2"]; add(fx,a,wind(1.6),.13); add(fx,a+.45,creak(.5,190),.22); add(fx,a+.50,joints(4,.4),.16); add(fx,a+1.62,creak(1.0,105),.34); add(fx,a+1.60,beat(),.6); add(fx,a+1.95,joints(6,.6),.24); add(fx,a+2.86,clack(110,800,40),.40); add(fx,a+2.86,beat(),.6); add(fx,a+3.05,creak(.7,140),.22); add(fx,a+3.15,joints(6,.7),.26); add(fx,a+3.2,breath(.85,False),.26)
add(mus,a,bowed([54,57],D["s2"]+.3,.8,.4),.13); add(mus,a+.1,glass(73),.15); add(mus,a+1.62,glass(76),.15); add(mus,a+2.86,glass(74,2.2,.004),.17)
# layer 2: a dull pulse. the bat
a=off["s3"]; add(fx,a+.12,cloth(.35),.14); add(fx,a+.60,whoosh(.34,300,2600),.42); add(fx,a+.92,snap(),1.0); add(fx,a+.93,beat(),.9); [add(fx,a+x,clack(500,3200,70),v) for x,v in ((1.42,.34),(1.55,.22),(1.63,.14),(1.75,.09))]; add(mus,a,bowed([54,57,61],D["s3"]+.2,.3,.3),.14)
a=off["s4"]; [add(fx,a+x+.05,lock(),.62) for x in (.22,.52,1.12)]; add(fx,a+.72,chain(.35),.20); add(fx,a+.95,creak(.8,120),.18); add(fx,a+1.0,whoosh(.9,60,300),.5); add(mus,a,bowed([55,58,61],D["s4"]+.2,.2,.3),.15); add(mus,a+1.0,glass(74,1.6),.15)
a=off["s5"]; add(fx,a,env(nz(lp(W(1.7),320)),.3,.2),.12); [add(fx,a+x,clack(110,900,42),.20) for x in (.18,.68,1.18)]; [add(fx,a+x,cloth(.22),.08) for x in (.3,.8)]; add(fx,a+2.15,joints(6,.8),.22); add(mus,a+.1,glass(69),.14); add(mus,a+.8,glass(73,2,.003),.13); add(fx,a+1.62,buzz(.27),.12); add(fx,a+1.93,lock(),.35); add(fx,a+1.93,boom(),.62); add(mus,a+1.93,bowed([61,62,66,67],1.6,.03,.5),.22); add(fx,a+2.5,breath(.9,False),.28); add(fx,a+2.55,beat(),.6)
x=off["s3"]
while x<P-.5: add(fx,x,beat(),.34); add(fx,x+.21,beat(),.20); x+=.98
# the front camera: everything thins out, half a second of nothing, then P
a=off["s6"]; add(fx,a+1.18,clack(1800,7000,160),.22); add(fx,a+1.75,nz(np.sin(2*np.pi*1560*tt(.05))*np.exp(-tt(.05)*50)),.05); add(fx,a+2.30,nz(np.sin(2*np.pi*1560*tt(.05))*np.exp(-tt(.05)*50)),.07); add(mus,a+.1,glass(78,2.0,.006),.13)
add(fx,P,boom(),1.0); add(fx,P,sting(),.55); add(mus,P,bowed([42,43,49,66,67,72],2.4,.01,1.2),.34); add(fx,P+.34,breath(.55,True),.42); add(fx,P+.95,breath(1.1,False),.30); add(fx,P+.30,joints(6,.8),.26)
# after P: only the low organ, claws, breath
a=off["s7"]; add(mus,P+1.2,organ([30,31,37],off['sb']+1.5-P-1.2,1.0,.35,.23),.27); add(mus,a,glass(73),.17); add(mus,a+1.7,glass(74),.17); add(mus,a+3.8,glass(69,2.4),.17); add(fx,a+.05,boom(),.35); add(fx,a+1.9,blade(1.5),.17); add(fx,a+2.2,joints(7,1.2),.22); add(fx,a+3.75,blade(.6),.09); add(fx,a+4.1,breath(1.1,False),.34)
a=off["s8"]; add(mus,a,bowed([54,57,61,62],3.0,.3,.5),.15)
for k in range(7): add(fx,a+.10+k*2.35/7,clack(120,900,38),.40); add(fx,a+.10+k*2.35/7,whoosh(.16,500,4000),.10); add(mus,a+.10+k*2.35/7,glass([73,74,76,78,79,81,82][k],1.2),.11)
add(mus,a+2.98,glass(69,2.6),.16); add(fx,a+2.98,joints(7,.75),.28); add(fx,a+3.05,creak(.7,130),.16); add(fx,a+3.95,joints(3,.3),.16); add(fx,a+3.75,breath(.8,True),.26); add(fx,a+4.55,beat(),.7); add(fx,a+5.10,creak(.25,240),.13); add(mus,a+4.55,bowed([61,62],2.2,.8,.5),.15); add(fx,a+5.3,breath(1.1,True),.24)
# the ages: fire, candle and clock, monitor. The last beep, and then almost nothing
a=off["s9"]; add(fx,a,fire(D["s9"]),.34); add(fx,a,boom(),.42); add(mus,a,bowed([42,49,54],D["s9"]+.4,.25,.5),.20); add(mus,a+.3,glass(66),.14); add(fx,a+1.2,breath(1.1,False),.24)
a=off["sa"]; add(fx,a,wind(D["sa"]),.12); add(fx,a,boom(),.36); [add(fx,a+.25+.5*k,clack(900,4200,150),.17 if k%2 else .23) for k in range(5)]; add(mus,a,bowed([42,50,57,61],D["sa"]+.3,.25,.5),.22); add(mus,a+.1,glass(69),.15); add(mus,a+1.4,glass(73),.13)
a=off["sb"]; [add(fx,a+x,beep(),.13) for x in (.17,1.07)]; add(fx,a,env(nz(lp(W(D["sb"]),180)),.05,.6),.10); add(mus,a,bowed([42,54,61,62],1.7,.15,.5),.20)
a=off["sc"]; add(fx,a+.55,joints(4,.4),.13); add(fx,a+1.10,beat(),.95); add(fx,a+1.32,creak(1.0,120),.34); add(fx,a+1.40,joints(10,.9),.32); add(mus,a+1.1,bowed([61,62,67],2.35,1.2,.05),.26); add(mus,a+1.1,organ([30,37],2.38,.6,.05),.24); add(fx,a+2.36,boom(),.70); add(fx,a+2.45,breath(1.0,False),.50); add(fx,a+3.15,whoosh(.34,160,1400),.20)
x=off["s9"]
while x<off["sb"]+1.2: add(fx,x,beat(),.28); add(fx,x+.21,beat(),.17); x+=.9
q=np.ones(N); q[int((P-.42)*SR):int(P*SR)]=.03; q=np.convolve(q,np.ones(900)/900,'same'); mus*=q; fx*=q
n=int(1.8*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.0); F=1<<int(np.ceil(np.log2(N+n)))
def rev(x,w): y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:N]; return x+nz(y)*np.max(np.abs(x))*w
mus=rev(mus,.40); fx=rev(fx,.14); room=lp(rng.standard_normal(N),260)*.03*q
e=np.convolve(np.abs(voice),np.ones(9000)/9000,"same"); duck=1-.60*np.clip(e/.06,0,1)
bed=mus*.84+fx*.86+room; o=bed*duck+voice; o[-int(.04*SR):]*=np.linspace(1,0,int(.04*SR)); o=np.tanh(o*1.05); sf.write("mix.wav",nz(o)*.95,SR); sf.write("bed.wav",bed*duck,SR); print(round(T,2),"P",round(P,2))
