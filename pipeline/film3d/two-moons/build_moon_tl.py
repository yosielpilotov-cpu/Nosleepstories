# "Two Moons": cuts moon1.mp3 into lines, sets the pauses, writes timeline.json + voice.wav
import json,subprocess,numpy as np,soundfile as sf
subprocess.run("ffmpeg -y -loglevel error -i moon1.mp3 -ar 48000 -ac 1 moon1.wav",shell=True,check=True);a,sr=sf.read("moon1.wav")
L=[("1a",.08,[(.05,1.62,"You're@.084 camping@.324 with@.724 your@.884 friends.@1.044")]),
("1b",.32,[(2.38,3.76,"One@2.42 of@2.56 them@2.7 stops@2.96 laughing.@3.3")]),
("2a",.40,[(4.69,5.55,"“Who's@4.8 that?”@5.12")]),
("3a",.72,[(6.18,7.26,"You@6.25 grab@6.4 the@6.6 flashlight.@6.72")]),
("3b",.62,[(7.75,8.72,"“Dude.@8.05"),(8.85,9.75,"It's@8.88 a@9.12 tree.”@9.28")]),
("3c",.22,[(10.25,11.26,"Everyone@10.3 laughs.@10.9")]),
("4a",.42,[(11.77,12.51,"He@11.85 doesn't.@12")]),
("4b",.50,[(13.09,13.91,"“It@13.2 moved.”@13.36")]),
("5a",.80,[(14.50,15.51,"So@14.6 you@14.8 check@14.94 again.@15.12")]),
("5b",.85,[(16.05,16.50,"Nothing.@16.1"),(16.81,17.55,"Just@16.86 trees.@17.2")]),
("6a",.62,[(18.23,20.25,"But@18.24 he's@18.4 not@18.64 looking@18.86 at@19.16 the@19.28 trees@19.42 anymore.@19.76")]),
("6b",.45,[(20.83,21.73,"He's@20.86 looking@21.15 up.@21.5")]),
("7a",.55,[(22.43,22.93,"“Guys...@22.48"),(23.60,25.11,"why@23.6 are@23.84 there@24.04 two@24.24 moons?”@24.54")]),
("9a",8.0,[(26.45,27.07,"You@26.55 run.@26.72")]),
("9b",.55,[(27.71,28.68,"It@27.8 doesn't@27.92 chase@28.2 you.@28.46")]),
("9c",.40,[(28.98,29.83,"It@29.02 never@29.18 does.@29.56")]),
("0a",1.0,[(30.44,33.01,"An@30.5 hour@30.7 down@30.94 the@31.2 road,@31.42 you're@31.88 finally@32.3 safe.@32.72")]),
("0b",.75,[(33.51,34.94,"But@33.58 he's@33.68 still@33.98 looking@34.3 up.@34.7")])]
t=0;out=np.zeros(int(60*sr));tl={}
for k,g,S in L:
    t+=g;st=t;W=[];al=np.concatenate([a[int(s*sr):int(e*sr)] for s,e,_ in S]);r=np.sqrt((al[np.abs(al)>.004]**2).mean());G=(.085/r)**.75
    for i,(s,e,w) in enumerate(S):
        if i:t+=.16 if k!='7a' else .45
        c=a[int(s*sr):int(e*sr)].copy()*G;n=int(.012*sr);c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);p=int(t*sr);out[p:p+len(c)]+=c
        for q in w.split(' '):x,y=q.rsplit('@',1);W.append([x,round(max(t,t+float(y)-s),3)])
        t+=e-s
    tl[k]=dict(s=round(st,3),e=round(t,3),w=W)
D=round(t+3.6,2);sf.write("voice.wav",out[:int(D*sr)],sr);json.dump(dict(dur=D,lines=tl),open("timeline.json","w"),indent=0,ensure_ascii=False)
print(D);[print(k,v['s'],v['e']) for k,v in tl.items()]
