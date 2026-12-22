# Scenes for "One Stop Closer" Part 1 (2026-12-22). New series in the detailed style (stops.py): layered morning street,
# painted face for the smiling man, ~22 short shots, STOPS AWAY counter, a scratched warning with its last word gouged out,
# small A/B picture tiles over the running scene. Climax-first hook: his face, big, in frame one.
import json, sys, random, math
from render import *
from stops import *
import render as _R
_vig = _R.vignette; _R.vignette = lambda ctx, strength=0.45: _vig(ctx, strength)   # lighter vignette: this series has detail worth seeing
TL = json.load(open("timeline.json"))
L = TL["lines"]; D = TL["scenes"]
def st(k): return L[k][0]
def en(k): return L[k][0] + L[k][1]

def cap(ctx, k, text, t, y=1640, size=60, hold=None, **kw):
    """Caption typed under the picture, synced to the narrator's line k."""
    t0 = st(k) - 0.1; t1 = en(k) + (hold if hold is not None else 0.5)
    a = fade(t, t0, t1, 0.2)
    if a <= 0: return
    n = len(text); frac = clamp((t - t0) / max(0.3, L[k][1]*0.85))
    ctx.save()
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC if kw.get("italic") else 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    lines = wrap(ctx, text, 900); shown = int(frac*n); lh = size*1.3; y0 = y-(len(lines)-1)*lh/2; used = 0
    col = kw.get("col", (0.97, 0.95, 0.92))
    for i, ln in enumerate(lines):
        vis = ln[:max(0, shown-used)]; used += len(ln)+1
        if not vis: continue
        x = W/2 - ctx.text_extents(ln)[4]/2; yy = y0+i*lh
        ctx.set_source_rgba(0, 0, 0, 0.9*a)
        for dx, dy in ((4, 4), (-2, 2), (2, -2), (0, 5), (-3, -1)): ctx.move_to(x+dx, yy+dy); ctx.show_text(vis)
        ctx.set_source_rgba(*col, a); ctx.move_to(x, yy); ctx.show_text(vis)
    ctx.restore()

RED = (1, 0.42, 0.38)
MX, MH = 650, 330                      # the man at the shelter (world coords)
HX, HY = head_pos(MX, 1018, MH)

def world(ctx, t, f, zoom=1.0, zc=(540, 900), out=(540, 900), **kw):
    kw.setdefault("rain", 0)
    ctx.save(); camera(ctx, zoom, zc, out=out); street(ctx, t, f, cam_x=zc[0] + (540 - out[0])/zoom, **kw); ctx.restore()

def face_cam(ctx, t, f, z, out=(540, 820), dy=18, **kw):
    """Close-up on his face at the shelter."""
    kw.setdefault("man_x", MX); world(ctx, t, f, zoom=z, zc=(HX, HY + dy), out=out, **kw)

def from_window(ctx, t, f, z=1.0, zc=(560, 880), curtains=0.0, **kw):
    """Your bedroom window, the street below."""
    world(ctx, t, f, zoom=z, zc=zc, out=(540, 880), **kw); rain_over(ctx, f, 0.5); window_frame(ctx, t, curtains=curtains)

from scipy.interpolate import PchipInterpolator as _P
_K = [0.0, 0.22, 0.42, 0.66, 1.0]   # window -> through the glass, looking left -> sweep right along the whole block -> onto him
def _path(sw): return _P(_K, [560, 560 - 500*sw, 560 - 1040*sw, 560 - 230*sw, HX])   # sw = how far it sweeps down the street
_X1, _XH = _path(1.0), _path(0.35)
_Y = _P(_K, [880, 860, 850, 850, HY + 20]); _Z = _P(_K, [math.log(z) for z in (0.95, 0.86, 0.82, 0.95, 5.2)])

def journey(ctx, t, f, p, curtains=0.0, path=None, **kw):
    """One continuous panoramic move. p = 0: inside your room; the camera slides out through the left pane, sweeps the whole
    street (houses, lamps, parked cars; far layers move slower) and closes in on the man at the shelter (p = 1)."""
    p = clamp(p); z = math.exp(float(_Z(p))); q = clamp((p - 0.66)/0.34)
    kw.setdefault("man_x", MX); world(ctx, t, f, zoom=z, zc=(float((path or _X1)(p)), float(_Y(p))), out=(540, 880 - 60*q), **kw); rain_over(ctx, f, 0.5)
    window_frame(ctx, t, curtains=curtains, fly=math.exp(9.5*p), anchor=(320, 700))

