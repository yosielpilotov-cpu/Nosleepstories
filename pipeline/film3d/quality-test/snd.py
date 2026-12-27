import numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
R=48000;D=5.2;n=int(R*D);t=np.arange(n)/R;g=np.random.default_rng(4);w=lambda:g.standard_normal(n)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
L=[]
for c in(0,1):
    m=bp(w(),120,700)*.10*(1+.5*np.sin(2*np.pi*.23*t+c))+bp(w(),1400,3200)*.012
    m+=.10*np.sin(2*np.pi*41*t)*np.minimum(1,t/2)+.05*np.sin(2*np.pi*(61.5+c*.4)*t)
    def hit(t0,x):
        i=int(t0*R);e=min(n,i+len(x));m[i:e]+=x[:e-i]
    q=lambda d:np.arange(int(R*d))/R
    a=q(.5);cr=bp(np.pad(g.standard_normal(len(a)),(0,n-len(a))),300,900)[:len(a)]
    for t0,f in((.35,310),(1.9,270),(2.75,240),(4.0,210)):   # chair and neck creaks: a stick-slip pulse train
        d=.55;a=q(d);ph=np.cumsum(38+30*np.sin(np.pi*a/d))/R;p=np.diff(np.floor(ph),prepend=0);x=np.zeros(n);x[:len(a)]=p;x=bp(x,f,f*3.2)[:len(a)]*np.sin(np.pi*a/d);hit(t0,x*2.2)
    a=q(.42);hit(1.15,.16*np.sign(np.sin(2*np.pi*172*a))*np.sin(2*np.pi*31*a)**2*(a<.4)*.6)   # the phone buzzes and lights up
    for k in range(9):a=q(.05);hit(2.05+k*.085,.10*g.standard_normal(len(a))*np.exp(-a*130))  # fingers on the wool
    a=q(2.1);s=np.zeros(len(a))
    for f in(587,622,659,1245,1319,1397):s+=np.sin(2*np.pi*f*(1+.004*a)*a+3*np.sin(2*np.pi*(5+f%3)*a)*.12+c)
    hit(3.05,s*.022*(a/2.1)**1.3);a=q(1.6);hit(3.05,.42*np.sin(2*np.pi*(34*a+9*(1-np.exp(-a*9))))*np.exp(-a*3))
    m*=np.where(t>4.93,np.exp(-(t-4.93)*60),1);L.append(m)
y=np.stack(L,1);y=np.tanh(y/np.abs(y).max()*1.4)*.8;wf.write('hq/s.wav',R,(y*32767).astype('int16'))
