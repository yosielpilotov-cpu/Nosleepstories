# Voice track and word times of "Face Unlock". Every line has a fixed start; the pictures are cut to these times (fac_film.js).
import json,numpy as np,scipy.io.wavfile as wf
SR=48000;x=wf.read('fac/v.wav')[1].astype(float)/32768
W=[(q.split()[0],float(q.split()[1]),float(q.split()[2])) for q in "Your .16 .32|phone .4 .64|just .72 .88|unlocked .96 1.28|itself. 1.36 1.96|It 2.88 2.96|only 3.04 3.2|opens 3.28 3.52|with 3.6 3.68|your 3.8 3.92|face. 4.16 4.42|But 5.947 6.0|it's 6.04 6.16|on 6.24 6.32|the 6.4 6.48|nightstand... 6.64 7.52|facing 7.84 8.16|the 8.24 8.32|ceiling. 8.4 8.84|So 10.08 10.32|whose 10.48 10.8|face... 10.96 11.88|is 11.92 12.08|up 12.2 12.32|there? 12.48 12.75".split("|")]
L=[('1', 0, 5, 0.05), ('2', 5, 6, 2.7), ('3a', 11, 5, 5.3), ('3b', 16, 3, 7.35), ('4a', 19, 3, 9.65), ('4b', 22, 3, 12.0)]
DUR=14.6;out=np.zeros(int(DUR*SR));TL={'dur':DUR,'lines':{}};n=int(.02*SR);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
for key,i,c,t in L:
    w=W[i:i+c];pv=W[i-1][2] if i else 0;nx=W[i+c][1] if i+c<len(W) else len(x)/SR
    lo=max(w[0][1]-.14,(pv+w[0][1])/2 if i else 0);hi=min(w[-1][2]+.40,(nx+w[-1][2])/2 if i+c<len(W) else nx)
    # cut at the quietest point near both ends
    q=lambda a,b:int(a*SR)+int(np.argmin(e[int(a*SR):max(int(a*SR)+1,int(b*SR))]))
    A=q(lo,w[0][1]+.01) if i else 0;B=q(max(w[-1][2]-.02,hi-.22),hi) if i+c<len(W) else len(x);y=x[A:B].copy();r=np.sqrt((y[np.abs(y)>.004]**2).mean());y*=(.085/r)**.75;f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    p=int(t*SR);out[p:p+len(y)]+=y[:len(out)-p];off=t-A/SR;TL['lines'][key]={'s':round(t,3),'e':round(t+len(y)/SR,3),'w':[[a,round(max(t,b+off),3)] for a,b,_ in w]}
wf.write('fac/voice.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16));json.dump(TL,open('fac/timeline.json','w'),indent=0);pe=0
for k,v in TL['lines'].items():print(k,v['s'],v['e'],'gap %.2f'%(v['s']-pe),' '.join(f"{a}@{b}" for a,b in v['w']));pe=v['e']
