# Story: "The Doorbell Clip" v2 (2026-12-19 demo of the new format: user's cloned voice, climax-first hook, 35-45 s, logical A/B).
# Segments of take1.mp3 (silencedetect -38dB d=0.35; merged lines split at d=0.12).
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":(0.13,2.32),"s1b":(2.87,4.11),
 "s2a":(5.14,6.34),
 "s3a":(7.35,10.36),
 "s4a":(11.05,12.25),"s4b":(12.72,13.31),
 "s5a":(14.27,17.15),"s5b":(17.81,18.57),"s5c":(19.01,20.41),
 "s6a":(21.08,22.03),"s6b":(22.44,23.44),"s6c":(24.34,26.85),
 "s7a":(27.72,29.43),"s7b":(29.96,31.99),
 "s8a":(32.76,33.48),"s8b":(34.43,36.08),"s8c":(36.82,39.50),"s8d":(40.13,41.41)}
kind = {k:"cap" for k in seg}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
SRC = {"take1.wav": a}
import os
for fn in ("take2.mp3","take3.mp3"):  # optional extra takes
    if os.path.exists(fn):
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",fn,"-ar","44100","-ac","1",fn[:-4]+".wav"],check=True)
        SRC[fn[:-4]+".wav"] = sf.read(fn[:-4]+".wav")[0]
LEAD, GAP, DOTS = 0.2, 0.3, 0.9
LEADS = {"s1":0.0,"s2":0.06}   # 2026-12-23: the time jump is a rewind over the same shot, no black card
TAIL = {"s1":0.2,"s2":0.08,"s3":0.3,"s4":0.4,"s5":0.4,"s6":0.5,"s7":0.7,"s8":1.8}
GAPS = {"s8":0.25}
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

json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
