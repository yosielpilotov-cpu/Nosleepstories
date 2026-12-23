# "It Only Watches" (standalone, 3D). Segments of take1.mp3 (silencedetect -38 dB, d=0.22)
import json, subprocess, numpy as np, soundfile as sf
seg={"s1a":(0,1.46),"s1b":(2.43,3.51),"s2a":(4.58,6.03),"s2b":(6.75,7.66),"s3a":(8.73,9.96),"s4a":(10.73,12.12),"s5a":(13.07,14.33),"s5b":(15.04,15.95),"s6a":(16.99,19.44),
 "s7a":(20.38,21.55),"s7b":(22.22,23.88),"s7c":(24.51,25.87),"s8a":(26.55,28.97),"s8b":(29.70,30.52),"s8c":(31.11,32.29),"s9a":(33.04,33.44),"s9b":(33.99,34.56),"s9c":(35.1063,35.85)}
AT={"s1a":.04,"s1b":2.15,"s2a":.10,"s2b":2.25,"s3a":.10,"s4a":.10,"s5a":.10,"s5b":1.95,"s6a":.10,"s7a":.12,"s7b":1.80,"s7c":3.90,"s8a":.12,"s8b":3.15,"s8c":4.65,"s9a":.12,"s9b":1.05,"s9c":3.05}   # line starts inside each scene
SC={"s1":3.7,"s2":3.5,"s3":1.9,"s4":2.0,"s5":3.4,"s6":4.3,"s7":5.6,"s8":6.5,"s9":5.0}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True); a,sr=sf.read("take1.wav"); tl={"scenes":SC,"lines":{}}
for k,(s,e) in seg.items():
    s=max(0,s-.05); e+=.12; c=a[int(s*sr):int(e*sr)].copy(); n=int(.01*sr); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); sf.write(f"n_{k}.wav",c,sr); tl["lines"][k]=[AT[k],round(len(c)/sr,3),"cap"]
json.dump(tl,open("timeline.json","w"),indent=1); print(round(sum(SC.values()),2)); [print(k,v[0],round(v[0]+v[1],2),SC[k[:2]]) for k,v in tl["lines"].items()]
