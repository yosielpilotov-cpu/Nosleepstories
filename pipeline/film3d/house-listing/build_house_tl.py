# Voice track and word times of "The House Was Cheap". Every line has a fixed start; the pictures are cut to these times (house_film.js).
import json,sys;import numpy as np,scipy.io.wavfile as wf;sys.path.insert(0,'house');from words import W
SR=48000;src={k:wf.read(f'house/{k}.wav')[1].astype(float)/32768 for k in ('n1','v1')}
# key, take, first word, number of words, start in the film
L=[('1a','n1',0,4,.15),('1b','n1',4,4,1.62),('1c','n1',8,3,2.84),('1d','v1',6,6,4.15),('2a','v1',12,5,6.10),('3a','v1',17,4,7.82),('4a','v1',21,4,9.50),('5a','v1',25,7,11.25),('6a','n1',11,5,14.55),('6b','n1',16,7,16.40),('6c','n1',23,6,18.95),
 ('7a','v1',47,4,21.45),('7b','v1',51,5,23.65),('7c','v1',56,4,25.95),('8a','v1',60,3,28.15),('8b','v1',63,2,30.60),('9a','v1',65,5,32.50),('10a','v1',70,4,34.85)]
DUR=42.70;out=np.zeros(int(DUR*SR));TL={'dur':DUR,'lines':{}};n=int(.02*SR);k20=np.ones(n)/n
for key,s,i,c,t in L:
    x=src[s];w=W[s][i:i+c];lo=w[0][1]-.12;hi=w[-1][2]+.35;a0,b0=max(0,int(lo*SR)),min(len(x),int(hi*SR));prev=W[s][i-1][2] if i else 0;nxt=W[s][i+c][1] if i+c<len(W[s]) else 1e9
    e=np.sqrt(np.convolve(x[a0:b0]**2,k20,'same'));on=np.flatnonzero(e>.006);gaps=np.flatnonzero(np.diff(on)>int((.42 if key=='5a' else .60 if key=='8a' else .30)*SR))
    A,B=on[0],on[-1]
    for g in gaps:                       # sound of a neighbouring sentence inside the window: keep the island with the words
        if (on[g]+a0)/SR<w[0][1]+.02:A=on[g+1]
        elif (on[g+1]+a0)/SR>w[-1][2]-.05:B=on[g];break
    A=max(0,A-int(.03*SR));B=min(b0-a0,B+int(.09*SR));y=x[a0+A:a0+B].copy();r=np.sqrt((y[np.abs(y)>.004]**2).mean());y*=(.085/r)**.75;f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    p=int(t*SR);out[p:p+len(y)]+=y[:len(out)-p];off=t-(a0+A)/SR;TL['lines'][key]={'s':round(t,3),'e':round(t+len(y)/SR,3),'w':[[q[0],round(max(t,q[1]+off),3)] for q in w]}
wf.write('house/voice.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16));json.dump(TL,open('house/timeline.json','w'),indent=0)
pe=0
for k,v in TL['lines'].items():print(k,v['s'],v['e'],'gap %.2f'%(v['s']-pe),' '.join(f"{a}@{b}" for a,b in v['w']));pe=v['e']
print('peak',abs(out).max().round(3))
