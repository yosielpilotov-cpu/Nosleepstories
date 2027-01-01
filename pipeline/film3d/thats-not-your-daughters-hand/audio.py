# Voices, recorded effects and music -> af/timeline.json (lines, words, mouths) and mix.wav. Run from the folder that holds arm/, co2/, win/, poo/ ...
import json,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
np.convolve=lambda a,b,m='full':fftconvolve(a,b,m)
SR=48000;D=87.0;N=int(round(D*24))*2000;W=json.load(open('arm/words.json'));V={k:sf.read(f'arm/{k}.wav')[0] for k in('v1','v2','vk')}
bp=lambda x,l,h,o=2:sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
# first take came without word times: its 23 phrases are found by their silences and the words shared out by length
B=[(0.09,2.12),(3.16,4.28),(5.57,7.56),(8.75,9.83),(10.52,11.24),(11.93,12.97),(14.14,15.33),(16.08,16.81),(17.39,18.26),(18.81,19.18),(19.91,21.66),(22.68,23.75),(24.29,25.22),(25.6,26.18),(26.94,28.16),(28.85,30.52),(31.29,32.87),(33.9,34.96),(35.51,35.97),(36.61,37.98),(38.54,39.5),(40.36,42.3),(42.95,44.31)]
T1=["That's not your daughter's hand you're holding.","Your daughter is behind you.","And you've been holding it since the lights went out.","You lift the candle.","It hides.","But it doesn't let go.","You follow the arm.","One elbow.","Two elbows.","Three.","And it keeps going around the corner.","You try to pull away.","It squeezes.","Twice.","That's your secret code.","Two squeezes means I love you.","You only ever taught it to her.","Then it comes back.","Lower.","And it isn't looking at you.","It's looking at her.","It turns its head the right way up.","So it looks more like her."]
W['v1']=[]
for (a,b),t in zip(B,T1):
    w=t.split();L=np.cumsum([0]+[len(re.sub(r'\W','',x))+1.6 for x in w]);L=L/L[-1]
    W['v1']+=[[x,a+(b-a)*L[i],a+(b-a)*L[i+1]] for i,x in enumerate(w)]
