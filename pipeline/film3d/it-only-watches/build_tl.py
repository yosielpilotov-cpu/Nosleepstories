# "It Only Watches" v3 (standalone, 3D). Segments of take1.mp3 (the 2026-12-23 take) and take2.mp3 (2026-12-24: s2, s9, sa, sb, sc). silencedetect -38 dB, d=0.22
import json, subprocess, numpy as np, soundfile as sf
seg={"s3a":(8.73,9.96),"s4a":(10.73,12.12),"s5a":(13.07,14.33),"s5b":(15.04,15.95),"s6a":(16.99,19.44),
 "s7a":(20.38,21.55),"s7b":(22.22,23.88),"s7c":(24.51,25.87),"s8a":(26.55,28.97),"s8b":(29.70,30.52),"s8c":(31.11,32.29)}
seg2={"s2a":(0,1.40),"s2b":(2.18,3.58),"s9a":(4.55,6.66),"saa":(7.59,10.04),"sba":(10.90,12.22),"sca":(13.21,15.36)}
seg3={"s1a":(0,1.36),"s1b":(2.44,4.44)}
AT={"s1a":.04,"s1b":1.62,"s2a":.10,"s2b":2.12,"s3a":.10,"s4a":.10,"s5a":.10,"s5b":1.95,"s6a":.10,"s7a":.12,"s7b":1.80,"s7c":3.90,"s8a":.12,"s8b":3.15,"s8c":4.65,"s9a":.30,"saa":.15,"sba":.15,"sca":.20}   # line starts inside each scene
SC={"s1":3.7,"s2":4.1,"s3":1.9,"s4":2.0,"s5":3.4,"s6":4.3,"s7":5.6,"s8":6.5,"s9":2.7,"sa":2.9,"sb":2.8,"sc":3.5}
tl={"scenes":SC,"lines":{}}
for f,S in (("take1",seg),("take2",seg2),("take3",seg3)):
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f+".mp3","-ar","44100","-ac","1",f+".wav"],check=True); a,sr=sf.read(f+".wav")
    for k,(s,e) in S.items():
        s=max(0,s-.05); e+=.12; c=a[int(s*sr):int(e*sr)].copy(); n=int(.01*sr); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); sf.write(f"n_{k}.wav",c,sr); tl["lines"][k]=[AT[k],round(len(c)/sr,3),"cap"]
tl["lines"]={k:tl["lines"][k] for k in AT}
json.dump(tl,open("timeline.json","w"),indent=1); print(round(sum(SC.values()),2)); [print(k,v[0],round(v[0]+v[1],2),SC[k[:2]]) for k,v in tl["lines"].items()]
