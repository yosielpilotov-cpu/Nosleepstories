# Scenes for "The 3:17 Texts" Part 2 (2026-12-19): climax-first hook, user's voice, A/B choice. Per-story copies live in pipeline/stories/<slug>/.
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
def title(ctx, t, a, txt="THE 3:17 TEXTS"):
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

def msgs(*keys_texts):  # bubble: typing dots 0.9 s, then text ~0.45 s after the narrator starts it
    return [(txt, st(k) - 0.45) for k, txt in keys_texts]

def S1(ctx, t, f):  # HOOK = the climax: the lock is being picked, and the thing inside texts RUN
    if t < 0.35: shake(ctx, f, 10)
    door_turn(ctx, t, f, 0.25, shake_amt=4)
    hook_text(ctx, t, [("SOMEONE IS PICKING YOUR FRONT LOCK.", None)], y=380, size=70, t0=-1)
    banner(ctx, t, st("s1b") + 1.2, "Unknown  \u00b7  3:17 AM", "RUN.")
    if t > st("s1b") - 0.1:
        hook_text(ctx, t, [("THE THING INSIDE YOUR HOUSE", (1, 0.4, 0.35)), ("JUST TEXTED YOU.", (1, 0.4, 0.35))], y=1450, size=62, t0=st("s1b")-0.1)

def S2(ctx, t, f):
    time_card(ctx, t, f, "TEN MINUTES EARLIER\u2026")

def S3(ctx, t, f):
    d = D["s3"]
    hallway(ctx, t, f, zoom=1 + 0.3*ease(t/d), lit=0.0)
    eyes(ctx, t, W/2, 800, ease((t - st("s3b") - 0.9)/0.8), s=1.0 + 0.2*ease(t/d))
    cap(ctx, "s3a", "You locked every door. And locked it in with you.", t, y=1580, size=60, hold=0.2)
    cap(ctx, "s3b", "At the end of the hallway\u2026 two eyes.", t, y=1580, size=62, col=RED, hold=1)

def S4(ctx, t, f):
    phone_close(ctx, t, f, msgs(("s4b", "Don't turn on the light.")))
    cap(ctx, "s4a", "Your phone lights up.", t, y=1600, hold=0.2)

def S5(ctx, t, f):
    gone = st("s5a") + 0.7
    hallway(ctx, t, f, zoom=1.3, lit=0.0)
    if t < gone: eyes(ctx, 0.5, W/2, 800, 1.0, s=1.2)
    elif t < gone + 0.12: eyes(ctx, 1.25, W/2, 800, 1.0, s=1.2)  # mid-blink, then nothing
    cap(ctx, "s5a", "The eyes blink out.", t, y=1580, size=64, hold=1)

def S6(ctx, t, f):
    phone_close(ctx, t, f, msgs(("s4b", "Don't turn on the light."), ("s6b", "I'm not what you should be afraid of."),
                                ("s6c", "I've been keeping you safe. Every night at 3:17.")) if False else
                [("Don't turn on the light.", -5)] + msgs(("s6b", "I'm not what you should be afraid of."), ("s6c", "I've been keeping you safe. Every night at 3:17.")))
    cap(ctx, "s6a", "Another message.", t, y=1640, hold=0.2)

def S7(ctx, t, f):
    tt = st("s7b") + 0.2
    door_turn(ctx, t, f, tt, shake_amt=6)
    cap(ctx, "s7a", "Then, from the front door. A scratch. Metal on metal.", t, y=1640, size=58, hold=0.2)
    cap(ctx, "s7b", "Someone is picking your lock.", t, y=1640, size=62, col=RED, hold=1)

def S8(ctx, t, f):
    g = 1 if t > st("s8a") + 0.6 else 0
    if g: shake(ctx, f, 8)
    phone_close(ctx, t, f, [("I've been keeping you safe. Every night at 3:17.", -5)] + msgs(("s8a", "The back door. RUN. NOW.")), glitch=g)
    if g and random.Random(f).random() > 0.6: ctx.set_source_rgba(0.6, 0, 0, 0.2); ctx.paint()

def S9(ctx, t, f):
    choice_card(ctx, t, f, st("s9b")-0.1, st("s9c")-0.1, st("s9d")-0.1, "Trust the messages. Run out the back.", "Lock yourself in the bedroom. Call 911.", part=3)
    cap(ctx, "s9a", "What do you do?", t, y=1640, size=56, italic=True, col=(0.75, 0.72, 0.7), hold=0.3)

FN = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5, "s6": S6, "s7": S7, "s8": S8, "s9": S9}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4", fade_in=(n != "s1"))  # frame one must be sharp (cold open)
    json.dump(D, open("durs.json", "w"))
