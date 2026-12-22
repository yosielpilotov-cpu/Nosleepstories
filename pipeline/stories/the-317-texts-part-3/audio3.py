# Mix for "The 3:17 Texts" Part 3 – FINALE (2026-12-20): voice + original score (D-minor music box, pads, piano pulse + heartbeat,
# cluster, near-silence before the reveal, broken music box on the end card) + natural SFX built from filtered noise.
import json, numpy as np, wave, soundfile as sf
TL=json.load(open("timeline.json")); D=json.load(open("durs.json")); L=TL["lines"]
order=[f"s{i}" for i in range(1,14)]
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
# ---------- story beats
hook_end=off["s2"]; b0=off["s8"]; eo=g("s9a")+3.0; pull=g("s9b"); slm=g("s9b")+1.55; end=off["s13"]
add(mus,0.0,pad([50,51,56],hook_end+0.3,att=0.05,rel=0.6),0.2)
add(mus,off["s2"],piano(38,3),0.3)
x=off["s4"]; i=0
while x<b0-1.0:
    c=chords[i%4]; d=min(4.6,b0-x+1.5)
    add(mus,x,pad(c,d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.15); add(mus,x,pad([c[0]-12],d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.11); x+=4.0; i+=1
motif=[74,77,81,80,77,74,73,74]
def play_motif(start,step=0.5,gain=0.18,det=0.0,notes=motif):
    for k,m in enumerate(notes): add(mus,start+k*step,musicbox(m,detune=det),gain)
play_motif(off["s5"]+0.1,step=0.5,gain=0.11,det=0.004)
for at,m in ((off["s4"],38),(off["s6"],38),(off["s7"],37)): add(mus,at,piano(m,5),0.3)
x=b0
while x<eo-0.8:
    p=(x-b0)/(eo-b0); add(mus,x,piano(62 if int(x*4)%2 else 63,0.6)*np.exp(-np.arange(int(0.6*SR))/SR*6),0.10+0.2*p); x+=0.5-0.27*p
nn=int((eo-b0)*SR); tt_=np.arange(nn)/SR
add(mus,b0,pad([62,63,68],eo-b0,att=(eo-b0)*0.5,rel=0.3)*(0.6+0.4*np.sin(2*np.pi*(4+6*tt_/(eo-b0))*tt_)),0.12)
add(mus,eo,pad([62,63,64,68,69],slm-eo+0.6,att=0.05,rel=0.5),0.24)       # dissonant cluster as the eyes open
add(mus,off["s10"],pad([50,53,57],g("s12c")-off["s10"]+1,att=1.0,rel=1.0),0.12)   # a sad, almost safe D minor
add(mus,off["s11"],piano(26,3),0.45)
add(mus,g("s12a")-0.1,piano(38,4),0.3); add(mus,g("s12b")-0.05,piano(50,4),0.2); add(mus,g("s12b")-0.05,piano(57,4),0.14)   # the twist: warm, not a scare
for k,m in enumerate(motif): add(mus,g("s12c")+0.12+k*0.55,musicbox(m,3,detune=-0.006-0.003*k),0.13)
add(mus,end,piano(26,4),0.5); add(mus,end+0.15,musicbox(73,3,detune=-0.03),0.15); add(mus,end+0.45,musicbox(74,3,detune=-0.04),0.12)
gg=np.ones(N); gg[int((eo-0.9)*SR):int(eo*SR)]=0.12; mus*=gg      # near-silence right before the eyes
e=int((T-0.8)*SR); mus[e:]*=np.linspace(1,0,N-e)
irn=int(2.2*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*3.0); ir[0]=4
Lf=1<<int(np.ceil(np.log2(N+irn))); wet=np.fft.irfft(np.fft.rfft(mus,Lf)*np.fft.rfft(ir,Lf),Lf)[:N]
mus=mus+wet/np.max(np.abs(wet))*np.max(np.abs(mus))*0.6; mus/=np.max(np.abs(mus))
# ---------- ambience: low drone + winter wind outside (off on the phone/notebook/hallway shots)
drone=0.18*np.sin(2*np.pi*55*t)+0.12*np.sin(2*np.pi*55.6*t)
wind=lp(rng.standard_normal(N),300)*3.0*(0.6+0.4*np.sin(2*np.pi*0.09*t))
outside=np.zeros(N)
for sc in ("s1","s4","s5","s6","s8","s9"): outside[int(off[sc]*SR):int((off[sc]+D[sc])*SR)]=1
outside=lp(outside,int(0.2*SR))
amb=drone*0.6+wind*(0.35+0.65*outside); amb[int((eo-0.9)*SR):int(eo*SR)]*=0.3; amb[int(end*SR):]*=0.4; amb[e:]*=np.linspace(1,0,N-e)
sfx=np.zeros(N)
def steps(at,until,every,gn):
    x=at
    while x<until: add(sfx,x,snowstep(),gn*rng.uniform(0.8,1.0)); x+=every*rng.uniform(0.92,1.08)
# cold open: a hit on frame one, the man's slow steps in the snow, then the text
add(sfx,0.0,sting(2.0),0.5); add(sfx,0.0,thump(),0.9)
steps(0.3,hook_end-0.2,0.62,0.18)
add(sfx,g("s1c")-0.35,buzz(),0.22); add(sfx,g("s1c")-0.3,ping(),0.12)
add(sfx,off["s3"],rewind(min(1.3,D["s3"])),0.3)
add(sfx,g("s4a")+0.3,lockclick(),0.5)
steps(g("s4b")+0.05,off["s5"]+0.2,0.26,0.25)          # you running barefoot through the snow
add(sfx,g("s6a")+0.45,creak(1.2),0.35)
add(sfx,g("s6b")+0.3,flash_click(),0.3)
for k in ("s7a","s7b","s10a"): add(sfx,g(k)-0.45,buzz(),0.2); add(sfx,g(k)+0.4,ping(),0.1)
steps(off["s8"]+0.2,eo-0.9,0.6,0.22)                  # he follows your footprints
x=b0+0.3
while x<eo-0.9:
    p=(x-b0)/(eo-b0); add(sfx,x,thump(),0.6); add(sfx,x+0.22,thump(),0.4); x+=1.0-0.5*p
add(sfx,eo,sting(2.0),0.45)
add(sfx,pull,thump(),0.9); add(sfx,pull+0.05,bp(rng.standard_normal(int(0.4*SR)),300,3000)*env(int(0.4*SR),0.01,0.3),0.25)   # dragged through the snow
add(sfx,slm,slam(),0.85)
x=off["s11"]+0.3
while x<off["s12"]: add(sfx,x,tick(),0.12); x+=0.5
add(sfx,g("s12c")+0.13,flash_click(),0.35)   # hallway light switch
bed=mus*0.55+amb*0.25+sfx; bed/=np.max(np.abs(bed))
ve=lp(np.abs(voice),int(0.15*SR)); duck=1-0.5*np.clip(ve/0.05,0,1)
mix=bed*duck*0.55+voice; mix=mix/np.max(np.abs(mix))*0.95
with wave.open('audio3.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print(T)
