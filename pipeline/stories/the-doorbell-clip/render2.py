# Scenes for "The Doorbell Clip" v2 (2026-12-19): climax-first hook, user's voice, A/B choice. Per-story copies live in pipeline/stories/<slug>/.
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

LIFT = 0.42
FACE = "double"
def glitch(ctx, f, a):
    """Signal tear on the feed at each jump closer (a 0..1)."""
    if a <= 0: return
    q = random.Random(f*7)
    for _ in range(int(3 + 9*a)):
        y = q.uniform(150, 1700); ctx.set_source_rgba(0.75, 0.9, 0.82, q.uniform(0.08, 0.35)*a); ctx.rectangle(0, y, W, q.uniform(6, 60)); ctx.fill()

BEATS = (0.0, 0.75, 1.5)   # it is closer after every tear; the fourth change is the smile on "it says you're the fake"
def S1(ctx, t, f):  # HOOK = the climax: it is at your door, closer at every signal tear, wearing your face
    d = D["s1"]; k = sum(t >= b for b in BEATS) - 1; since = t - BEATS[k]
    x, y, s = fig_at(0.02); sm = ease((t - st("s1b") - 0.05)/0.35)
    ctx.save(); shake(ctx, f, 16*max(0, 1 - since/0.22) + 5*sm)
    z = (1.75, 2.45, 3.3)[k] + 0.12*since + 0.5*sm
    doorcam(ctx, t, f, fig=dict(p=0.02, facing="toward", face=1, face_style=FACE, smile=sm),
            clock="12/23  04:11:%02d" % (3+int(t)), zoom=z, zc=(x, y-0.93*420*s + 60))
    ctx.restore(); lift(ctx, LIFT); glitch(ctx, f, clamp(1 - since/0.2))
    # voice, picture and text each say something different: the text is what IT says
    hook_text(ctx, t, [("IT HAS YOUR FACE.", None)], y=345, size=76, t0=-1)
    hook_text(ctx, t, [("\u201cTHE ONE INSIDE", (1, 0.4, 0.35)), ("ISN'T ME.\u201d", (1, 0.4, 0.35))], y=1430, size=78, t0=BEATS[2])

