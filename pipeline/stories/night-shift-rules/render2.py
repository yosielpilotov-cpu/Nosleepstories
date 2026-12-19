# Scenes for "Night Shift Rules" (2026-12-18, interactive A/B Part 1). Earlier stories' scene files live in git history.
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
def title(ctx, t, a, txt="NIGHT SHIFT RULES"):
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

def flicker(t, f, t0, t1):
    if t0 < t < t1: return 1.0 if random.Random(f).random() > 0.35 else 0.1
    return 1.0

def S1(ctx, t, f):
    d = D["s1"]
    gas_store(ctx, t, f, lit=1.0, zoom=1+0.08*t/d, zc=(540, 800))
    title(ctx, t, fade(t, 0.0, d-0.1, 0.3), "NIGHT SHIFT RULES")
    cap(ctx, "s1a", "Your first night shift at the gas station comes with a note taped to the register.", t, y=1460, size=58, hold=2)

def S2(ctx, t, f):
    rules_note(ctx, t, f, [("1. Never restock after 3 AM.", st("s2a")+0.5),
                           ("2. If the lights flicker, count the customers.", st("s2b")+0.4),
                           ("3. NEVER give anyone the bathroom key.", st("s2c")+0.5)])

def S3(ctx, t, f):
    d = D["s3"]; lit = flicker(t, f, st("s3a")+0.9, en("s3a")+0.4)
    seen = t > st("s3b") + 1.2
    gas_store(ctx, t, f, lit=lit if t < en("s3a")+0.4 else 0.75, fig=dict(where="aisle") if seen and lit > 0.5 else None,
              zoom=1+0.25*ease((t-st("s3b"))/(d-st("s3b"))) if t > st("s3b") else 1, zc=(640, 850))
    cap(ctx, "s3a", "3:12 AM. The lights flicker.", t, y=1460, size=64, hold=0.2)
    cap(ctx, "s3b", "You count. One customer. Aisle four.", t, y=1460, size=62, hold=0.2)
    cap(ctx, "s3c", "But you never heard the door chime.", t, y=1460, size=62, col=RED, hold=2)

def S4(ctx, t, f):
    d = D["s4"]
    gas_store(ctx, t, f, lit=0.75, fig=dict(where="counter", eyeglow=0.3), zoom=1+0.06*t/d, zc=(540, 1100))
    cap(ctx, "s4a", "He walks up to the counter.", t, y=1520, size=62, hold=0.2)
    cap(ctx, "s4b", "And asks for the bathroom key.", t, y=1520, size=62, col=RED, hold=2)

def S5(ctx, t, f):
    if t < st("s5b") - 0.2:
        gas_store(ctx, t, f, lit=0.75, fig=dict(where="counter", eyeglow=0.3), zoom=1.06, zc=(540, 1100))
    else:
        badge_close(ctx, t, f, t0=st("s5b") - 0.1)
    cap(ctx, "s5a", "You tell him no. Rule three.", t, y=1520, size=62, hold=0.2)
    cap(ctx, "s5b", "He sets a police badge on the counter.", t, y=1520, size=62, hold=0.2)
    cap(ctx, "s5c", "\u201cSomeone called 911 from that bathroom. Ten minutes ago.\u201d", t, y=1520, size=60, italic=True, col=RED, hold=2)

def S6(ctx, t, f):
    wall_phone(ctx, t, f, ring=t < en("s6a") + 0.3)
    cap(ctx, "s6a", "Then the store phone rings.", t, y=1460, size=62, hold=0.2)
    cap(ctx, "s6b", "It's your manager.", t, y=1460, size=62, hold=0.2)
    cap(ctx, "s6c", "\u201cDon't open that bathroom. No matter who asks.\u201d", t, y=1460, size=60, italic=True, col=RED, hold=2)

def S7(ctx, t, f):
    d = D["s7"]; kt = en("s7a") - 0.5
    if kt < t < kt + 1.2: shake(ctx, f, 8)
    gas_store(ctx, t, f, lit=0.6, bath_glow=0.5 + 0.5*abs(math.sin(t*3)), zoom=1.2 + 0.4*ease(t/d), zc=(935, 640))
    cap(ctx, "s7a", "And from inside the bathroom\u2026 someone knocks.", t, y=1460, size=62, col=RED, hold=2)

def S8(ctx, t, f):
    choice_card(ctx, t, f, st("s8b")-0.1, st("s8c")-0.1, st("s8d")-0.1, "Give the officer the key", "Follow rule three. Keep it locked.")
    cap(ctx, "s8a", "What do you do?", t, y=1640, size=56, italic=True, col=(0.75, 0.72, 0.7), hold=0.3)

FN = {"s1": S1, "s2": S2, "s3": S3, "s4": S4, "s5": S5, "s6": S6, "s7": S7, "s8": S8}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4")
    json.dump(D, open("durs.json", "w"))
