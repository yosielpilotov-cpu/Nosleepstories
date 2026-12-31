# Voices, recorded effects and music -> win/timeline.json (lines, words, mouths) and win/mix.wav. Run from the folder that holds nur/ and win/.
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
np.convolve=lambda a,b,m="full":np.maximum(fftconvolve(a,b,m),0)
SR=48000;D=84.0;N=int(round(D*24))*2000;W=json.load(open('win/words.json'));V={k:sf.read(f'win/{k}.wav')[0] for k in('v1','v2','vt','vy')}
def bp(x,l,h,o=2):return sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
# start, speaker, take, words, yellow words, options
P=[(.05,'n','v1','Mom is at your window.','WINDOW',{'red':1,'y':1690}),(1.85,'n','v1','You live on the fourth floor.','FOURTH',{'y':1700}),(3.95,'t','vt','Let me in, sweetie.','',{'y':1720}),(5.95,'t','vt','I forgot my keys.','',{'y':1720}),
(7.7,'n','v1','But Mom is asleep.','ASLEEP',{'y':1690}),(9.3,'n','v1','Down the hall.','',{'y':1690}),(10.6,'n','v1','And your little brother is in the next bed.','BROTHER',{'y':1720}),
(12.75,'n','v1','The old man upstairs warned you about it.','WARNED',{'y':1690}),(15.6,'n','v1','It has to do whatever you tell it.','WHATEVER',{'y':1700}),(18.06,'n','v1','But it keeps every word you say.','KEEPS',{'red':1,'y':1700}),
(21.2,'y','vy','Go away.','GO AWAY.',{'y':1700}),(22.75,'n','v1','So it does what you said.','DOES',{'y':1690}),(24.5,'n','v1','It goes to the next window.','NEXT',{'y':1690}),(26.6,'n','v1','His.','HIS',{'red':1,'y':1690}),(27.55,'t','vt','Is he sleeping?','',{'y':1720}),
(29.4,'y','vy',"Don't come near him!",'COME',{'y':1700}),(30.75,'n','v1','It stops.','STOPS',{'y':1700}),(31.95,'n','v1','And it listens.','LISTENS',{'red':1,'y':1700}),(33.25,'y','vy',"You're not getting in.",'IN',{'y':1700}),(34.8,'n','v1','So you scream for Mom.','SCREAM',{'y':1720}),(36.35,'y','vy','Mom!','MOM',{'y':1720}),
(37.5,'n','v1','You try again.','',{'y':1720}),(38.95,'n','v1','Nothing comes out.','NOTHING',{'red':1,'y':1720}),(40.8,'c','vy','Mom.','MOM',{'red':1,'y':1720}),(42.1,'n','v1','That word belongs to it now.','BELONGS',{'y':1720}),(45.1,'n','v2',"And then... it's gone.",'GONE',{'y':1690}),(47.7,'n','v2','You count the words you gave it.','COUNT',{'y':1720}),
(51.95,'c','vy','Come.','COME',{'red':1,'y':1690}),(53.1,'c','vy','In.','IN',{'red':1,'y':1690}),(54.3,'n','v2',"And it always does what it's told.",'ALWAYS',{'y':1720}),(56.9,'n','v2','It walks past Mom.','MOM',{'y':1720}),(59.1,'n','v2','It walks past you.','YOU',{'y':1720}),(61.1,'n','v2','It stops at his bed.','HIS',{'red':1,'y':1700}),
(63.1,'n','v2',"You need a word it doesn't have.",'WORD',{'y':1720}),(65.55,'y','vy','Out!','OUT',{'y':1720}),(67.2,'n','v2','And it has to go.','HAS',{'y':1700}),(68.85,'n','v2','In the morning, Mom asks what happened.','ASKS',{'y':1690}),(72.2,'n','v2','You open your mouth.','MOUTH',{'y':1720}),(74.0,'n','v2','It kept them all.','ALL',{'red':1,'y':1720}),
(75.6,'n','v2','That night, your best friend hears a tap on the glass.','TAP',{'y':1720}),(79.2,'n','v2','You... are at her window.','YOU',{'red':1,'y':1690}),(81.2,'c','vy','Let me in.','',{'y':1690}),(82.2,'c','vy','I forgot my keys.','',{'y':1690})]
v=np.zeros(N);L={};room=np.zeros(N);cur={k:0 for k in W};env={k:np.zeros(int(D*24)+3) for k in 'tyc'}
cl=lambda s:re.sub(r'[^a-z]','',s.lower())
for n,(t,who,tk,text,hot,o) in enumerate(P):
    ws=text.split();A=W[tk];i=cur[tk]
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)];cur[tk]=i+len(ws);a=max(0,q[0][1]-.07);b=q[-1][2]+.16
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.03)
    y=V[tk][int(a*SR):int(b*SR)].copy();e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same'));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600);a+=c0/SR;y=y[c0:c1]
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'t':.12,'y':.12,'c':.115}[who]/r)**(.8 if who=='n' else .95)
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
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('win/timeline.json','w'))
K=list(L);print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None):
    x,_=sf.read(p);x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
