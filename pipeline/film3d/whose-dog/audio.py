import json,subprocess,numpy as np,soundfile as sf
SR=48000;D=10.95;N=int(D*SR);v1,_=sf.read('dog/v.wav');K=1.08
subprocess.run('ffmpeg -v error -y -i dog/v2.wav -af atempo=1.08 dog/v2f.wav',shell=True,check=True);v2,_=sf.read('dog/v2f.wav')
W=[l.split() for l in "Your .16 dog .40 won't .88 stop 1.28 pulling. 1.60|And 2.80 every 3.12 other 3.48 dog 3.68 in 3.92 the 4.0 park 4.16 is 4.48 running 4.64 away. 5.04|“He's 6.082 friendly!” 6.722 you 7.362 say. 7.682|Then 8.143 you 8.246 get 8.446 home... 8.646|and 9.873 your 10.046 dog 10.286 is 10.486 in 10.646 the 10.806 window. 11.086".split('|')]
W=[[w if k%2==0 else float(w)/(K if n<3 else 1) for k,w in enumerate(l)] for n,l in enumerate(W)]
C=[(.10/K,2.34/K),(2.72/K,5.62/K),(6.04/K,len(v2)/SR),(8.03,9.12),(9.8,len(v1)/SR)];AT=[.03,2.05,4.6,6.4,8.0]
o=np.zeros(N);L={}
for k,((a,b),t,w) in enumerate(zip(C,AT,W)):
    y=(v2 if k<3 else v1)[int(a*SR):int(b*SR)].copy();y*=(.09/np.sqrt((y[np.abs(y)>.004]**2).mean()))**.75;f=600;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(t*SR);y=y[:N-i];o[i:i+len(y)]+=y
    L[str(k+1)]={'s':t,'e':round(t+len(y)/SR,3),'w':[[w[j],round(float(w[j+1])-a+t,3)] for j in range(0,len(w),2)]}
json.dump({'dur':D,'lines':L},open('dog/timeline.json','w'));print({k:(l['s'],l['e']) for k,l in L.items()})
fx=np.zeros((N,2))
def put(p,t,g,a=0,b=None,fi=.01,fo=.1,lp=None):
    x,_=sf.read(p);x=x[int(a*SR):None if b is None else int(b*SR)].copy();x=x/np.abs(x).max()*g
    if lp:
        F=np.fft.rfft(x,axis=0);q=np.fft.rfftfreq(len(x),1/SR);x=np.fft.irfft(F/(1+(q/lp)**4)[:,None],len(x),axis=0)
    k=np.arange(len(x))/SR;x*=(np.clip(k/fi,0,1)*np.clip((k[-1]-k)/fo,0,1))[:,None];i=int(t*SR);x=x[:N-i];fx[i:i+len(x)]+=x
put('dog/sfx/dogs1.wav',.45,.26,1.5,4.3,fo=.5);put('dog/sfx/dogs2.wav',2.1,.24,1.3,3.7,fo=.5);put('dog/sfx/dogs1.wav',2.9,.15,3.0,4.5,fo=.5)
for t,g in((.08,.34),(.98,.32),(2.23,.20),(3.13,.18),(5.45,.32)):put('dog/sfx/leash1.wav',t,g,1.28,1.95,fo=.2)
put('dog/sfx/bark1.wav',6.55,.17,0,1.3,fo=.03,lp=1100);put('dog/sfx/bark1.wav',7.85,.30,1.3,3.45,fi=.03,lp=2300);put('dog/sfx/bark2.wav',10.15,.34,0,.8,lp=2300)
put('poo/sfx/hit.wav',7.83,.55)
# the cheerful guitar slows down like a record and dies when you see the window
x,_=sf.read('poo/m2.wav');z=np.arange(N)/SR;E,s0=7.80,.75;t=np.where(z<E-s0,z,E-s0+s0*(np.clip((z-(E-s0))/s0,0,1)-np.clip((z-(E-s0))/s0,0,1)**2/2));g=np.stack([np.interp(t*SR,np.arange(len(x)),x[:,c]) for c in(0,1)],1);g=g/np.sqrt((g[:int(7*SR)]**2).mean())*.036;fx+=g*(np.clip((E-z)/.12,0,1)*np.clip(z/.03,0,1))[:,None]
m,_=sf.read('poo/m1.wav');T0=7.83;m=m[int(40.3*SR):int((40.3+D-T0)*SR)].copy();m=m/np.sqrt((m**2).mean())*.045;n=len(m);m*=np.clip(np.arange(n)/SR/.05,0,1)[:,None]*np.clip((n-np.arange(n))/SR/.12,0,1)[:,None];i=int(T0*SR);fx[i:i+n]+=m[:N-i]
y=o[:,None]*1.0+fx;sf.write('dog/mix.wav',y/max(1,np.abs(y).max()/.95),SR)
