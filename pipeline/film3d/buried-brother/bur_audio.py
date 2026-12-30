# Voice, recorded effects and score for "You Buried Your Brother in the Sand" -> bur/timeline.json, bur/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=39.4;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('bur/v1.wav')
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1',.05,'You buried your brother in the sand.',[(.23,2.09)]),('2',2.18,'And he just waved at you...|from the water.',[(2.77,4.05),(4.43,5.13)]),('3',4.88,'But his head is still here.',[(5.94,7.84)]),('4',7.10,'“Quit staring.|Dig me out.”',[(8.76,9.6),(9.92,10.46)]),('5',9.18,"You don't touch the shovel.",[(11.22,12.75)]),('6',11.02,'You ask it something only he would know.',[(13.39,15.44)]),('7',13.42,'“What did I break when we were kids?”',[(16.14,17.8)]),('8',15.34,'“My nose,”|it says.|“Twice.”',[(18.52,19.21),(19.45,20.0),(20.57,21.1)]),('9',18.12,'Correct.',[(21.81,22.43)]),('10',19.08,"And the one in the water won't answer.",[(23.19,24.92)]),('11',21.12,'He just keeps waving.',[(25.52,26.64)]),('12',22.58,'So you dig.',[(27.29,27.96)]),('13',24.02,'One hand.',[(28.51,29.07)]),('14',25.05,'Two hands.',[(29.69,30.4)]),('15',26.92,'Three.',[(31.21,31.64)]),('16',28.10,'You told the nose story at lunch.',[(32.62,34.76)]),('17',30.55,'Sitting right on top of it.',[(35.41,36.92)]),('18',32.46,'You run.',[(37.62,38.18)]),('19',33.40,'The sand runs faster.',[(38.55,39.76)]),('20',35.00,'And your brother is still waving.',[(40.15,41.73)]),('21',37.02,'He was never waving hello.',[(42.56,44.41)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'15':.42,'17':.42,'21':.40}
for k,t,s,g in P:
    a,b=g[0][0]-.05,min(g[-1][1]+.12,len(V0)/SR);y=V0[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('bur/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
O='poo/sfx/';dig=lambda t,g:put('bur/dig.wav',t,g,.26,.62,fi=.01,fo=.12)
for t in (0,11.2,22.4,33.6):put('bur/sea.wav',t,.055,0,12,fi=.6 if t else .02,fo=.8)
put('fou/slow1.wav',0,.10,0,6.5,fi=.5,fo=1.5)
for t in (22.70,23.10,23.44):dig(t,.33)
dig(23.84,.36);dig(24.90,.40);put('fou/slow2.wav',20.33,.34,0,6.02,fi=1.0,fo=.03)
put(O+'hit.wav',26.34,1.0);put(O+'land.wav',26.34,.40,0,.8);dig(26.60,.30);dig(26.83,.26);dig(27.10,.22)
put(O+'heart.wav',28.1,.16,0,2.6,fi=.2,fo=.1);dig(29.28,.22);dig(29.9,.20);put('bur/rumble.wav',29.4,.26,.8,4.6,fi=.5,fo=.4);put('bur/rumble.wav',32.4,.34,1.6,4.4,fi=.1,fo=.5)
put(O+'steps.wav',32.45,.24,0,1.0);put(O+'steps.wav',33.42,.22,0,1.0);put(O+'steps.wav',34.30,.20,0,.6)
for t in (32.6,33.1,33.6,34.1,34.5):dig(t,.22)
dig(37.05,.26);dig(38.02,.20);put('fou/slow2.wav',36.4,.24,3.0,6.02,fi=.6,fo=.05)
# score: one worn music box under everything; it stops for the third hand
mb,_=sf.read('bur/music.wav');mb/=np.sqrt((mb[:30*SR]**2).mean());z=np.arange(N)/SR;m=mb[:N].copy()
m*=np.interp(z,[0,.05,22.4,23.6,26.1,26.34,26.9,28.0,36.9,38.4,39.4],[0,.062,.062,.040,.022,0,0,.058,.062,.055,.045])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.45*pr)[:,None];fx*=(1-.45*pr)[:,None]
du=np.ones(N);V3=bp(v,300,4000);M3=bp(m.mean(1),300,4000);F3=bp(fx.mean(1),300,4000);w=int(.15*SR)
for l in L.values():
    A,B_=int(l['s']*SR),int(l['e']*SR);g=1.0
    while g>.35 and 20*np.log10(V3[A:B_].std()/np.std(M3[A:B_]*g+F3[A:B_]))<8.2:g-=.03
    du[max(0,A-w):B_+w]=np.minimum(du[max(0,A-w):B_+w],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];m*=du[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('bur/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
