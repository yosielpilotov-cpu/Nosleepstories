# Voice track and word times of "The Countdown". Every line has a fixed start; the pictures are cut to these times (nye_film.js).
import json,numpy as np,scipy.io.wavfile as wf
SR=48000;x=wf.read('nye/v2.wav')[1].astype(float)/32768
W=[(q.split()[0],float(q.split()[1]),float(q.split()[2])) for q in "Everyone .084 .404|on .484 .564|your .644 .724|street .804 1.044|is 1.124 1.204|counting 1.284 1.604|down. 1.684 2.124|He 2.964 3.124|started 3.284 3.444|before 3.644 3.844|you. 3.924 4.244|Nine. 5.764 6.564|In 6.964 7.044|the 7.084 7.124|window 7.204 7.444|across 7.604 7.844|the 7.924 8.004|street. 8.084 8.844|Seven. 9.364 10.124|On 10.404 10.484|the 10.564 10.644|sidewalk. 10.764 11.604|Five. 12.084 12.844|On 13.124 13.204|your 13.284 13.444|front 13.564 13.684|door. 13.764 14.124|You 14.964 15.124|yell. 15.204 15.924|Nobody 16.324 16.644|looks. 16.724 17.311|So 18.084 18.164|you 18.244 18.324|run 18.404 18.484|inside, 18.724 19.084|and 19.204 19.284|lock 19.364 19.524|the 19.564 19.604|door. 19.684 20.044|Two. 20.804 21.724|On 21.764 21.844|your 21.924 22.084|stairs. 22.364 22.684|And 23.444 23.604|on 23.684 23.764|your 23.844 24.004|mirror... 24.204 24.764|one. 25.124 25.844|Midnight. 26.484 27.364|And 27.764 27.844|the 27.924 28.004|whole 28.124 28.244|street 28.324 28.644|goes 28.724 28.964|quiet. 29.204 29.764|So 30.212 30.244|you 30.324 30.404|look. 30.484 31.204|They're 31.764 32.084|all 32.164 32.404|staring 32.564 32.884|at 32.964 33.044|your 33.124 33.284|window. 33.524 33.804|No. 34.804 35.857|Behind 35.924 36.404|you. 36.484 36.884".split('|')]
# key, first word, how many, start in the film
L=[('1a',0,7,.03),('1b',7,4,2.55),('2a',11,1,4.45),('2b',12,6,5.35),('3a',18,1,7.55),('3b',19,3,8.40),('4a',22,1,10.15),('4b',23,4,11.0),('5a',27,2,12.75),('5b',29,2,14.35),('6a',31,8,15.85),('7a',39,1,18.75),('7b',40,3,19.75),('8a',43,4,21.35),('8b',47,1,23.15),('9a',48,1,26.25),('9b',49,6,27.45),('9c',55,3,29.95),('10a',58,6,31.55),('11a',64,1,34.35),('11b',65,2,35.75)]
DUR=38.7;out=np.zeros(int(DUR*SR));TL={'dur':DUR,'lines':{}};n=int(.02*SR);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
for key,i,c,t in L:
    w=W[i:i+c];pv=W[i-1][2] if i else 0;nx=W[i+c][1] if i+c<len(W) else len(x)/SR
    lo=max(w[0][1]-.14,(pv+w[0][1])/2 if i else 0);hi=min(w[-1][2]+.40,(nx+w[-1][2])/2 if i+c<len(W) else nx)
    # cut at the quietest point near both ends
    q=lambda a,b:int(a*SR)+int(np.argmin(e[int(a*SR):max(int(a*SR)+1,int(b*SR))]))
    A=q(lo,w[0][1]+.01) if i else 0;B=q(max(w[-1][2]-.02,hi-.22),hi) if i+c<len(W) else len(x);y=x[A:B].copy();r=np.sqrt((y[np.abs(y)>.004]**2).mean());y*=(.085/r)**.75;f=int(.012*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    p=int(t*SR);out[p:p+len(y)]+=y[:len(out)-p];off=t-A/SR;TL['lines'][key]={'s':round(t,3),'e':round(t+len(y)/SR,3),'w':[[a,round(max(t,b+off),3)] for a,b,_ in w]}
wf.write('nye/voice.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16));json.dump(TL,open('nye/timeline.json','w'),indent=0);pe=0
for k,v in TL['lines'].items():print(k,v['s'],v['e'],'gap %.2f'%(v['s']-pe),' '.join(f"{a}@{b}" for a,b in v['w']));pe=v['e']
