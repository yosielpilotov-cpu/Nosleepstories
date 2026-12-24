# "Room Six" / The Watcher in the museum: cuts take2.mp3 into lines, tightens the pauses, writes timeline.json (absolute times) + voice.wav
import json,subprocess,numpy as np,soundfile as sf
subprocess.run("ffmpeg -y -loglevel error -i take2.mp3 -ar 48000 -ac 1 take2.wav",shell=True,check=True);a,sr=sf.read("take2.wav")
# key: gap before the line, sub-segments of the take, words of each sub-segment with start times in the take
L=[("1a",.06,[(0.04,2.29,"It's@.08 in@.32 every@.64 painting@.96 in@1.44 this@1.52 museum.@1.72")]),
("1b",.30,[(3.14,4.52,"Nobody@3.2 ever@3.76 painted@4 it.@4.4")]),
("2a",.42,[(5.62,6.28,"Room@5.72 one.@6"),(6.74,7.32,"A@6.72 hunt,@6.88"),(7.60,9.21,"forty@7.68 thousand@8.16 years@8.64 old.@8.96")]),
("2b",.30,[(9.75,10.82,"It's@9.8 behind@9.92 the@10.24 mammoth.@10.32")]),
("3a",.62,[(11.49,12.14,"Room@11.52 two.@11.84"),(12.62,13.45,"On@12.64 this@12.8 tomb,@13.04"),(13.70,15.08,"everyone@13.88 looks@14.16 sideways.@14.4")]),
("3b",.42,[(15.62,16.43,"Not@15.68 everyone.@15.92")]),
("4a",.72,[(17.02,17.71,"Room@17.04 three.@17.36"),(18.14,19.42,"It's@18.08 hiding@18.32 behind@18.64 a@18.96 letter.@19.04")]),
("4b",.42,[(19.89,20.47,"Badly.@20.09")]),
("5a",.72,[(21.01,21.75,"Room@21.04 four.@21.36"),(22.16,23.25,"A@22.16 city@22.32 burns.@22.64"),(23.55,24.60,"Everyone@23.52 runs.@24.08")]),
("5b",.40,[(25.02,26.02,"It@25.04 just@25.2 watches.@25.44")]),
("6a",.70,[(26.45,27.20,"Room@26.48 five.@26.8"),(27.59,28.69,"An@27.6 old@27.76 photograph.@28"),(29.08,31.45,"Everyone@29.04 moved,@29.52 so@30.32 everyone@30.64 blurred.@31.04")]),
("6b",.42,[(31.88,32.49,"It@31.97 didn't.@32.08")]),
("7a",.55,[(32.91,34.07,"And@32.95 in@33.16 every@33.36 room,@33.68"),(34.37,35.50,"it's@34.4 a@34.56 little@34.72 closer.@34.96")]),
("8a",.55,[(35.89,36.88,"So@35.98 you@36.08 ask@36.24 the@36.4 guard:@36.48"),(37.21,38.26,"“Who@37.28 painted@37.44 that@37.84 thing?”@38")]),
("8b",.40,[(38.71,39.31,"He@38.77 says:@39"),(39.47,40.02,"“What@39.52 thing?”@39.76")]),
("9a",.55,[(40.45,41.55,"He@40.53 opens@40.64 the@40.96 glass.@41.04")]),
("9b",.70,[(41.90,43.32,"And@41.9 the@42 painting@42.16 is@42.64 empty.@42.88")]),
("0a",.62,[(43.72,45.25,"It@43.74 was@43.84 never@44.08 in@44.4 the@44.52 paintings.@44.64")]),
("0b",.40,[(45.56,46.76,"It@45.65 was@45.76 in@45.88 the@45.96 reflection.@46.08")]),
("0c",.62,[(47.13,48.08,"Right@47.2 behind@47.44 you.@47.92")]),
("0d",.95,[(48.43,49.86,"Your@48.5 screen@48.64 is@48.92 glass,@49.04 too.@49.44")])]
t=0;out=np.zeros(int(60*sr));tl={}
for k,g,S in L:
    t+=g;st=t;W=[]
    for i,(s,e,w) in enumerate(S):
        if i:t+=.16
        c=a[int(s*sr):int(e*sr)].copy();n=int(.008*sr);c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);p=int(t*sr);out[p:p+len(c)]+=c
        for q in w.split(' '):
            x,y=q.rsplit('@',1);W.append([x,round(max(t,t+float(y)-s),3)])
        t+=e-s
    tl[k]=dict(s=round(st,3),e=round(t,3),w=W)
D=round(t+1.35,2);sf.write("voice.wav",out[:int(D*sr)],sr);json.dump(dict(dur=D,lines=tl),open("timeline.json","w"),indent=0,ensure_ascii=False)
print(D);[print(k,v['s'],v['e']) for k,v in tl.items()]
