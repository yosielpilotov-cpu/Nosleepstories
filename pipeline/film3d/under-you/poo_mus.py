# Fits the two recorded pieces to the picture (cut time): 15.9 it opens its arms, 30-32 out of the water, 36.6 the grip, 47 it dissolves, 51.3 the walk
import os,numpy as np,soundfile as sf
from scipy.ndimage import gaussian_filter1d
SR=48000;N=int(55.24*SR)
def lay(x,segs,xf=.25):
    o=np.zeros((N,2));k=int(xf*SR)
    for out,a,b in segs:
        s=x[max(0,int(a*SR)):int(b*SR)].copy();w=np.ones(len(s));h=min(k,len(s)//2)
        if a>0:w[:h]=np.sin(np.linspace(0,np.pi/2,h))
        w[-h:]=np.minimum(w[-h:],np.cos(np.linspace(0,np.pi/2,h)));i=int(out*SR);s=(s*w[:,None])[:N-i];o[i:i+len(s)]+=s
    return o
def even(x,p,w=.5):   # bring the quiet notes up and the loud part down, slowly
    n=len(x)//480;e=np.sqrt(gaussian_filter1d((x[:n*480]**2).mean(1).reshape(n,480).mean(1),w*100,truncate=3))+.012;e=np.interp(np.arange(len(x)),np.arange(n)*480+240,e);return x*((e/np.median(e))**-p)[:,None]
if os.path.exists('poo/m1.wav'):
    x,_=sf.read('poo/m1.wav');y=even(lay(x,[(0,0,35.2),(35.95,40.3,47.75),(43.15,45.0,52.4),(51.35,0,4.6)]),.35);sf.write('poo/mus1.wav',y*.5/np.abs(y).max()*np.clip((N-np.arange(N))/(.5*SR),0,1)[:,None],SR)
if os.path.exists('poo/m2.wav'):
    x,_=sf.read('poo/m2.wav');z=np.arange(N)/SR
    # the record stops dead when the shadow grips you, and comes back when it is gone
    t=np.interp(z,[0,35.6,37.2,46.9,47.0,56],[0,35.6,36.5,36.5,40.4,49.4]);g=np.interp(z,[0,35.6,36.9,37.2,47.6,48.8,56],[1,1,.8,0,0,1,1]);q=t*SR;x=even(x,.25)
    y=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)*g[:,None];sf.write('poo/mus2.wav',y*.5/np.abs(y).max()*np.clip((N-np.arange(N))/(.5*SR),0,1)[:,None],SR)
for n in(1,2):
    if os.path.exists(f'poo/mus{n}.wav'):x,_=sf.read(f'poo/mus{n}.wav');print(n,[round(20*np.log10(np.sqrt((x[i*SR:(i+1)*SR]**2).mean())+1e-6)) for i in range(55)])
