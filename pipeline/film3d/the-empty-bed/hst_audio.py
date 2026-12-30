# Voice, recorded effects and score for "The Empty Bed" -> hst/timeline.json, hst/mix.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;D=65.6;N=int(D*SR);R=np.random.default_rng(5);V={k:(lambda x:x if x.ndim==1 else x.mean(1))(sf.read(f'hst/{f}.wav')[0]) for k,f in dict(n='v1',m='vm1',w='vn1').items()}
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
src=open('film/poo_audio.py').read();exec(src[src.index('def kw(x)'):src.index('\nWEAR=')])
# id, who (n narrator, m man, w nurse, y you), start, words (| per phrase), phrases in the take
P=[('1','n',.04,'The man in the empty bed|is begging you to close your eyes.',[(.10,1.75),(1.75,3.43)]),('2','m',3.62,'“Close them.|She’s coming.”',[(.11,.71),(1.08,1.83)]),('3','n',5.58,"It's your first night in the hospital.",[(4.87,6.45)]),('4','n',7.42,'No window.',[(7.37,8.08)]),('5','n',8.36,'No clock.',[(8.76,9.41)]),('6','w',9.28,'“That bed’s been empty all week.”',[(.13,2.52)]),('7','m',11.98,'“Whatever she says...|don’t open your eyes.”',[(2.85,3.74),(4.26,5.58)]),('8','n',14.98,'She only checks your drip.',[(13.25,14.40)]),('9','n',16.36,'She seems nice.',[(15.27,16.14)]),('10','n',17.52,'Then you look at the drip.',[(17.18,18.48)]),
 ('11','n',19.62,"It's dripping up.",[(19.63,20.39)]),('12','n',20.72,"It isn't filling you.",[(21.60,22.61)]),('13','n',22.02,"It's emptying you.",[(23.30,24.28)]),('14','n',23.30,'You reach for the button.',[(25.45,26.48)]),('15','m',24.55,'“Don’t.|If you call...|she’s the one who comes.”',[(6.56,6.93),(7.36,7.98),(8.25,9.43)]),('16','n',28.02,"She's back already.",[(27.23,28.11)]),('17','w',29.18,'“Are you awake, sweetheart?”',[(4.50,6.13)]),('18','n',31.12,'Her face is an inch from yours.',[(28.97,30.87)]),('19','w',33.28,'“I know you can hear me.”',[(7.32,8.84)]),('20','n',35.02,'And your eyes are opening.',[(31.51,32.53)]),
 ('21','n',36.78,"The hand isn't hurting you.",[(33.56,34.93)]),('22','n',38.44,"It's hiding you.",[(35.75,36.49)]),('23','w',39.50,'“Just one little look.”',[(10.33,12.23)]),('24','y',43.15,'“Why are you helping me?”',[(10.60,11.68)]),('25','m',44.58,'“Because that was my bed.',[(12.94,14.26)]),('26','m',46.42,'And I looked.”',[(15.22,15.91)]),('27','n',47.66,"So you don't look.",[(37.49,38.51)]),('28','n',49.02,"You don't look.",[(39.16,40.12)]),('29','n',50.42,'And then...|you feel the sun on your face.',[(40.96,41.42),(41.92,43.35)]),('30','w',53.10,'“Good morning, sweetheart. You can open your eyes now.”',[(13.60,16.19)]),('31','w',59.75,'“Don’t worry.|That bed’s empty.”',[(17.28,18.08),(18.36,19.39)])]
v=np.zeros(N);L={};om=np.zeros(N);WEAR={'11':.40,'18':.38,'26':.36};env=np.zeros(int(D*24)+2);room=np.zeros(N)
for k,who,t,s,g in P:
    U=V['m' if who=='y' else who];a,b=g[0][0]-.05,min(g[-1][1]+.10,len(U)/SR);y=U[int(a*SR):int(b*SR)].copy();r=np.sqrt((y[np.abs(y)>.006]**2).mean());y*=(.10/r)**(.75 if who=='n' else .92)
    if who=='y':y=lp(y,2600)*1.25
    if who=='w':y=y+.0*y
    f=700;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR)
    if k in WEAR:q=y.copy();y=oldmic(np.pad(q,(0,2400)),WEAR[k],1)[:len(q)];y*=kw(q)/kw(y)*1.25;om[i:i+len(y)]=1
    y=y[:N-i];v[i:i+len(y)]+=y
    if who in 'wm':  # a little ward around the characters
        for d,gn in((.031,.16),(.057,.12),(.089,.08),(.131,.05)):
            q=lp(y,3200)*gn;j=i+int(d*SR);room[j:j+len(q)]+=q[:max(0,N-j)]
    if who=='m':
        e=np.sqrt(np.convolve(y**2,np.ones(1500)/1500,'same'))
        for fr in range(int(t*24),int((t+len(y)/SR)*24)+1):
            p=int((fr/24-t)*SR)
            if 0<=p<len(e):env[fr]=min(1,(e[p]/.11)**.8)
    w=[]
    for (p,q_),part in zip(g,s.split('|')):
        ws=part.split();c=np.cumsum([0]+[len(x)+1.5 for x in ws]);w+=[[x,round(t+p-a+(q_-p)*c[j]/c[-1],3)] for j,x in enumerate(ws)]
    L[k]={'s':t,'e':round(t+g[-1][1]-a,3),'w':w,'who':who}
