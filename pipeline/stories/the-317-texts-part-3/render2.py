# Scenes for "The 3:17 Texts" Part 3 – FINALE (2026-12-20): climax-first hook (chase + message), user's voice, THE END card.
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

GOLD = (1, 0.82, 0.35)
def small(ctx, txt, y, size=38, col=(0.85, 0.83, 0.8), a=1.0):
    ctx.save(); ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(size); tw = ctx.text_extents(txt)[4]
    ctx.set_source_rgba(0, 0, 0, 0.8*a); ctx.move_to(W/2-tw/2+3, y+3); ctx.show_text(txt)
    ctx.set_source_rgba(*col, a); ctx.move_to(W/2-tw/2, y); ctx.show_text(txt); ctx.restore()

def vote_card(ctx, t, f, a_txt, b_txt, pick="A"):
    """Last episode's choice card: the option viewers voted for lights up and the other dims."""
    choice_card(ctx, t, f, -1, -1, 999, a_txt, b_txt, top="YOU VOTED.")
    p = ease((t - 0.35)/0.3); y = 560 + (340 if pick == "A" else 0)
    ctx.set_source_rgba(0, 0, 0, 0.7*p); rrect(ctx, 80, y-10, 920, 280, 40); ctx.fill()
    if p > 0:
        yy = 560 + (0 if pick == "A" else 340)
        ctx.set_source_rgba(*GOLD, p); ctx.set_line_width(10); rrect(ctx, 85, yy-5, 910, 270, 42); ctx.stroke()
        hook_text(ctx, t, [(f"{pick} WINS.", GOLD)], y=1330, size=70, t0=0.35)

def notebook(ctx, t, f, t0):
    """Police evidence: the man's notebook, one line per night, all at 3:17."""
    bg(ctx, (0.03, 0.03, 0.035)); glow(ctx, W/2, 700, 800, (0.9, 0.85, 0.7), 0.12)
    ctx.save(); ctx.translate(W/2, 760); ctx.rotate(0.03)
    ctx.set_source_rgb(0.82, 0.8, 0.72); ctx.rectangle(-400, -520, 800, 1000); ctx.fill()
    ctx.set_source_rgba(0.55, 0.6, 0.75, 0.35); ctx.set_line_width(2)
    for yy in range(-420, 470, 70): ctx.move_to(-360, yy); ctx.line_to(360, yy); ctx.stroke()
    ctx.set_source_rgb(0.6, 0.1, 0.1); ctx.rectangle(-330, -520, 4, 1000); ctx.fill()
    ctx.set_source_rgb(0.85, 0.85, 0.8); ctx.rectangle(-230, -600, 460, 70); ctx.fill()
    ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(36); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.move_to(-200, -553); ctx.show_text("EVIDENCE  #0317")
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    rows = ["Dec 2   3:17  locked.", "Dec 5   3:17  locked.", "Dec 9   3:17  she woke up.", "Dec 12  3:17  light on.",
            "Dec 16  3:17  locked again.", "Dec 19  3:17  tonight."]
    for i, r_ in enumerate(rows):
        tt = t0 + i*0.45
        if t < tt: break
        ctx.set_source_rgb(0.15, 0.13, 0.2) if i < 5 else ctx.set_source_rgb(0.6, 0.04, 0.04)
        ctx.move_to(-300, -360 + i*140); ctx.show_text(r_[:int(len(r_)*clamp((t-tt)/0.4))])
    ctx.restore()

PRE = (0.2, 0.0)  # unused helper slot
def S1(ctx, t, f):  # HOOK = the climax: hiding in the snow, a man came out the back door, the phone says "That one isn't me."
    if t < 0.3: shake(ctx, f, 8)
    backyard(ctx, t, f, door_open=1.0, man=dict(p=0.18 + 0.03*t, beam=1.0, walk=t), zoom=1.06, zc=(560, 900))
    hook_text(ctx, t, [("SOMEONE FOLLOWED YOU OUT THE BACK DOOR.", None)], y=400, size=68, t0=-1)
    banner(ctx, t, st("s1c") - 0.35, "Unknown  \u00b7  3:19 AM", "That one isn't me.")
    small(ctx, "THE 3:17 TEXTS \u00b7 FINALE", 1600, size=40, col=(0.9, 0.86, 0.8))

def S2(ctx, t, f):
    vote_card(ctx, t, f, "Trust the messages. Run out the back.", "Lock yourself in the bedroom. Call 911.", pick="A")
    cap(ctx, "s2a", "You voted A.", t, y=1560, size=58, hold=0.6)

def S3(ctx, t, f):
    time_card(ctx, t, f, "TWO MINUTES EARLIER\u2026")

