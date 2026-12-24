# STANDALONE version (closed ending). Full mix for "One Stop Closer" (3D): voice, D-minor music box that detunes every morning, pads, heartbeat, and natural SFX from filtered noise.
import json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
TL=json.load(open("timeline.json")); L=TL["lines"]; D=TL["scenes"]; SR=44100; off={}; acc=0
for s in [f"s{i}" for i in (1,2,3,4,5,6,7,8,11,12,13)]: off[s]=acc; acc+=round(D[s]*30)/30
T=acc; N=int(SR*T); t=np.arange(N)/SR; rng=np.random.default_rng(4); g=lambda k:off[k[:-1]]+L[k][0]; ge=lambda k:g(k)+L[k][1]
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x); nz=lambda x:x/(np.max(np.abs(x))+1e-9); W=lambda d:rng.standard_normal(int(d*SR)); tt=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def add(b,at,s,v=1.0):
    i=int(at*SR); j=min(N,i+len(s))
    if 0<=i<N: b[i:j]+=v*s[:j-i]
def env(x,a,r): x=x.copy(); n=int(a*SR); m=int(r*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def crack(n=7,span=.10):
    o=np.zeros(int(.35*SR)); at=0
    for k in range(n): m=tt(.03); s=bp(W(.03),1200,5200)*np.exp(-m*420)+.8*bp(W(.03),260,900)*np.exp(-m*170); i=int(at*SR); o[i:i+len(s)]+=s*rng.uniform(.35,1); at+=span/n*rng.uniform(.4,1.7)
    return nz(o)
cloth=lambda d=.25:nz(bp(W(d),500,3000)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**2)
boom=lambda:nz(np.sin(2*np.pi*(38+30*np.exp(-tt(1.6)*14))*tt(1.6))*np.exp(-tt(1.6)*3)+.5*lp(W(1.6),220)*np.exp(-tt(1.6)*8))
def pad(ms,d,a,r): x=tt(d); s=sum(sum(np.sin(2*np.pi*hz(m)*q*h*x+h)/h**1.4 for h in range(1,6)) for m in ms for q in (.996,1,1.005)); return env(nz(lp(s,1400)),a,r)
def mbox(m,det=0,d=2.6): x=tt(d); f=hz(m)*(1+det); return nz(np.sin(2*np.pi*f*x)*np.exp(-x*2.2)+.35*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*6)+.15*np.sin(2*np.pi*f*5.4*x)*np.exp(-x*10))
piano=lambda m,d=4:nz(sum((.6**k)*np.sin(2*np.pi*hz(m)*(k+1)*tt(d)*(1+.0004*k*k))*np.exp(-tt(d)*(1.1+.8*k)) for k in range(6)))
beat=lambda:nz(np.sin(2*np.pi*50*tt(.25)*(1-tt(.25)))*np.exp(-tt(.25)*18)); tick=lambda:nz(bp(W(.05),1500,4000)*np.exp(-tt(.05)*150))
sting=lambda:env(nz(sum(np.sin(2*np.pi*f*tt(2.2)) for f in (233,247,370,523))*.25+W(2.2)*.3*np.exp(-tt(2.2)*4)),.004,1.6)
hiss=lambda d:env(nz(bp(W(d),1800,7000)),.01,d*.75); scratch=lambda d=.16:env(nz(bp(W(d),2600,8500)*(.55+.45*np.sin(2*np.pi*95*tt(d)))),.004,.05)
wet=lambda:nz(bp(W(.2),200,900)*np.exp(-tt(.2)*30)+.3*bp(W(.2),2000,6000)*np.exp(-tt(.2)*60)); paw=lambda:nz(bp(W(.05),1500,5000)*np.exp(-tt(.05)*160))
def growl(d): x=tt(d); s=bp(W(d),90,420)*(.35+.65*np.maximum(0,np.sin(2*np.pi*(27+3*np.sin(x*2.1))*x))**2)+.35*bp(W(d),700,1500)*np.maximum(0,np.sin(2*np.pi*27*x))**3; return env(nz(s),.25,.4)
def rew(d): n=int(d*SR); x=W(d); o=np.zeros(n); k=n//12; [o.__setitem__(slice(i*k,(i+1)*k),bp(x,300+180*i,(300+180*i)*1.8)[i*k:(i+1)*k]) for i in range(12)]; return env(nz(o),.05,.25)
voice=np.zeros(N)
def level(x):   # same loudness for every line (they come from different takes)
    if np.max(np.abs(x))<1e-4: return x   # silent slot
    e=np.convolve(x**2,np.ones(2205)/2205,'same'); r=np.sqrt(np.mean(x[e>e.max()*.02]**2)+1e-9); return x*np.clip(.085/r,.4,2.6)
