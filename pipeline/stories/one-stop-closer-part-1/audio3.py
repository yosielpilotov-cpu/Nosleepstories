# Mix for "One Stop Closer" Part 1 (2026-12-22): voice + original score (D-minor music box, pads, piano pulse + heartbeat,
# cluster, near-silence before the reveal, broken music box on the end card) + natural SFX built from filtered noise.
import json, numpy as np, wave, soundfile as sf
TL=json.load(open("timeline.json")); D=json.load(open("durs.json")); L=TL["lines"]
order=[f"s{i}" for i in range(1,11)]
off={}; acc=0
for s in order: off[s]=acc; acc+=round(D[s]*30)/30
SR=44100; T=acc; N=int(SR*T); t=np.arange(N)/SR
rng=np.random.default_rng(1)
def g(k): return off[k[:-1]]+L[k][0]
def ge(k): return g(k)+L[k][1]
def env(n,a=0.005,r=0.2):
    e=np.ones(n); na=int(a*SR); nr=int(r*SR)
    if na: e[:na]=np.linspace(0,1,na)
    if nr: e[-nr:]*=np.linspace(1,0,nr)
    return e
def add(buf,at,sig,gn=1.0):
    i=int(at*SR); j=min(N,i+len(sig))
    if 0<=i<N: buf[i:j]+=gn*sig[:j-i]
def lp(x,k): return np.convolve(x,np.ones(k)/k,mode='same')
def hz(m): return 440*2**((m-69)/12)
# ---------- voice
voice=np.zeros(N)
for k in L: a,_=sf.read(f"n_{k}.wav"); add(voice,g(k),a)
voice=voice/np.max(np.abs(voice))*0.9
# ---------- music (same score style, re-timed to this story's beats)
mus=np.zeros(N)
def musicbox(m,d=2.5,detune=0.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=hz(m)*(1+detune)
    s=np.sin(2*np.pi*f*tt)*np.exp(-tt*2.2)+0.35*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt*6)+0.15*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt*10)
    s[:60]*=np.linspace(0,1,60); return s
def piano(m,d=4.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=hz(m)
    s=sum((0.6**k)*np.sin(2*np.pi*f*(k+1)*tt*(1+0.0004*k*k))*np.exp(-tt*(1.1+0.8*k)) for k in range(6))
    s[:80]*=np.linspace(0,1,80); return s
def pad(notes,d,att=1.5,rel=1.5):
    n=int(d*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for dt in (-0.004,0,0.005):
            f=hz(m)*(1+dt); s+=sum(np.sin(2*np.pi*f*h*tt+h)/h for h in range(1,7))
    s=lp(s,40)/len(notes); e=np.ones(n); a=int(att*SR); r=int(rel*SR); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)
    return s*e
chords=[[50,53,57],[46,50,53],[43,46,50],[45,49,52]]
from scipy.signal import butter, sosfilt, lfilter
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lowp(x,fc,o=2): return sosfilt(butter(o,fc,fs=SR,output='sos'),x)
def sting(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*tt) for f in (233,247,370,523))*0.25+rng.standard_normal(n)*0.4*np.exp(-tt*3)
    return (s+np.sin(2*np.pi*40*tt)*np.exp(-tt*2)*1.2)*env(n,0.005,1.5)
def thump():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*50*tt*(1-tt))*np.exp(-tt*18)
def tick():
    n=int(0.05*SR); tt=np.arange(n)/SR; return lowp(rng.standard_normal(n),3000)*np.exp(-tt*150)
def buzz(d=0.7):
    n=int(d*SR); tt=np.arange(n)/SR; s=np.sign(np.sin(2*np.pi*170*tt))*0.5+np.sin(2*np.pi*340*tt)*0.3
    return lp(s*((tt%0.45)<0.3),8)*env(n,0.01,0.05)
def ping():
    n=int(0.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1318*tt)+0.5*np.sin(2*np.pi*1976*tt))*np.exp(-tt*8)
def rewind(d=1.2):  # tape whoosh: band-passed noise sweeping up
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); out=np.zeros(n); k=n//12
    for i in range(12):
        lo=300+2200*i/12; seg=bp(x,lo,lo*1.8)[i*k:(i+1)*k]; out[i*k:i*k+len(seg)]=seg
    return lp(out,20)/np.max(np.abs(out))*env(n,0.05,0.25)
def knock(gn=1.0):  # knuckle on a wooden door: low body thud + short dry crack
    n=int(0.18*SR); tt=np.arange(n)/SR
    body=bp(rng.standard_normal(n),90,320)*np.exp(-tt*35); crack=bp(rng.standard_normal(n),900,3000)*np.exp(-tt*260)
    s=body/np.max(np.abs(body))+0.35*crack/np.max(np.abs(crack)); return s/np.max(np.abs(s))*gn