def S4(ctx, t, f):
    if t < st("s4b") - 0.1:
        door_turn(ctx, t, f, st("s4a") + 0.3, shake_amt=5)
    else:
        backyard(ctx, t, f, door_open=1.0, prints=clamp((t - st("s4b"))/1.0), zoom=1.15 - 0.1*clamp((t - st("s4b"))/1.2), zc=(650, 900))
    cap(ctx, "s4a", "The front lock clicks.", t, y=1560, size=62, col=RED, hold=0.0)
    cap(ctx, "s4b", "You run out the back.", t, y=1560, size=62, hold=0.3)

def S5(ctx, t, f):
    d = D["s5"]
    backyard(ctx, t, f, door_open=0.0, zoom=1.0 + 0.05*t/d, zc=(650, 900))
    cap(ctx, "s5a", "You hide behind the shed. In the snow.", t, y=1560, size=60, hold=0.3)

def S6(ctx, t, f):
    op = ease((t - st("s6a") - 0.5)/1.0); mp = t > st("s6b") - 0.1
    backyard(ctx, t, f, door_open=op, man=dict(p=0.0, beam=clamp((t - st("s6b"))/0.4)) if mp else None, zoom=1.08, zc=(650, 850))
    cap(ctx, "s6a", "The back door creaks open.", t, y=1560, size=62, hold=0.0)
    cap(ctx, "s6b", "A man steps out.", t, y=1560, size=62, col=RED, hold=0.3)

def S7(ctx, t, f):
    phone_close(ctx, t, f, msgs(("s7a", "That one isn't me."), ("s7b", "Stay down.")), ts="Today 3:19 AM")

def S8(ctx, t, f):
    d = D["s8"]; p = 0.08 + 0.3*ease(t/d)
    backyard(ctx, t, f, door_open=1.0, man=dict(p=p, beam=1.0, walk=t*0.8), zoom=1.0 + 0.1*t/d, zc=(500, 1300))
    cap(ctx, "s8a", "His flashlight finds your footprints.", t, y=1560, size=60, hold=0.3)

def S9(ctx, t, f):
    eo = st("s9a") + 3.0; pull = st("s9b"); slam = st("s9b") + 1.55
    if t < pull: man = dict(p=0.38, beam=1.0)
    elif t < pull + 0.35: man = dict(p=0.38*(1 - ease((t - pull)/0.35)), beam=0.6)
    else: man = None
    if pull < t < pull + 0.35 or slam < t < slam + 0.4: shake(ctx, f, 12)
    backyard(ctx, t, f, door_open=1.0, slam=ease((t - slam)/0.12), man=man,
             eyes_a=ease((t - eo)/0.6) if t < slam else 0, zoom=1.0 + 0.25*ease((t - st("s9a"))/3.5), zc=(650, 760))
    cap(ctx, "s9a", "Then, behind him, in the doorway\u2026 two eyes open.", t, y=1560, size=58, hold=0.0)
    cap(ctx, "s9b", "He's pulled inside. The door slams.", t, y=1560, size=60, hold=0.3)

def S10(ctx, t, f):
    phone_close(ctx, t, f, [("That one isn't me.", -5), ("Stay down.", -5)] + msgs(("s10a", "Safe now. Come back in.")), ts="Today 3:21 AM")

def S11(ctx, t, f):
    notebook(ctx, t, f, st("s11b"))
    cap(ctx, "s11a", "Police find his notebook.", t, y=1600, size=60, hold=0.0)
    cap(ctx, "s11b", "He tried your door every night. At 3:17.", t, y=1600, size=60, col=RED, hold=0.3)

def S12(ctx, t, f):
    """The twist said out loud: dark hallway + its eyes, then the light comes on, then the eyes again on "For it."."""
    d = D["s12"]; on = st("s12c") + 0.15
    lit = 0.9*ease((t - on)/0.12) * (0.55 if 0.10 < t - on < 0.17 else 1.0)
    hallway(ctx, t, f, zoom=1.0 + 0.15*t/d, lit=lit)
    a = 0.95*ease((t - 0.1)/0.5)*(1 - ease((t - on)/0.5)) + 0.8*ease((t - st("s12d") + 0.2)/0.5)
    eyes(ctx, 0.5 + (t if t < on else 0), W/2, 800, a, s=0.9)
    cap(ctx, "s12a", "It was never hunting you.", t, y=1560, size=62, hold=0.05)
    cap(ctx, "s12b", "It was guarding you.", t, y=1560, size=68, col=GOLD, hold=0.25)
    cap(ctx, "s12c", "Now, at 3:17, you leave the hallway light on.", t, y=1560, size=58, hold=0.0)
    cap(ctx, "s12d", "For it.", t, y=1560, size=72, col=GOLD, hold=0.5)

def S13(ctx, t, f):
    end_card(ctx, t, 0.15)

FN = {f"s{i}": globals()[f"S{i}"] for i in range(1, 14)}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4", fade_in=(n != "s1"))  # frame one must be sharp (cold open)
    json.dump(D, open("durs.json", "w"))
