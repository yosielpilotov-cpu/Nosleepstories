import json, numpy as np, wave, soundfile as sf
TL=json.load(open("timeline.json")); D=json.load(open("durs.json")); L=TL["lines"]
order=["s1","s2","s3","s4","s5","s6","s7","s8","s9"]
off={}; acc=0
for s in order: off[s]=acc; acc+=round(D[s]*30)/30
SR=44100; T=acc; N=int(SR*T); t=np.arange(N)/SR
rng=np.random.default_rng(1)
def g(k): return off[k[:2]]+L[k][0]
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
# story beats ("The 3:17 Texts" Part 2: climax-first hook, then the rewind)
hook_end=off["s2"]
b0=off["s6"]; b1=g("s7b")               # build: the messages... until "someone is picking your lock"
gap0=off["s5"]; rev=g("s5a")+L["s5a"][1]*0.6   # near-silence as the eyes blink out
lock=off["s7"]+L["s7b"][0]+0.2
ch=off["s9"]
add(mus,0.0,pad([50,51,56],hook_end+0.3,att=0.05,rel=0.6),0.2)
x=off["s3"]; i=0
while x<b0-1.0:
    c=chords[i%4]; d=min(4.6,b0-x+1.5)
    add(mus,x,pad(c,d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.16); add(mus,x,pad([c[0]-12],d,att=min(1.5,d/3),rel=min(1.5,d/3)),0.12); x+=4.0; i+=1
motif=[74,77,81,80,77,74,73,74]
def play_motif(start,step=0.5,gain=0.18,det=0.0,notes=motif):
    for k,m in enumerate(notes): add(mus,start+k*step,musicbox(m,detune=det),gain)
play_motif(off["s3"]+0.1,step=0.5,gain=0.12,det=0.004)
for at,m in ((off["s3"],38),(off["s4"],38),(off["s6"],37)): add(mus,at,piano(m,5),0.33)
x=b0
while x<b1:
    p=(x-b0)/(b1-b0); add(mus,x,piano(62 if int(x*4)%2 else 63,0.6)*np.exp(-np.arange(int(0.6*SR))/SR*6),0.10+0.2*p); x+=0.5-0.27*p
nn=int((b1-b0)*SR); tt_=np.arange(nn)/SR
add(mus,b0,pad([62,63,68],b1-b0,att=(b1-b0)*0.5,rel=0.3)*(0.6+0.4*np.sin(2*np.pi*(4+6*tt_/(b1-b0))*tt_)),0.12)
add(mus,b1,pad([62,63,64,68,69],ch-b1+0.5,att=0.05,rel=0.8),0.22)
add(mus,ch,piano(26,3),0.5)
for k,m in enumerate(motif): add(mus,ch+0.6+k*0.9,musicbox(m,3,detune=-0.01-0.004*k),0.13)
add(mus,ch,pad([50,56],T-ch,att=1.0,rel=1.5),0.10)
gg=np.ones(N); gg[int(gap0*SR):int(rev*SR)]=0.15; mus*=gg
e=int((T-1.0)*SR); mus[e:]*=np.linspace(1,0,N-e)
irn=int(2.2*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*3.0); ir[0]=4
Lf=1<<int(np.ceil(np.log2(N+irn))); wet=np.fft.irfft(np.fft.rfft(mus,Lf)*np.fft.rfft(ir,Lf),Lf)[:N]
mus=mus+wet/np.max(np.abs(wet))*np.max(np.abs(mus))*0.6; mus/=np.max(np.abs(mus))
# ---------- ambience + sfx
drone=0.18*np.sin(2*np.pi*55*t)+0.12*np.sin(2*np.pi*55.6*t)
wind=lp(rng.standard_normal(N),400)*3.0*(0.6+0.4*np.sin(2*np.pi*0.07*t))
amb=(drone+wind); amb[int(gap0*SR):int(rev*SR)]*=0.3; amb[int(ch*SR):]*=0.5; amb[e:]*=np.linspace(1,0,N-e)
sfx=np.zeros(N)
def sting(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*tt) for f in (233,247,370,523))*0.25+rng.standard_normal(n)*0.4*np.exp(-tt*3)
    return (s+np.sin(2*np.pi*40*tt)*np.exp(-tt*2)*1.2)*env(n,0.005,1.5)
