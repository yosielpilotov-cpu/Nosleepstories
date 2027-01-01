# Voices, recorded effects and music -> af/timeline.json (lines, words, mouths) and mix.wav. Run from the folder that holds arm/, co2/, win/, poo/ ...
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
np.convolve=lambda a,b,m='full':fftconvolve(a,b,m)
SR=48000;D=71.5;N=int(round(D*24))*2000;W=json.load(open('elv/words.json'));V={k:sf.read(f'elv/{k}.wav')[0] for k in('vn','vc')}
import subprocess
if not __import__('os').path.exists('elv/vl.wav'):subprocess.run('ffmpeg -v error -y -i elv/vc.wav -af rubberband=pitch=0.63:formant=shifted elv/vl.wav',shell=True,check=True)
V['vl']=sf.read('elv/vl.wav')[0]
bp=lambda x,l,h,o=2:sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
LO={'y':1700};R={**LO,'red':1}
P=[(.05,'n','vn',"It has eleven eyes.",'ELEVEN',LO),(2.05,'n','vn',"None of them are its own.",'NONE',R),(3.98,'n','vn',"You can't move.",'CAN’T',LO),(5.3,'n','vn',"There are chains on your wrists.",'CHAINS',LO),(7.35,'n','vn',"And your best friend is locked in that cage.",'BEST FRIEND',LO),
(10.75,'c','vc',"Oh, good.",'',LO),(12.15,'c','vc',"You're awake.",'AWAKE',LO),(13.95,'c','vc',"Two keys.",'TWO',LO),(15.4,'c','vc',"One opens your chains.",'CHAINS',LO),(17.45,'c','vc',"One opens the cage.",'CAGE',LO),(19.45,'c','vc',"You may use one.",'ONE',R),
(21.15,'c','vc',"When the light goes out,",'LIGHT',LO),(22.8,'c','vc',"I keep whoever is still locked.",'KEEP',R),(25.0,'n','vn',"The light is already dying.",'DYING',R),(27.55,'c','vc',"The left key is yours.",'LEFT',LO),(29.55,'c','vc',"The right one is your friend's.",'RIGHT',LO),
(32.1,'c','vc',"Oh.",'',LO),(32.95,'c','vc',"And sometimes... I lie.",'LIE',R),(35.75,'n','vn',"You look at its eyes.",'EYES',LO),(37.5,'n','vn',"One is a child's.",'CHILD’S',LO),(39.1,'n','vn',"One still has makeup on.",'MAKEUP',LO),(40.9,'n','vn',"One won't stop crying.",'CRYING',LO),
(42.85,'c','vc',"They chose wrong.",'WRONG',R),(44.5,'n','vn',"Then one more opens.",'ONE MORE',LO),(47.0,'n','vn',"It's empty.",'EMPTY',R),(48.7,'c','vc',"This one is for you.",'YOU',R),
(50.5,'n','vn',"Your friend points left.",'LEFT',LO),(52.3,'n','vn',"To save you?",'SAVE',LO),(53.65,'n','vn',"Or because it's lying?",'LYING',R),(55.5,'n','vn',"Look at the eyes.",'EYES',LO),(57.15,'n','vn',"Ten of them are watching you.",'TEN',LO),(59.0,'n','vn',"The crying one is looking at the right key.",'CRYING RIGHT',LO),
(63.4,'c','vc',"Choose.",'CHOOSE',R),(65.1,'n','vn',"So... left?",'LEFT',{'y':1720}),(67.15,'n','vn',"Or right?",'RIGHT',{'y':1720})]
v=np.zeros(N);L={};room=np.zeros(N);cur={k:0 for k in W};env={'c':np.zeros(int(D*24)+3)};cl=lambda s:re.sub(r'[^a-z]','',s.lower())
for n,(t,who,tk,text,hot,o) in enumerate(P):
    ws=text.split();A=W[tk];i=cur[tk]
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)];cur[tk]=i+len(ws);a=max(0,q[0][1]-.07);b=q[-1][2]+.16
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.03)
    y=V[tk][int(a*SR):int(b*SR)].copy();e=np.sqrt(np.maximum(np.convolve(y**2,np.ones(960)/960,'same'),0));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600);a+=c0/SR;y=y[c0:c1]
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'c':.120}[who]/r)**(.8 if who=='n' else .95)
    if who!='n':
        vl=V['vl'][int(a*SR):int(a*SR)+len(y)];vl=np.pad(vl,(0,len(y)-len(vl)));y=y+vl*(y.std()/(vl.std()+1e-9))*.42
    if who!='n':y*=min(10**(-22/20)/y.std(),.95/np.abs(y).max())
    f=500;y[:f]*=np.linspace(0,1,f);y[-1800:]*=np.linspace(1,0,1800);j=int(t*SR);y=y[:N-j];v[j:j+len(y)]+=y
    if who!='n':
        for d,g in((.031,.20),(.057,.14),(.097,.10),(.151,.06)):
            z=lp(y,3200)*g;k=j+int(d*SR);room[k:k+len(z)]+=z[:max(0,N-k)]
        e=np.sqrt(np.maximum(np.convolve(y**2,np.ones(1500)/1500,'same'),0))
        for fr in range(int(t*24),int((t+len(y)/SR)*24)+1):
            p=int((fr/24-t)*SR)
            if 0<=p<len(e):env[who][fr]=min(1,(e[p]/.15)**.9)
    L[f'{n:02d}']={'s':t,'e':round(t+len(y)/SR,3),'w':[[x,round(max(t,t+w[1]-a),3)] for x,w in zip(ws,q)],'who':who,'hot':hot.replace("'",'’').split(),**o}
    if who!='n':L[f'{n:02d}']['w'][0][0]='“'+ws[0];L[f'{n:02d}']['w'][-1][0]+='”'
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('elv/af/timeline.json','w'))
K=list(L);print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2));C={}
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None,pan=0):
    if p not in C:C[p]=sf.read(p)[0]
    x=C[p];x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];x*=[1-max(0,pan),1+min(0,pan)];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