z=np.arange(N)/SR
for t in np.arange(0,D,7.8):put('nur/wind.wav',float(t),.050,0,9,fi=.02 if t==0 else 1.2,fo=1.2)
Z='poo/sfx/';C='win/'
put(C+'nails.wav',0,.34,0,1.8,fi=.01,fo=.2);put(C+'nails.wav',3.7,.22,1.6,5.4,fi=.02,fo=.5);put('fou/slow1.wav',0,.12,1.5,5.4,fi=.02,fo=.25)
put('co2/neck.wav',1.8,.30,0,2.0,fi=.05,fo=.4);put(Z+'night.wav',7.6,.05,0,5,fi=.3,fo=.8);put(C+'nails.wav',17.95,.42,0,3.2,fi=.02,fo=.3)
put(Z+'heart.wav',20.4,.13,0,2.4,fi=.3,fo=.3);put('co2/neck.wav',23.0,.30,0,3.6,fi=.1,fo=.4);put(C+'nails.wav',26.7,.16,0,1.8,fi=.1,fo=.5);put('fou/slow2.wav',27.0,.12,0,6,fi=2,fo=.5)
put('co2/neck.wav',31.6,.20,1,2.6,fi=.1,fo=.3);put(Z+'heart.wav',36.9,.17,0,3.9,fi=.3,fo=.05);put(Z+'hit.wav',40.72,.42,0,2.5,fo=1);put('co2/neck.wav',42.4,.28,0,2.6,fi=.1,fo=.5)
put('fou/slow1.wav',46.8,.12,0,5.2,fi=1.5,fo=.5);put('ord/sfx/knock.wav',50.2,.60,0,1.4);put('coa/lock.wav',53.45,.42,0,1.3);put('ord/sfx/door.wav',54.2,.30,0,2.2,fi=.02,fo=.4)
put(C+'unfold.wav',54.6,.50,0,8.6,fi=.2,fo=.6);put(Z+'heart.wav',58.8,.16,0,6.4,fi=.6,fo=.05);put('fou/slow2.wav',60.4,.24,0,5.05,fi=3.2,fo=.03)
put(Z+'hit.wav',66.5,.85,0,3,fo=1.2);put(C+'unfold.wav',66.5,.45,9,11.4,fi=.01,fo=.5);put('co2/rush.wav',66.45,.50,0,1.8,fi=.01,fo=.5)
put('co2/neck.wav',74.0,.34,0,1.7,fi=.05,fo=.3);put(C+'nails.wav',76.95,.42,0,2.2,fi=.01,fo=.2);put('fou/slow1.wav',78.6,.13,0,5.4,fi=1.6,fo=.05);put('co2/neck.wav',79.2,.24,0,2.2,fi=.1,fo=.5);put(C+'nails.wav',82.0,.20,1.6,3.6,fi=.1,fo=.03)
mb,_=sf.read('coa/music.wav');mb=mb/np.sqrt((mb**2).mean());ev=np.sqrt(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'));mb/=np.maximum(ev,.35)[:,None]**.7;X=int(1.5*SR);m=np.zeros((N,2));f=np.linspace(0,1,X)[:,None];j=0
while j<N:
    q=mb.copy();q[:X]*=f if j else 1;q[-X:]*=f[::-1];k=min(len(q),N-j);m[j:j+k]+=q[:k];j+=len(q)-X
quiet=np.interp(z,[0,30.9,31.1,33.0,33.3,38.0,38.3,40.6,40.9,65.1,65.4,66.4,66.5,D],[1,1,.35,.35,1,1,.3,.3,1,1,.1,.1,1,1])
m*=(quiet*np.interp(z,[0,.04,7,8,20,27,34,41,45,50,54,60,65,66.5,68.6,69.5,73.5,76,83.95,D],[0,.040,.040,.050,.05,.045,.045,.05,.045,.035,.045,.055,.05,.02,.03,.045,.045,.045,.040,.03]))[:,None]
e=np.sqrt(np.convolve(v**2,np.ones(5760)/5760,'same'));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.15*SR)
for l in L.values():
    A,B=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[A:B].std()/(M3[A:B].std()*g+1e-9))<9:g-=.03
    du[max(0,A-wd):B+wd]=np.minimum(du[max(0,A-wd):B+wd],g)
h=np.hanning(14400);du=np.convolve(np.pad(du,7200,'edge'),h/h.sum(),'same')[7200:-7200];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('win/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB')
print('line levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
