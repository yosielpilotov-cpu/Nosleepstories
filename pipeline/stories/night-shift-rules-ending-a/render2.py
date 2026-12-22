# Scenes for "Night Shift Rules" – ENDING A (bonus, 2026-12-21): the branch one viewer voted for (let your manager in). Climax-first hook, eyes-closed POV, THE END card.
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

def msgs(*keys_texts):  # bubble: typing dots 0.9 s, then text ~0.45 s after the narrator starts it
    return [(txt, st(k) - 0.45) for k, txt in keys_texts]

GOLD = (1, 0.82, 0.35)
def small(ctx, txt, y, size=38, col=(0.85, 0.83, 0.8), a=1.0):
    ctx.save(); ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(size); tw = ctx.text_extents(txt)[4]
    ctx.set_source_rgba(0, 0, 0, 0.8*a); ctx.move_to(W/2-tw/2+3, y+3); ctx.show_text(txt)
    ctx.set_source_rgba(*col, a); ctx.move_to(W/2-tw/2, y); ctx.show_text(txt); ctx.restore()


MGR = dict(where="counter", face=1.0, smile=0.0, face_style="manager")   # your manager: an ordinary older man, grey moustache
COP = dict(where="bathroom", face=0, cap=True, rim=(1, 0.35, 0.25))     # the "officer": a faceless back-lit shape

def eyelids(ctx, o, f=0):
    """Your own eyelids: o = 1 open, 0 shut. Soft curved black lids from top and bottom, light leaking red through them when shut."""
    if o >= 1: return
    gap = 1000*o; yt = H/2 - gap/2 - 60; yb = H/2 + gap/2 + 60
    for top in (True, False):
        y = yt if top else yb; d = 1 if top else -1
        ctx.move_to(-50, -50 if top else H+50); ctx.line_to(-50, y - d*140); ctx.curve_to(300, y + d*40, 780, y + d*40, W+50, y - d*140)
        ctx.line_to(W+50, -50 if top else H+50); ctx.close_path(); ctx.set_source_rgb(0, 0, 0); ctx.fill()
        g = cairo.LinearGradient(0, y - d*200, 0, y + d*20)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.9); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, min(y - d*200, y + d*20), W, 220); ctx.fill()
    if o < 0.05:
        glow(ctx, W/2, H/2, 700, (0.35, 0.02, 0.02), 0.25*(1 - o/0.05))

def vote_card(ctx, t, f):
    choice_card(ctx, t, f, -1, -1, 999, "Let your manager in.", "Keep every door locked. Call 911.", top="1 VOTE FOR A.")
    p = ease((t - 0.35)/0.3)
    ctx.set_source_rgba(0, 0, 0, 0.7*p); rrect(ctx, 80, 890, 920, 280, 40); ctx.fill()
    if p > 0:
        ctx.set_source_rgba(*GOLD, p); ctx.set_line_width(10); rrect(ctx, 85, 555, 910, 270, 42); ctx.stroke()
        hook_text(ctx, t, [("THIS ENDING IS YOURS.", GOLD)], y=1330, size=64, t0=0.35)

def S1(ctx, t, f):  # HOOK = the climax: eyes half shut, your manager in front of you, the bathroom open behind him
    if t < 0.3: shake(ctx, f, 8)
    ctx.save(); ctx.translate(0, 150); gas_store(ctx, t, f, lit=0.5, bath_open=1.0, fig=COP, fig2=MGR, zoom=1.0 + 0.02*t, zc=(560, 900)); ctx.restore()
    eyelids(ctx, 0.74 - 0.04*math.sin(t*2.2))
    ctx.set_source_rgba(0, 0, 0, 0.55); ctx.rectangle(0, 300, W, 110); ctx.fill()
    hook_text(ctx, t, [("HE SAYS: OPEN YOUR EYES.", None)], y=375, size=60, t0=-1)
    if t > st("s1b") - 0.1:
        hook_text(ctx, t, [("THE BATHROOM SAYS: DON'T.", RED)], y=1420, size=60, t0=st("s1b")-0.1)
    small(ctx, "NIGHT SHIFT RULES \u00b7 ENDING A", 1640, size=40, col=(0.9, 0.86, 0.8))

def S2(ctx, t, f):
    vote_card(ctx, t, f)
    cap(ctx, "s2a", "One of you chose A. This ending is yours.", t, y=1560, size=56, hold=0.3)

def S3(ctx, t, f):
    time_card(ctx, t, f, "FIVE MINUTES EARLIER\u2026")

def S4(ctx, t, f):
    d = D["s4"]; inside = t > st("s4b") - 0.15
    if not inside:
        unl = st("s4a") + 0.6
        if t < unl and int(t*2.6) % 2 == 0: shake(ctx, f, 3)
        gas_store(ctx, t, f, lit=0.7, bath_glow=0.5, outside=dict(x=645, eyeglow=0.0), zoom=1.35, zc=(645, 640))
    else:
        if random.Random(f).random() > 0.5: shake(ctx, f, 2)   # he's shaking
        gas_store(ctx, t, f, lit=0.7, bath_glow=0.5, fig=MGR, zoom=1.05, zc=(540, 1000))
        r = random.Random(7)
        for k in range(14):   # rain dripping off him
            x = 400 + r.random()*280; y0 = 700 + r.random()*400; y = y0 + ((t*600 + r.random()*400) % 500)
            ctx.set_source_rgba(0.7, 0.8, 0.9, 0.5); ctx.rectangle(x, y, 3, 18); ctx.fill()
    cap(ctx, "s4a", "You let your manager in.", t, y=1560, size=62, hold=0.0)
    cap(ctx, "s4b", "He's soaked. Shaking.", t, y=1560, size=62, hold=0.3)

