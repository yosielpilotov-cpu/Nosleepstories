# Voice, recorded effects and score for "Never Hold a Stranger's Dog" -> str/timeline.json, str/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=38.0;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('str/v1.wav')
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1',.05,"Never hold a stranger's dog.",[(.11,1.99)]),('2',2.2,"You're holding one right now.",[(2.83,4.08)]),('3',3.70,"A man said: |“Just one second.”",[(5.01,5.62),(5.86,6.69)]),('4',5.55,"Then he ran.",[(7.05,7.74)]),('5',6.55,"Every other dog is running too.",[(8.33,10.0)]),('6',8.55,"You try to let go.",[(10.56,11.52)]),('7',9.95,"You can't.",[(12.11,12.71)]),('8',11.45,"A jogger stops to help.",[(13.34,14.40)]),('9',12.75,"She takes the leash.",[(14.84,15.71)]),('10',13.90,"Your hand is free.",[(16.15,16.97)]),('11',15.1,"The collar |opens.",[(17.6,18.2),(18.34,19.0)]),('12',17.0,"And closes on her.",[(19.57,20.65)]),('13',18.55,"Now it stands up.",[(21.37,22.42)]),('14',20.30,"Now it holds the leash.",[(23.07,24.48)]),('15',22.05,"You run home. |You lock the door.",[(24.92,25.6),(25.83,26.62)]),('16',24.0,"But your own dog |is barking at your hand.",[(27.02,28.04),(28.17,29.19)]),('17',26.6,"The leash is still there.",[(29.67,30.89)]),('18',28.15,"It goes under the door.",[(31.36,32.49)]),('19',29.75,"It came back for its other dog.",[(32.93,34.88)]),('20',32.0,"A... |you cut the leash.",[(35.31,35.65),(36.0,36.93)]),('21',33.95,"B... |you open the door.",[(37.3,37.59),(37.91,38.85)]),('22',35.85,"You choose.",[(39.25,39.98)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'17':.42,'19':.46}
for k,t,s,g in P:
    a,b=g[0][0]-.05,min(g[-1][1]+.12,len(V0)/SR);y=V0[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('str/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
S='str/sfx/';O='poo/sfx/';G='dog/sfx/'
put(S+'pant.wav',0,.27,0,3.65,fi=.003,fo=.3);put(S+'pant.wav',14.9,.26,2.0,4.4,fi=.2,fo=.2);put(S+'pant.wav',30.2,.20,2.0,3.9,fi=.3,fo=.3,cut=1800)
for t,g in((.10,.34),(1.23,.32),(4.55,.16),(6.88,.24),(7.78,.22),(9.96,.36),(10.28,.24),(12.95,.18),(20.73,.32),(21.48,.32),(28.83,.20),(32.48,.26),(33.58,.26),(34.48,.24),(35.48,.28),(36.38,.30),(37.30,.55)):put(G+'leash1.wav',t,g,1.28,1.95,fo=.2)
put(G+'dogs1.wav',6.45,.26,1.5,3.7,fo=.5);put(G+'dogs2.wav',6.9,.20,1.3,3.1,fo=.5)
put(O+'steps.wav',5.60,.24,0,.95);put(O+'steps.wav',11.40,.15,0,.75);put(O+'steps.wav',22.0,.24,0,1.0)
put(S+'collar.wav',15.80,.30,1.15,1.62);put(S+'collar.wav',17.24,.75,2.15,2.6);put(O+'hit.wav',17.26,.55);put(O+'nails.wav',18.7,.16,0,1.2,fo=.3)
put(O+'hit.wav',22.98,.40,cut=900);put(S+'collar.wav',23.42,.30,2.15,2.5)
put(G+'bark1.wav',23.95,.26,1.3,3.45,fi=.03);put(G+'bark2.wav',26.0,.16,0,.8,cut=2500);put(G+'bark1.wav',29.7,.10,1.3,3.45,fi=.03,cut=800);put(G+'bark2.wav',32.9,.10,0,.8);put(G+'bark2.wav',35.0,.10,0,.8)
put(O+'heart.wav',31.95,.34,0,5.3,fi=.2,fo=.2);put(O+'hit.wav',37.30,.50,fo=.3)
# score: its own hits fall on the collar (17.28) and on the choice (31.8)
m,_=sf.read('str/music.wav');o=int((24-17.28)*SR);m=m[o:o+N].copy();z=np.arange(N)/SR;K=[(0,1.5),(4,1.5),(5.3,1),(13.6,1),(14.1,.45),(16.6,.30),(17.24,.30),(17.28,1.5),(20,1.3),(22,.75),(27.9,.62),(28.2,.34),(29.6,.38),(31.6,1.4),(37.2,1.7),(37.5,1.0),(38,0)]
m*=np.interp(z,[k[0] for k in K],[k[1] for k in K])[:,None]*.63;m[:240]*=np.linspace(0,1,240)[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.45*pr)[:,None];fx*=(1-.45*pr)[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('str/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
