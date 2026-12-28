import json,numpy as np,soundfile as sf
SR=48000;D=11.4;N=int(D*SR);v,_=sf.read('dog/v.wav')
W=[l.split() for l in "Every .086 dog .406 in .606 the .726 park .886 is 1.206 running 1.366 away 1.606 from 1.846 yours. 2.046|Yours 3.366 isn't 3.686 barking. 4.046|It 5.366 isn't 5.526 even 5.766 breathing. 6.206|Then 8.143 you 8.246 get 8.446 home... 8.646|and 9.873 your 10.046 dog 10.286 is 10.486 in 10.646 the 10.806 window. 11.086".split('|')]
C=[(0,2.62),(3.24,4.72),(5.24,7.02),(8.03,9.12),(9.8,len(v)/SR)];AT=[.05,2.85,4.75,6.85,8.45]
o=np.zeros(N);L={}
for k,((a,b),t,w) in enumerate(zip(C,AT,W)):
    y=v[int(a*SR):int(b*SR)].copy();y*=(.09/np.sqrt((y[np.abs(y)>.004]**2).mean()))**.75;f=600;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR);y=y[:N-i];o[i:i+len(y)]+=y
    L[str(k+1)]={'s':t,'e':round(t+len(y)/SR,3),'w':[[w[j],round(float(w[j+1])-a+t,3)] for j in range(0,len(w),2)]}
json.dump({'dur':D,'lines':L},open('dog/timeline.json','w'));print({k:(l['s'],l['e']) for k,l in L.items()})
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.01,fo=.1,lp=None):
    x,_=sf.read(p);x=x[int(a*SR):None if b is None else int(b*SR)].copy();x=x/np.abs(x).max()*g
    if lp:
        F=np.fft.rfft(x,axis=0);q=np.fft.rfftfreq(len(x),1/SR);x=np.fft.irfft(F/(1+(q/lp)**4)[:,None],len(x),axis=0)
    k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
put('dog/sfx/dogs1.wav',0,.42,1.5,4.3,fo=.5);put('dog/sfx/dogs2.wav',.35,.26,1.7,4.1,fo=.5)
put('dog/sfx/leash1.wav',4.95,.34,.6,2.6,fo=.25)
put('dog/sfx/bark1.wav',7.0,.17,0,1.3,fo=.03,lp=1100);put('dog/sfx/bark1.wav',8.3,.30,1.3,3.45,fi=.03,lp=2300);put('dog/sfx/bark2.wav',10.6,.34,0,.8,lp=2300)
put('poo/sfx/hit.wav',8.28,.55)
m,_=sf.read('poo/m1.wav');m=m[int(40.3*SR):int((40.3+D-8.28)*SR)].copy();m=m/np.sqrt((m**2).mean())*.045;n=len(m);m*=np.clip(np.arange(n)/SR/.05,0,1)[:,None]*np.clip((n-np.arange(n))/SR/.12,0,1)[:,None];i=int(8.28*SR);fx[i:i+n]+=m[:N-i]
y=o[:,None]*1.0+fx;sf.write('dog/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
