import json, numpy as np, wave, soundfile as sf
TL=json.load(open("timeline.json")); D=json.load(open("durs.json")); L=TL["lines"]
order=["s1","s2","s3","s4","s5","s6","s7","s8"]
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
# story beats ("The Doorbell Clip" v2: climax-first hook, then the rewind)
hook_end=off["s2"]                      # cold open on the climax
b0=off["s5"]; b1=g("s6b")+0.6           # build: it turns around... until the doorbell
gap0=g("s6c")-0.2; rev=g("s7b")+L["s7b"][1]*0.8   # near-silence under "Let me in", sting on "can't remember"
ch=off["s8"]
# hook: low cluster under the cold open
add(mus,0.0,pad([50,51,56],hook_end+0.3,att=0.05,rel=0.6),0.2)
x=off["s3"]; i=0
while x<gap0-0.5:
    c=chords[i%4]; d=min(4.6,gap0-x+1.0)
    add(mus,x,pad(c,d,rel=min(1.5,d/2)),0.16); add(mus,x,pad([c[0]-12],d,rel=min(1.5,d/2)),0.12); x+=4.0; i+=1
motif=[74,77,81,80,77,74,73,74]
def play_motif(start,step=0.5,gain=0.18,det=0.0,notes=motif):
    for k,m in enumerate(notes): add(mus,start+k*step,musicbox(m,detune=det),gain)
play_motif(off["s3"]+0.1,step=0.45,gain=0.13); play_motif(off["s4"]+0.2,step=0.5,gain=0.10,det=0.004)
for at,m in ((off["s3"],38),(off["s4"],38),(off["s5"],37)): add(mus,at,piano(m,5),0.33)
x=b0
while x<b1:
    p=(x-b0)/(b1-b0); add(mus,x,piano(62 if int(x*4)%2 else 63,0.6)*np.exp(-np.arange(int(0.6*SR))/SR*6),0.10+0.2*p); x+=0.5-0.27*p
nn=int((b1-b0)*SR); tt_=np.arange(nn)/SR
add(mus,b0,pad([62,63,68],b1-b0,att=(b1-b0)*0.5,rel=0.3)*(0.6+0.4*np.sin(2*np.pi*(4+6*tt_/(b1-b0))*tt_)),0.12)
add(mus,rev,pad([62,63,64,68,69],ch-rev+0.5,att=0.05,rel=0.8),0.22)
add(mus,ch,piano(26,3),0.5)
for k,m in enumerate(motif): add(mus,ch+0.6+k*0.9,musicbox(m,3,detune=-0.01-0.004*k),0.13)
add(mus,ch,pad([50,56],T-ch,att=1.0,rel=1.5),0.10)
gg=np.ones(N); gg[int(gap0*SR):int(rev*SR)]=0.12; mus*=gg
e=int((T-1.2)*SR); mus[e:]*=np.linspace(1,0,N-e)
irn=int(2.2*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*3.0); ir[0]=4
Lf=1<<int(np.ceil(np.log2(N+irn))); wet=np.fft.irfft(np.fft.rfft(mus,Lf)*np.fft.rfft(ir,Lf),Lf)[:N]
mus=mus+wet/np.max(np.abs(wet))*np.max(np.abs(mus))*0.6; mus/=np.max(np.abs(mus))
# ---------- ambience + sfx
drone=0.18*np.sin(2*np.pi*55*t)+0.12*np.sin(2*np.pi*55.6*t)
wind=lp(rng.standard_normal(N),400)*3.0*(0.6+0.4*np.sin(2*np.pi*0.07*t))
hiss=lp(rng.standard_normal(N),30)*0.6  # camera-feed hiss
amb=(drone+wind+hiss); amb[int(gap0*SR):int(rev*SR)]*=0.3; amb[int(ch*SR):]*=0.5; amb[e:]*=np.linspace(1,0,N-e)
sfx=np.zeros(N)
def step(gn=1.0):
    n=int(0.18*SR); tt=np.arange(n)/SR; return (lp(rng.standard_normal(n),6)*np.exp(-tt*30)+np.sin(2*np.pi*70*tt)*np.exp(-tt*25))*gn
def sting(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*tt) for f in (233,247,370,523))*0.25+rng.standard_normal(n)*0.4*np.exp(-tt*3)
    return (s+np.sin(2*np.pi*40*tt)*np.exp(-tt*2)*1.2)*env(n,0.005,1.5)
def thump():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*50*tt*(1-tt))*np.exp(-tt*18)
def tick():
    n=int(0.05*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*2000*tt)*np.exp(-tt*120)
def chime():  # ding-dong doorbell
    out=np.zeros(int(2.2*SR))
    for k,(f0,at) in enumerate(((659,0.0),(523,0.55))):
        n=int(1.6*SR); tt=np.arange(n)/SR; s=(np.sin(2*np.pi*f0*tt)+0.4*np.sin(2*np.pi*f0*2.01*tt))*np.exp(-tt*2.5)
        i=int(at*SR); out[i:i+n]+=s[:len(out)-i]
    return out
def rewind(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f0=300+2500*tt/d
    return lp(np.sin(2*np.pi*np.cumsum(f0)/SR)*0.5+rng.standard_normal(n)*0.3,3)*env(n,0.05,0.2)
# frame-one hit for the cold open
add(sfx,0.0,sting(2.0),0.55); add(sfx,0.0,thump(),0.9)
def tear(d=0.16):  # signal tear: short burst of filtered noise + a low knock
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); return ((x-lp(x,9))*np.exp(-tt*22)*0.6+np.sin(2*np.pi*62*tt)*np.exp(-tt*28))
for at,gn in ((0.75,0.5),(1.5,0.65),(g("s1b")+0.05,0.8)): add(sfx,at,tear(),gn)
# rewind into "one hour earlier"
add(sfx,off["s2"],rewind(min(1.4,D["s2"])),0.25)
# footsteps
def walk(a,b,rate,g0,g1):
    x=a
    while x<b:
        p=(x-a)/max(0.01,b-a); add(sfx,x,step(),g0+(g1-g0)*p); x+=rate
walk(off["s3"]+0.2,off["s4"]-0.2,0.55,0.16,0.06)
walk(off["s5"]+0.1,g("s5a")+L["s5a"][1],0.55,0.06,0.04)
walk(off["s6"]+0.1,g("s6a")+L["s6a"][1]+0.3,0.42,0.06,0.3)
# heartbeat through the build
x=b0+0.3
while x<b1:
    p=(x-b0)/(b1-b0); add(sfx,x,thump(),0.7); add(sfx,x+0.22,thump(),0.45); x+=1.0-0.55*p
add(sfx,g("s5c")+0.5,sting(2.0),0.3)
# the doorbell
add(sfx,off["s6"]+L["s6b"][0]+0.6,chime(),0.35)
add(sfx,rev,sting(3.0),0.5)
x=ch+0.3
while x<T-0.5: add(sfx,x,tick(),0.12); x+=0.5
bed=mus*0.55+amb*0.25+sfx; bed/=np.max(np.abs(bed))
ve=lp(np.abs(voice),int(0.15*SR)); duck=1-0.5*np.clip(ve/0.05,0,1)
mix=bed*duck*0.55+voice; mix=mix/np.max(np.abs(mix))*0.95
with wave.open('audio3.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print(T)