LO={'y':1690};X={'y':1800,'z':84}
P=[(.04,'n','v1',T1[0],"NOT DAUGHTER'S",{**LO,'red':1}),(2.6,'n','v1',T1[1],'BEHIND',LO),(4.15,'n','v1',T1[2],'LIGHTS OUT',LO),(6.5,'n','v1',T1[3],'CANDLE',LO),(8.0,'n','v1',T1[4],'HIDES',LO),(9.05,'n','v1',T1[5],'DOESN’T',{**LO,'red':1}),
(10.55,'n','v1',T1[6],'ARM',LO),(12.15,'n','v1',T1[7],'ONE',LO),(13.5,'n','v1',T1[8],'TWO',LO),(14.9,'n','v1',T1[9],'THREE',{**LO,'red':1}),(15.6,'n','v1',T1[10],'CORNER',LO),
(17.8,'n','v1',T1[11],'PULL',LO),(19.25,'n','v1',T1[12],'SQUEEZES',LO),(20.6,'n','v1',T1[13],'TWICE',{**LO,'red':1}),(21.6,'n','v1',T1[14],'SECRET CODE',LO),(23.1,'n','v1',T1[15],'I LOVE YOU',LO),(25.1,'n','v1',T1[16],'ONLY HER',LO),
(27.0,'k','vk',"It does that to me too.",'ME',LO),(28.5,'k','vk',"Every night.",'EVERY NIGHT',{**LO,'red':1}),(30.5,'n','v1',T1[17],'BACK',{'y':330}),(31.95,'n','v1',T1[18],'LOWER',{'y':330}),(32.85,'n','v1',T1[19],'ISN’T',{'y':330}),(34.6,'n','v1',T1[20],'HER',{'y':330,'red':1}),(36.05,'n','v1',T1[21],'RIGHT WAY UP',{'y':330}),(38.45,'n','v1',T1[22],'HER',{'y':330,'red':1}),
(40.3,'k','vk',"Don't let go.",'DON’T',LO),(41.6,'k','vk',"It just finds another hand.",'ANOTHER',{**LO,'red':1}),(43.9,'n','v2',"So you hold on.",'HOLD',LO),(45.55,'n','v2',"But it isn't pulling you.",'',LO),(47.25,'n','v2',"It's pulling itself.",'ITSELF',{**X,'red':1}),(49.1,'n','v2',"Hand.",'HAND',X),(50.25,'n','v2',"Over hand.",'HAND',X),(51.5,'n','v2',"Over hand.",'HAND',{**X,'red':1}),
(52.8,'n','v2',"It stops at your ear.",'EAR',X),(54.7,'n','v2',"Two squeezes.",'TWO',X),(56.2,'n','v2',"And it waits, like it wants an answer.",'ANSWER',X),(59.8,'n','v2',"You push the candle into its fingers.",'CANDLE',LO),(62.2,'n','v2',"It doesn't scream.",'DOESN’T',{**LO,'red':1}),(63.6,'n','v2',"It just lets go.",'GO',LO),
(66.7,'n','v2',"The lights come back.",'LIGHTS',LO),(68.15,'n','v2',"The hallway is empty.",'EMPTY',LO),(70.0,'n','v2',"You lock the door.",'LOCK',LO),(71.6,'n','v2',"You get into bed with her, and find her hand under the blanket.",'HAND',{'y':1690}),(75.1,'n','v2',"Two squeezes.",'TWO',{'y':1420}),(76.1,'n','v2',"I love you.",'LOVE',{'y':1420}),(77.15,'n','v2',"And she squeezes back.",'BACK',{'y':1420}),(78.65,'n','v2',"Twice.",'TWICE',{'y':1420}),
(79.65,'n','v2',"Then she hugs you.",'HUGS',{'y':1800}),(81.1,'n','v2',"With both arms.",'BOTH',{'y':1800}),(84.05,'n','v2',"So whose hand are you holding?",'WHOSE',{'y':1740,'red':1})]
v=np.zeros(N);L={};room=np.zeros(N);cur={k:0 for k in W};env={'k':np.zeros(int(D*24)+3)};cl=lambda s:re.sub(r'[^a-z]','',s.lower())
for n,(t,who,tk,text,hot,o) in enumerate(P):
    ws=text.split();A=W[tk];i=cur[tk]
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)];cur[tk]=i+len(ws);a=max(0,q[0][1]-.07);b=q[-1][2]+.16
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.03)
    y=V[tk][int(a*SR):int(b*SR)].copy();e=np.sqrt(np.maximum(np.convolve(y**2,np.ones(960)/960,'same'),0));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600);a+=c0/SR;y=y[c0:c1]
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'k':.115}[who]/r)**(.8 if who=='n' else .95)
    if who!='n':y*=min(10**(-24.5/20)/y.std(),.95/np.abs(y).max())
    f=500;y[:f]*=np.linspace(0,1,f);y[-1800:]*=np.linspace(1,0,1800);j=int(t*SR);y=y[:N-j];v[j:j+len(y)]+=y
    if who!='n':
        for d,g in((.027,.15),(.049,.10),(.083,.06)):
            z=lp(y,3200)*g;k=j+int(d*SR);room[k:k+len(z)]+=z[:max(0,N-k)]
        e=np.sqrt(np.maximum(np.convolve(y**2,np.ones(1500)/1500,'same'),0))
        for fr in range(int(t*24),int((t+len(y)/SR)*24)+1):
            p=int((fr/24-t)*SR)
            if 0<=p<len(e):env[who][fr]=min(1,(e[p]/.13)**.8)
    L[f'{n:02d}']={'s':t,'e':round(t+len(y)/SR,3),'w':[[x,round(max(t,t+w[1]-a),3)] for x,w in zip(ws,q)],'who':who,'hot':hot.replace("'",'’').split(),**o}
    if who!='n':L[f'{n:02d}']['w'][0][0]='“'+ws[0];L[f'{n:02d}']['w'][-1][0]+='”'
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('arm/af/timeline.json','w'))
K=list(L);print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2));C={}
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None,pan=0):
    if p not in C:C[p]=sf.read(p)[0]
    x=C[p];x=np.stack([x,x],1) if x.ndim==1 else x;x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];x*=[1-max(0,pan),1+min(0,pan)];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