def S1(ctx, t, f):  # HOOK: his face, big, staring up at you. Then the wide view: he's at YOUR stop.
    if t < 0.3: shake(ctx, f, 7)
    k = st("s1b") - 0.35   # pull back: from his face, across the street, back through YOUR window
    p = 1 - ease((t - k)/2.1) if t > k else 1.0
    journey(ctx, t, f, p, look_up=1.0, smile=1.0, path=_XH)
    if t < k + 0.5:
        text_band(ctx, 230, 450)
        hook_text(ctx, t, [("ON MONDAY HE WAS", None), ("5 STOPS AWAY.", None)], y=330, size=68, t0=-1)
    else:
        text_band(ctx, 250, 420, 0.75)
        hook_text(ctx, t, [("TODAY HE'S AT MINE.", RED)], y=330, size=74, t0=st("s1b") - 0.1)
    counter_badge(ctx, t, "STOPS AWAY", 0, day="FRI 7:42 AM", hot=True)

def S2(ctx, t, f):
    time_card(ctx, t, f, "FIVE DAYS EARLIER\u2026")

def S3(ctx, t, f):  # Monday: from the bus, a man at a stop; then his face
    d = D["s3"]; k = st("s3a") + 1.7
    if t < k:
        bus_view(ctx, t, f, seed=2, stop="9", scroll=-900 + 900*(1 - (1 - clamp(t/k))**2), man_x=MX, look_up=0.15, smile=0.45, sign="NEXT: 5TH AVE")
    else:
        bus_view(ctx, t, f, seed=2, stop="9", scroll=0, man_x=MX, look_up=0.15, smile=0.5, sign="NEXT: 5TH AVE", zoom=5.0 + 0.4*(t - k), zc=(HX, HY + 25))
    counter_badge(ctx, t, "STOPS AWAY", 5, day="MON 7:42 AM")
    cap(ctx, "s3a", "Monday. A man at a bus stop smiles at you.", t, hold=0.3)

def S4(ctx, t, f):  # Tuesday: same man, same smile; the route map
    k = st("s4b") - 0.1
    if t < st("s4a") + 1.3:
        bus_view(ctx, t, f, seed=3, stop="9", scroll=-520 + 520*(1 - (1 - clamp(t/1.3))**2), man_x=MX, look_up=0.2, smile=0.6, sign="NEXT: OAK ST")
    elif t < k:
        bus_view(ctx, t, f, seed=3, stop="9", scroll=0, man_x=MX, look_up=0.2, smile=0.62, sign="NEXT: OAK ST", zoom=6.0, zc=(HX, HY + 25))
    else:
        bus_view(ctx, t, f, seed=3, stop="9", scroll=0, man_x=MX, look_up=0.2, smile=0.6, sign="NEXT: OAK ST")
        route_map(ctx, t, 5, 4, k + 0.2, today="TUE")
    counter_badge(ctx, t, "STOPS AWAY", 4, prev=5, t_flip=0.3, day="TUE 7:42 AM")
    cap(ctx, "s4a", "Tuesday. Same man. Same smile.", t, hold=0.0)
    cap(ctx, "s4b", "One stop closer to your house.", t, hold=0.3)

def S5(ctx, t, f):  # Wednesday: the bus stops, the doors open, he doesn't get on; his eyes follow you
    k = st("s5b") - 0.1
    if t < k:
        bus_view(ctx, t, f, seed=4, stop="9", scroll=-260*(1 - ease(t/1.0)), man_x=MX, look_up=0.25, smile=0.72, sign="STOP REQUESTED")
    else:
        q = ease((t - k)/(D["s5"] - k))
        bus_view(ctx, t, f, seed=4, stop="9", scroll=260*q, man_x=MX, look_up=0.25, smile=0.75, sign="NEXT: ELM ST", zoom=5.5, zc=(HX + 10*q, HY + 25))
    counter_badge(ctx, t, "STOPS AWAY", 3, prev=4, t_flip=0.3, day="WED 7:42 AM")
    cap(ctx, "s5a", "Wednesday. Closer.", t, hold=0.0)
    cap(ctx, "s5b", "He never gets on the bus.", t, hold=0.3)

