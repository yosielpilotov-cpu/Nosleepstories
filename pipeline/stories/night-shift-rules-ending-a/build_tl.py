# Story: "Night Shift Rules" – ENDING A (bonus, 2026-12-21): the branch one viewer voted for (let your manager in). User's cloned voice, climax-first hook, THE END card.
# Segments of take1.mp3 (silencedetect -38dB d=0.2); sub-segments of a line are joined with a 0.12 s pause.
import json, subprocess, numpy as np, soundfile as sf
seg = {"s1a":[(0.12,1.30),(1.74,2.68)], "s1b":[(3.96,5.53),(5.98,6.48)],
 "s2a":[(7.41,8.67),(9.15,10.57)],
 "s3a":[(11.53,12.64)],
 "s4a":[(13.57,14.73)], "s4b":[(15.47,16.27),(16.63,17.26)],
 "s5a":[(18.20,19.50)], "s5b":[(20.20,21.16)],
 "s6a":[(21.84,23.36)], "s6b":[(24.07,24.93),(25.28,26.47)],
 "s7a":[(27.12,28.50)], "s7b":[(29.18,30.59),(30.99,31.99)],
 "s8a":[(32.71,33.38),(33.72,34.23),(34.86,35.42)],
 "s9a":[(36.16,36.69),(36.91,37.69),(38.15,38.97)], "s9b":[(39.61,41.46),(41.91,42.39)],
 "s10a":[(43.03,45.01)], "s10b":[(45.64,46.63),(47.08,48.00)],
 "s11a":[(48.62,49.43),(49.69,50.53)], "s11b":[(51.17,53.04)]}
kind = {k:"cap" for k in seg}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
def piece(s,e):
    s=max(0,s-0.05); e=min(len(a)/sr,e+0.1); c=a[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); return c
LEAD, GAP, INNER = 0.06, 0.1, 0.08
LEADS = {"s1":0.0}
TAIL = {"s1":0.25,"s2":0.3,"s3":0.15,"s4":0.2,"s5":0.2,"s6":0.3,"s7":0.25,"s8":0.5,"s9":0.4,"s10":0.3,"s11":0.6,"s12":2.0}
order=[f"s{i}" for i in range(1,13)]  # s12 = silent end card
tl={"scenes":{}, "lines":{}}
for sc in order:
    t=LEADS.get(sc,LEAD)
    for k in [k for k in seg if k[:-1]==sc]:
        parts=[piece(s,e) for s,e in seg[k]]; clip=parts[0]
        for p in parts[1:]: clip=np.concatenate([clip,np.zeros(int(INNER*sr)),p])
        sf.write(f"n_{k}.wav",clip,sr)
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+GAP
    tl["scenes"][sc]=round((t-GAP if t>LEADS.get(sc,LEAD) else 0)+TAIL.get(sc,0.3),2)
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
