# STANDALONE version (closed ending, no A/B vote): s1-s8 are identical to Part 1 v4, then s11 (the word on the window), s12 (the reflection), s13 (the new man at the stop). take6 = the ending.
import json, os, numpy as np, soundfile as sf
T1,HK,T3,T4="take1","hook","take3","take4"   # take4 (2026-12-22 evening) = "But the dog does." + "A. Go out, and warn your neighbor."
seg={"s1a":(HK,[(.17,1.29)]),"s1b":(HK,[(2.30,3.30)]),"s1c":(T1,[(35.43,36.19)]),"s2a":(T1,[(5.75,6.90)]),"s3a":(T1,[(7.65,8.11),(8.64,10.48)]),"s4a":(T1,[(11.16,11.68),(12.14,12.89),(13.21,14.00)]),"s4b":(T1,[(14.69,16.43)]),
"s5a":(T1,[(17.02,17.56),(18.12,18.62)]),"s5b":(T1,[(19.32,20.81)]),"s6a":(T1,[(21.49,21.99),(22.36,23.34)]),"s6b":(T1,[(23.84,24.76)]),"s7a":(T1,[(25.37,27.71)]),"s7b":(T1,[(28.33,29.62),(29.94,30.35)]),"s7c":(T1,[(31.04,32.29)]),
"s8a":(T1,[(32.98,33.44),(33.84,34.93)]),"s8b":(T1,[(35.43,36.19)]),"s8c":(HK,[(.17,1.29)]),"s8d":(HK,[(2.30,3.30)]),"s9a":(T1,[(38.81,40.88)]),"s9b":(T1,[(41.37,42.49)]),"s9c":(T3,[(.15,1.15)]),
"s10a":(T1,[(43.15,43.81)]),"s10b":(T3,[(1.80,3.90)]),"s10c":(T1,[(46.87,47.10),(47.48,49.60)]),"s10d":(T1,[(50.11,51.62)])}
LATE=False; T6="take6"
seg={k:v for k,v in seg.items() if k[:-1] not in ("s9","s10")}
seg.update({"s11a":(T6,[(.15,2.21)]),"s11b":(T6,[(3.12,3.65)]),"s12a":(T6,[(4.57,5.69)]),"s12b":(T6,[(6.50,7.50)]),"s13a":(T6,[(8.36,8.92),(9.73,11.43)]),"s13b":(T6,[(12.14,13.12)])})
SLOT={}
A={k:(sf.read(k+".wav")[0] if os.path.exists(k+".wav") else np.zeros(44100*6)) for k in (T1,HK,T6)}; SR=44100
START={"s1b":1.50,"s1c":3.85}; LEAD={"s1":.06,"s3":.10,"s8":.22,"s11":.30,"s12":.40,"s13":.10}; GAPS={"s11b":.45,"s12b":.65,"s13b":.45,"s4b":.50,"s5b":.62,"s6b":.50,"s7b":.45,"s7c":.70,"s8b":.60,"s8c":.45,"s8d":.72,"s9b":.35,"s9c":.45,"s10b":.35,"s10c":.32,"s10d":.28}
TAIL={"s11":.75,"s12":1.05,"s13":1.20,"s1":0,"s2":.12,"s3":.62,"s4":.55,"s5":.62,"s6":.62,"s7":.58,"s8":.85,"s9":.60 if os.path.exists("take3.wav") else .25,"s10":1.0}; FIX={"s1":5.2,"s2":1.4333}; JOIN={"s2":.10}   # v4: calmer pace (user, 2026-12-22): voice at its real speed, air between lines
TEMPO=1.0   # the calm take is a touch slow for a Short; 5% is not audible as a change
tl={"scenes":{},"lines":{}}
for sc in [f"s{i}" for i in (1,2,3,4,5,6,7,8,11,12,13)]:
    t=LEAD.get(sc,.08)
    for k in [k for k in seg if k[:-1]==sc]:
        src,parts=seg[k]; cl=[]
        for s,e in parts:
            c=A[src][int(max(0,s-.04)*SR):int((e+.09)*SR)].copy(); n=int(.01*SR); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n); cl+= [np.zeros(int(JOIN.get(sc,.26)*SR))] if cl else []; cl.append(c)
        c=np.concatenate(cl); sf.write('tmp.wav',c,SR); os.system(f'ffmpeg -y -loglevel error -i tmp.wav -af atempo={1.05 if sc=="s2" else TEMPO if sc!="s1" else 1} n_{k}.wav'); c=sf.read(f'n_{k}.wav')[0]; t+=GAPS.get(k,0); t=START.get(k) or t; d=SLOT.get(k,len(c)/SR); tl["lines"][k]=[round(t,3),round(d,3)]; t+=d
    tl["scenes"][sc]=FIX.get(sc,round(round((t+TAIL[sc])*30)/30,4))
json.dump(tl,open("timeline.json","w"),indent=1); print(tl["scenes"],round(sum(tl["scenes"].values()),2))
