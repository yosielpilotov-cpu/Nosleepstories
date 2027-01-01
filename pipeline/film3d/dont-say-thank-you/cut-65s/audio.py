# Voice, recorded effects and music -> af/timeline.json (lines, words, mouths) and mix.wav. Run from the folder that holds gif/, cut/, co2/, poo/ ...
import json,re,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
np.convolve=lambda a,b,m='full':fftconvolve(a,b,m)
SR=48000;D=65.0;N=int(round(D*24))*2000;W=json.load(open('gif/words.json'));V={'vg':sf.read('gif/vg.wav')[0]}
# Grandma's voice is the narrator's own take, raised; the thing that borrowed it keeps something lower underneath
for k,p in(('hi',1.34),('lo',.58)):
    if not os.path.exists(f'gif/p_{k}.wav'):subprocess.run(f'ffmpeg -v error -y -i gif/vg.wav -af rubberband=pitch={p}:formant=shifted gif/p_{k}.wav',shell=True,check=True)
    V[k]=sf.read(f'gif/p_{k}.wav')[0];V[k]=np.pad(V[k],(0,max(0,len(V['vg'])-len(V[k]))))
bp=lambda x,l,h,o=2:sosfilt(butter(o,[l,h],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def oldmic(x,w,soft=0): # an old microphone, only for the moments of realization
    x=x/(np.sqrt((x[np.abs(x)>.25*np.abs(x).max()]**2).mean())+1e-9);n=len(x);t=np.arange(n)/SR;x=np.interp(t+.0006*np.sin(2*np.pi*.9*t)+.00006*np.sin(2*np.pi*6.3*t),t,x)
    e=np.sqrt(np.maximum(lp(x**2,20),0))+1e-5;x=x*np.minimum(e**-(.10+.12*w),2.6)*np.clip((e-.006)/.010,0,1);lo,hi=270+180*w-60*soft,4100-1400*w+900*soft;y=bp(x,lo,hi);q=lo;d_=0
    for f in(900,1900,hi):b=bp(y,q,f);r=np.sqrt((b**2).mean())+1e-9;d=1+1.2*w;d_=d_+(np.tanh(d*b/r+.25)-np.tanh(.25))*r/np.tanh(d)*.8;q=f
    m=(.20+.25*w)*(1-.6*soft);y=bp((1-m)*y+m*d_,lo*.95,hi*1.06);y=y+(.45+.40*w)*bp(y,950,1500,1)+.35*bp(y,2100,2700,1)
    for dl,g in((.0021,.34),(.0047,-.20)):k=int(dl*SR);y[k:]+=g*y[:-k]
    return y
Y={'y':1700};R={**Y,'red':1};Q={'i0':17} # Q: where "What do we say?" sits in the take; it is used twice
P=[(.05,'n',"It's standing on your porch.",'PORCH',Y),(2.2,'n',"And it's holding out a gift.",'GIFT',R),(4.25,'n',"It doesn't knock.",'KNOCK',Y),(5.6,'n',"It doesn't blink.",'BLINK',R),
(7.1,'n',"Your grandmother taught you manners.",'GRANDMOTHER',Y),(9.25,'g',"What do we say?",'',Y),(10.85,'n',"You always say thank you.",'THANK',Y),(13.15,'n',"Except at this door.",'EXCEPT',R),
(15.2,'n',"If something brings you a gift, and you thank it...",'THANK',R),(18.05,'n',"it can come in.",'IN',R),(20.9,'n',"Now it's closer.",'CLOSER',R),(22.8,'n',"Look at the ribbon.",'RIBBON',Y),(24.35,'m',"That's her knot.",'HER KNOT',R),
(25.95,'n',"Your dog won't go near it.",'DOG',Y),(29.3,'n',"Its mouth is moving.",'MOUTH',Y),(31.25,'m',"It's practicing.",'PRACTICING',R),(34.15,'n',"You push the door.",'PUSH',Y),(35.8,'n',"It doesn't push back.",'DOESN’T',R),
(41.1,'n',"Then it sets the box down.",'BOX',Y),(43.1,'n',"And it's gone.",'GONE',R),(44.75,'n',"But the box is warm.",'WARM',Y),(46.75,'n',"And something inside is breathing.",'BREATHING',R),(51.0,'t',"What do we say?",'',Y),(53.0,'n',"And it just slips out.",'SLIPS',Y),(54.95,'w',"Thank you.",'THANK YOU',R),
(59.45,'e',"You're welcome.",'WELCOME',R),(61.75,'n',"Now it has a new gift.",'NEW GIFT',R)]
v=np.zeros(N);room=np.zeros(N);L={};cur=0;env={'c':np.zeros(int(D*24)+3)};cl=lambda s:re.sub(r'[^a-z]','',s.lower());A=W['vg']
for n,(t,who,text,hot,o) in enumerate(P):
    ws=text.split();i=cur if who!='t' else 0
    while [cl(x[0]) for x in A[i:i+len(ws)]]!=[cl(x) for x in ws]:
        i+=1;assert i<len(A),text
    q=A[i:i+len(ws)]
    if who!='t':cur=i+len(ws)
    a=max(0,q[0][1]-.06);b=q[-1][2]+.14
    if i+len(ws)<len(A):b=min(b,A[i+len(ws)][1]-.02)
    sl=slice(int(a*SR),int(b*SR));y=V['hi' if who in 'gte' else 'vg'][sl].copy();ref=V['vg'][sl]
    e=np.sqrt(np.maximum(np.convolve(ref**2,np.ones(960)/960,'same'),0));on=np.where(e>e.max()*.045)[0];c0=max(0,on[0]-900);c1=min(len(y),on[-1]+3600)
    if who=='e':low=V['lo'][sl].copy();y=y+low*(y.std()/(low.std()+1e-9))*.85
    a+=c0/SR;y=y[c0:c1]
    if who in 'mw':y=oldmic(y,.5 if who=='m' else .35)
    if who=='t':y=oldmic(y,.7,.3)
    r=np.sqrt((y[np.abs(y)>.15*np.abs(y).max()]**2).mean());y*=({'n':.135,'m':.120,'w':.110,'g':.115,'t':.100,'e':.150}[who]/r)**(.85 if who=='n' else 1);y*=min(1,.9/np.abs(y).max())
    f=500;y[:f]*=np.linspace(0,1,f);y[-1800:]*=np.linspace(1,0,1800);j=int(t*SR);y=y[:N-j];v[j:j+len(y)]+=y
    if who in 'gte':
        for d,g in((.031,.20),(.057,.14),(.097,.10),(.151,.06),(.23,.05)):
            z=lp(y,3200)*g*(1.5 if who=='e' else 1);k=j+int(d*SR);room[k:k+len(z)]+=z[:max(0,N-k)]
        e=np.sqrt(np.maximum(np.convolve(y**2,np.ones(1500)/1500,'same'),0));e/=e.max()
        for fr in range(int(t*24),int((t+len(y)/SR)*24)+1):
            p=int((fr/24-t)*SR)
            if 0<=p<len(e):env['c'][fr]=min(1,e[p]**.9)
    L[f'{n:02d}']={'s':t,'e':round(t+len(y)/SR,3),'w':[[x,round(max(t,t+w[1]-a),3)] for x,w in zip(ws,q)],'who':'n' if who in 'nmw' else 'c','hot':hot.replace("'",'’').split(),**o}
    if who in 'gte':L[f'{n:02d}']['w'][0][0]='“'+ws[0];L[f'{n:02d}']['w'][-1][0]+='”'
json.dump({'dur':D,'lines':L,'env':{k:[round(float(x),3) for x in e] for k,e in env.items()}},open('gif/af/timeline.json','w'))
K=list(L);print('ends',' '.join(f"{L[q]['e']:.2f}" for q in K));print('gaps',' '.join(f"{L[q]['w'][0][0]}:{L[q]['s']-L[p]['e']:.2f}" for p,q in zip(K,K[1:])))
fx=np.zeros((N,2));C={}
def put(p,t,g,a=0,b=None,fi=.008,fo=.12,cut=None,pan=0,rate=1):
    if p not in C:C[p]=sf.read(p)[0]
    x=C[p];x=np.stack([x,x],1) if x.ndim==1 else x;ln=len(x)/SR
    if b is not None and b>ln:a=max(0,a-(b-ln));b=ln
    x=x[int(a*SR):None if b is None else int(b*SR)].copy()
    if rate!=1:n=int(len(x)/rate);q=np.arange(n)*rate;x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    if cut:x=np.stack([lp(x[:,c],cut) for c in(0,1)],1)
    x=x/np.abs(x).max()*g;k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];x*=[1-max(0,pan),1+min(0,pan)];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
z=np.arange(N)/SR
for w,g in(('nur/wind.wav',.045),('poo/sfx/night.wav',.022)):
    ln=len(sf.read(w)[0])/SR;t=0
    while t<D:put(w,t,g,fi=.02 if t==0 else 1.2,fo=1.2);t+=ln-1.2
NK='co2/neck.wav';J=json.load(open('elv/hits.json'))
neck=lambda t,g,k=0,d=.42:put(NK,t,g,J['neck'][k%len(J['neck'])]-.03,J['neck'][k%len(J['neck'])]-.03+d,fo=.1)
CR,CO,LK,SN='cut/creak.wav','coa/coat.wav','coa/lock.wav','co2/sniff.wav'
click=lambda t,g=.16:put('str/sfx/collar.wav',t,g,2.0,2.14,fo=.05,cut=3500) # the bulb ticking
exec(open('gif/cues.py').read())
mb=sf.read('fou/box.wav')[0];mb=np.stack([mb,mb],1) if mb.ndim==1 else mb;X=3*SR;k=np.linspace(0,1,X)[:,None];lo=mb.copy();m2=np.zeros((N+len(mb),2));p=0
while p<N:
    b=mb.copy();b[:X]*=k if p else 1;b[-X:]*=1-k;m2[p:p+len(b)]+=b;p+=len(mb)-X
mb=m2[:N]/np.sqrt((m2[:N]**2).mean());e5=np.sqrt(np.maximum(np.convolve((mb**2).mean(1),np.ones(SR*4)/(SR*4),'same'),1e-9));m=mb/np.maximum(e5,.35)[:,None]**.7;m*=np.interp(z,*MUS)[:,None]
e=np.sqrt(np.maximum(np.convolve(v**2,np.ones(5760)/5760,'same'),0));pr=np.convolve(np.clip(e/.03,0,1),np.ones(7200)/7200,'same');m*=(1-.42*pr)[:,None];fx*=(1-.35*pr)[:,None]
V3=bp(v,300,4000);M3=bp((m+fx).mean(1),300,4000);du=np.ones(N);wd=int(.12*SR)
for l in L.values():
    a,b=int(l['s']*SR),int(l['e']*SR);g=1.
    while g>.2 and 20*np.log10(V3[a:b].std()/(M3[a:b].std()*g+1e-9))<9:g-=.03
    du[max(0,a-wd):b+wd]=np.minimum(du[max(0,a-wd):b+wd],g)
h=np.hanning(9600);du=np.convolve(np.pad(du,4800,'edge'),h/h.sum(),'same')[4800:-4800];bed=(m+fx)*du[:,None]
y=(v+room)[:,None]+bed;y=np.tanh(y*1.5)/1.5;sf.write('gif/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
B3=bp(bed.mean(1),300,4000);d=[20*np.log10(V3[int(l['s']*SR):int(l['e']*SR)].std()/(B3[int(l['s']*SR):int(l['e']*SR)].std()+1e-9)) for l in L.values()];print('voice over bed: min',round(min(d),1),'dB');print('levels',[round(20*np.log10(v[int(l['s']*SR):int(l['e']*SR)].std())) for l in L.values()])
print('bed rms per 2s',[round(20*np.log10(bed[i:i+2*SR].std()+1e-9)) for i in range(0,N,2*SR)])
