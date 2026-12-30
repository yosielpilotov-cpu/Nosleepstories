import numpy as np,soundfile as sf,sys
SR=48000;D=15.2083;N=int(D*SR)
import subprocess
def ld(p):
    y=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(y,'f4').reshape(-1,2).astype(float)
w=ld(sys.argv[1]);w=w[:int(9.6*SR)];w=w/np.sqrt((w**2).mean())
y=np.zeros((N,2));X=SR
for st in (0,len(w)-X):# two passes with a one second crossfade
    n=min(len(w),N-st);e=np.ones(n);e[:X]=np.sin(np.linspace(0,np.pi/2,X)) if st else 1;
    if n==len(w):e[-X:]*=np.cos(np.linspace(0,np.pi/2,X))
    y[st:st+n]+=w[:n]*e[:,None]
t=np.arange(N)/SR;g=np.interp(t,[0,.4,9.4,9.9,11.0,11.5,12.4,13.6,14.2,15.0,15.2],[0,1,1.15,.7,.5,.14,.14,.75,.9,.8,0]);y*=.045*g[:,None]
b=ld(sys.argv[2]);k=len(b);b=b/np.abs(b).max()*.42;b[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]**2;i=int(9.86*SR);y[i:i+k]+=b
sf.write(sys.argv[3],np.tanh(y),SR)
