# Voice, recorded effects and score for "Never Hold a Stranger's Dog" -> ord/timeline.json, ord/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=37.6;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('ord/v1.wav')
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1',.05,"It takes your friends in this order.",[(.07,1.87)]),('2',2.10,"And you know |all of them.",[(2.63,3.11),(3.27,3.71)]),('3',3.45,"One rule:",[(4.52,5.04)]),('4',4.20,"Stay in the car.",[(5.57,6.57)]),('5',5.50,"First, the one who says: |“I'll go check.”",[(7.51,9.03),(9.30,10.03)]),('6',8.95,"He did |not check.",[(10.69,11.16),(11.29,11.60)]),('7',10.25,"Then, |the one who laughs |at everything.",[(12.17,12.58),(12.75,13.70),(13.85,14.36)]),('8',12.72,"He told it a joke.",[(15.04,15.91)]),('9',14.35,"It didn't laugh.",[(16.45,17.04)]),('10',15.45,"Then, the one who slept through the rule.",[(17.78,19.71)]),('11',17.75,"She got out to pee.",[(20.29,21.11)]),('12',20.42,"Someone knocks.",[(22.6,23.52)]),('13',21.70,"“It's me.",[(24.2,24.61)]),('14',22.42,"Let me in.”",[(25.23,25.70)]),('15',23.25,"It's his voice.",[(26.64,27.5)]),('16',24.42,"And the one who would never leave |a friend behind",[(28.25,29.84),(29.98,30.68)]),('17',27.10,"opens the door.",[(31.34,32.09)]),('18',28.88,"Now it's |just you.",[(33.2,33.29),(33.48,33.96)]),('19',29.95,"You lock every door.",[(34.77,35.76)]),('20',31.45,"Then a seat belt |clicks",[(36.37,37.13),(37.3,37.77)]),('21',33.20,"behind you.",[(38.23,38.70)]),('22',35.10,"Send this to the one who'd go check.",[(39.69,41.37)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'13':.55,'14':.55,'21':.42}
for k,t,s,g in P:
    a,b=g[0][0]-.05,min(g[-1][1]+.12,len(V0)/SR);y=V0[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('ord/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
S='str/sfx/';M_='ord/sfx/';O='poo/sfx/';G='dog/sfx/'
put(O+'night.wav',0,.10,0,None,fi=.3,fo=.5)
C_=lambda t,g:put(S+'collar.wav',t,g,2.15,2.5)
C_(4.66,.45);put(M_+'door.wav',7.10,.45,.35,1.05);put(O+'steps.wav',8.0,.24,0,.9);put(O+'land.wav',8.86,.30,0,.6);put(O+'hit.wav',9.50,.30,cut=1200)
put(M_+'laugh.wav',10.35,.16,.15,2.1,fo=.2);put(M_+'laugh.wav',12.45,.30,.15,1.55,fo=.02);put(O+'hit.wav',15.08,.5)
put(M_+'door.wav',17.05,.30,.35,1.05);put(O+'nails.wav',18.65,.20,0,.9,fo=.3);put(O+'hit.wav',18.95,.40)
put(M_+'knock.wav',19.47,.75,.25,1.1);C_(26.95,.45);put(M_+'door.wav',27.12,.35,.35,1.0);put(M_+'door.wav',28.25,.60,2.6,3.3)
for t in(30.12,30.40,30.68,30.95):C_(t,.42)
put(M_+'belt.wav',31.55,.10,1.2,2.1,fi=.2);put(M_+'belt.wav',32.43,.60,2.38,2.65);put(O+'heart.wav',31.9,.30,0,2.4,fi=.2,fo=.2);put(O+'hit.wav',34.40,.75)
# score: a sneaking comedy that is cut dead by the knocks, then the drone, whose stab falls when the lamps come on
m1,_=sf.read('ord/music.wav');m2,_=sf.read('ord/music2.wav');z=np.arange(N)/SR;m=np.zeros((N,2));k=int(19.5*SR);m[:k]=m1[:k]*np.interp(z[:k],[0,3.9,4.4,14.05,14.10,15.05,15.12,19.42,19.5],[.62,.62,.85,.85,.0,.0,1,1,0])[:,None]*.75
STAB=9.75;o=34.40-STAB;i=int(o*SR)
q=m2[max(0,-i):];i=max(0,i);q=q[:N-i];zz=z[i:i+len(q)];m[i:i+len(q)]+=q*np.interp(zz,[o+.5,o+3,34.3,34.4,35.0,37.3,37.6],[0,3.0,2.0,2.0,1.7,1.4,0])[:,None]
p=m2[int(11.2*SR):int(19.2*SR)];i=int(19.6*SR);m[i:i+len(p)]+=p*np.interp(np.arange(len(p))/SR,[0,.6,5.5,8],[0,2.8,2.8,0])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.50*pr)[:,None];fx*=(1-.45*pr)[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('ord/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
