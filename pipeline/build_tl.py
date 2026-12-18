# Story: "The Doorbell Clip" (2026-12-18). Segments of take1.mp3 (silencedetect -38dB d=0.35, merged lines split at d=0.12).
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":(0,3.22),"s2a":(4.42,5.30),"s2b":(5.93,7.13),"s3a":(7.88,10.96),
 "s4a":(11.69,12.72),"s4b":(13.54,14.74),"s4c":(15.30,16.19),
 "s5a":(16.64,17.60),"s5b":(17.99,18.69),"s5c":(19.00,19.53),
 "s6a":(20.14,22.96),"s6b":(23.61,24.38),"s6c":(24.86,25.98),
 "s7a":(26.80,28.19),"s8a":(28.69,29.64),"s8b":(30.04,31.58),"s9a":(32.13,34.69)}
kind = {k:"cap" for k in seg}  # no narrated phone messages in this story (notifications are visual only)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
LEAD, GAP, DOTS = 0.4, 0.45, 0.9
LEADS = {"s1":0.15}
TAIL = {"s5":0.6,"s6":1.0,"s7":1.8,"s8":1.6,"s9":1.8}
GAPS = {"s5":0.25}
tl={"scenes":{}, "lines":{}}
order=["s1","s2","s3","s4","s5","s6","s7","s8","s9"]
for sc in order:
    t=LEADS.get(sc,LEAD); gp=GAPS.get(sc,GAP)
    for k in [k for k in seg if k[:2]==sc]:
        s,e=seg[k]; s=max(0,s-0.06); e=e+0.12
        clip=a[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); clip[:n]*=np.linspace(0,1,n); clip[-n:]*=np.linspace(1,0,n)
        sf.write(f"n_{k}.wav",clip,sr)
        if kind[k]=="msg": t+=DOTS
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+gp
    tl["scenes"][sc]=round(t-gp+TAIL.get(sc,0.7),2)
tl["scenes"]["s1"]=max(tl["scenes"]["s1"],4.6)
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
