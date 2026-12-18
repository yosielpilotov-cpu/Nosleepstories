# Scenes for "The Doorbell Clip" (2026-12-18). Earlier stories' scene files live in git history.
import json, sys, random, math
import render as R
from render import *
TL = json.load(open("timeline.json"))
L = TL["lines"]; D = TL["scenes"]
def st(k): return L[k][0]
def en(k): return L[k][0] + L[k][1]

def cap(ctx, k, text, t, y=1560, size=60, hold=None, **kw):
    t0 = st(k) - 0.1; t1 = en(k) + (hold if hold is not None else 0.5)
    a = fade(t, t0, t1, 0.2)
    if a <= 0: return
    n = len(text); frac = clamp((t - t0) / max(0.3, L[k][1]*0.85))
    ctx.save()
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC if kw.get("italic") else 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    lines = wrap(ctx, text, 900); shown = int(frac*n); lh = size*1.3; y0 = y-(len(lines)-1)*lh/2; used = 0
    col = kw.get("col", (0.95, 0.93, 0.9))
    for i, ln in enumerate(lines):
        vis = ln[:max(0, shown-used)]; used += len(ln)+1
        if not vis: continue
        x = W/2 - ctx.text_extents(ln)[4]/2; yy = y0+i*lh
        ctx.set_source_rgba(0, 0, 0, 0.85*a)
        for dx, dy in ((4, 4), (-2, 2), (2, -2), (0, 5)): ctx.move_to(x+dx, yy+dy); ctx.show_text(vis)
        ctx.set_source_rgba(*col, a); ctx.move_to(x, yy); ctx.show_text(vis)
    ctx.restore()

