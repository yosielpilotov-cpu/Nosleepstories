# Story: "Night Shift Rules" (2026-12-18, interactive A/B Part 1). Segments of take1.mp3 (silencedetect -38dB d=0.35; lines merge consecutive segments).
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":(0,4.28),
 "s2a":(5.33,8.68),"s2b":(9.58,13.17),"s2c":(13.89,17.02),
 "s3a":(18.08,20.68),"s3b":(21.33,24.28),"s3c":(24.98,26.73),
 "s4a":(27.46,28.85),"s4b":(29.26,30.75),
 "s5a":(0.16,2.61,"take3.wav"),"s5b":(3.19,4.96,"take3.wav"),"s5c":(5.77,9.40,"take3.wav"),
 "s6a":(10.10,11.54,"take3.wav"),"s6b":(12.01,12.82,"take3.wav"),"s6c":(13.45,16.54,"take3.wav"),
 "s7a":(16.99,19.75,"take3.wav"),
 "s8a":(20.26,20.92,"take3.wav"),"s8b":(21.56,23.64,"take3.wav"),"s8c":(24.24,27.06,"take3.wav"),"s8d":(27.53,28.91,"take3.wav")}
# s1-s4 from take1 (original); s5-s8 re-recorded neutral (take3) after the user asked for a believable reason to give the key
kind = {k:"cap" for k in seg}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
SRC = {"take1.wav": a}
import os
for fn in ("take2.mp3","take3.mp3"):
    if os.path.exists(fn):
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",fn,"-ar","44100","-ac","1",fn[:-4]+".wav"],check=True)
        SRC[fn[:-4]+".wav"] = sf.read(fn[:-4]+".wav")[0]
LEAD, GAP, DOTS = 0.25, 0.35, 0.9
LEADS = {"s1":0.15}
TAIL = {"s3":0.4,"s4":0.5,"s5":0.5,"s6":0.5,"s7":1.0,"s8":1.8}
GAPS = {"s2":0.2,"s8":0.25}
tl={"scenes":{}, "lines":{}}
order=["s1","s2","s3","s4","s5","s6","s7","s8"]
for sc in order:
    t=LEADS.get(sc,LEAD); gp=GAPS.get(sc,GAP)
    for k in [k for k in seg if k[:2]==sc]:
        s,e=seg[k][:2]; src=SRC[seg[k][2]] if len(seg[k])>2 else a; s=max(0,s-0.06); e=e+0.12
        clip=src[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); clip[:n]*=np.linspace(0,1,n); clip[-n:]*=np.linspace(1,0,n)
        sf.write(f"n_{k}.wav",clip,sr)
        if kind[k]=="msg": t+=DOTS
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+gp
    tl["scenes"][sc]=round(t-gp+TAIL.get(sc,0.7),2)
tl["scenes"]["s1"]=max(tl["scenes"]["s1"],5.0)
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
