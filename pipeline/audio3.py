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
# ---------- music (same score, re-timed to scenes)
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
gap_a=ge("s7a")+0.3
x=0.5; i=0
while x<gap_a-0.5:
    c=chords[i%4]; d=min(4.6,gap_a-x+1.0); put=add
    add(mus,x,pad(c,d,rel=min(1.5,d/2)),0.16); add(mus,x,pad([c[0]-12],d,rel=min(1.5,d/2)),0.12); x+=4.0; i+=1
motif=[74,77,81,80,77,74,73,74]
def play_motif(start,step=0.5,gain=0.18,det=0.0):
    for k,m in enumerate(motif): add(mus,start+k*step,musicbox(m,detune=det),gain)
play_motif(1.0); play_motif(off["s2"]+0.3,gain=0.12); play_motif(off["s3"],step=0.6,gain=0.11,det=0.003); play_motif(off["s4"],step=0.6,gain=0.12,det=0.006)
for sc,m in (("s3",38),("s4",38),("s5",37)): add(mus,off[sc],piano(m,5),0.35)
b0=off["s5"]; b1=g("s6b")-0.3; x=b0
while x<b1:
    p=(x-b0)/(b1-b0); add(mus,x,piano(62 if int(x*4)%2 else 63,0.6)*np.exp(-np.arange(int(0.6*SR))/SR*6),0.10+0.2*p); x+=0.5-0.25*p
n=int((b1-b0)*SR); tt=np.arange(n)/SR
add(mus,b0,pad([62,63,68],b1-b0,att=(b1-b0)*0.5,rel=0.3)*(0.6+0.4*np.sin(2*np.pi*(4+6*tt/(b1-b0))*tt)),0.12)
add(mus,b1,pad([62,63,64,68],gap_a-b1+0.8,att=0.05,rel=1.5),0.2)
r=off["s8"]+0.3
for k,m in enumerate(motif[:5]): add(mus,r+k*0.9,musicbox(m,3,detune=-0.01-0.004*k),0.16)
add(mus,r+4.5,musicbox(62,4,detune=-0.03),0.15); add(mus,off["s9"],piano(26,3),0.5)
gg=np.ones(N); gg[int(gap_a*SR):int(off["s8"]*SR)]=0.15; mus*=gg
e=int((off["s9"]+0.5)*SR); mus[e:]*=np.linspace(1,0,N-e)
irn=int(2.2*SR); ir=rng.standard_normal(irn)*np.exp(-np.arange(irn)/SR*3.0); ir[0]=4
Lf=1<<int(np.ceil(np.log2(N+irn))); wet=np.fft.irfft(np.fft.rfft(mus,Lf)*np.fft.rfft(ir,Lf),Lf)[:N]
mus=mus+wet/np.max(np.abs(wet))*np.max(np.abs(mus))*0.6; mus/=np.max(np.abs(mus))
# ---------- ambience + sfx
drone=0.18*np.sin(2*np.pi*55*t)+0.12*np.sin(2*np.pi*55.6*t)
wind=lp(rng.standard_normal(N),400)*3.0*(0.6+0.4*np.sin(2*np.pi*0.07*t))
amb=(drone+wind)*np.clip(t/2,0,1); amb[int(gap_a*SR):int(off["s8"]*SR)]*=0.3; amb[e:]*=np.linspace(1,0,N-e)
sfx=np.zeros(N)
def buzz(d=0.9):
    n=int(d*SR); tt=np.arange(n)/SR; s=np.sign(np.sin(2*np.pi*170*tt))*0.5+np.sin(2*np.pi*340*tt)*0.3
    return lp(s*((tt%0.45)<0.3),8)*env(n,0.01,0.05)
def ping():
    n=int(0.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1318*tt)+0.5*np.sin(2*np.pi*1976*tt))*np.exp(-tt*8)
add(sfx,g("s1a"),buzz(),0.25)
for k in ("s2b","s4b","s4c","s7a"): add(sfx,g(k)-0.9,buzz(0.7),0.22); add(sfx,g(k)-0.05,ping(),0.10)
n=int(2.2*SR); tt=np.arange(n)/SR
fl=(np.sin(2*np.pi*120*tt)+0.15*rng.standard_normal(n))*(rng.random(n//1470+1).repeat(1470)[:n]>0.25)
add(sfx,g("s3b"),lp(fl,4)*env(n,0.01,0.1),0.1)
def click():
    n=int(0.12*SR); tt=np.arange(n)/SR; return rng.standard_normal(n)*np.exp(-tt*80)+np.sin(2*np.pi*900*tt)*np.exp(-tt*60)
a_,b_=g("s5b"),ge("s5b")
for at in (a_-0.3,(a_+b_)/2,b_+0.3): add(sfx,at,click(),0.45); add(sfx,at+0.07,click(),0.25)
def thump():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*50*tt*(1-tt))*np.exp(-tt*18)
x=b0+0.3
while x<b1:
    p=(x-b0)/(b1-b0); add(sfx,x,thump(),0.7); add(sfx,x+0.22,thump(),0.45); x+=1.0-0.55*p
def sting(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR
    s=sum(np.sin(2*np.pi*f*tt) for f in (233,247,370,523))*0.25+rng.standard_normal(n)*0.4*np.exp(-tt*3)
    return (s+np.sin(2*np.pi*40*tt)*np.exp(-tt*2)*1.2)*env(n,0.005,1.5)
add(sfx,b1,sting(),0.4); add(sfx,off["s8"]+0.4,sting(3.5),0.5)
n=int(1.9*SR); gl=rng.standard_normal(n)*(rng.random(n//800+1).repeat(800)[:n]>0.5); add(sfx,gap_a,gl*env(n,0.01,0.05),0.16)
bed=mus*0.55+amb*0.25+sfx; bed/=np.max(np.abs(bed))
ve=lp(np.abs(voice),int(0.15*SR)); duck=1-0.5*np.clip(ve/0.05,0,1)
mix=bed*duck*0.55+voice; mix=mix/np.max(np.abs(mix))*0.95
with wave.open('audio3.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print(T)
