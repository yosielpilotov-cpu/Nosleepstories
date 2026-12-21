# Story: "Night Shift Rules" Part 3 – FINALE (2026-12-20): user's cloned voice, climax-first hook, THE END card.
# Segments of take1.mp3 (silencedetect -38dB d=0.2). A line can be several sub-segments: they are joined with a short
# 0.12 s pause, so long breaths inside a line are tightened and the episode stays near 45 s.
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":[(0.20,2.41)], "s1b":[(3.53,5.42),(5.95,6.64)],
 "s2a":[(3.83,4.71)],
 "s3a":[(10.91,12.07)],
 "s4a":[(12.74,14.41)], "s4b":[(14.76,15.95)],
 "s5a":[(16.57,19.05)],
 "s6a":[(21.19,22.76)], "s6b":[(23.27,24.67),(24.98,26.97)],
 "s7a":[(27.51,28.19),(28.40,29.86)], "s7b":[(30.22,30.94),(31.43,32.06),(32.37,32.90)],
 "s8a":[(33.29,34.85)], "s8c":[(36.49,37.40),(37.73,39.01)],
 "s9a":[(39.39,40.05),(40.43,41.93)],
 "s10a":[(42.32,45.14)], "s10b":[(45.48,46.07)], "s10c":[(46.47,47.95),(48.34,49.62)]}
kind = {k:"cap" for k in seg}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
# 2026-12-21: Part 2 got real votes, so the opening line comes from a short extra take ("You voted B.") instead of "Nobody voted."
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take2.mp3","-ar","44100","-ac","1","take2.wav"],check=True)
a2, _ = sf.read("take2.wav"); TAKE2 = {"s2a"}
def piece(s,e,a=a):
    s=max(0,s-0.05); e=e+0.1; c=a[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); return c
LEAD, GAP, DOTS, INNER = 0.08, 0.12, 0.45, 0.12
LEADS = {"s1":0.0}
TAIL = {"s1":0.25,"s2":0.85,"s3":0.15,"s4":0.2,"s5":0.2,"s6":0.25,"s7":0.25,"s8":0.3,"s9":0.3,"s10":0.6,"s11":1.9}
order=[f"s{i}" for i in range(1,12)]  # s11 = silent end card
tl={"scenes":{}, "lines":{}}
for sc in order:
    t=LEADS.get(sc,LEAD)
    for k in [k for k in seg if k[:-1]==sc]:
        parts=[piece(s,e,a2 if k in TAKE2 else a) for s,e in seg[k]]; clip=parts[0]
        for p in parts[1:]: clip=np.concatenate([clip,np.zeros(int(INNER*sr)),p])
        sf.write(f"n_{k}.wav",clip,sr)
        if kind[k]=="msg": t+=DOTS
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+GAP
    tl["scenes"][sc]=round((t-GAP if t>LEADS.get(sc,LEAD) else 0)+TAIL.get(sc,0.3),2)  # s13 = silent end card
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