z=np.arange(N)/SR
ln=len(sf.read('nur/wind.wav')[0])/SR;t=0
while t<66:put('nur/wind.wav',t,.06,fi=.02 if t==0 else 1.2,fo=1.2);t+=ln-1.2
fx[int(66.5*SR):]*=.25
NK,GR,UN='co2/neck.wav','arm/grip.wav','win/unfold.wav'
J=json.load(open('arm/hits.json'))
neck=lambda t,g,k=0,d=.42:put(NK,t,g,J['neck'][k%len(J['neck'])]-.03,J['neck'][k%len(J['neck'])]-.03+d,fo=.1)
grip=lambda t,g,k=0,d=.5:put(GR,t,g,J['grip'][k%len(J['grip'])]-.04,J['grip'][k%len(J['grip'])]-.04+d,fo=.12)
put('co2/sniff.wav',.25,.14,0,2.0,fo=.3)
neck(0.42,.26,0);neck(1.15,.34,1);neck(1.75,.24,2);neck(5.1,.28,3);neck(6.3,.22,1)
put('co2/rush.wav',7.62,.36,.2,.95,fo=.25);grip(8.9,.30,0);grip(1.68,.26,1);grip(86.0,.30,0)
put(UN,10.5,.13,0,7.2,fi=.5,fo=.6)
for t,k in((12.0,0),(13.4,1),(14.85,2)):neck(t,.36,k)
put('fou/slow1.wav',15.2,.10,0,2.5,fi=1,fo=.05)
grip(18.2,.28,1);grip(19.15,.50,0);grip(20.4,.56,1);grip(23.1,.14,0);grip(23.65,.14,1)
put('poo/sfx/heart.wav',25.0,.15,0,3.1,fi=.5,fo=.2);grip(28.8,.26,0);grip(29.35,.26,1)
put(UN,30.3,.20,3,5.0,fi=.1,fo=.4)
for t,k,g in((31.95,0,.34),(33.9,1,.28),(36.25,2,.48),(36.85,3,.50),(37.45,0,.52),(38.1,1,.58)):neck(t,g,k)
put('fou/slow2.wav',34.6,.10,0,4.0,fi=1.5,fo=.4)
put('poo/sfx/heart.wav',40.2,.17,0,3.6,fi=.3,fo=.2)
for t,k,g in((47.25,0,.42),(49.1,1,.52),(50.25,0,.58),(51.55,1,.66)):grip(t,g,k);neck(t-.02,g*.6,k)
put('fou/slow1.wav',45.5,.13,0,5.6,fi=2,fo=.1)
put('co2/sniff.wav',52.9,.16,2,4.6,fo=.4);grip(54.85,.50,0);grip(55.5,.54,1);neck(53.9,.3,2);neck(57.9,.34,3);put('co2/gulp.wav',58.5,.22,0,1.2,fo=.3)
put('nur/puff.wav',60.7,.36,0,1.2,fo=.5)
for i in range(4):neck(63.5+i*.17,.30,i,.25)
put('co2/rush.wav',64.5,.5,0,2.0,fo=.5);put(UN,65.0,.34,6,7.6,fo=.3)
put('ord/sfx/door.wav',70.45,.26,0,.95)
put('coa/coat.wav',71.6,.10,0,1.6,fo=.5)
for t,g in((75.1,.10),(75.65,.10),(77.4,.20),(78.75,.24)):grip(t,g,0 if g==.10 else 1)
put('coa/coat.wav',79.6,.13,0,1.4,fo=.5)
put(UN,82.3,.24,8,11.5,fi=.3,fo=.6);put('fou/slow2.wav',81.6,.13,0,5.3,fi=1.6,fo=.05);neck(83.9,.42,1);neck(85.3,.36,2)
mb=sf.read('str/music.wav')[0];mb=np.stack([mb,mb],1) if mb.ndim==1 else mb;mb=np.concatenate([mb]*int(np.ceil(N/len(mb))))[:N];mb=mb/np.sqrt((mb**2).mean());e5=np.sqrt(np.maximum(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'),1e-9));m=mb/np.maximum(e5,.35)[:,None]**.7
m*=np.interp(z,[0,.04,18,19,21.4,22,30,36,40,52.5,53,59.5,60,64.4,64.6,66.4,67.5,79,82,82.4,84,D-.05,D],[0,.050,.050,.022,.022,.050,.050,.030,.050,.056,.020,.020,.046,.046,.012,.012,.056,.056,.050,.022,.046,.046,.02])[:,None]
e=np.sqrt(np.maximum(np.convolve(v**2,np.ones(5760)/5760,'same'),0));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.12*SR)
for l in L.values():
    A,B2=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[A:B2].std()/(M3[A:B2].std()*g+1e-9))<9:g-=.03
    du[max(0,A-wd):B2+wd]=np.minimum(du[max(0,A-wd):B2+wd],g)
h=np.hanning(9600);du=np.convolve(np.pad(du,4800,'edge'),h/h.sum(),'same')[4800:-4800];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('arm/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB')
print('line levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
