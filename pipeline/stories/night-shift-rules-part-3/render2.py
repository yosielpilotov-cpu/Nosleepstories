# Scenes for "Night Shift Rules" Part 3 – FINALE (2026-12-20): climax-first hook (a contradiction: 911 says he is no cop), user's voice, THE END card.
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

def vote_card(ctx, t, f, a_txt, b_txt, pick="A"):
    """Last episode's choice card: the option viewers voted for lights up and the other dims."""
    choice_card(ctx, t, f, -1, -1, 999, a_txt, b_txt, top="YOU VOTED.")
    p = ease((t - 0.35)/0.3); y = 560 + (340 if pick == "A" else 0)
    ctx.set_source_rgba(0, 0, 0, 0.7*p); rrect(ctx, 80, y-10, 920, 280, 40); ctx.fill()
    if p > 0:
        yy = 560 + (0 if pick == "A" else 340)
        ctx.set_source_rgba(*GOLD, p); ctx.set_line_width(10); rrect(ctx, 85, yy-5, 910, 270, 42); ctx.stroke()
        hook_text(ctx, t, [(f"{pick} WINS.", GOLD)], y=1330, size=70, t0=0.35)

def flicker(t, f, t0, t1):
    if t0 < t < t1: return 1.0 if random.Random(f).random() > 0.35 else 0.1
    return 1.0

def bath_view(ctx, t, f, z=1.3, **kw):
    """gas_store zoomed on the restroom door and shifted so the door sits mid-frame."""
    ctx.save(); ctx.translate(-300, 250); gas_store(ctx, t, f, zoom=z, zc=(935, 640), **kw); ctx.restore()

def S1(ctx, t, f):  # HOOK = the climax: the "officer" walks out of the bathroom, smiling; 911 says no officer was sent
    if t < 0.3: shake(ctx, f, 8)
    bath_view(ctx, t, f, z=1.3 + 0.03*t, lit=0.55, bath_open=1.0, fig=dict(where="bathroom", face=0, cap=True, rim=(1, 0.35, 0.25)))  # no face yet: pure back-lit shape
    ctx.set_source_rgba(0, 0, 0, 0.6); ctx.rectangle(0, 290, W, 100); ctx.fill()
    hook_text(ctx, t, [("911 SAYS HE ISN'T A COP.", None)], y=360, size=62, t0=-1)
    if t > st("s1b") - 0.1:
        hook_text(ctx, t, [("AND HE JUST WALKED OUT", RED), ("OF THE BATHROOM.", RED)], y=1330, size=56, t0=st("s1b")-0.1)
    small(ctx, "NIGHT SHIFT RULES \u00b7 FINALE", 1600, size=40, col=(0.9, 0.86, 0.8))

def S2(ctx, t, f):
    vote_card(ctx, t, f, "Let your manager in.", "Keep every door locked. Call 911.", pick="B")
    cap(ctx, "s2a", "You voted B.", t, y=1560, size=58, hold=0.6)

def S3(ctx, t, f):
    time_card(ctx, t, f, "TWO MINUTES EARLIER\u2026")

def S4(ctx, t, f):
    d = D["s4"]; pound = int(t*2.6) % 2 == 0
    if pound: shake(ctx, f, 3)
    gas_store(ctx, t, f, lit=0.7, bath_glow=0.4, outside=dict(x=645 + (8 if pound else 0)), zoom=1.05 + 0.1*t/d, zc=(600, 700))
    cap(ctx, "s4a", "You keep every door locked.", t, y=1560, size=62, hold=0.0)
    cap(ctx, "s4b", "You call 911.", t, y=1560, size=64, hold=0.3)

def S5(ctx, t, f):
    d = D["s5"]
    gas_store(ctx, t, f, lit=0.7, bath_glow=0.4, outside=dict(x=645, eyeglow=0.2 + 0.8*ease(t/d)), zoom=1.4 + 0.4*ease(t/d), zc=(645, 560))
    cap(ctx, "s5a", "Outside, your manager stops pounding.", t, y=1560, size=60, hold=0.3)

def S6(ctx, t, f):
    wall_phone(ctx, t, f, ring=False)
    cap(ctx, "s6a", "The dispatcher goes quiet.", t, y=1500, size=62, hold=0.0)
    cap(ctx, "s6b", "\u201cNo officer was sent. And no call came from that bathroom.\u201d", t, y=1500, size=58, italic=True, col=RED, hold=0.3)