def thump():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*50*tt*(1-tt))*np.exp(-tt*18)
def tick():
    n=int(0.05*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*2000*tt)*np.exp(-tt*120)
def click():
    n=int(0.12*SR); tt=np.arange(n)/SR; return rng.standard_normal(n)*np.exp(-tt*80)+np.sin(2*np.pi*900*tt)*np.exp(-tt*60)
from scipy.signal import butter, lfilter, sosfilt
# --- lockpick (v4 = short dry ticks, after user feedback; v2, 2026-12-19, after user feedback): small resonant metal ticks from the pins, dry friction of the pick
# in the keyway, the odd heavier pin "set" click, all heard from down the hall (low-passed, small room). No hiss bursts, no beeps.
lock_trk=np.zeros(N)
def lk_add(at,sig,gn=1.0):
    i=int(at*SR); j=min(N,i+len(sig))
    if 0<=i<N: lock_trk[i:j]+=gn*sig[:j-i]
def reson(x,f,tau):
    r=np.exp(-1/(tau*SR)); w=2*np.pi*f/SR
    return lfilter([1-r],[1,-2*r*np.cos(w),r*r],x)
def metal_tick(size=1.0,gn=1.0):
    n=int(0.06*SR); ex=np.zeros(n); k=int(0.0015*SR); ex[:k]=rng.standard_normal(k)*np.linspace(1,0,k)
    out=np.zeros(n)
    for f,tau,w in ((2150,0.006,1.0),(3420,0.004,0.7),(4780,0.003,0.5),(6300,0.002,0.3)):   # very short rings: dry, not tonal
        out+=w*reson(ex,f*size*rng.uniform(0.85,1.15),tau*rng.uniform(0.7,1.3))
    out=out/np.max(np.abs(out))+0.35*ex   # plus the raw tap
    return out/np.max(np.abs(out))*gn
BP_FR=butter(2,[700,3200],btype='band',fs=SR,output='sos')
def friction(d,gn=0.12):
    n=int(d*SR); nz=sosfilt(BP_FR,rng.standard_normal(n))
    am=lp(np.abs(rng.standard_normal(n)),int(0.01*SR)); am/=np.max(am)
    return nz/np.max(np.abs(nz))*am*np.sin(np.linspace(0,np.pi,n))*gn
def pin_set():
    n=int(0.08*SR); tt=np.arange(n)/SR
    tock=sosfilt(butter(2,[150,500],btype='band',fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-tt*90)
    mt=np.zeros(n); m=metal_tick(0.72,1.0); mt[:len(m)]=m
    return mt+0.8*tock/np.max(np.abs(tock))
HP_TK=butter(2,2500,btype='high',fs=SR,output='sos')
def lock_click(gn=1.0):   # v4 (user: "short ticks", v3 sounded like a marble in a can): a dry ~3 ms tick, no body, no knock, no ring
    n=int(0.006*SR); tt=np.arange(n)/SR
    ex=rng.standard_normal(n)*np.exp(-tt*1400)
    tk=sosfilt(HP_TK,ex)+0.4*reson(ex,rng.uniform(4300,4700),0.0008)
    return tk/np.max(np.abs(tk))*gn
def picking(at,dur,gn):   # short ticks in steady little runs, small pauses between runs
    x=at
    while x<at+dur-0.1:
        k=rng.integers(3,6); step=rng.uniform(0.11,0.17)
        for _ in range(k):
            if x>=at+dur: break
            lk_add(x,lock_click(rng.uniform(0.75,1.0)),gn); x+=step*rng.uniform(0.9,1.1)
        x+=rng.uniform(0.25,0.5)
def scrape(d=1.2):  # the "metal on metal" moment: a quick even run of ticks
    n=int(d*SR); out=np.zeros(n); x=0.0
    while x<d-0.02:
        c=lock_click(rng.uniform(0.7,1.0)); i=int(x*SR); j=min(n,i+len(c)); out[i:j]+=c[:j-i]; x+=rng.uniform(0.09,0.12)
    return out
def buzz(d=0.7):
    n=int(d*SR); tt=np.arange(n)/SR; s=np.sign(np.sin(2*np.pi*170*tt))*0.5+np.sin(2*np.pi*340*tt)*0.3
    return lp(s*((tt%0.45)<0.3),8)*env(n,0.01,0.05)
def ping():
    n=int(0.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1318*tt)+0.5*np.sin(2*np.pi*1976*tt))*np.exp(-tt*8)
