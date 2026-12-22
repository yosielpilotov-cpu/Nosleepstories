# Story: "The 3:17 Texts" Part 3 – FINALE (2026-12-20): user's cloned voice, climax-first hook, phone messages narrated, THE END card.
# Segments of take1.mp3 (silencedetect -38dB d=0.2). A line can be several sub-segments: they are joined with a short
# 0.22 s pause, so long breaths inside a line are tightened and the episode stays in 35-45 s.
import json, subprocess, numpy as np, soundfile as sf
# 2026-12-22 (user: the last line wasn't clear): new lines s12a/s12b "It was never hunting you. It was guarding you." (take3.mp3)
# take3.mp3 is a SILENT placeholder until the voice take exists (text-only version); then set the two segments from silencedetect.
TAKE3_A, TAKE3_B = (0.10,1.40), (2.00,3.20)
seg = {"s1a":[(0.12,2.19)], "s1b":[(3.02,4.03)], "s1c":[(4.42,5.36)],
 "s2a":[(0.15,1.09)],
 "s3a":[(9.40,10.55)],
 "s4a":[(11.25,12.52)], "s4b":[(12.84,13.90)],
 "s5a":[(14.44,15.71),(16.99,17.60)],
 "s6a":[(18.20,19.74)], "s6b":[(20.10,21.12)],
 "s7a":[(21.74,22.70)], "s7b":[(23.22,23.96)],
 "s8a":[(24.45,26.38)],
 "s9a":[(26.80,27.23),(27.45,28.11),(28.33,29.08),(29.56,30.78)], "s9b":[(31.30,32.38),(32.62,33.70)],
 "s10a":[(34.14,34.74),(35.07,35.66)],
 "s11a":[(36.18,37.56)], "s11b":[(37.93,40.92)],
 "s12a":[TAKE3_A], "s12b":[TAKE3_B], "s12c":[(41.46,43.12),(43.46,44.80)], "s12d":[(45.24,45.75)]}
kind = {k:"cap" for k in seg}; kind.update({"s7a":"msg","s7b":"msg","s10a":"msg"})
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take1.mp3","-ar","44100","-ac","1","take1.wav"],check=True)
a, sr = sf.read("take1.wav")
# 2026-12-21: Part 2 got real votes, so the opening line comes from a short extra take ("You voted A.") instead of "Nobody voted."
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take2.mp3","-ar","44100","-ac","1","take2.wav"],check=True)
a2, _ = sf.read("take2.wav"); TAKE2 = {"s2a"}
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","take3.mp3","-ar","44100","-ac","1","take3.wav"],check=True)
a3, _ = sf.read("take3.wav"); TAKE3 = {"s12a","s12b"}
def piece(s,e,a=a):
    s=max(0,s-0.05); e=e+0.1; c=a[int(s*sr):int(e*sr)].copy(); n=int(0.01*sr); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); return c
LEAD, GAP, DOTS, INNER = 0.08, 0.14, 0.45, 0.12
LEADS = {"s1":0.0, "s12":0.35}
EXTRA = {"s12a":0.2, "s12b":0.45}  # let the twist breathe before the light comes on
TAIL = {"s1":0.25,"s2":0.85,"s3":0.15,"s4":0.2,"s5":0.25,"s6":0.2,"s7":0.3,"s8":0.2,"s9":0.2,"s10":0.3,"s11":0.25,"s12":0.4,"s13":1.9}
order=[f"s{i}" for i in range(1,14)]
tl={"scenes":{}, "lines":{}}
for sc in order:
    t=LEADS.get(sc,LEAD)
    for k in [k for k in seg if k[:-1]==sc]:
        parts=[piece(s,e,a2 if k in TAKE2 else a3 if k in TAKE3 else a) for s,e in seg[k]]; clip=parts[0]
        for p in parts[1:]: clip=np.concatenate([clip,np.zeros(int(INNER*sr)),p])
        sf.write(f"n_{k}.wav",clip,sr)
        if kind[k]=="msg": t+=DOTS
        d=len(clip)/sr; tl["lines"][k]=[round(t,3),round(d,3),kind[k]]; t+=d+GAP+EXTRA.get(k,0)
    tl["scenes"][sc]=round((t-GAP if t>LEADS.get(sc,LEAD) else 0)+TAIL.get(sc,0.3),2)  # s13 = silent end card
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
