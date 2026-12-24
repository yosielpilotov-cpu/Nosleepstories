# "The Fire Went Out": cuts tent1.mp3 into lines, sets the pauses, writes timeline.json + voice.wav
import json,subprocess,numpy as np,soundfile as sf
subprocess.run("ffmpeg -y -loglevel error -i tent1.mp3 -ar 48000 -ac 1 tent1.wav",shell=True,check=True);a,sr=sf.read("tent1.wav")
W=[w for w in json.load(open("tent_words.json")) if 0<=w["start"]];ws=[];sk=False
for w in W:
    x=w["text"]
    if x.startswith("["):sk=True
    if not sk:ws.append(w)
    if x.endswith("]"):sk=False
# line, gap before, number of words
L=[("1a",.08,5),("1b",.35,5),("2a",.45,2),("2b",.50,5),("3a",.60,5),("4a",.60,6),("4b",.45,2),("5a",.45,4),("5b",.30,3),("5c",.45,4),("6a",2.30,4),("7a",2.0,8),("7b",.50,5),("7c",.30,3),("8a",.85,4),("9a",1.15,8),("10a",1.55,7),("10b",.60,4)]
env=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));t=0;out=np.zeros(int(70*sr));tl={};i=0;n=len(ws)
for k,g,c in L:
    q=ws[i:i+c];lo=(ws[i-1]["end"]+.02) if i else 0;hi=(ws[i+c]["start"]-.02) if i+c<n else len(a)/sr;i+=c
    s=max(lo,q[0]["start"]-.10);e=min(hi,q[-1]["end"]+.45);v=np.where(env[int(s*sr):int(e*sr)]>.006)[0]
    s,e=max(lo,s+v[0]/sr-.05),min(hi,s+v[-1]/sr+.08)
    x=a[int(s*sr):int(e*sr)].copy();r=np.sqrt((x[np.abs(x)>.004]**2).mean());x*=(.085/r)**.75;m=int(.012*sr);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
    t+=g;p=int(t*sr);out[p:p+len(x)]+=x;f=lambda z:z.replace('"','“',1) if z.startswith('"') else z.replace('"','”')
    tl[k]=dict(s=round(t,3),e=round(t+e-s,3),w=[[f(z["text"]),round(max(t,t+z["start"]-s),3)] for z in q]);t+=e-s
D=round(t+4.9,2);sf.write("voice.wav",out[:int(D*sr)],sr);json.dump(dict(dur=D,lines=tl),open("timeline.json","w"),indent=0,ensure_ascii=False)
print(D);[print(k,v['s'],v['e'],' '.join(z[0] for z in v['w'])) for k,v in tl.items()]