def slam():  # heavy door slam: low boom + wood crack + short room tail
    n=int(1.0*SR); tt=np.arange(n)/SR
    boom=lowp(rng.standard_normal(n),180)*np.exp(-tt*9); crack=bp(rng.standard_normal(n),600,4000)*np.exp(-tt*60)
    s=boom/np.max(np.abs(boom))+0.6*crack/np.max(np.abs(crack))+0.5*np.sin(2*np.pi*55*tt)*np.exp(-tt*7); return s/np.max(np.abs(s))
def creak(d=1.1):  # door hinge: stick-slip micro-clicks through a wood resonance (not a pure tone)
    n=int(d*SR); out=np.zeros(n); x=0.0
    while x<d-0.01:
        i=int(x*SR); c=rng.standard_normal(int(0.004*SR))*np.linspace(1,0,int(0.004*SR)); j=min(n,i+len(c)); out[i:j]+=c[:j-i]
        x+=0.006+0.02*(0.5+0.5*np.sin(x*7))*rng.uniform(0.6,1.4)
    s=bp(out,350,1400)+0.4*bp(out,1800,2600); return s/np.max(np.abs(s))*env(n,0.05,0.3)
def snowstep():  # footstep crunch in snow: a dense burst of tiny grains, low-passed
    n=int(0.32*SR); tt=np.arange(n)/SR; g=rng.standard_normal(n)*(rng.random(n)>0.92)
    s=bp(g,500,4500)*np.sin(np.pi*np.minimum(1,tt/0.28))**0.6; return s/np.max(np.abs(s))
def lockclick():  # deadbolt turning: two dry metal clacks
    n=int(0.25*SR); out=np.zeros(n)
    for at in (0.0,0.11):
        i=int(at*SR); m=int(0.02*SR); tt=np.arange(m)/SR; c=bp(rng.standard_normal(m),1500,6000)*np.exp(-tt*300)+0.5*bp(rng.standard_normal(m),200,700)*np.exp(-tt*120)
        out[i:i+m]+=c
    return out/np.max(np.abs(out))
def flash_click():
    n=int(0.04*SR); tt=np.arange(n)/SR; return bp(rng.standard_normal(n),2000,7000)*np.exp(-tt*400)
def rain(d):
    n=int(d*SR); return lowp(bp(rng.standard_normal(n),800,6000),5000)
# ---------- extra natural sounds for this story (filtered noise, no pure tones)
def engine(d):   # bus engine: low rumble with slow wobble
    n=int(d*SR); tt=np.arange(n)/SR; x=lowp(rng.standard_normal(n),140)*(1+0.25*np.sin(2*np.pi*3.1*tt))
    return x/np.max(np.abs(x))
def hiss(d=0.9):  # air brakes / doors: band-passed noise with fast attack, slow release
    n=int(d*SR); x=bp(rng.standard_normal(n),1800,7000); return x/np.max(np.abs(x))*env(n,0.01,d*0.7)
def swish(d=0.8):  # curtains sliding on the rod
    n=int(d*SR); x=bp(rng.standard_normal(n),400,2500); tt=np.arange(n)/SR; return x/np.max(np.abs(x))*np.sin(np.pi*tt/d)**1.5
def jingle():   # dog tags: two tiny metal clicks
    n=int(0.12*SR); out=np.zeros(n)
    for at in (0.0,0.05):
        i=int(at*SR); m=int(0.03*SR); tt=np.arange(m)/SR; out[i:i+m]+=bp(rng.standard_normal(m),3000,9000)*np.exp(-tt*200)
    return out/np.max(np.abs(out))
def step_wet():  # footstep on a wet pavement
    n=int(0.2*SR); tt=np.arange(n)/SR; x=bp(rng.standard_normal(n),200,900)*np.exp(-tt*30)+0.3*bp(rng.standard_normal(n),2000,6000)*np.exp(-tt*60)
    return x/np.max(np.abs(x))
def ring():  # phone ringback, a soft tone pair in short bursts (phone sounds are fine as tones)
    n=int(2.0*SR); tt=np.arange(n)/SR; s=(np.sin(2*np.pi*440*tt)+np.sin(2*np.pi*480*tt))*((tt%2.0)<1.0)*0.5
    return lp(s,4)
def scratch(d=0.18):  # a key dragged on plexiglass
    n=int(d*SR); x=bp(rng.standard_normal(n),2500,8000)*(0.6+0.4*np.sin(2*np.pi*90*np.arange(n)/SR)); return x/np.max(np.abs(x))*env(n,0.005,0.05)
