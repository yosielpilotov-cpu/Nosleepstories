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
import sys;sys.path.insert(0,'film');from poo_map import inv,DUR
N=int(DUR*SR);d=inv(17.5)-15.55;z=np.arange(N)/SR;nrm=lambda y,r:y/np.sqrt((y[np.abs(y).max(1)>1e-3]**2).mean())*r
# 1) the guitar of the old record, bright: it slows down and dies on "It doesn't.", comes back when everyone looks up, dies again on the last line
x,_=sf.read('poo/m2.wav');x=even(x,.25);g=np.zeros((N,2))
def disc(a,b,s0,slow=.75,fin=.02):   # plays from film time a, dies at film time b
    A,B=inv(a),inv(b);t=np.where(z<B-slow,z-A,0);u=np.clip((z-(B-slow))/slow,0,1);t=np.where(z<B-slow,z-A,(B-slow-A)+slow*(u-u**2/2));q=(s0+np.clip(t,0,None)*1.03)*SR
    y=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1);return y*(np.clip((z-A)/fin,0,1)*(z<B)*np.clip((B-z)/.12,0,1))[:,None]
g=nrm(disc(0,17.0,0),1.0)+nrm(disc(67.3,72.1,24.2,.95,.4),.9)
# 2) the horror score, from the moment the shadow opens its arms
h,_=sf.read('poo/m1.wav');h=even(lay(h,[(15.4+d,15.4,35.2),(35.95+d,40.3,47.75),(43.15+d,45.0,45.0+inv(54.7)-43.15-d),(inv(54.7),24.0,24.0+inv(60.3)-inv(54.7)),(inv(60.3),36.2,36.2+inv(65.9)-inv(60.3)),(inv(73.4),2.8,2.8+inv(76.7)-inv(73.4)),(inv(76.72),40.3,40.3+DUR-inv(76.72))]),.45);h=nrm(h,1.25)
y=g+h;y*=np.clip((N-np.arange(N))/(.4*SR),0,1)[:,None];sf.write('poo/mus3.wav',y*.5/np.abs(y).max(),SR)
print('guitar dies',round(inv(17.0),2),'| horror in',round(inv(17.35),2),'| guitar back',round(inv(67.3),2),'| dies',round(inv(72.1),2));print([round(20*np.log10(np.sqrt((y[i*SR//2:(i+1)*SR//2]**2).mean())+1e-4)) for i in range(int(DUR*2))])