def S7(ctx, t, f):
    op = ease((t - st("s7a") - 1.2)/0.8)
    if t < st("s7b") + 0.6:
        bath_view(ctx, t, f, z=1.2, lit=0.6, bath_open=op, bath_glow=0.6*(1-op), fig=dict(where="bathroom", face=0, cap=True, rim=(1, 0.35, 0.25)))
    else:  # he walks toward the counter; the light starts to catch his face
        q = ease((t - st("s7b") - 0.6)/(D["s7"] - st("s7b") - 0.4))
        gas_store(ctx, t, f, lit=0.65, bath_open=1.0, fig=dict(where="walk", p=0.6*q, face=0.06*q, cap=True, face_style="human", walk=t, rim=(1, 0.35, 0.25)), zoom=1.05, zc=(540, 1000))
    cap(ctx, "s7a", "Behind you, the bathroom door opens.", t, y=1560, size=60, hold=0.0)
    cap(ctx, "s7b", "He walks out. \u201cAll clear,\u201d he says.", t, y=1560, size=60, hold=0.3)

def S8(ctx, t, f):
    fl = st("s8a") + 0.9
    if t < fl:
        rules_note(ctx, t, f, [("1. Never restock after 3 AM.", -5), ("2. If the lights flicker, count the customers.", -5), ("3. NEVER give anyone the bathroom key.", -5)])
    elif t < fl + 0.3:
        ctx.save(); ctx.translate(W/2, 0); ctx.scale(1 - (t - fl)/0.3, 1); ctx.translate(-W/2, 0)
        rules_note(ctx, t, f, [("1. Never restock after 3 AM.", -5), ("2. If the lights flicker, count the customers.", -5), ("3. NEVER give anyone the bathroom key.", -5)])
        ctx.restore()
    else:
        rules_back(ctx, t, f, st("s8c") - 0.1, flip=ease((t - fl - 0.3)/0.3))
    cap(ctx, "s8a", "You flip the rules note over.", t, y=1640, size=58, hold=0.0)
    cap(ctx, "s8c", "If it comes out, don't look at its face.", t, y=1640, size=58, italic=True, col=RED, hold=0.3)

def S9(ctx, t, f):
    d = D["s9"]; hit = st("s9a") + 1.0
    if t > hit: shake(ctx, f, 6)
    q = 0.6 + 0.4*ease(t/hit); fc = 0.08 + 0.22*ease(t/hit) + 0.7*ease((t - hit + 0.15)/0.25)   # last steps, then the face fully in the light
    gas_store(ctx, t, f, lit=flicker(t, f, hit, hit + 0.8)*0.65, bath_open=1.0, fig=dict(where="walk", p=q, face=fc, smile=0.3, cap=True, face_style="human", walk=t if t < hit else 0), zoom=1.1 + 0.35*ease(t/d), zc=(540, 800))
    if t > hit and random.Random(f).random() > 0.6: ctx.set_source_rgba(0.6, 0, 0, 0.25); ctx.paint()
    cap(ctx, "s9a", "Too late. It's already wearing yours.", t, y=1600, size=60, col=RED, hold=0.3)

def S10(ctx, t, f):
    k = st("s10c")
    if t < k - 0.1:
        gas_store(ctx, t, f, lit=1.0, fig=dict(where="counter", face=1.0, smile=1.0, face_style="human"), zoom=1.05, zc=(540, 1100))  # you, at the counter: the same face
    else:
        knock = (t - k) > 1.4 and int((t - k)*3) % 2 == 0
        if knock: shake(ctx, f, 7)
        bath_view(ctx, t, f, z=1.2 + 0.25*ease((t - k)/2.5), lit=0.9, bath_glow=0.5 + 0.5*abs(math.sin(t*3)))
    cap(ctx, "s10a", "At 6 AM, the day shift finds you at the counter.", t, y=1560, size=58, hold=0.0)
    cap(ctx, "s10b", "Smiling.", t, y=1560, size=70, col=RED, hold=0.0)
    cap(ctx, "s10c", "And from inside the bathroom\u2026 someone is knocking.", t, y=1560, size=58, hold=0.6)

def S11(ctx, t, f):
    end_card(ctx, t, 0.15)

FN = {f"s{i}": globals()[f"S{i}"] for i in range(1, 12)}
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for a in sys.argv[2:]:
            n, tt = a.split(":"); frame(FN[n], float(tt), 3).write_to_png(f"v2_{n}_{tt}.png")
    else:
        for n in sys.argv[2:]: render_scene(n, FN[n], D[n], f"v2_{n}.mp4", fade_in=(n != "s1"))  # frame one must be sharp (cold open)
    json.dump(D, open("durs.json", "w"))