# ---------- story beats
hook_end=off["s2"]; b0=off["s8"]; hit=g("s8b")+0.2; end=off["s10"]
add(mus,0.0,pad([50,51,56],hook_end+0.3,att=0.05,rel=0.6),0.2)
add(mus,off["s2"],piano(38,3),0.3)
x=off["s3"]; i=0
while x<b0-1.0:
    c=chords[i%4]; d=min(4.6,b0-x+1.5)
    add(mus,x,pad(c,d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.15); add(mus,x,pad([c[0]-12],d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.11); x+=4.0; i+=1
motif=[74,77,81,80,77,74,73,74]
for day,sc in enumerate(("s3","s4","s5")):   # the music box motif comes back every morning, a little more out of tune
    for k,m in enumerate(motif[:5]): add(mus,off[sc]+0.2+k*0.42,musicbox(m,detune=0.004+0.006*day),0.1)
for at,m in ((off["s3"],38),(off["s4"],38),(off["s5"],37),(off["s6"],36),(off["s7"],35)): add(mus,at,piano(m,5),0.28)
x=b0
while x<off["s10"]-0.5:
    p=(x-b0)/(off["s10"]-b0); add(mus,x,piano(62 if int(x*4)%2 else 63,0.6)*np.exp(-np.arange(int(0.6*SR))/SR*6),0.10+0.2*p); x+=0.5-0.25*p
add(mus,hit,pad([62,63,64,68,69],2.5,att=0.05,rel=1.0),0.22)                 # cluster when the camera reaches his face
add(mus,end,piano(26,4),0.5)
for k,m in enumerate(motif): add(mus,end+0.6+k*0.55,musicbox(m,3,detune=-0.01-0.005*k),0.12)   # broken music box under the choice
gg=np.ones(N); gg[int((hit-0.9)*SR):int(hit*SR)]=0.15; mus*=gg
e=int((T-0.8)*SR); mus[e:]*=np.linspace(1,0,N-e)
irn=int(2.2*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*3.0); ir[0]=4
Lf=1<<int(np.ceil(np.log2(N+irn))); wet=np.fft.irfft(np.fft.rfft(mus,Lf)*np.fft.rfft(ir,Lf),Lf)[:N]
mus=mus+wet/np.max(np.abs(wet))*np.max(np.abs(mus))*0.6; mus/=np.max(np.abs(mus))
# ---------- ambience: drizzle + far traffic outside; bus engine on the bus mornings; muffled behind your window
rn=rain(T); rn/=np.max(np.abs(rn)); traffic=lowp(rng.standard_normal(N),250); traffic/=np.max(np.abs(traffic))
amb=rn*0.35+traffic*0.25+0.1*np.sin(2*np.pi*55*t)
bus=np.zeros(N)
for sc in ("s3","s4","s5"): bus[int(off[sc]*SR):int((off[sc]+D[sc])*SR)]=1
bus=lp(bus,int(0.15*SR)); amb=amb*(1-0.5*bus)+engine(T)*0.55*bus
inside=np.zeros(N)
for sc in ("s1","s8","s9","s10"): inside[int(off[sc]*SR):int((off[sc]+D[sc])*SR)]=1
inside=lp(inside,int(0.15*SR)); amb=amb*(1-0.45*inside)+lowp(amb,900)*0.45*inside
amb[int((hit-0.9)*SR):int(hit*SR)]*=0.3; amb[e:]*=np.linspace(1,0,N-e)
sfx=np.zeros(N)
add(sfx,0.0,sting(2.0),0.5); add(sfx,0.0,thump(),0.9)
add(sfx,off["s3"]-0.05,rewind(0.1),0.0)
add(sfx,off["s2"],rewind(min(1.3,D["s2"])),0.3)
add(sfx,g("s5a")+0.1,hiss(1.0),0.25); add(sfx,g("s5a")+0.9,hiss(0.7),0.18)    # air brakes, doors open
add(sfx,g("s5b")+0.2,hiss(0.6),0.15)                                            # doors close, he stays
add(sfx,g("s6a")+0.3,ring(),0.08)
for k in range(int(D["s7"]*2)):                                                 # key scratches as the words appear
    if g("s7b")-0.3+k*0.18<g("s7b")+1.4: add(sfx,g("s7b")-0.3+k*0.18,scratch(),0.12*rng.uniform(0.5,1))
for k in range(10): add(sfx,g("s7c")+0.1+k*0.06,scratch(0.08),0.15)
add(sfx,off["s8"]+0.15,swish(1.1),0.3)
x=b0+0.3
while x<off["s10"]-0.5:
    p=(x-b0)/(off["s10"]-b0); add(sfx,x,thump(),0.55); add(sfx,x+0.22,thump(),0.35); x+=1.0-0.45*p
add(sfx,hit,sting(2.0),0.45)
x=off["s9"]+0.2
while x<off["s9"]+D["s9"]: add(sfx,x,step_wet(),0.12); x+=0.48
for k in range(int(D["s9"]/0.5)): add(sfx,off["s9"]+0.3+k*0.5,jingle(),0.05)
x=end+0.3
while x<T-0.5: add(sfx,x,tick(),0.12); x+=0.5
bed=mus*0.55+amb*0.25+sfx; bed/=np.max(np.abs(bed))
ve=lp(np.abs(voice),int(0.15*SR)); duck=1-0.5*np.clip(ve/0.05,0,1)
mix=bed*duck*0.55+voice; mix=mix/np.max(np.abs(mix))*0.95
with wave.open('audio3.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print(T)
