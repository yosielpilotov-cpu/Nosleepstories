import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
# scene: list of (key, spoken, kind)  kind: cap | msg
SC = {
 "s1": [("s1a", "Every night at three seventeen A.M.... my phone lights up.", "cap")],
 "s2": [("s2a", "One message. Unknown number.", "cap"), ("s2b", "You left the hallway light on.", "msg"), ("s2c", "I live alone.", "cap")],
 "s3": [("s3a", "I checked. The hallway light was off.", "cap"), ("s3b", "I turned it on. Nothing there.", "cap"), ("s3c", "I turned it off... and went back to bed.", "cap")],
 "s4": [("s4a", "The next night...", "cap"), ("s4b", "You checked. Good.", "msg"), ("s4c", "Now go to sleep.", "msg")],
 "s5": [("s5a", "So I unplugged everything.", "cap"), ("s5b", "I locked every door.", "cap")],
 "s6": [("s6a", "Three seventeen A.M. The phone was dead.", "cap"), ("s6b", "It lit up anyway.", "cap")],
 "s7": [("s7a", "Why did you lock me in?", "msg")],
 "s8": [("s8a", "I hadn't locked it out.", "cap"), ("s8b", "I had locked it in... with me.", "cap")],
 "s9": [("s9a", "Part two? Follow, so you don't miss it.", "cap")],
}
LEAD, GAP, MSGDOTS = 0.5, 0.45, 0.9
TAIL = {"s7": 2.2, "s8": 1.2, "s9": 1.2}
tl = {"scenes": {}, "lines": {}}
for sc, items in SC.items():
    t = LEAD
    for key, txt, kind in items:
        if kind == "msg": t += MSGDOTS
        a, sr = k.create(txt, voice="am_onyx", speed=0.88, lang="en-us")
        # trim silence
        idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0]-600): idx[-1]+2000]
        sf.write(f"n_{key}.wav", a, sr)
        d = len(a)/sr
        tl["lines"][key] = [round(t, 3), round(d, 3), kind]
        t += d + GAP
    tl["scenes"][sc] = round(t - GAP + TAIL.get(sc, 0.7), 2)
json.dump(tl, open("timeline.json", "w"), indent=1)
print(tl["scenes"], sum(tl["scenes"].values()))