z=np.arange(N)/SR
rn=np.random.default_rng(4).random(12)
ln=len(sf.read('nur/wind.wav')[0])/SR;t=0
while t<D:put('nur/wind.wav',t,.05,fi=.02 if t==0 else 1.2,fo=1.2);t+=ln-1.2
NK,GR,UN='co2/neck.wav','elv/grip.wav','win/unfold.wav';J=json.load(open('elv/hits.json'))
neck=lambda t,g,k=0,d=.42:put(NK,t,g,J['neck'][k%len(J['neck'])]-.03,J['neck'][k%len(J['neck'])]-.03+d,fo=.1)
grp=lambda t,g,k=0,d=.5:put(GR,t,g,J['grip'][k%len(J['grip'])]-.04,J['grip'][k%len(J['grip'])]-.04+d,fo=.12)
ch=lambda t,g,a=0,d=.9,n=1:put(f'dog/sfx/leash{n}.wav',t,g,a,a+d,fo=.25)
put('co2/sniff.wav',.1,.10,0,1.8,fo=.3);neck(.35,.22,0);neck(1.0,.18,2);neck(1.88,.46,1)
ch(4.9,.16,.1,.5);ch(5.35,.34,.2,1.2);ch(6.5,.26,1.2,.7)
put('ord/sfx/door.wav',7.3,.13,0,.9);put(UN,8.3,.15,2,4,fi=.3,fo=.5);grp(9.2,.34,0)
put(UN,10.2,.20,4,6.2,fi=.05,fo=.5);neck(10.5,.32,2);neck(11.95,.44,3)
ch(14.1,.17,.3,.6,2);ch(14.75,.17,.9,.6,2)
ch(15.6,.36,.2,.7);ch(16.3,.34,1.2,.8);put('coa/lock.wav',17.8,.24,0,1.2,fo=.3);ch(18.45,.18,.5,.6,2);neck(20.1,.36,0)
put('fou/slow1.wav',20.8,.12,0,4.4,fi=1.6,fo=.2);neck(25.4,.10,1);put('co2/rush.wav',25.9,.30,.2,.9,fo=.3);neck(26.12,.5,2);neck(26.34,.34,3)
ch(27.5,.18,.3,.7,2);ch(29.45,.18,.9,.7,2)
put('co2/sniff.wav',31.9,.12,2,4,fo=.4)
for i in range(5):neck(34.70+i*.035,.24,i,.12)
put('poo/sfx/heart.wav',35.6,.15,0,7.2,fi=.4,fo=.4);neck(38.18,.2,1,.15);neck(39.5,.2,2,.15)
neck(42.7,.40,3);grp(45.3,.22,1);grp(45.95,.34,0);put('co2/gulp.wav',46.35,.20,0,1.2,fo=.3);neck(49.4,.44,0)
put('fou/slow2.wav',44.6,.12,0,5.4,fi=1.5,fo=.4)
ch(50.4,.15,.5,.5,2);put('co2/sniff.wav',53.5,.10,2,3.8,fo=.4)
put('poo/sfx/heart.wav',55.2,.17,0,8.2,fi=.4,fo=.2);ch(60.3,.14,.3,.8,2)
for i in range(10):neck(61.75+rn[i]*.55,.20,i,.13)
grp(62.70,.50,1);put('co2/rush.wav',62.72,.16,.2,.8,fo=.3);neck(63.2,.3,0)
ch(65.3,.17,.3,.8,2);ch(67.1,.17,.9,.8,2);put('fou/slow1.wav',65.5,.13,0,5.5,fi=2,fo=.03);put('coa/lock.wav',70.98,.26,0,.5,fo=.1)
mb=sf.read('str/music.wav')[0];mb=np.stack([mb,mb],1) if mb.ndim==1 else mb;mb=np.concatenate([mb]*int(np.ceil(N/len(mb))))[:N];mb=mb/np.sqrt((mb**2).mean());e5=np.sqrt(np.maximum(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'),1e-9));m=mb/np.maximum(e5,.35)[:,None]**.7
m*=np.interp(z,[0,.04,10,10.6,20.8,21.2,24.8,25.8,26.4,27.3,34.5,34.75,35.6,42.5,42.7,44.4,44.6,50,55,55.4,61.4,61.6,62.7,63.3,64.9,70.9,71,D],[0,.050,.050,.038,.038,.022,.022,.03,.008,.040,.040,.010,.050,.050,.024,.024,.046,.05,.05,.030,.030,.014,.006,.02,.050,.050,.008,.008])[:,None]
e=np.sqrt(np.maximum(np.convolve(v**2,np.ones(5760)/5760,'same'),0));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.12*SR)
for l in L.values():
    A,B2=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[A:B2].std()/(M3[A:B2].std()*g+1e-9))<9:g-=.03
    du[max(0,A-wd):B2+wd]=np.minimum(du[max(0,A-wd):B2+wd],g)
h=np.hanning(9600);du=np.convolve(np.pad(du,4800,'edge'),h/h.sum(),'same')[4800:-4800];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('elv/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB')
print('line levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