def S6(ctx, t, f):  # Thursday: you call the police; flashing lights over an empty shelter
    k = st("s6b") - 0.15
    if t < k:
        phone_call(ctx, t, f, st("s6a"))
    else:
        world(ctx, t, f, zoom=0.95, zc=(420 + 260*t/D["s6"], 870), out=(540, 900), police=1.0, rain=0); rain_over(ctx, f, 0.6)
    counter_badge(ctx, t, "STOPS AWAY", 1, prev=3, t_flip=0.3, day="THU 7:42 AM", hot=True)
    cap(ctx, "s6a", "Thursday, you call the police.", t, hold=0.0)
    cap(ctx, "s6b", "They find no one.", t, hold=0.3)

def S7(ctx, t, f):  # the scratched warning; its last word gouged out
    scratched_glass(ctx, t, f, 0.35, st("s7c") + 0.1, pan=0.4*t/D["s7"], t_len=en("s7b") - 0.7)
    cap(ctx, "s7a", "But someone scratched a warning into the shelter.", t, size=56, hold=0.0)
    cap(ctx, "s7b", "\u201cIf he reaches your stop, don't\u2026\u201d", t, size=58, italic=True, col=RED, hold=0.0)
    cap(ctx, "s7c", "The last word is gone.", t, hold=0.3)

def S8(ctx, t, f):  # Friday: the curtains open; he's at your stop, looking up at you
    k = st("s8b") - 0.1
    if t < k:
        journey(ctx, t, f, 0.0, look_up=1.0, smile=0.9, curtains=1 - ease((t - 0.2)/1.1))
    else:   # the camera leaves your room: through the glass, across the street, onto his face
        journey(ctx, t, f, 0.55*ease((t - k)/3.2) + 0.45*clamp((t - k)/3.2), look_up=1.0, smile=1.0)
    counter_badge(ctx, t, "STOPS AWAY", 0, prev=1, t_flip=st("s8b"), day="FRI 7:42 AM", hot=True)
    cap(ctx, "s8a", "Friday. You open the curtains.", t, hold=0.0)
    cap(ctx, "s8b", "He's at your stop. Looking up. At you.", t, hold=0.3)

def S9(ctx, t, f):  # the neighbour walks his dog right past him and doesn't look
    d = D["s9"]; k = st("s9b") - 0.1; p = 0.05 + 0.75*t/d
    if t < k:
        from_window(ctx, t, f, z=1.12, zc=(470, 862), man_x=MX, look_up=1.0, smile=1.0, neighbor=p)
    else:
        face_cam(ctx, t, f, 4.2, out=(540, 760), look_up=1.0, smile=1.0, neighbor=p); rain_over(ctx, f, 0.5)
    counter_badge(ctx, t, "STOPS AWAY", 0, day="FRI 7:43 AM", hot=True)
    cap(ctx, "s9a", "Your neighbor walks his dog right past him.", t, hold=0.0)
    cap(ctx, "s9b", "He doesn't even look.", t, hold=0.3)

def S10(ctx, t, f):  # the choice: he slowly raises a hand and waves up at you; small A/B tiles over the scene
    d = D["s10"]
    from_window(ctx, t, f, z=1.25 + 0.2*ease(t/d), zc=(MX - 165 + 20*ease(t/d), 850 - 18*ease(t/d)), man_x=MX, look_up=1.0, smile=1.0, wave=clamp((t - 0.6)/2.5))
    counter_badge(ctx, t, "STOPS AWAY", 0, day="FRI 7:44 AM", hot=True)
    if t > st("s10a") - 0.1: text_band(ctx, 250, 420, 0.7)
    hook_text(ctx, t, [("WHAT DO YOU DO?", None)], y=330, size=70, t0=st("s10a") - 0.1)
    ab_tiles(ctx, t, st("s10b") - 0.2, "Go out and film him.", "Stay in. Call 911 again.", part=2, t_cta=st("s10d") - 0.1)

FN = {f"s{i}": globals()[f"S{i}"] for i in range(1, 11)}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v_{n}.mp4", fade_in=(n != "s1"))
    json.dump(D, open("durs.json", "w"))
