# Story: "The 3:17 Texts" Part 2 (2026-12-19): user's cloned voice, climax-first hook, phone messages narrated, A/B choice.
# Segments of take1.mp3 (silencedetect -38dB d=0.35; merged lines split at d=0.12).
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":(0.16,2.12),"s1b":(3.00,5.99),
 "s2a":(6.55,7.60),
 "s3a":(8.22,11.08),"s3b":(11.67,14.10),
 "s4a":(14.65,15.64),"s4b":(16.15,17.24),
 "s5a":(17.75,18.89),
 "s6a":(19.36,20.25),"s6b":(20.71,22.31),"s6c":(22.78,26.34),
 "s7a":(26.82,30.84),"s7b":(31.29,33.00),
 "s8a":(33.44,35.49),
 "s9a":(35.98,36.69),"s9b":(37.17,40.01),"s9c":(40.48,43.60),"s9d":(44.05,45.43)}
kind = {k:"cap" for k in seg}; kind.update({"s4b":"msg","s6b":"msg","s6c":"msg","s8a":"msg"})
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
SRC = {"take1.wav": a}
import os
for fn in ("take2.mp3","take3.mp3"):  # optional extra takes
    if os.path.exists(fn):
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",fn,"-ar","44100","-ac","1",fn[:-4]+".wav"],check=True)
        SRC[fn[:-4]+".wav"] = sf.read(fn[:-4]+".wav")[0]
LEAD, GAP, DOTS = 0.2, 0.25, 0.45
LEADS = {"s1":0.0}
TAIL = {"s1":0.25,"s2":0.2,"s3":0.25,"s4":0.3,"s5":0.3,"s6":0.3,"s7":0.25,"s8":0.5,"s9":1.0}
GAPS = {"s9":0.2}
tl={"scenes":{}, "lines":{}}
order=["s1","s2","s3","s4","s5","s6","s7","s8","s9"]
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
