# Voice, recorded effects and score for "One More Coat", Part 1 -> cop/timeline.json, cop/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=44.0;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('coa/v2.wav');V9,_=sf.read('cop/n1.wav');OFF=100.;V9=V9 if V9.ndim==V0.ndim else V9.mean(1)
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1',.05,"There's one more coat than there are guests.",[(.11,2.45)]),('2',2.68,'And that one|has feet.',[(3.14,3.96),(4.18,5.09)]),('3',4.95,"Your best friend's party.",[(6.1,7.3)]),('4',6.45,'Eight guests.',[(8.0,8.77)]),('5',7.50,'Nine coats.',[(9.3,10.19)]),('6',8.68,'You look away.',[(10.91,11.71)]),('7',9.80,"Now it's one hook closer to the door.",[(12.37,14.44)]),('8',12.22,'It only moves...|when somebody leaves.',[(15.13,16.19),(16.42,17.55)]),('9',15.00,'Because everyone who leaves...|takes a coat.',[(18.15,19.6),(19.98,20.8)]),('10',17.95,'“I’m heading out,”|says Dana.',[(21.42,22.05),(22.42,23.06)]),('11',19.84,'You grab her coat first.',[(23.49,24.61)]),('13',21.26,'She gets home safe.',[(26.43,27.4)]),('14',22.54,'So you hand out every coat.',[(27.91,29.45)]),('16',24.48,"Until there's only one left on the rack.",[(31.56,33.79)]),('17',27.19,"And it isn't yours.",[(34.45,35.97)]),('18',29.05,'Yours...|is already walking home.',[(36.74,37.28),(37.64,39.11)]),('19',31.72,'With your keys in the pocket.',[(39.69,41.08)]),
   ('20',33.74,'The red one opens its sleeves.',[(100.12,102.12)]),('21',35.88,'“Don’t forget your coat,”',[(103.36,104.48)]),('22',37.16,'says your best friend.',[(105.17,106.28)]),('23',38.5,'A...|you put it on.',[(107.48,107.82),(108.38,109.22)]),('24',40.42,'B...|you leave without one.',[(110.0,110.4),(110.95,112.0)]),('25',42.62,'You choose.',[(112.88,113.72)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'2':.40,'18':.42,'20':.42}
for k,t,s,g in P:
    U,o=(V9,OFF) if g[0][0]>=OFF else (V0,0.);a,b=g[0][0]-.05,min(g[-1][1]+.12,o+len(U)/SR);y=U[int((a-o)*SR):int((b-o)*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('cop/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
O='poo/sfx/';DR='ord/sfx/door.wav';coat=lambda t,g:put('coa/coat.wav',t,g,CO,CO+.55,fi=.01,fo=.2)
LK=2.75;CO=1.15
for t,g in((0,.026),(9.2,.024),(18.4,.022)):put('coa/party.wav',t,g,0,10,fi=.5 if t else .02,fo=.8)
put('fou/slow1.wav',0,.10,0,6.5,fi=.5,fo=1.5);put(O+'steps.wav',9.72,.16,0,.5);put(O+'steps.wav',12.2,.05,0,.9);put(DR,13.02,.17,0,.9)
put(O+'steps.wav',13.5,.10,0,.9);coat(20.10,.34);put(O+'steps.wav',21.14,.12,0,1.0)
for t in(22.74,23.14,23.51,23.87,24.21):coat(t,.10)
put('coa/jingle.wav',29.07,.08,1.0,3.4,fi=.2);put('coa/jingle.wav',31.61,.26,1.75,3.6,fi=.02,fo=.3);put(O+'night.wav',28.97,.05,0,4.4,fi=.3,fo=.1)
put('fou/slow2.wav',27.41,.32,0,6.02,fi=3.4,fo=.03);put(O+'hit.wav',33.43,1.0);put(O+'land.wav',33.43,.40,0,.8);coat(33.46,.40)
put(O+'night.wav',35.85,.045,0,6,fi=.3,fo=1.5);coat(38.62,.16);put('fou/slow1.wav',38.2,.10,0,5.8,fi=1.5,fo=.1)
# score: one worn music box under everything; it stops for the sleeves
mb,_=sf.read('coa/music.wav');mb/=np.sqrt((mb[:30*SR]**2).mean());z=np.arange(N)/SR;m=mb[:N].copy()
m*=np.interp(z,[0,.05,28.5,29.5,33.2,33.43,33.9,34.8,44],[0,.062,.062,.045,.024,0,0,.056,.062])[:,None]
for a,b in((4.95,6.2),(12.2,14.7),(24.5,26.9),(27.2,28.75)):m*=(1-.42*np.interp(z,[a-.3,a,b,b+.3],[0,1,1,0]))[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.45*pr)[:,None];fx*=(1-.45*pr)[:,None]
du=np.ones(N);V3=bp(v,300,4000);M3=bp(m.mean(1),300,4000);F3=bp(fx.mean(1),300,4000);w=int(.15*SR)
for l in L.values():
    A,B_=int(l['s']*SR),int(l['e']*SR);g=1.0
    while g>.35 and 20*np.log10(V3[A:B_].std()/np.std(M3[A:B_]*g+F3[A:B_]))<8.2:g-=.03
    du[max(0,A-w):B_+w]=np.minimum(du[max(0,A-w):B_+w],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];m*=du[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('cop/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
