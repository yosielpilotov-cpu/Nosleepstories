# Voices, recorded effects and music -> nf/timeline.json (lines, words, mouths) and nf/mix.wav. Run from the folder that holds nur/ and nf/.
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;D=75.2;N=int(round(D*24))*2000;W=json.load(open('nur/words.json'));V={k:sf.read(f'nur/{k}.wav')[0] for k in('v1','vb2','vk1','vm1')}
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
# start, speaker, take, words, yellow words, options
P=[(.05,'n','v1',"There's a nurse in your hallway.",'NURSE',{'y':1640}),(1.62,'n','v1',"And she brought you a birthday cake.",'BIRTHDAY CAKE',{'y':1640}),(3.72,'n','v1',"It's not your birthday.",'NOT',{}),(5.25,'n','v1','Four candles.','FOUR',{}),
(6.62,'n','v1',"She doesn't speak.",'SPEAK',{'y':1690}),(8.05,'n','v1',"She doesn't blink.",'BLINK',{'y':1690,'m':20}),(9.55,'k','vk1',"Whatever she does... don't blow them out.",'DON’T BLOW',{}),(12.72,'n','v1',"Your little sister isn't even surprised.",'SURPRISED',{}),
(15.25,'n','v1','You look back.','',{}),(16.55,'n','v1','Three candles.','THREE',{}),(17.98,'n','v1','And you never saw her move.','NEVER',{'y':1690}),(20.05,'n','v1','The room is freezing.','FREEZING',{}),(22.2,'n','v1','Then Mom opens the door.','MOM',{}),
(24.15,'m','vm1','Nora?','',{}),(25.0,'m','vm1','Who are you talking to?','WHO',{}),(26.95,'n','v1',"She's looking right at the nurse.",'NURSE',{'y':1690}),(28.95,'n','v1',"She can't see her.",'CAN’T',{'red':1,'y':1690}),(30.75,'n','v1','Two candles.','TWO',{'y':1690}),
(32.35,'k','vk1','Please.','',{}),(33.2,'k','vk1','Not again.','AGAIN',{'red':1}),(34.95,'n','vb2','Again?','AGAIN',{'red':1,'y':1690}),(36.35,'n','vb2','One candle.','ONE',{'y':1640}),(37.72,'n','vb2',"She's close enough to kiss you goodnight.",'KISS',{'y':1690,'m':22}),
(40.45,'n','vb2','So you blow.','BLOW',{'y':1690}),(42.9,'n','vb2',"The flame doesn't move.",'DOESN’T',{'red':1,'y':1690}),(45.3,'n','vb2','You blow harder.','HARDER',{'y':1690}),(47.85,'n','vb2','Nothing.','NOTHING',{'red':1,'y':1690}),(49.05,'n','vb2','And the nurse nods.','NODS',{'y':1690,'m':22}),
(51.45,'n','vb2',"Your sister's breath is white in the cold.",'BREATH',{}),(54.75,'n','vb2',"So was Mom's.",'',{}),(56.5,'n','vb2',"You don't have any.",'DON’T',{'red':1}),(58.75,'n','vb2','Not since the ice broke.','ICE',{'red':1,'y':1640}),
(62.35,'w','vm1','Ready?','READY',{'y':1700}),(63.55,'n','vb2','You could go.','GO',{'y':1700}),(65.0,'k','vk1',"Don't go.",'DON’T',{}),(66.2,'n','vb2',"But she's crying.",'',{}),(67.95,'n','vb2','So you stay.','STAY',{'y':1700}),
(69.7,'n','vb2','And you forget.','FORGET',{'red':1,'y':1600}),(73.55,'n','vb2','And tomorrow night...','',{})]
v=np.zeros(N);L={};room=np.zeros(N);cur={k:0 for k in W};env={'k':np.zeros(int(D*24)+3),'m':np.zeros(int(D*24)+3)}
cl=lambda s:re.sub(r'[^a-z]','',s.lower())
for n,(t,who,tk,text,hot,o) in enumerate(P):
    ws=text.split();A=W[tk];i=cur[tk]
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)];cur[tk]=i+len(ws);a=max(0,q[0][1]-.07);b=q[-1][2]+.16
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.03)
    y=V[tk][int(a*SR):int(b*SR)].copy();e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same'));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600);a+=c0/SR;y=y[c0:c1]
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'k':.115,'m':.115,'w':.105}[who]/r)**(.8 if who=='n' else .95)
    if who!='n':y*=min(10**(-24.5/20)/y.std(),.95/np.abs(y).max())
    f=500;y[:f]*=np.linspace(0,1,f);y[-1800:]*=np.linspace(1,0,1800);j=int(t*SR);y=y[:N-j];v[j:j+len(y)]+=y
    if who!='n':
        for d,g in((.027,.15),(.049,.10),(.083,.06)):
            z=lp(y,3200)*g;k=j+int(d*SR);room[k:k+len(z)]+=z[:max(0,N-k)]
    if who in env:
        e=np.sqrt(np.convolve(y**2,np.ones(1500)/1500,'same'))
        for fr in range(int(t*24),int((t+len(y)/SR)*24)+1):
            p=int((fr/24-t)*SR)
            if 0<=p<len(e):env[who][fr]=min(1,(e[p]/.13)**.8)
    L[f'{n:02d}']={'s':t,'e':round(t+len(y)/SR,3),'w':[[x,round(max(t,t+w[1]-a),3)] for x,w in zip(ws,q)],'who':who,'hot':hot.split(),**o}
    if who!='n':L[f'{n:02d}']['w'][0][0]='“'+ws[0];L[f'{n:02d}']['w'][-1][0]+='”'
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('nf/timeline.json','w'))
K=list(L);print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
w,_=sf.read('nur/wind.wav');ln=len(w)/SR;z=np.arange(N)/SR;t=0
while t<D:put('nur/wind.wav',t,.085,0,None,fi=.02 if t==0 else 1.2,fo=1.2);t+=ln-1.2
quiet=np.interp(z,[0,41.2,41.5,42.75,43.2,46.3,46.6,47.75,48.2,D],[1,1,.04,.04,.8,.8,.04,.04,.8,1]);fx*=quiet[:,None]
S='nur/';put(S+'puff.wav',16.35,.42,0,1.2);put(S+'puff.wav',26.8,.34,0,1.0);put(S+'puff.wav',36.38,.46,0,1.2)
put('hst/drip.wav',20.55,.16,1.22,1.7,fi=.004);put('hst/drip.wav',21.45,.13,1.22,1.7,fi=.004)
put('ord/sfx/door.wav',22.5,.24,0,.95);put('ord/sfx/door.wav',30.1,.22,0,.8,cut=2200)
put('fou/slow1.wav',27.6,.10,0,5.6,fi=1.2,fo=1.5);put('poo/sfx/heart.wav',37.4,.20,0,3.8,fi=.4,fo=.2);put('fou/slow2.wav',38.4,.15,3.0,6.0,fi=1.6,fo=.05)
put('poo/sfx/heart.wav',43.2,.15,0,3.1,fi=.3,fo=.1);put(S+'ice.wav',58.45,.62,.35,3,fo=.6);put('fou/slow1.wav',61.2,.09,0,5.6,fi=1,fo=1.5)
for a in(69.95,):put(S+'scratch.wav',a,.36,.05,1.25,fo=.1)
put('fou/slow1.wav',72.2,.10,0,3.0,fi=1.4,fo=.05)
mb,_=sf.read('nur/music.wav');mb=mb/np.sqrt((mb**2).mean());m=np.zeros((N,2));k=min(N,len(mb));env5=np.sqrt(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'));mb/=np.maximum(env5,.35)[:,None]**.7;m[:k]=mb[:k]
m*=np.interp(z,[0,.04,30,31,40,41.2,41.4,42.8,44,46.2,46.5,48,49,56.2,57,61,68,72,D-.05,D],[0,.050,.050,.042,.050,.040,0,0,.034,.034,0,0,.044,.044,.034,.058,.058,.062,.055,.03])[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.15*SR)
for l in L.values():
    A,B=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[A:B].std()/(M3[A:B].std()*g+1e-9))<9:g-=.03
    du[max(0,A-wd):B+wd]=np.minimum(du[max(0,A-wd):B+wd],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('nf/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB')
print('line levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
