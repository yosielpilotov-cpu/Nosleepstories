#!/usr/bin/env python3
"""Map a retention curve onto an episode's scenes and list the worst drops.
usage: retention.py curve.json VIDEO_ID [timeline.json] [length_seconds]
curve.json = saved Windsor get_data result:
  TikTok : video_id, video_view_retention_second, video_view_retention_percentage
  YouTube: video, elapsed_video_time_ratio, audience_watch_ratio (one video per request; needs length_seconds)
"""
import json, sys
args = sys.argv[1:]
rows = json.load(open(args[0]))["data"]; vid = args[1]
tl = next((a for a in args[2:] if a.endswith(".json")), None)
length = next((float(a) for a in args[2:] if not a.endswith(".json")), None)
c = {}
for r in rows:
    if r.get("video_id") == vid and r.get("video_view_retention_second") not in (None, ""):
        c[float(r["video_view_retention_second"])] = float(r["video_view_retention_percentage"]) * 100
    elif r.get("video") == vid:
        if not length: sys.exit("YouTube curve: pass length_seconds")
        c[r["elapsed_video_time_ratio"] * length] = r["audience_watch_ratio"] * 100
if not c: sys.exit("no curve for " + vid)
ts = sorted(c); at = lambda t: c[min(ts, key=lambda x: abs(x - t))]
print("checkpoints:", "  ".join(f"{t}s={at(t):.0f}%" for t in (1, 2, 3, 5, 10, 15, 20, 30) if t <= ts[-1]), f" end={c[ts[-1]]:.0f}%")
if tl:
    t = 0; out = []
    for s, d in json.load(open(tl))["scenes"].items():
        a, b = at(t), at(min(t + d, ts[-1])); out.append((s, t, t + d, a, b, 100 * (a - b) / max(a, 1e-6) / d)); t += d
    for s, x, y, a, b, r in out: print(f"{s:>4} {x:5.1f}-{y:5.1f}s  {a:5.1f}% -> {b:5.1f}%  loses {r:4.1f}% of its viewers per second")
    print("worst scenes:", ", ".join(o[0] for o in sorted(out, key=lambda o: -o[5])[:3]))
