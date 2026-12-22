# Cuts the narration into lines and writes timeline.json. take1 = main take, hook = the two hook lines, take3 = the two late lines.
import json, os, numpy as np, soundfile as sf
T1,HK,T3="take1","hook","take3"
seg={"s1a":(HK,[(.17,1.29)]),"s1b":(HK,[(2.30,3.30)]),"s1c":(T1,[(35.43,36.19)]),"s2a":(T1,[(5.75,6.90)]),"s3a":(T1,[(7.65,8.11),(8.64,10.48)]),"s4a":(T1,[(11.16,11.68),(12.14,12.89),(13.21,14.00)]),"s4b":(T1,[(14.69,16.43)]),
"s5a":(T1,[(17.02,17.56),(18.12,18.62)]),"s5b":(T1,[(19.32,20.81)]),"s6a":(T1,[(21.49,21.99),(22.36,23.34)]),"s6b":(T1,[(23.84,24.76)]),"s7a":(T1,[(25.37,27.71)]),"s7b":(T1,[(28.33,29.62),(29.94,30.35)]),"s7c":(T1,[(31.04,32.29)]),
"s8a":(T1,[(32.98,33.44),(33.84,34.93)]),"s8b":(T1,[(35.43,36.19)]),"s8c":(HK,[(.17,1.29)]),"s8d":(HK,[(2.30,3.30)]),"s9a":(T1,[(38.81,40.88)]),"s9b":(T1,[(41.37,42.49)]),"s9c":(T3,[(.15,1.15)]),
"s10a":(T1,[(43.15,43.81)]),"s10b":(T3,[(1.80,3.90)]),"s10c":(T1,[(46.87,47.10),(47.48,49.60)]),"s10d":(T1,[(50.11,51.62)])}
LATE=os.path.exists("take3.wav")
if not LATE: seg.update({"s9a":(T1,[(38.81,40.88)]),"s9b":(T1,[(41.37,42.49)]),"s9c":(T3,[(.1,.3)]),"s10b":(T1,[(44.42,44.74),(45.14,45.62)])})
SLOT={"s9a":2.25,"s9b":1.15,"s9c":1.05,"s10b":2.15} if LATE else {"s9a":2.25,"s9b":1.15,"s9c":1.05}
A={k:(sf.read(k+".wav")[0] if os.path.exists(k+".wav") else np.zeros(44100*6)) for k in (T1,HK,T3)}; SR=44100
START={"s1b":1.50,"s1c":3.85}; LEAD={"s1":.06,"s3":.10,"s8":.22,"s10":.10}; GAPS={"s4b":.12,"s5b":.38,"s6b":.22,"s7b":.12,"s7c":.18,"s8b":.25,"s8c":.18,"s8d":.34,"s9b":.12,"s9c":.28,"s10b":.25,"s10c":.25,"s10d":.22}
TAIL={"s1":0,"s2":.12,"s3":.30,"s4":.35,"s5":.35,"s6":.40,"s7":.50,"s8":.42,"s9":.60 if os.path.exists("take3.wav") else .12,"s10":1.3}; FIX={"s1":5.2}
TEMPO=1.05   # the calm take is a touch slow for a Short; 5% is not audible as a change
tl={"scenes":{},"lines":{}}
for sc in [f"s{i}" for i in range(1,11)]:
    t=LEAD.get(sc,.08)
    for k in [k for k in seg if k[:-1]==sc]:
        src,parts=seg[k]; cl=[]
        for s,e in parts:
            c=A[src][int(max(0,s-.04)*SR):int((e+.09)*SR)].copy(); n=int(.01*SR); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); cl+= [np.zeros(int(.10*SR))] if cl else []; cl.append(c)
        c=np.concatenate(cl); sf.write('tmp.wav',c,SR); os.system(f'ffmpeg -y -loglevel error -i tmp.wav -af atempo={TEMPO if sc!="s1" else 1} n_{k}.wav'); c=sf.read(f'n_{k}.wav')[0]; t+=GAPS.get(k,0); t=START.get(k) or t; d=SLOT.get(k,len(c)/SR); tl["lines"][k]=[round(t,3),round(d,3)]; t+=d
    tl["scenes"][sc]=FIX.get(sc,round(round((t+TAIL[sc])*30)/30,4))
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"],round(sum(tl["scenes"].values()),2))