for k in L: add(voice,g(k),level(sf.read(f"n_{k}.wav")[0]))
voice=np.tanh(voice*1.6)/1.6
voice=nz(voice)*.9; mus=np.zeros(N); fx=np.zeros(N)
J8=[ge("s8c")+.18,ge("s8c")+.60,ge("s8c")+1.02]; c12=g("s12b")-.10; c13=g("s13b")-.10
# hook
add(fx,0,boom(),.75); add(mus,0,pad([38,44,45],3.2,.02,1.2),.34); add(mus,1.18,pad([62,63,68,69],1.6,.03,1.0),.20); add(mus,2.4,pad([26,38,39],2.9,.8,.6),.34)
for at,v,n in ((.50,.62,6),(.86,.72,7),(1.18,.95,10),(2.05,.85,9)): add(fx,at,crack(n),v); add(fx,at,cloth(),.10)
add(fx,1.27,boom(),.45); add(fx,2.5,nz(bp(W(2.0),250,1600))*np.sin(np.pi*np.linspace(0,1,2*SR))**2,.22); add(mus,2.5,pad([50,56,62],2.7,1.2,.5),.22); add(fx,off["s2"],rew(min(1.3,D["s2"])),.30)
# mornings
motif=[74,77,81,80,77]
for i,s in enumerate(("s3","s4","s5")): add(mus,off[s],piano(38-i),.34); add(mus,off[s],pad([[50,53,57],[46,50,53],[45,49,52]][i],D[s]+.5,.5,.8),.17); [add(mus,off[s]+.15+k*.52,mbox(m,.003+.008*i),.14) for k,m in enumerate(motif)]
add(fx,off["s3"],env(nz(lp(W(D["s3"]),140)),.2,.3),.34); add(fx,off["s4"],env(nz(lp(W(D["s4"]),140)),.2,.3),.30); add(fx,off["s5"],env(nz(lp(W(D["s5"]),120)),.2,.3),.26)
c5=g("s5b")+.25; add(fx,off["s5"]+.05,hiss(.9),.20); add(fx,off["s5"]+.12,sting(),.17); add(fx,off["s5"]+.12,boom(),.40); add(fx,c5-.35,hiss(.6),.13); add(fx,c5,crack(6),.55); add(fx,g("s4a")+1.27,beat(),.6); add(fx,g("s4b")+.45,tick(),.4); add(fx,g("s4b")+.95,boom(),.22)
# thursday
add(mus,off["s6"],piano(36),.34); r=(np.sin(2*np.pi*440*tt(1.1))+np.sin(2*np.pi*480*tt(1.1)))*.5; add(fx,off["s6"]+.15,env(lp(r,1500),.02,.1),.055); add(mus,off["s6"],pad([36,43,44],D["s6"]+D["s7"]-.5,1.5,1.5),.20)
a=off["s7"]+.45; e=g("s7b")+L["s7b"][1]-.15
while a<e: add(fx,a,scratch(rng.uniform(.10,.2)),.11*rng.uniform(.5,1)); a+=rng.uniform(.13,.22)
for k in range(11): add(fx,g("s7c")+.05+k*.052,scratch(.09),.17)
add(mus,g("s7c"),pad([62,63,68],1.9,.05,1.2),.16)
# friday
add(mus,off["s8"],piano(35),.36); add(mus,off["s8"]+.7,pad([38,45,46],2.6,1.0,.7),.13); add(fx,off["s8"]+.22,nz(bp(W(1.6),400,2600))*np.sin(np.pi*np.linspace(0,1,int(1.6*SR)))**1.5,.22); add(fx,g("s8b")-.1,nz(bp(W(2.0),250,1600))*np.sin(np.pi*np.linspace(0,1,2*SR))**2,.09); add(mus,g("s8b")-.2,pad([50,51,56],J8[0]-g("s8b")+.2,1.4,.05),.20)
for at,v,n in zip(J8,(.8,.9,1.0),(7,8,12)): add(fx,at,crack(n),v); add(fx,at,cloth(),.10)
add(fx,J8[2]+.08,sting(),.30); add(fx,J8[2]+.08,boom(),.65); add(mus,J8[2]+.08,pad([62,63,64,68,69],2.0,.03,1.2),.24)
# the word on the window: a wet finger squeaks on the glass, letter by letter
add(mus,off["s11"],piano(33),.36); add(mus,off["s11"],pad([38,45,46],D["s11"]+.3,.8,.5),.20)
def squeak(d): x=tt(d); f=rng.uniform(620,900)*(1+.22*np.sin(np.pi*x/d)); y=bp(W(d),500,2600)*(.4+.6*np.sin(2*np.pi*np.cumsum(f)/SR*.12)**2)+.10*np.sin(2*np.pi*np.cumsum(f*(1+.01*np.sin(2*np.pi*31*x)))/SR); return env(nz(y),.03,.07)
x=off["s11"]+.32; e=g("s11b")
while x<e-.12: d=rng.uniform(.16,.30); add(fx,x,squeak(min(d,e-x)),.12*rng.uniform(.7,1)); x+=d+rng.uniform(.03,.09)
add(fx,g("s11b")-.02,boom(),.50); add(mus,g("s11b"),pad([62,63,68],2.0,.05,1.4),.20)
# the reflection: everything drops out, then the hand comes down
add(mus,off["s12"],pad([26,38,39],D["s12"],.6,.6),.26); add(fx,off["s12"]+.18,cloth(.35),.13)
x=off["s12"]+.25
while x<c12-.1: add(fx,x,beat(),.55); add(fx,x+.2,beat(),.34); x+=.72
add(fx,c12,cloth(.5),.16); add(fx,c12+.30,sting(),.30); add(fx,c12+.30,boom(),.62); add(mus,c12+.30,pad([62,63,64,68,69],2.3,.03,1.3),.24); add(fx,c12+1.35,crack(8),.75)
# monday again: the first morning's melody, now badly out of tune
add(mus,off["s13"],piano(38),.34); add(mus,off["s13"],pad([50,53,57],D["s13"],.5,.6),.17); [add(mus,off["s13"]+.15+k*.52,mbox(m,-.022-.004*k),.15) for k,m in enumerate(motif)]
add(fx,off["s13"],env(nz(lp(W(D["s13"]-.1),140)),.2,.3),.34); add(fx,off["s13"]+1.7,hiss(.7),.10); add(fx,c13,beat(),.7); add(fx,c13+.02,boom(),.35); add(mus,c13,pad([62,63,68],2.2,.05,.8),.18); add(fx,c13+1.45,crack(10),.85)
# rain: open outside, muffled behind glass
R=nz(bp(rng.standard_normal(N),700,6500)); M=lp(R,650)*1.6; ins=np.zeros(N)
for a_,b_ in ((4.1,off["s3"]),(off["s3"],off["s6"]+g("s6b")-off["s6"]-.15),(off["s8"],g("s8b")+.4),(off["s11"],off["s13"]+c13-off["s13"])): ins[int(a_*SR):int(b_*SR)]=1
ins=np.convolve(ins,np.ones(4000)/4000,'same'); rainb=(R*(1-ins)+M*ins)*.085; rainb[int(off["s2"]*SR):int(off["s3"]*SR)]*=.2
qz=np.ones(N); qz[int((J8[0]-.45)*SR):int(J8[0]*SR)]=.12; qz[int((c12-.40)*SR):int((c12+.28)*SR)]=.15; mus*=np.convolve(qz,np.ones(2000)/2000,'same')
n=int(1.6*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.2); F=1<<int(np.ceil(np.log2(N+n))); wetm=np.fft.irfft(np.fft.rfft(mus,F)*np.fft.rfft(ir,F),F)[:N]; mus=mus+nz(wetm)*np.max(np.abs(mus))*.45
e=np.convolve(np.abs(voice),np.ones(9000)/9000,"same"); duck=1-.66*np.clip(e/.06,0,1); # the bed stays present between lines: no moment feels empty
o=(mus*.92+fx*1.05+rainb)*duck+voice; o[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR)); o=np.tanh(o*1.05); sf.write("mix.wav",nz(o)*.95,SR); print(round(T,2))
if __import__("os").environ.get("STEMS"): sf.write("bed.wav",(mus*.92+fx*1.05+rainb)*duck,SR); sf.write("vox.wav",voice,SR)
