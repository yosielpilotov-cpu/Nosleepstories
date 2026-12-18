import json, sys, random, math
import render as R
from render import *
TL = json.load(open("timeline.json"))
L = TL["lines"]; D = TL["scenes"]; D["s1"] = max(D["s1"], 6.0)
def st(k): return L[k][0]
def en(k): return L[k][0] + L[k][1]

def cap(ctx, k, text, t, y=1560, size=60, hold=None, **kw):
    t0 = st(k) - 0.1; t1 = en(k) + (hold if hold is not None else 0.5)
    # typing paced to speech
    a = fade(t, t0, t1, 0.25)
    if a <= 0: return
    n = len(text); frac = clamp((t - t0) / max(0.3, L[k][1]*0.85))
    if kw.pop("typing", True) is False: frac = 1
    caption(ctx, text[:max(1, int(frac*n))] if frac < 1 else text, t, t0, t1, y=y, size=size, typing=False, **kw) if False else None
    # reuse caption but with full-text layout and partial reveal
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

def msgs(*keys_texts):  # bubble appears when narration starts; dots 0.9s before
    return [(txt, st(k) - 0.9) for k, txt in keys_texts]

def S1(ctx, t, f):
    d = D["s1"]
    ctx.save(); z = 1 + 0.06*t/d; ctx.translate(W/2, 950); ctx.scale(z, z); ctx.translate(-W/2, -950)
    pulse = 0.6 + 0.4*abs(math.sin(t*3)) if t > st("s1a") else 0.0
    bedroom(ctx, t, f, phone_on=pulse); ctx.restore()
    title_card(ctx, t, fade(t, 0.2, d-0.2, 0.6))
    cap(ctx, "s1a", "Every night at 3:17 AM, my phone lights up.", t, y=1330, size=66, hold=3)

def S2(ctx, t, f):
    phone_close(ctx, t, f, msgs(("s2b", "You left the hallway light on.")))
    cap(ctx, "s2a", "One message. Unknown number.", t, hold=0.3)
    cap(ctx, "s2c", "I live alone.", t, size=70, col=(0.95, 0.75, 0.7), hold=2)

def S3(ctx, t, f):
    lit = 0.0
    if st("s3b") < t < en("s3b") + 0.3: lit = 0.8 if random.Random(f).random() > 0.25 else 0.1
    shake(ctx, f, 2); hallway(ctx, t, f, zoom=1 + 0.08*t/D["s3"], lit=lit)
    cap(ctx, "s3a", "I checked. The hallway light was off.", t, y=1580, hold=0.3)
    cap(ctx, "s3b", "I turned it on. Nothing there.", t, y=1580, hold=0.3)
    cap(ctx, "s3c", "I turned it off and went back to bed.", t, y=1580, hold=2)

def S4(ctx, t, f):
    phone_close(ctx, t, f, msgs(("s4b", "You checked. Good."), ("s4c", "Now go to sleep.")))
    cap(ctx, "s4a", "The next night...", t, italic=True, hold=0.4)

def S5(ctx, t, f):
    a, b = st("s5b"), en("s5b")
    door_locks(ctx, t, f, [a-0.3, (a+b)/2, b+0.3])
    cap(ctx, "s5a", "So I unplugged everything.", t, y=1640, hold=0.3)
    cap(ctx, "s5b", "I locked every door.", t, y=1640, hold=2)

def S6(ctx, t, f):
    lt = st("s6b") - 0.3
    on = 0.0 if t < lt else (1.0 if random.Random(f).random() > 0.15 else 0.3)
    ctx.save(); z = 1 + 0.12*ease(t/D["s6"]); ctx.translate(760, 948); ctx.scale(z, z); ctx.translate(-760, -948)
    shake(ctx, f, 6 if t > lt else 0); bedroom(ctx, t, f, phone_on=on); ctx.restore()
    cap(ctx, "s6a", "3:17 AM. The phone was dead.", t, y=1330, size=66, hold=0.3)
    cap(ctx, "s6b", "It lit up anyway.", t, y=1330, size=66, col=(1, 0.6, 0.55), hold=2)

def S7(ctx, t, f):
    g = 1 if t > en("s7a") + 0.3 else 0
    if g: shake(ctx, f, 10)
    phone_close(ctx, t, f, msgs(("s7a", "Why did you lock me in?")), glitch=g)
    if g and random.Random(f).random() > 0.6: ctx.set_source_rgba(0.7, 0, 0, 0.25); ctx.paint()

def S8(ctx, t, f):
    d = D["s8"]
    hallway(ctx, t, f, zoom=1.0 + 0.5*ease(t/d), lit=0.0)
    eyes(ctx, t, W/2, 800, ease((t-0.4)/1.2), s=1.0 + 0.4*ease(t/d))
    cap(ctx, "s8a", "I hadn't locked it out.", t, y=1580, hold=0.3)
    cap(ctx, "s8b", "I had locked it in. With me.", t, y=1580, col=(1, 0.55, 0.5), hold=2)

def S9(ctx, t, f):
    bg(ctx, (0, 0, 0)); a = fade(t, 0.2, D["s9"], 0.4)
    ctx.select_font_face(SERIF, 0, 1)
    for txt, y, sz, col in (("PART 2?", 860, 76, (0.85, 0.08, 0.06)), ("Follow so you don't miss it.", 980, 52, (0.9, 0.88, 0.85))):
        ctx.set_font_size(sz); tw = ctx.text_extents(txt)[4]; ctx.set_source_rgba(*col, a); ctx.move_to(W/2-tw/2, y); ctx.show_text(txt)

FN = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5, "s6": S6, "s7": S7, "s8": S8, "s9": S9}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4")
    json.dump(D, open("durs.json", "w"))