def rewind(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f0=300+2500*tt/d
    return lp(np.sin(2*np.pi*np.cumsum(f0)/SR)*0.5+rng.standard_normal(n)*0.3,3)*env(n,0.05,0.2)
# cold open: hit + lock being picked + the RUN text
add(sfx,0.0,sting(2.0),0.55); add(sfx,0.0,thump(),0.9)
# Lockpick = the user's chosen sound: "Lockpicking / Picking a Lock" by Jochi SFX (free for video projects, no redistribution,
# so the file is NOT in the repo: download it from the author's free SFX pack and save it as lockpick_ref.wav, mono 44.1 kHz).
# Two passes in it: A = 1.20-5.50 s, B = 6.50-8.78 s. Without the file, the synthetic ticks above are used instead.
import os
REF=None
if os.path.exists("lockpick_ref.wav"):
    REF,_r=sf.read("lockpick_ref.wav"); REF=REF if REF.ndim==1 else REF.mean(1)
def ref_cut(a,b,fi=0.01,fo=0.08):
    x=REF[int(a*SR):int(b*SR)].copy(); x*=env(len(x),fi,fo); return x
if REF is not None: lk_add(0.15,ref_cut(1.20,min(5.50,1.20+hook_end-0.35)),1.0)
else: picking(0.1,hook_end-0.3,0.5); lk_add(0.3,scrape(1.0),0.4)
add(sfx,g("s1b")+1.2,buzz(),0.22); add(sfx,g("s1b")+1.25,ping(),0.12)
add(sfx,off["s2"],rewind(min(1.4,D["s2"])),0.25)
# messages
for k in ("s4b","s6b","s6c","s8a"): add(sfx,g(k)-0.45,buzz(),0.2); add(sfx,g(k)+0.4,ping(),0.1)
# eyes blink out: soft hit
add(sfx,g("s5a")+0.7,thump(),0.6)
# heartbeat through the build
x=b0+0.3
while x<b1:
    p=(x-b0)/(b1-b0); add(sfx,x,thump(),0.7); add(sfx,x+0.22,thump(),0.45); x+=1.0-0.55*p
# the scratch at the front door, then picking
if REF is not None:
    t0=g("s7a")+1.3; lk_add(t0,ref_cut(6.50,8.78),1.0)          # "a scratch, metal on metal"
    t1=t0+2.38; lk_add(t1,ref_cut(1.20,1.20+max(0.5,off["s8"]-t1-0.05),fo=0.3),1.0)   # keeps picking up to the text
else:
    lk_add(g("s7a")+1.3,scrape(1.3),0.55); picking(g("s7a")+2.8,off["s8"]-g("s7a")-2.8,0.6)
# dry, slightly softened top
if REF is None: lock_trk=sosfilt(butter(2,8000,fs=SR,output='sos'),lock_trk)
lock_trk=lock_trk; lock_trk/=np.max(np.abs(lock_trk))   # mixed on its own below, so its clicks stay clear
add(sfx,lock,sting(3.0),0.45)
n=int(1.6*SR); gl=rng.standard_normal(n)*(rng.random(n//800+1).repeat(800)[:n]>0.5); add(sfx,g("s8a")+0.6,gl*env(n,0.01,0.05),0.12)
x=ch+0.3
while x<T-0.5: add(sfx,x,tick(),0.12); x+=0.5
bed=mus*0.55+amb*0.25+sfx; bed/=np.max(np.abs(bed))
ve=lp(np.abs(voice),int(0.15*SR)); duck=1-0.5*np.clip(ve/0.05,0,1)
mix=bed*duck*0.55+lock_trk*0.6*(1-0.3*np.clip(ve/0.05,0,1))+voice; mix=mix/np.max(np.abs(mix))*0.95
with wave.open('audio3.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print(T)
