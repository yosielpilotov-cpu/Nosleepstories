import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":(0,4.47),"s2a":(5.19,7.35),"s2b":(8.15,9.85),"s2c":(11.0,11.74),"s3a":(12.23,14.42),"s3b":(15.03,17.21),
 "s3c":(17.63,19.84),"s4a":(20.48,21.2),"s4b":(21.83,23.21),"s4c":(23.68,24.44),"s5a":(25.14,26.65),"s5b":(26.75,28.03),
 "s6a":(28.47,31.16),"s6b":(31.86,32.98),"s7a":(33.44,34.84),"s8a":(35.38,36.57),"s8b":(37.02,39.02),"s9a":(39.67,42.27)}
kind = {k:"cap" for k in seg}; kind.update({"s2b":"msg","s4b":"msg","s4c":"msg","s7a":"msg"})
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
LEAD, GAP, DOTS = 0.5, 0.55, 0.9
TAIL = {"s7":2.2,"s8":1.4,"s9":1.2}
tl={"scenes":{}, "lines":{}}
order=["s1","s2","s3","s4","s5","s6","s7","s8","s9"]
for sc in order:
    t=LEAD
    for k in [k for k in seg if k[:2]==sc]:
        s,e=seg[k]; s=max(0,s-0.06); e=e+0.12
        clip=a[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); clip[:n]*=np.linspace(0,1,n); clip[-n:]*=np.linspace(1,0,n)
        sf.write(f"n_{k}.wav",clip,sr)
        if kind[k]=="msg": t+=DOTS
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+GAP
    tl["scenes"][sc]=round(t-GAP+TAIL.get(sc,0.8),2)
tl["scenes"]["s1"]=max(tl["scenes"]["s1"],6.0)
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
