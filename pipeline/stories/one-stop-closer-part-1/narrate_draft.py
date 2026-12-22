# DRAFT voice only (Kokoro am_onyx, free): lets the episode be timed and previewed while ElevenLabs is down. Final = the user's voice via build_tl.py.
import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("../kokoro/kokoro-v1.0.onnx", "../kokoro/voices-v1.0.bin")
LINES = {"s1a":"On Monday, he was five stops away.","s1b":"Today, he's at mine.","s2a":"Five days earlier.","s3a":"Monday. A man at a bus stop smiles at you.",
"s4a":"Tuesday. Same man. Same smile.","s4b":"One stop closer to your house.","s5a":"Wednesday. Closer.","s5b":"He never gets on the bus.",
"s6a":"Thursday, you call the police.","s6b":"They find no one.","s7a":"But someone scratched a warning into the shelter.","s7b":"If he reaches your stop, don't...","s7c":"The last word is gone.",
"s8a":"Friday. You open the curtains.","s8b":"He's at your stop. Looking up. At you.","s9a":"Your neighbor walks his dog right past him.","s9b":"He doesn't even look.",
"s10a":"What do you do?","s10b":"A. Go out and film him.","s10c":"B. Stay inside, and call nine one one again.","s10d":"Comment A or B."}
TAIL = {"s1":1.25,"s2":0.15,"s3":0.35,"s4":0.45,"s5":0.35,"s6":0.5,"s7":0.4,"s8":1.35,"s9":0.35,"s10":2.0}
tl = {"scenes":{}, "lines":{}}
for sc in [f"s{i}" for i in range(1,11)]:
    t = 0.0 if sc == "s1" else 0.06
    for key in [x for x in LINES if x[:-1] == sc]:
        a, sr = k.create(LINES[key], voice="am_onyx", speed=1.0, lang="en-us")
        i = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, i[0]-400): i[-1]+1500]
        import scipy.signal as ss; a = ss.resample_poly(a, 44100, sr); sf.write(f"n_{key}.wav", a, 44100)
        d = len(a)/44100; tl["lines"][key] = [round(t,3), round(d,3), "cap"]; t += d + 0.14
    tl["scenes"][sc] = round(t - 0.14 + TAIL[sc], 2)
json.dump(tl, open("timeline.json","w"), indent=1); print(tl["scenes"], round(sum(tl["scenes"].values()),2))