def S2(ctx, t, f):  # rewind over the same shot: it walks backwards, away from your door
    d = D["s2"]; p = clamp(t/d); q = ease(p); pos = 0.02 + 0.80*q
    x, y, s = fig_at(pos); mins = int(71 - 69*p); sec = 59 - int(p*400) % 60
    ctx.save(); ctx.translate(random.Random(f).uniform(-14, 14), 0)
    doorcam(ctx, t, f, fig=dict(p=pos, facing="toward", face=1 - q, face_style=FACE, eyeglow=q, smile=1, walk=-t*2.2),
            clock="12/23  %02d:%02d:%02d" % (3 + mins//60, mins % 60, sec), zoom=3.8 - 2.8*ease(p*1.6), zc=(x, y-0.93*420*s + 60*(1-q)))
    ctx.restore(); lift(ctx, LIFT); glitch(ctx, f, 0.55)
    ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(44); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.move_to(70, 290); ctx.show_text("\u25c0\u25c0 REW")
    hook_text(ctx, t, [("ONE HOUR EARLIER\u2026", None)], y=1430, size=80, t0=-1)

def S3(ctx, t, f):
    d = D["s3"]
    doorcam(ctx, t, f, fig=dict(p=0.05 + 0.35*t/d, walk=t), clock="12/23  03:02:%02d" % (5+int(t)), zoom=1+0.04*t/d); lift(ctx, LIFT)
    cap(ctx, "s3a", "Your doorbell camera caught you leaving the house at 3 AM.", t, y=1420, size=60, hold=1)

def S4(ctx, t, f):
    d = D["s4"]
    couch_watch(ctx, t, f, feed=dict(p=0.5), zoom=1+0.25*ease(t/d)); lift(ctx, LIFT)
    cap(ctx, "s4a", "But you were on the couch.", t, y=1560, hold=0.15)
    cap(ctx, "s4b", "Watching.", t, y=1560, size=74, col=RED, hold=1)

def S5(ctx, t, f):
    d = D["s5"]; stop = en("s5a")
    p = 0.5 + 0.45*ease(t/stop) if t < stop else 0.95
    facing = "toward" if t > st("s5b") + 0.2 else "away"
    sm = ease((t - st("s5c") - 0.2)/0.8)
    x, y, s = fig_at(p)
    zt = st("s5b"); z = 1 + 1.6*ease((t-zt)/(d-zt)) if t > zt else 1
    if sm > 0.5: shake(ctx, f, 3)
    doorcam(ctx, t, f, fig=dict(p=p, facing=facing, smile=sm, eyeglow=sm, walk=t if t < stop else 0),
            clock="12/23  03:04:%02d" % (10+int(t)), zoom=z, zc=(x, y-150*s)); lift(ctx, LIFT)
    cap(ctx, "s5a", "On the screen, you walk to the end of the driveway.", t, y=1420, size=60, hold=0.2)
    cap(ctx, "s5b", "Turn around.", t, y=1420, size=64, hold=0.2)
    cap(ctx, "s5c", "And smile at the camera.", t, y=1420, size=64, col=RED, hold=1)

def S6(ctx, t, f):
    d = D["s6"]; arrive = en("s6a") + 0.3
    p = 0.95 - 0.93*ease(t/arrive) if t < arrive else 0.02
    ring = st("s6b") + 0.6
    if ring < t < ring + 0.5: shake(ctx, f, 6)
    x, y, s = fig_at(p)
    doorcam(ctx, t, f, fig=dict(p=p, facing="toward", face=ease((0.55-p)/0.4), face_style=FACE, smile=1 if t < arrive else 0.55, eyeglow=1, walk=t if t < arrive else 0),
            clock="12/23  04:10:%02d" % (40+int(t)), zoom=1 + (0.55*ease((t-arrive)/1.5) if t > arrive else 0), zc=(x, y-0.9*420*s)); lift(ctx, LIFT)
    if t > ring:  # doorbell press indicator
        a = clamp((t-ring)/0.2) * (0.6 + 0.4*abs(math.sin((t-ring)*5)))
        ctx.set_source_rgba(0.3, 0.7, 1, a); ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(36)
        txt = "\u25cf DOORBELL PRESSED"; tw = ctx.text_extents(txt)[4]; ctx.move_to(W/2 - tw/2, 290); ctx.show_text(txt)
    cap(ctx, "s6a", "Then it comes back.", t, y=1420, size=64, hold=0.2)
    cap(ctx, "s6b", "And rings the doorbell.", t, y=1420, size=64, hold=0.2)
    cap(ctx, "s6c", "\u201cLet me in. The one inside isn't me.\u201d", t, y=1420, size=64, italic=True, col=RED, hold=1)

def S7(ctx, t, f):
    d = D["s7"]
    shake(ctx, f, 2 + 3*t/d)
    couch_watch(ctx, t, f, feed=dict(p=0.0, facing="toward", eyeglow=1, smile=0.4), zoom=1.3 + 0.3*ease(t/d)); lift(ctx, LIFT)
    cap(ctx, "s7a", "It knows your first dog's name.", t, y=1580, hold=0.2)
    cap(ctx, "s7b", "And you can't remember how you got home tonight.", t, y=1580, col=RED, hold=1)

def S8(ctx, t, f):
    choice_card(ctx, t, f, st("s8b")-0.1, st("s8c")-0.1, st("s8d")-0.1, "Unlock the door", "Keep it locked. Call 911.")
    cap(ctx, "s8a", "What do you do?", t, y=1640, size=56, italic=True, col=(0.75, 0.72, 0.7), hold=0.3)

FN = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5, "s6": S6, "s7": S7, "s8": S8}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4", fade_in=(n == "s8"), fade_out=(n == "s8"))  # frame one must be sharp (cold open)
    json.dump(D, open("durs.json", "w"))
