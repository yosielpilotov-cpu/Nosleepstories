# Voice, recorded effects and score for "Never Hold a Stranger's Dog, Part 2" -> cut/timeline.json, cut/mix.wav. Run from the work folder.
import json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D=39.2;N=int(D*SR);R=np.random.default_rng(5);V0,_=sf.read('cut/v1.wav')
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])   # kw(), oldmic()
# line: start in the film, then the words with where each phrase sits in the take
P=[('1', 0.05, "You're on a leash.", [(0.1, 1.05)]), ('2', 1.25, 'And something outside is holding it.', [(1.69, 3.39)]), ('3', 3.25, 'A stranger asked you to hold his dog.', [(4.18, 5.85)]), ('4', 5.2, "It wasn't a dog.", [(6.53, 7.6)]), ('5', 6.6, "Now it's pulling you to the door.", [(8.25, 9.77)]), ('6', 8.4, 'So you cut the leash.', [(10.24, 11.27)]), ('7', 9.95, 'The pulling stops.', [(11.81, 12.83)]), ('8', 11.3, 'Then your dog stops barking.', [(13.44, 14.84)]), ('9', 13.0, "He's looking behind you.", [(15.57, 16.73)]), ('10', 15.3, 'You cut the only thing keeping it outside.', [(17.93, 20.74)]), ('11', 18.35, 'It opens a collar.', [(21.48, 22.47)]), ('12', 19.55, 'Your size.', [(23.05, 23.76)]), ('13', 20.5, 'But you remember who wore it first.', [(24.29, 25.88)]), ('14', 22.35, 'So you close it on its neck.', [(26.22, 27.55)]), ('15', 24.25, 'It sits.', [(27.95, 28.59)]), ('16', 25.2, "She's free.", [(28.98, 29.58)]), ('17', 26.15, "You're not.", [(30.06, 30.72)]), ('18', 27.2, 'If you let go...', [(31.21, 32.09)]), ('19', 28.45, 'it stands up.', [(32.45, 33.26)]), ('20', 30.05, 'Now you know why that man ran.', [(33.76, 35.65)]), ('21', 32.3, 'So you go back to the park.', [(36.43, 37.73)]), ('22', 33.9, 'You find someone nice.', [(38.16, 39.23)]), ('23', 35.3, '“Could you hold my dog?”', [(39.6, 40.54)]), ('24', 36.55, '“Just one second.”', [(40.86, 41.57)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'10':.42,'20':.42}
for k,t,s,g in P:
    a,b=g[0][0]-.05,min(g[-1][1]+.12,len(V0)/SR);y=V0[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**.75
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.3;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y;w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w}
json.dump({'dur':D,'lines':L},open('cut/timeline.json','w'))
ks=list(L);gaps={f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])};print('gaps',gaps)
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
S='str/sfx/';O='poo/sfx/';G='dog/sfx/';leash=lambda t,g:put(G+'leash1.wav',t,g,1.28,1.95,fo=.2)
put(S+'pant.wav',0,.17,0,1.2,fi=.003,fo=.25);put('fou/slow1.wav',0,.12,0,6.5,fi=.5,fo=1.5)
for t,g in((.10,.30),(1.33,.32),(2.03,.24),(2.60,.26),(4.02,.14),(5.53,.24),(6.13,.22),(6.60,.36),(7.20,.32),(7.76,.36),(24.2,.16),(26.2,.24),(26.45,.22),(26.7,.24),(29.53,.40),(36.1,.18)):leash(t,g)
put(G+'bark1.wav',1.15,.09,1.3,3.45,fi=.05,cut=1600);put(G+'bark1.wav',6.5,.10,1.3,3.45,fi=.05,cut=1600);put(G+'bark2.wav',9.1,.10,0,.8,cut=1600);put(G+'bark1.wav',10.55,.13,1.3,2.78,fi=.05,fo=.03)
put('cut/snip.wav',9.47,.80,1.36,1.75,fi=.002);put(O+'nails.wav',10.15,.08,0,.9,fo=.3)
put('cut/creak.wav',13.45,.26,1.0,2.55,fi=.05,fo=.15);put('fou/slow2.wav',9.0,.36,0,6.02,fi=1.0,fo=.03)
put(O+'hit.wav',15.0,1.0);put(O+'land.wav',15.0,.40,0,.8);put(S+'pant.wav',16.2,.14,2.0,4.4,fi=.3,fo=.3)
put(S+'collar.wav',18.74,.34,1.15,1.62);put(S+'collar.wav',23.78,.90,2.15,2.6);put(O+'hit.wav',23.80,.42,cut=1200)
put(S+'collar.wav',25.32,.40,1.15,1.62);put(O+'steps.wav',25.62,.24,0,.55)
put(O+'heart.wav',27.2,.20,0,2.6,fi=.2,fo=.1);put('fou/slow2.wav',28.2,.26,4.0,5.4,fi=.3,fo=.05,cut=1500)
put(O+'steps.wav',30.0,.22,0,1.0);put(O+'steps.wav',31.0,.18,0,.95);put(O+'steps.wav',36.7,.24,0,1.0);put(O+'steps.wav',37.6,.26,0,.75)
put('fou/slow2.wav',36.0,.34,2.9,6.02,fi=.6,fo=.03);put(O+'hit.wav',38.97,.45,cut=900,b=.23,fo=.03)
# score: one worn toy piano under everything; it stops for the door (15.0) and the collar (23.8)
mb,_=sf.read('cut/music.wav');mb/=np.sqrt((mb[:30*SR]**2).mean());z=np.arange(N)/SR;m=mb[:N].copy()
m*=np.interp(z,[0,.05,12.6,13.6,14.9,15.0,15.6,16.6,23.4,23.78,24.3,24.8,27.2,28.2,29.6,30.2,38.0,38.9,39.2],[0,.062,.062,.040,.025,0,0,.055,.055,.012,.012,.060,.060,.042,.042,.062,.062,.05,.03])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.45*pr)[:,None];fx*=(1-.45*pr)[:,None]
du=np.ones(N);V3=bp(v,300,4000);M3=bp(m.mean(1),300,4000);F3=bp(fx.mean(1),300,4000);w=int(.15*SR)
for l in L.values():
    A,B_=int(l['s']*SR),int(l['e']*SR);g=1.0
    while g>.35 and 20*np.log10(V3[A:B_].std()/np.std(M3[A:B_]*g+F3[A:B_]))<8.2:g-=.03
    du[max(0,A-w):B_+w]=np.minimum(du[max(0,A-w):B_+w],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];m*=du[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=v[:,None]*1.0+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('cut/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('music dB/2s',[round(float(20*np.log10(m[i:i+2*SR].std()+1e-9))) for i in range(0,N,2*SR)])