def S5(ctx, t, f):
    d = D["s5"]
    gas_store(ctx, t, f, lit=0.7, bath_glow=0.5 + 0.3*abs(math.sin(t*3)), fig=MGR, zoom=1.15 + 0.15*ease(t/d), zc=(540, 900))
    cap(ctx, "s5a", "\u201cDid you give anyone the key?\u201d", t, y=1560, size=60, italic=True, hold=0.0)
    cap(ctx, "s5b", "\u201cOnly the officer.\u201d", t, y=1560, size=62, italic=True, col=RED, hold=0.3)

RULES = [("1. Never restock after 3 AM.", -5), ("2. If the lights flicker, count the customers.", -5), ("3. NEVER give anyone the bathroom key.", -5)]
def S6(ctx, t, f):
    fl = st("s6a") + 0.9
    if t < fl: rules_note(ctx, t, f, RULES)
    elif t < fl + 0.3:
        ctx.save(); ctx.translate(W/2, 0); ctx.scale(1 - (t - fl)/0.3, 1); ctx.translate(-W/2, 0); rules_note(ctx, t, f, RULES); ctx.restore()
    else: rules_back(ctx, t, f, st("s6b") - 0.1, flip=ease((t - fl - 0.3)/0.3))
    cap(ctx, "s6a", "He flips the rules note over.", t, y=1640, size=58, hold=0.0)
    cap(ctx, "s6b", "If it comes out, don't look at its face.", t, y=1640, size=58, italic=True, col=RED, hold=0.3)

def S7(ctx, t, f):
    k = st("s7b")
    if t < k - 0.1:
        op = ease((t - st("s7a") - 0.3)/1.0)
        bath_view(ctx, t, f, z=1.25, lit=0.6, bath_open=op, bath_glow=0.6*(1 - op), fig=COP)
    else:
        ctx.save(); ctx.translate(0, 120); gas_store(ctx, t, f, lit=0.6, bath_open=1.0, fig=COP, fig2=MGR, zoom=1.1, zc=(560, 900)); ctx.restore()
        eyelids(ctx, 1 - ease((t - k - 0.8)/(D["s7"] - k - 0.6)))
    cap(ctx, "s7a", "The bathroom door opens.", t, y=1560, size=62, hold=0.0)
    cap(ctx, "s7b", "\u201cClose your eyes,\u201d he says. \u201cNo matter what.\u201d", t, y=1560, size=58, italic=True, hold=0.3)

def S8(ctx, t, f):   # eyes shut: black, red light through the lids, a shadow passing
    bg(ctx, (0, 0, 0)); eyelids(ctx, 0.0)
    for k in range(3):
        s0 = st("s8a") + 0.4 + k*0.75
        if s0 < t < s0 + 0.5:
            ctx.set_source_rgba(0, 0, 0, 0.6*math.sin(math.pi*(t - s0)/0.5)); ctx.paint()   # something passes in front of the light
    cap(ctx, "s8a", "Footsteps. Slow. Then nothing.", t, y=1560, size=62, hold=0.5)

def S9(ctx, t, f):
    bg(ctx, (0, 0, 0)); eyelids(ctx, 0.0)
    if t > st("s9b") + 1.8:   # the bathroom's "Don't." : the red light flares through your eyelids
        glow(ctx, W/2, H/2, 900, (0.7, 0.02, 0.02), 0.3*random.Random(f).random()); shake(ctx, f, 4)
    cap(ctx, "s9a", "\u201cIt's gone,\u201d says your manager. \u201cOpen your eyes.\u201d", t, y=1500, size=58, italic=True, hold=0.0)
    cap(ctx, "s9b", "From the bathroom, the same voice: \u201cDon't.\u201d", t, y=1500, size=60, italic=True, col=RED, hold=0.4)

def S10(ctx, t, f):
    k = st("s10b") - 0.3
    if t < k:
        bg(ctx, (0, 0, 0)); eyelids(ctx, 0.0)
        ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(90); txt = "5:5" + str(9 if t > k - 0.8 else 8) + " AM"
        tw = ctx.text_extents(txt)[4]; ctx.set_source_rgba(0.7, 0.08, 0.06, 0.25); ctx.move_to(W/2 - tw/2, 800); ctx.show_text(txt)
    else:
        gas_store(ctx, t, f, lit=1.0, zoom=1.02 + 0.04*(t - k), zc=(540, 900))
        eyelids(ctx, ease((t - k)/0.8))
    cap(ctx, "s10a", "You keep them closed until 6 AM.", t, y=1560, size=62, hold=0.0)
    cap(ctx, "s10b", "The store is empty. Both of them are gone.", t, y=1560, size=58, hold=0.3)

def S11(ctx, t, f):
    rules_back(ctx, t, f, -5, flip=1.0, extra=("5. Never let the manager in.", st("s11b") - 0.1))
    cap(ctx, "s11a", "On the rules note, there's a new line.", t, y=1640, size=58, hold=0.0)
    cap(ctx, "s11b", "Never let the manager in.", t, y=1640, size=64, italic=True, col=RED, hold=0.6)

def S12(ctx, t, f):
    end_card(ctx, t, 0.15, sub="Vote next time. Follow.")

def bath_view(ctx, t, f, z=1.3, **kw):
    ctx.save(); ctx.translate(-300, 250); gas_store(ctx, t, f, zoom=z, zc=(935, 640), **kw); ctx.restore()

FN = {f"s{i}": globals()[f"S{i}"] for i in range(1, 13)}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4", fade_in=(n != "s1"))
    json.dump(D, open("durs.json", "w"))
