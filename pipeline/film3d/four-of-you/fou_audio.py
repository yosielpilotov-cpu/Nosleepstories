# Voice, recorded effects and score for "Four of You Got In This Car" -> fou/timeline.json, fou/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=34.8;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('fou/v1.wav')
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1',.05,"Four of you |got in this car.",[(.18,.66),(.72,1.60)]),('2',1.88,"Now there are |five.",[(2.16,2.82),(2.88,3.20)]),('3',3.18,"Nobody screams.",[(4.10,5.25)]),('4',4.55,"Nobody gets out.",[(5.78,6.70)]),('5',5.68,"You lock the doors.",[(7.24,8.35)]),('6',7.00,"She has an idea.",[(9.02,10.10)]),('7',8.30,"One question each.",[(10.58,11.68)]),('8',9.60,"Something only |a friend would know.",[(12.18,12.88),(12.96,13.85)]),('9',11.55,"He admits |he owes you |twenty dollars.",[(14.50,15.06),(15.10,15.54),(15.62,16.38)]),('10',13.60,"Okay.",[(16.82,17.36)]),('11',14.40,"That's really him.",[(17.73,18.70)]),('12',15.60,"But everyone |gets it right.",[(19.36,19.94),(20.0,20.80)]),('13',17.42,"It's been |listening |the whole trip.",[(21.38,21.80),(21.80,22.28),(22.32,23.35)]),('14',19.75,"Then she remembers:",[(24.22,25.42)]),('15',21.18,"its eyes shine |in the dark.",[(25.88,26.88),(26.92,27.60)]),('16',23.20,"She turns off |the light.",[(28.14,28.90),(28.96,29.40)]),('17',25.25,"You look at each of them.",[(30.18,31.60)]),('18',27.32,"Nothing.",[(32.02,32.90)]),('19',28.62,"So why…",[(33.20,34.05)]),('20',29.80,"is everyone |looking at you?",[(34.40,35.14),(35.18,35.95)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'19':.40,'20':.40}
for k,t,s,g in P:
    a,b=g[0][0]-.05,min(g[-1][1]+.12,len(V0)/SR);y=V0[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('fou/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
S='str/sfx/';M_='ord/sfx/';O='poo/sfx/';G='dog/sfx/'
put(O+'night.wav',0,.10,0,None,fi=.05,fo=.3)
C_=lambda t,g:put(S+'collar.wav',t,g,2.15,2.5)
put('fou/slow1.wav',0,.16,0,6.5,fi=1.0,fo=1.5);put('fou/slow2.wav',26.02,.62,0,6.06,fi=.8,fo=.03);C_(1.76,.6)
for t in(5.72,6.02,6.32,6.60):C_(t,.34)
put(O+'hit.wav',21.95,.26,cut=1500);C_(24.48,.6)
put(O+'heart.wav',24.9,.17,0,None,fi=.2,fo=.3);put(O+'hit.wav',32.08,1.0);put(O+'land.wav',32.08,.45,0,.8)
# score: one creepy music box under everything, in 8 s phrases; it stops for the blast at 32.08 and starts over, so the last seconds lead into the first
mb,_=sf.read('fou/box.wav');mb/=np.sqrt((mb[:30*SR]**2).mean());z=np.arange(N)/SR;m=np.zeros((N,2));k=int(32.08*SR);m[:k]=mb[:k];o=int(32.50*SR);m[o:]=mb[:N-o]
m*=np.interp(z,[0,.05,24.4,25.2,30.9,31.9,32.08,32.49,32.6,34.6,34.8],[0,.060,.060,.050,.050,.022,0,0,.055,.055,.03])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.50*pr)[:,None];fx*=(1-.45*pr)[:,None]
# every line stays at least 8 dB over the music: it dips under the ones that need it
du=np.ones(N);V3=bp(v,300,4000);M3=bp(m.mean(1),300,4000);F3=bp(fx.mean(1),300,4000)
for l in L.values():
    A,B_=int(l['s']*SR),int(l['e']*SR);g=1.0
    while g>.35 and 20*np.log10(V3[A:B_].std()/np.std(M3[A:B_]*g+F3[A:B_]))<8.2:g-=.03
    du[max(0,A-int(.15*SR)):B_+int(.15*SR)]=np.minimum(du[max(0,A-int(.15*SR)):B_+int(.15*SR)],g)
du=np.convolve(np.pad(du,7200,'edge'),np.hanning(14400)/np.hanning(14400).sum(),'same')[7200:-7200];m*=du[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('fou/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
