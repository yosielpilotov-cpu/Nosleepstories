# Voice track and word times of "The Empty Chair". Every line has a fixed start; the pictures are cut to these times (sel_film.js).
import json,numpy as np,scipy.io.wavfile as wf
SR=48000;x=wf.read('sel/v1.wav')[1].astype(float)/32768
W=[(q.split()[0],float(q.split()[1]),float(q.split()[2])) for q in "The .084 .244|chair .364 .484|behind .564 .964|you 1.044 1.124|is 1.204 1.284|supposed 1.364 1.684|to 1.724 1.764|be 1.844 1.924|empty. 2.004 2.444|So 3.284 3.444|who 3.524 3.684|just 3.764 3.924|sent 4.004 4.164|you 4.244 4.324|this? 4.404 4.804|You 6.244 6.404|turn 6.484 6.564|around. 6.644 7.644|Nobody. 8.532 8.804|Then, 10.004 10.524|another 10.724 11.124|photo. 11.204 11.884|Closer. 12.244 12.924|You 14.084 14.164|turn 14.244 14.404|around 14.484 14.724|again. 14.804 15.524|Still 16.004 16.244|empty. 16.324 17.244|The 17.924 18.164|third 18.324 18.484|one... 18.564 19.244|is 19.284 19.524|different. 19.804 20.404|You're 20.804 20.964|not 21.044 21.124|alone 21.204 21.524|in 21.604 21.684|it. 21.804 21.964|Someone 23.284 23.844|is 23.924 24.084|sitting 24.164 24.484|next 24.564 24.804|to 24.884 24.964|you. 25.044 25.304|Don't 26.301 26.484|turn 26.604 26.724|your 26.804 26.884|head. 26.964 27.604|It 28.004 28.164|wants 28.244 28.484|a 28.564 28.644|photo 28.804 28.964|of 29.044 29.124|your 29.244 29.364|face. 29.604 30.05".split("|")]
L=[('1a', 0, 9, 0.03), ('1b', 9, 6, 2.65), ('2a', 15, 3, 4.7), ('2b', 18, 1, 6.5), ('3a', 19, 3, 7.7), ('3b', 22, 1, 9.75), ('4a', 23, 4, 10.95), ('4b', 27, 2, 12.75), ('5a', 29, 5, 14.5), ('5b', 34, 5, 17.3), ('6a', 39, 6, 19.1), ('7a', 45, 4, 21.8), ('8a', 49, 7, 23.7)]
DUR=27.0;out=np.zeros(int(DUR*SR));TL={'dur':DUR,'lines':{}};n=int(.02*SR);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
for key,i,c,t in L:
    w=W[i:i+c];pv=W[i-1][2] if i else 0;nx=W[i+c][1] if i+c<len(W) else len(x)/SR
    lo=max(w[0][1]-.14,(pv+w[0][1])/2 if i else 0);hi=min(w[-1][2]+.40,(nx+w[-1][2])/2 if i+c<len(W) else nx)
    # cut at the quietest point near both ends
    q=lambda a,b:int(a*SR)+int(np.argmin(e[int(a*SR):max(int(a*SR)+1,int(b*SR))]))
    A=q(lo,w[0][1]+.01) if i else 0;B=q(max(w[-1][2]-.02,hi-.22),hi) if i+c<len(W) else len(x);y=x[A:B].copy();r=np.sqrt((y[np.abs(y)>.004]**2).mean());y*=(.085/r)**.75;f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    p=int(t*SR);out[p:p+len(y)]+=y[:len(out)-p];off=t-A/SR;TL['lines'][key]={'s':round(t,3),'e':round(t+len(y)/SR,3),'w':[[a,round(max(t,b+off),3)] for a,b,_ in w]}
wf.write('sel/voice.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16));json.dump(TL,open('sel/timeline.json','w'),indent=0);pe=0
for k,v in TL['lines'].items():print(k,v['s'],v['e'],'gap %.2f'%(v['s']-pe),' '.join(f"{a}@{b}" for a,b in v['w']));pe=v['e']
