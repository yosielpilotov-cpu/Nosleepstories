# Sound for the 3D hook test: the user's voice, neck cracks on each jerk of the head, low hit on frame one, rain (muffled once the camera is inside), low cluster.
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR=44100; T=5.4; N=int(SR*T); t=np.arange(N)/SR; rng=np.random.default_rng(4)
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],btype='band',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x)
nz=lambda x:x/np.max(np.abs(x))
def add(b,at,s,g=1.0): i=int(at*SR); j=min(N,i+len(s)); b[i:j]+=g*s[:j-i]
def crack(n=7,span=.10):   # cartilage: a burst of short dry snaps, each with a tiny woody body
    o=np.zeros(int(.35*SR)); at=0
    for k in range(n):
        m=int(.03*SR); tt=np.arange(m)/SR; s=bp(rng.standard_normal(m),1200,5200)*np.exp(-tt*420)+.8*bp(rng.standard_normal(m),260,900)*np.exp(-tt*170)
        i=int(at*SR); o[i:i+m]+=s*rng.uniform(.35,1); at+=span/n*rng.uniform(.4,1.7)
    return nz(o)
def cloth(d=.25): n=int(d*SR); return nz(bp(rng.standard_normal(n),500,3000)*np.sin(np.pi*np.arange(n)/n)**2)
def boom(): n=int(1.6*SR); tt=np.arange(n)/SR; return nz(np.sin(2*np.pi*(38+30*np.exp(-tt*14))*tt)*np.exp(-tt*3)+.5*lp(rng.standard_normal(n),220)*np.exp(-tt*8))
hz=lambda m:440*2**((m-69)/12)
def pad(ms,d,a,r): n=int(d*SR); tt=np.arange(n)/SR; s=sum(sum(np.sin(2*np.pi*hz(m)*q*h*tt+h)/h**1.4 for h in range(1,6)) for m in ms for q in (.996,1,1.005)); e=np.ones(n); e[:int(a*SR)]=np.linspace(0,1,int(a*SR)); e[-int(r*SR):]*=np.linspace(1,0,int(r*SR)); return nz(lp(s,1400)*e)
v,_=sf.read('hook.wav'); voice=np.zeros(N); add(voice,.06,v[int(.12*SR):int(1.36*SR)]); add(voice,1.50,v[int(2.26*SR):int(3.42*SR)]); voice=nz(voice)*.9
bed=np.zeros(N); add(bed,0,boom(),.75); add(bed,0,pad([38,44,45],3.2,.02,1.2),.20); add(bed,1.18,pad([62,63,68,69],1.6,.03,1.0),.13); add(bed,2.4,pad([26,38,39],3.0,.8,.6),.22)
for at,g,n in ((.50,.62,6),(.86,.72,7),(1.18,.95,10),(2.05,.85,9)): add(bed,at,crack(n),g); add(bed,at,cloth(),.10)
add(bed,1.27,boom(),.45)
r=bp(rng.standard_normal(N),700,6500); r=nz(r); inside=np.clip((t-4.1)/.5,0,1); r=r*(1-inside)+lp(r,650)*1.5*inside; bed+=r*.055
n=int(2.0*SR); w=np.linspace(0,1,n); s=nz(bp(rng.standard_normal(n),250,1600))*np.sin(np.pi*w)**2; add(bed,2.6,s,.10)     # air as the camera flies back
for x in np.arange(4.5,5.3,.5): m=int(.05*SR); add(bed,x,bp(rng.standard_normal(m),1500,4000)*np.exp(-np.arange(m)/SR*150)*.4,.12)   # your clock
e=np.convolve(np.abs(voice),np.ones(6000)/6000,'same'); duck=1-.35*np.clip(e/.06,0,1); o=bed*duck+voice; o[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR)); sf.write('hook_mix.wav',nz(o)*.95,SR)