json.dump({'dur':D,'lines':L,'env':[round(float(x),3) for x in env]},open('hst/timeline.json','w'))
ks=list(L);print('gaps',{f'{p}-{q}':round(L[q]['s']+.05-L[p]['e'],2) for p,q in zip(ks,ks[1:])})
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
O='poo/sfx/';H='hst/'
for t in np.arange(0,50,8.6):put(H+'ward.wav',t,.050,.3,9.3,fi=.5 if t else .02,fo=.5)
put(H+'ward.wav',58.9,.05,.3,7.0,fi=.3,fo=.1)
put('fou/slow1.wav',0,.10,0,5.6,fi=.4,fo=1.5);put(H+'shoes.wav',3.5,.09,.5,2.1,cut=2500);put(H+'curtain.wav',5.36,.20,.6,1.6,fo=.3)
put(H+'shoes.wav',16.9,.09,1.7,3.3);
for t in(18.95+.30/.6,18.95+1.02+.6):put(H+'drip.wav',t,.26,1.22,1.7,fi=.004)
put('fou/slow1.wav',18.6,.10,0,6,fi=1,fo=1.5);put('str/sfx/collar.wav',26.12,.22,0,.18);put('ord/sfx/belt.wav',26.12,.12,0,.2)
put(H+'shoes.wav',26.9,.16,2.3,3.4);put('ord/sfx/door.wav',27.88,.22,0,.9);put(O+'heart.wav',29.1,.16,0,3.8,fi=.3,fo=.5);put('fou/slow1.wav',29.0,.12,0,7.2,fi=1.5,fo=.4)
put(O+'land.wav',36.36,.34,0,.6);put(O+'heart.wav',36.6,.13,0,4.6,fi=.3,fo=.6);put(H+'shoes.wav',41.45,.14,.5,2.2);put('ord/sfx/door.wav',42.75,.13,0,.8,cut=1800)
put('fou/slow1.wav',46.8,.09,0,6,fi=1,fo=1.5);put('fou/slow2.wav',50.92,.24,0,6.02,fi=3.6,fo=.05)
put(O+'hit.wav',56.92,1.0);put(O+'land.wav',56.92,.42,0,.8);put(O+'heart.wav',57.4,.14,0,1.3,fo=.2);put(H+'shoes.wav',58.95,.10,.5,1.6);put('fou/slow1.wav',61.5,.12,0,4.1,fi=1.6,fo=.05)
mb,_=sf.read('coa/music.wav');mb/=np.sqrt((mb[:30*SR]**2).mean());z=np.arange(N)/SR;ln=len(mb)
m=np.zeros((N,2));xf=2*SR;p=0
while p<N:
    seg=mb[:min(ln,N-p)].copy();q=min(xf,len(seg))
    if p:seg[:q]*=np.linspace(0,1,q)[:,None]
    if p+ln<N:seg[-xf:]*=np.linspace(1,0,xf)[:,None]
    m[p:p+len(seg)]+=seg;p+=ln-xf
m*=np.interp(z,[0,.05,28,29,36.3,37.5,50,55.5,56.9,57.2,58.8,59.6,D],[0,.060,.060,.046,.046,.058,.056,.022,0,0,0,.056,.060])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.45*pr)[:,None];fx*=(1-.45*pr)[:,None]
du=np.ones(N);V3=bp(v,300,4000);M3=bp(m.mean(1),300,4000);F3=bp(fx.mean(1),300,4000);w=int(.15*SR)
for l in L.values():
    A,B_=int(l['s']*SR),int(l['e']*SR);g=1.0
    while g>.2 and 20*np.log10(V3[A:B_].std()/np.std((M3[A:B_]+F3[A:B_])*g))<8.6:g-=.03
    du[max(0,A-w):B_+w]=np.minimum(du[max(0,A-w):B_+w],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];m*=du[:,None];fx*=du[:,None]
h=bp(R.standard_normal(N),500,3000,1);h/=h.std();mic=np.convolve(om,np.ones(2400)/2400,'same')*h*.0035
y=(v+room)[:,None]+mic[:,None]+m+fx;y=np.tanh(y*1.1)/1.1;y[-200:]*=np.linspace(1,0,200)[:,None];sf.write('hst/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B=(m+fx).mean(1)+mic;q=lambda x:bp(x,300,4000);A_,B_=q(v),q(B)
print('voice over bed dB',{k:round(float(20*np.log10(np.std(A_[int(l['s']*SR):int(l['e']*SR)])/np.std(B_[int(l['s']*SR):int(l['e']*SR)]))),1) for k,l in L.items()})
print('level per line',{k:round(float(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std()))) for k,l in L.items()})
