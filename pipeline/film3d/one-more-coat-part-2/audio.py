# Voices, recorded effects and music -> co2/timeline.json (lines, words, mouths) and co2/mix.wav. Run from the folder that holds nur/ and co2/.
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;D=86.7;N=int(round(D*24))*2000;W=json.load(open('co2/words.json'));V={k:sf.read(f'co2/{k}.wav')[0] for k in('v1','v2','vf','vd')}
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
# start, speaker, take, words, yellow words, options
P=[(.05,'n','v1','Something is wearing your coat.','WEARING',{'y':1720}),(2.0,'n','v1','It got home before you.','BEFORE',{'y':1690}),(3.85,'n','v1','And that... is not its face.','NOT',{'red':1,'y':1720}),
(6.75,'n','v1','Tonight, everyone at the party took a coat home.','EVERYONE',{'y':1600}),(9.95,'n','v1',"You're the only one who left without yours.",'ONLY',{'y':1400}),(12.6,'n','v1','So something else went home in it.','ELSE',{'red':1,'y':1690}),(15.0,'n','v1','With your keys.','KEYS',{}),
(16.6,'n','v1','It hangs itself on the hook.','HANGS',{'y':1690}),(18.9,'n','v1',"Like it's waiting for you to put it on.",'WAITING',{'y':1690}),(21.85,'n','v1','Then it smells you.','SMELLS',{'red':1,'y':1690}),(24.85,'n','v1',"Don't breathe.",'BREATHE',{'y':1690}),
(27.6,'n','v1','The face in the cloth moves its lips.','LIPS',{'y':1700}),(30.45,'f','vf','Help me.','HELP',{'y':1700}),(31.75,'f','vf',"It's so... tight in here.",'TIGHT',{'y':1700}),(34.3,'n','v1','You know that voice.','KNOW',{'y':1690}),(36.1,'n','v1','She left the party before you did.','BEFORE',{'y':1690}),
(38.5,'n','v1','And the zipper comes down.','ZIPPER',{'y':1690}),(40.95,'n','v1','Another coat.','',{'y':1690}),(42.25,'n','v1','And another.','',{'y':1690}),(43.5,'n','v1','Eight guests.','EIGHT',{'y':1690}),(44.55,'n','v1','Eight coats.','EIGHT',{'y':1690}),(45.8,'n','v1','Nobody got home.','NOBODY',{'red':1,'y':1690}),
(47.8,'n','v2',"And this... is what's wearing them.",'THIS',{'red':1,'y':1700}),(51.1,'n','v2','It has no eyes.','NO',{'y':1700}),(52.85,'n','v2','It finds you by your coat.','COAT',{'y':1700}),(54.7,'n','v2',"And you're not wearing one.",'NOT',{'y':1400}),(56.2,'n','v2','So you grab one off the rack...','GRAB',{'y':1690}),(57.7,'n','v2','and throw it down the basement stairs.','THROW',{'y':1690}),(59.85,'n','v2','It goes after it.','',{'y':1690}),
(62.85,'n','v2','You did it.','',{'y':1690}),(64.4,'n','v2','Then you read the name on the hook.','NAME',{'y':1690}),(66.75,'n','v2','Dad.','DAD',{'red':1,'y':1690}),(67.7,'n','v2','And the basement light is on.','ON',{'red':1,'y':1690}),(70.45,'d','vd','Hello? Is somebody there?','',{'y':1700}),(72.65,'n','v2','You could warn him.','WARN',{'y':1700}),(74.05,'n','v2','But then it would hear you.','HEAR',{'y':1700}),(75.85,'n','v2',"So you don't.",'DON’T',{'red':1,'y':1700}),
(79.3,'n','v2','Something comes back up the stairs.','BACK',{'y':1660}),(81.95,'n','v2',"It has Dad's voice.",'DAD’S',{'red':1,'y':1690}),(83.75,'d','vd',"It's okay.",'',{'y':1720}),(84.75,'d','vd',"It's only me.",'ME',{'y':1720}),(86.2,'n','v2','But...','',{'y':1720})]
v=np.zeros(N);L={};room=np.zeros(N);cur={k:0 for k in W};env={'f':np.zeros(int(D*24)+3),'d':np.zeros(int(D*24)+3)}
cl=lambda s:re.sub(r'[^a-z]','',s.lower())
for n,(t,who,tk,text,hot,o) in enumerate(P):
    ws=text.split();A=W[tk];i=cur[tk]
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)];cur[tk]=i+len(ws);a=max(0,q[0][1]-.07);b=q[-1][2]+.16
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.03)
    y=V[tk][int(a*SR):int(b*SR)].copy();e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same'));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600);a+=c0/SR;y=y[c0:c1]
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'f':.115,'d':.115}[who]/r)**(.8 if who=='n' else .95)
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
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('co2/timeline.json','w'))
K=list(L);print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
z=np.arange(N)/SR
for t in np.arange(0,D,7.8):put('nur/wind.wav',float(t),.050,0,9,fi=.02 if t==0 else 1.2,fo=1.2)
Z='poo/sfx/';C='co2/'
put(C+'neck.wav',0,.30,0,2.2,fi=.02,fo=.5);put(C+'neck.wav',4.35,.34,0,2.2,fi=.1,fo=.5);put('fou/slow1.wav',0,.13,1.5,6.7,fi=.02,fo=.25)
put(Z+'steps.wav',6.9,.10,0,3.6,cut=2600);put(Z+'night.wav',6.55,.05,0,6,fi=.3,fo=1);put(Z+'steps.wav',12.6,.13,0,2.2);put('coa/coat.wav',13.6,.18,0,1.2)
put('coa/lock.wav',15.35,.34,0,1.4);put('coa/coat.wav',16.7,.30,0,1.7);put('coa/coat.wav',19.5,.20,0,1.5);put(Z+'heart.wav',21.6,.13,0,7,fi=.6,fo=.8)
put(C+'sniff.wav',22.9,.50,.8,2.4,fi=.05);put(C+'sniff.wav',25.6,.60,2.6,5.2,fi=.05);put('fou/slow2.wav',21.6,.10,0,6,fi=2,fo=.4)
put(C+'neck.wav',36.4,.24,1.0,3.2,fi=.05,fo=.4);put(C+'zip.wav',38.75,.50,.6,3.9,fi=.03,fo=.3);put('coa/coat.wav',40.8,.30,0,1.0);put('coa/coat.wav',42.05,.30,0,1.0)
put('fou/slow2.wav',42.9,.26,0,6.0,fi=3.5,fo=.03);put(C+'neck.wav',44.4,.20,0,3,fi=.3)
put(Z+'hit.wav',48.95,.95);put(C+'neck.wav',49.1,.55,1.2,5,fi=.02,fo=.6);put(C+'sniff.wav',53.0,.42,2.6,4.6,fi=.05)
put('coa/coat.wav',56.25,.40,0,1.2);put('coa/coat.wav',57.6,.32,0,1.4);put(C+'rush.wav',59.35,.62,0,4.2,fi=.02,fo=.8);put(Z+'heart.wav',62.5,.09,0,5,fi=.4,fo=1)
put('fou/slow1.wav',66.2,.12,0,6,fi=1.5,fo=1);put(Z+'heart.wav',72.4,.15,0,4.7,fi=.6,fo=.03);put(C+'neck.wav',74.2,.13,1.5,3.8,fi=.4,fo=.3)
put(C+'gulp.wav',77.2,.50,0,1.6,fi=.01,fo=.2);put(Z+'land.wav',77.75,.42,0,1.2,cut=900)
for k,t in enumerate((79.45,80.0,80.7,81.3)):put(Z+'land.wav',t,.16+.03*k,0,.5,cut=1300)
put('fou/slow1.wav',80.4,.13,0,6.3,fi=2,fo=.05);put(C+'neck.wav',84.0,.24,0,2.7,fi=.3,fo=.05)
mb,_=sf.read('coa/music.wav');mb=mb/np.sqrt((mb**2).mean());ev=np.sqrt(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'));mb/=np.maximum(ev,.35)[:,None]**.7;X=int(1.5*SR);m=np.zeros((N,2));f=np.linspace(0,1,X)[:,None];j=0
while j<N:
    q=mb.copy();q[:X]*=f if j else 1;q[-X:]*=f[::-1];k=min(len(q),N-j);m[j:j+k]+=q[:k];j+=len(q)-X
quiet=np.interp(z,[0,24.3,24.6,27.2,27.8,48.3,48.55,48.9,49.0,76.95,77.15,78.9,79.6,D],[1,1,.25,.25,1,1,.05,.05,1,1,.55,.55,1,1]);fx*=np.where((z>48.3)&(z<48.95),quiet,1)[:,None]
m*=(quiet*np.interp(z,[0,.04,6,8,21,24,27,38,47,49,50,56,59,62.5,64,70,77,79,86.65,D],[0,.040,.040,.055,.050,.03,.040,.045,.055,0,.03,.045,.05,.03,.045,.045,.03,.045,.040,.03]))[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.15*SR)
for l in L.values():
    A,B=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[A:B].std()/(M3[A:B].std()*g+1e-9))<9:g-=.03
    du[max(0,A-wd):B+wd]=np.minimum(du[max(0,A-wd):B+wd],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('co2/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB')
print('line levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