RED = (1, 0.55, 0.5)
def title(ctx, t, a, txt="THE DOORBELL CLIP"):
    if a <= 0: return
    ctx.save(); ctx.select_font_face(SERIF, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(84)
    tw = ctx.text_extents(txt)[4]; jit = random.Random(int(t*30)).uniform(-3, 3)
    ctx.set_source_rgba(0.8, 0.05, 0.05, a*0.6); ctx.move_to(W/2-tw/2+6+jit, 344); ctx.show_text(txt)
    ctx.set_source_rgba(0.95, 0.92, 0.88, a); ctx.move_to(W/2-tw/2, 340); ctx.show_text(txt); ctx.restore()

def banner(ctx, t, t0, head, body):
    p = ease((t-t0)/0.35)
    if p <= 0: return
    ctx.save(); ctx.translate(0, -160*(1-p))
    ctx.set_source_rgba(0.14, 0.14, 0.17, 0.95); rrect(ctx, 60, 90, W-120, 170, 40); ctx.fill()
    ctx.set_source_rgba(0.95, 0.2, 0.15, 1); rrect(ctx, 95, 125, 100, 100, 24); ctx.fill()
    ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(54); ctx.set_source_rgb(1, 1, 1); ctx.move_to(128, 195); ctx.show_text("!")
    ctx.set_font_size(36); ctx.move_to(225, 162); ctx.show_text(head)
    ctx.select_font_face("DejaVu Sans", 0, 0); ctx.set_font_size(34); ctx.set_source_rgba(0.85, 0.85, 0.9, 1); ctx.move_to(225, 215); ctx.show_text(body)
    ctx.restore()

def S1(ctx, t, f):
    d = D["s1"]; p = 0.22 + 0.5*t/d
    doorcam(ctx, t, f, fig=dict(p=p, walk=t), clock="12/17  03:00:%02d" % (41+int(t)), zoom=1+0.05*t/d)
    title(ctx, t, fade(t, 0.0, d-0.1, 0.3))
    cap(ctx, "s1a", "My doorbell camera caught me leaving the house at 3 AM.", t, y=1420, size=64, hold=2)

def S2(ctx, t, f):
    phone_close(ctx, t, f, [("Motion detected at your Front Door.", -0.6), ("Person detected. 3:00 AM", st("s2a")-0.5)], header="Front Door", ts="Today 3:00 AM", icon="!")
    cap(ctx, "s2a", "I was asleep.", t, hold=0.25)
    cap(ctx, "s2b", "The door was still locked.", t, col=RED, hold=2)

def S3(ctx, t, f):
    d = D["s3"]
    couch_watch(ctx, t, f, feed={}, zoom=1+0.06*t/d)
    cap(ctx, "s3a", "So the next night, I stayed up and watched the live feed.", t, y=1560, hold=2)

def S4(ctx, t, f):
    d = D["s4"]; ob = st("s4b") + 0.3
    porch = 0.4 + 0.9*ease((t-ob)/0.4) if t > ob else 0.4
    fig = None; wt = st("s4c") - 0.2
    if t > wt: fig = dict(p=0.02 + 0.3*ease((t-wt)/(d-wt)), walk=t)
    shake(ctx, f, 3 if t > ob else 0)
    doorcam(ctx, t, f, fig=fig, porch=porch, clock="12/18  03:02:%02d" % (3+int(t)), zoom=1+0.04*t/d)
    cap(ctx, "s4a", "3:02 AM.", t, y=1420, size=86, col=RED, hold=0.3)
    cap(ctx, "s4b", "My front door opened.", t, y=1420, size=64, hold=0.3)
    cap(ctx, "s4c", "And I walked out.", t, y=1420, size=64, hold=2)

def S5(ctx, t, f):
    d = D["s5"]
    shake(ctx, f, 2 if t > st("s5c") else 0)
    couch_watch(ctx, t, f, feed=dict(p=0.4 + 0.2*t/d), zoom=1+0.35*ease(t/d))
    cap(ctx, "s5a", "But I was right here.", t, y=1560, hold=0.15)
    cap(ctx, "s5b", "On the couch.", t, y=1560, hold=0.15)
    cap(ctx, "s5c", "Watching.", t, y=1560, size=74, col=RED, hold=2)

def S6(ctx, t, f):
    d = D["s6"]
    stop = en("s6a"); p = 0.6 + 0.35*ease(t/stop) if t < stop else 0.95
    facing = "toward" if t > st("s6b") + 0.2 else "away"
    sm = ease((t - st("s6c") - 0.3)/0.8)
    x, y, s = fig_at(p)
    zt = st("s6b"); z = 1 + 1.6*ease((t-zt)/(d-zt)) if t > zt else 1
    if sm > 0.5: shake(ctx, f, 3)
    doorcam(ctx, t, f, fig=dict(p=p, facing=facing, smile=sm, eyeglow=sm, walk=t if t < stop else 0),
            clock="12/18  03:04:%02d" % (10+int(t)), zoom=z, zc=(x, y-150*s))
    cap(ctx, "s6a", "On the screen, it stopped at the end of the driveway.", t, y=1420, size=60, hold=0.3)
    cap(ctx, "s6b", "Turned around.", t, y=1420, size=64, hold=0.3)
    cap(ctx, "s6c", "And smiled at the camera.", t, y=1420, size=64, col=RED, hold=2)

def S7(ctx, t, f):
    d = D["s7"]; p = 0.9 - 0.88*ease(t/d)
    shake(ctx, f, 2 + 6*t/d)
    doorcam(ctx, t, f, fig=dict(p=p, facing="toward", smile=1, eyeglow=1, walk=t), clock="12/18  03:05:%02d" % (2+int(t)))
    if random.Random(f).random() > 0.7: ctx.set_source_rgba(0.6, 0, 0, 0.18); ctx.paint()
    cap(ctx, "s7a", "Then it walked back to the door.", t, y=1420, size=64, hold=2)

def S8(ctx, t, f):
    tt = st("s8b") + 0.5
    door_turn(ctx, t, f, tt, shake_amt=7)
    banner(ctx, t, st("s8a") - 0.4, "Front Door", "Unlocked with your key.  now")
    cap(ctx, "s8a", "It had my key.", t, y=1640, hold=0.3)
    cap(ctx, "s8b", "And I just heard the lock turn.", t, y=1640, col=RED, hold=2)

def S9(ctx, t, f):
    bg(ctx, (0, 0, 0)); a = fade(t, 0.2, D["s9"], 0.4)
    ctx.select_font_face(SERIF, 0, 1)
    for txt, y, sz, col in (("PART 2?", 860, 80, (0.85, 0.08, 0.06)), ("Follow so you don't miss it.", 980, 52, (0.9, 0.88, 0.85))):
        ctx.set_font_size(sz); tw = ctx.text_extents(txt)[4]; ctx.set_source_rgba(*col, a); ctx.move_to(W/2-tw/2, y); ctx.show_text(txt)
    cap(ctx, "s9a", "...if I'm still here.", t, y=1420, size=56, italic=True, col=(0.75, 0.72, 0.7), hold=3)

FN = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5, "s6": S6, "s7": S7, "s8": S8, "s9": S9}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4")
    json.dump(D, open("durs.json", "w"))
