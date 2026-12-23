import cairocffi as cairo, math, random, subprocess, sys, os
import numpy as np

W, H, FPS = 1080, 1920, 30
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"

# ---------- shared layers ----------
def make_grain(seed):
    rng = np.random.default_rng(seed)
    w, h = W // 2, H // 2
    v = rng.integers(0, 256, (h, w), dtype=np.uint8)
    a = np.full((h, w), 255, np.uint8)
    arr = bytearray(np.dstack([v, v, v, a]).tobytes())
    surf = cairo.ImageSurface.create_for_data(arr, cairo.FORMAT_ARGB32, w, h, w * 4)
    return surf, arr
GRAIN = [make_grain(i) for i in range(6)]

def grain(ctx, f, amt=0.07):
    s, _ = GRAIN[f % len(GRAIN)]
    ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_NEAREST)
    ctx.paint_with_alpha(amt); ctx.restore()

def vignette(ctx, strength=0.9):
    g = cairo.RadialGradient(W/2, H/2, 300, W/2, H/2, 1150)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, strength)
    ctx.set_source(g); ctx.paint()

def bg(ctx, c=(0.02, 0.025, 0.04)):
    ctx.set_source_rgb(*c); ctx.paint()

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def fade(t, t0, t1, d=0.4):
    return clamp((t-t0)/d) * clamp((t1-t)/d)

def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()

def wrap(ctx, text, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if ctx.text_extents(t)[4] > maxw and cur:
            lines.append(cur); cur = w_
        else: cur = t
    if cur: lines.append(cur)
    return lines

def caption(ctx, text, t, t0, t1, y=1330, size=66, italic=False, col=(0.95, 0.93, 0.9), typing=True):
    a = fade(t, t0, t1, 0.35)
    if a <= 0: return
    ctx.save()
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    lines = wrap(ctx, text, 900)
    n = len(text)
    shown = n if not typing else int(clamp((t - t0) / max(0.6, n * 0.045)) * n)
    lh = size * 1.3
    y0 = y - (len(lines)-1) * lh / 2
    used = 0
    for i, ln in enumerate(lines):
        vis = ln[:max(0, shown - used)]; used += len(ln) + 1
        if not vis: continue
        tw = ctx.text_extents(ln)[4]
        x = W/2 - tw/2; yy = y0 + i*lh
        ctx.set_source_rgba(0, 0, 0, 0.85*a)
        for dx, dy in ((4, 4), (-2, 2), (2, -2), (0, 5)):
            ctx.move_to(x+dx, yy+dy); ctx.show_text(vis)
        ctx.set_source_rgba(*col, a); ctx.move_to(x, yy); ctx.show_text(vis)
    ctx.restore()

def shake(ctx, f, amt):
    r = random.Random(f)
    ctx.translate(r.uniform(-amt, amt), r.uniform(-amt, amt))

def lift(ctx, k):
    """Raise exposure without greying the blacks (colour dodge): k 0.4 = about 1.7x brighter. Call it before drawing text."""
    ctx.save(); ctx.identity_matrix(); ctx.set_operator(cairo.OPERATOR_COLOR_DODGE); ctx.set_source_rgb(k, k, k); ctx.paint(); ctx.restore()

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

# ---------- pieces ----------
def bedroom(ctx, t, f, phone_on=1.0, clock=True):
    bg(ctx, (0.015, 0.02, 0.035))
    # window with moonlight + blinds
    ctx.set_source_rgba(0.25, 0.32, 0.45, 0.55); ctx.rectangle(640, 260, 300, 420); ctx.fill()
    ctx.set_source_rgba(0.02, 0.025, 0.04, 1)
    for i in range(12): ctx.rectangle(640, 260 + i*35 + 22, 300, 13); ctx.fill()
    ctx.set_source_rgba(0.08, 0.09, 0.12, 1); ctx.set_line_width(14); ctx.rectangle(640, 260, 300, 420); ctx.stroke()
    # moon light patch on floor
    ctx.set_source_rgba(0.25, 0.32, 0.45, 0.08)
    ctx.move_to(640, 680); ctx.line_to(940, 680); ctx.line_to(1080, 1180); ctx.line_to(560, 1180); ctx.close_path(); ctx.fill()
    # bed
    ctx.set_source_rgb(0.05, 0.055, 0.075); rrect(ctx, -60, 900, 700, 420, 30); ctx.fill()
    ctx.set_source_rgb(0.08, 0.085, 0.11); rrect(ctx, 20, 860, 260, 110, 40); ctx.fill()
    ctx.set_source_rgb(0.035, 0.04, 0.055); ctx.rectangle(-60, 820, 30, 600); ctx.fill()
    # nightstand
    ctx.set_source_rgb(0.06, 0.05, 0.05); ctx.rectangle(680, 960, 300, 320); ctx.fill()
    ctx.set_source_rgb(0.03, 0.025, 0.025); ctx.rectangle(700, 1060, 260, 8); ctx.fill()
    # clock
    if clock:
        ctx.set_source_rgb(0.02, 0.02, 0.02); rrect(ctx, 840, 880, 130, 80, 10); ctx.fill()
        glow(ctx, 905, 920, 110, (1, 0.1, 0.05), 0.25)
        ctx.select_font_face(MONO, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(48)
        ctx.set_source_rgb(1, 0.15, 0.1); ctx.move_to(858, 937); ctx.show_text("3:17")
    # phone on nightstand
    if phone_on > 0:
        glow(ctx, 760, 945, 260*phone_on, (0.6, 0.75, 1), 0.45*phone_on)
    ctx.save(); ctx.translate(760, 948); ctx.scale(1, 0.32)
    ctx.set_source_rgb(0.02, 0.02, 0.025); rrect(ctx, -60, -110, 120, 220, 18); ctx.fill()
    if phone_on > 0:
        ctx.set_source_rgba(0.75, 0.85, 1, phone_on); rrect(ctx, -52, -100, 104, 200, 12); ctx.fill()
    ctx.restore()

def phone_close(ctx, t, f, msgs, header="Unknown", dead=False, light=1.0, glitch=0, ts="Today 3:17 AM", icon="?"):
    bg(ctx, (0.01, 0.012, 0.02))
    cx, cy, pw, ph = W/2, 820, 640, 1180
    if light > 0: glow(ctx, cx, cy, 800, (0.4, 0.55, 1), 0.28*light)
    ctx.set_source_rgb(0.03, 0.03, 0.035); rrect(ctx, cx-pw/2, cy-ph/2, pw, ph, 70); ctx.fill()
    ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.set_line_width(6); rrect(ctx, cx-pw/2, cy-ph/2, pw, ph, 70); ctx.stroke()
    sx, sy, sw, sh = cx-pw/2+24, cy-ph/2+24, pw-48, ph-48
    if dead or light <= 0:
        ctx.set_source_rgb(0, 0, 0); rrect(ctx, sx, sy, sw, sh, 50); ctx.fill(); return
    ctx.save(); rrect(ctx, sx, sy, sw, sh, 50); ctx.clip()
    ctx.set_source_rgb(0.06*light, 0.065*light, 0.08*light); ctx.paint()
    # header
    ctx.set_source_rgba(0.12, 0.12, 0.15, light); ctx.rectangle(sx, sy, sw, 190); ctx.fill()
    ctx.set_source_rgba(0.35, 0.35, 0.4, light); ctx.arc(cx, sy+80, 42, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(0.12, 0.12, 0.15, light); ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(44)
    tw0 = ctx.text_extents(icon)[4]; ctx.move_to(cx-tw0/2, sy+96); ctx.show_text(icon)
    ctx.select_font_face("DejaVu Sans", 0, 0); ctx.set_font_size(32)
    ctx.set_source_rgba(0.85, 0.85, 0.9, light)
    tw = ctx.text_extents(header)[4]; ctx.move_to(cx-tw/2, sy+165); ctx.show_text(header)
    # time stamp
    ctx.set_font_size(26); ctx.set_source_rgba(0.5, 0.5, 0.55, light)
    tw = ctx.text_extents(ts)[4]; ctx.move_to(cx-tw/2, sy+250); ctx.show_text(ts)
    # bubbles
    y = sy + 300
    ctx.set_font_size(46)
    for (text, t0) in msgs:
        if t < t0: continue
        p = ease((t-t0)/0.35)
        # typing dots before the bubble
        if t < t0 + 0.9:
            ctx.set_source_rgba(0.22, 0.22, 0.26, light); rrect(ctx, sx+30, y, 150, 80, 38); ctx.fill()
            for i in range(3):
                b = 0.4 + 0.6*abs(math.sin((t-t0)*6 - i*0.8))
                ctx.set_source_rgba(0.7, 0.7, 0.75, b*light); ctx.arc(sx+70+i*35, y+40, 10, 0, 2*math.pi); ctx.fill()
            y += 110; continue
        lines = wrap(ctx, text, sw-160)
        bw = max(ctx.text_extents(l)[4] for l in lines) + 60; bh = len(lines)*60 + 44
        ctx.set_source_rgba(0.22, 0.22, 0.26, light); rrect(ctx, sx+30, y, bw, bh, 34); ctx.fill()
        ctx.set_source_rgba(0.95, 0.95, 0.97, light)
        for i, l in enumerate(lines):
            jx = (random.Random(f*7+i).uniform(-12, 12) if glitch else 0)
            ctx.move_to(sx+60+jx, y+70+i*60); ctx.show_text(l)
        y += bh + 30
    ctx.restore()

def hallway(ctx, t, f, zoom=1.0, lit=0.0, door_open=0.0):
    bg(ctx, (0.012, 0.014, 0.022))
    ctx.save(); ctx.translate(W/2, 860); ctx.scale(zoom, zoom); ctx.translate(-W/2, -860)
    vx, vy = W/2, 820
    dw, dh = 220, 400
    x0, x1, y0, y1 = vx-dw/2, vx+dw/2, vy-dh/2, vy+dh/2
    base = 0.05 + 0.25*lit
    # floor
    ctx.set_source_rgb(base*0.6, base*0.55, base*0.5)
    ctx.move_to(-200, 2100); ctx.line_to(W+200, 2100); ctx.line_to(x1, y1); ctx.line_to(x0, y1); ctx.close_path(); ctx.fill()
    # ceiling
    ctx.set_source_rgb(base*0.4, base*0.4, base*0.45)
    ctx.move_to(-200, -300); ctx.line_to(W+200, -300); ctx.line_to(x1, y0); ctx.line_to(x0, y0); ctx.close_path(); ctx.fill()
    # walls
    for side, xe, xd in ((-1, -200, x0), (1, W+200, x1)):
        ctx.set_source_rgb(base*0.75, base*0.75, base*0.85)
        ctx.move_to(xe, -300); ctx.line_to(xd, y0); ctx.line_to(xd, y1); ctx.line_to(xe, 2100); ctx.close_path(); ctx.fill()
    # side door frames on left wall
    ctx.set_source_rgba(0, 0, 0, 0.5)
    ctx.move_to(130, 420); ctx.line_to(300, 560); ctx.line_to(300, 1130); ctx.line_to(130, 1330); ctx.close_path(); ctx.fill()
    # light switch right wall
    ctx.set_source_rgb(0.35*(0.4+lit), 0.35*(0.4+lit), 0.33*(0.4+lit)); ctx.rectangle(800, 900, 40, 70); ctx.fill()
    # end door: dark opening
    ctx.set_source_rgb(0.0, 0.0, 0.0); ctx.rectangle(x0, y0, dw, dh); ctx.fill()
    if door_open < 1:
        ctx.set_source_rgb(base*0.9, base*0.8, base*0.7)
        ctx.rectangle(x0, y0, dw*(1-door_open), dh); ctx.fill()
        ctx.set_source_rgb(0.3*(0.3+lit), 0.25*(0.3+lit), 0.1); ctx.arc(x0+dw*(1-door_open)-30, vy+20, 9, 0, 2*math.pi); ctx.fill()
    # ceiling lamp
    ctx.set_source_rgb(0.15+0.8*lit, 0.15+0.75*lit, 0.12+0.5*lit); ctx.arc(W/2, 300, 40, 0, math.pi); ctx.fill()
    if lit > 0: glow(ctx, W/2, 320, 700, (1, 0.85, 0.55), 0.35*lit)
    ctx.restore()

def eyes(ctx, t, x, y, a, s=1.0):
    if a <= 0: return
    blink = 1.0
    ph = t % 2.6
    if 1.2 < ph < 1.35: blink = 0.1
    for dx in (-38*s, 38*s):
        glow(ctx, x+dx, y, 70*s, (1, 1, 0.9), 0.35*a)
        ctx.save(); ctx.translate(x+dx, y); ctx.scale(1, blink)
        ctx.set_source_rgba(1, 1, 0.95, a); ctx.arc(0, 0, 13*s, 0, 2*math.pi); ctx.fill()
        ctx.restore()

def door_locks(ctx, t, f, locks):
    bg(ctx, (0.015, 0.017, 0.025))
    glow(ctx, W/2, 300, 900, (0.5, 0.55, 0.7), 0.12)
    ctx.set_source_rgb(0.08, 0.06, 0.05); ctx.rectangle(240, 180, 600, 1300); ctx.fill()
    ctx.set_source_rgb(0.04, 0.03, 0.025); ctx.set_line_width(10)
    for (px, py, pw, ph) in ((300, 250, 480, 450), (300, 760, 480, 600)):
        ctx.rectangle(px, py, pw, ph); ctx.stroke()
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.rectangle(200, 140, 40, 1340); ctx.fill(); ctx.rectangle(840, 140, 40, 1340); ctx.fill()
    ctx.rectangle(200, 140, 680, 40); ctx.fill()
    # knob
    ctx.set_source_rgb(0.45, 0.38, 0.2); ctx.arc(770, 760, 28, 0, 2*math.pi); ctx.fill()
    for i, t0 in enumerate(locks):
        if t < t0: continue
        p = ease((t-t0)/0.15); y = 420 + i*140 if i < 2 else 1050
        sc = 1 + 0.25*(1-p)
        ctx.save(); ctx.translate(760, y); ctx.scale(sc, sc)
        ctx.set_source_rgb(0.55, 0.5, 0.35); rrect(ctx, -40, -30, 80, 60, 10); ctx.fill()
        ctx.set_source_rgb(0.25, 0.22, 0.15); ctx.rectangle(-110*p, -10, 70*p, 20); ctx.fill()
        ctx.restore()


# ---------- doorbell-camera story pieces ----------
NV = (0.72, 0.82, 0.76)  # night-vision tint
def nvc(ctx, v, a=1.0):  # grey level in night-vision palette
    ctx.set_source_rgba(v*NV[0], v*NV[1], v*NV[2], a)

def figure(ctx, x, y, s, facing="away", smile=0.0, eyeglow=0.0, t=0.0, walk=0.0, face=0.0, cap=False, rim=None, face_style="grin"):
    """Silhouette standing with feet at (x,y), scale s (1 = 420 px tall).
    face 0..1 = how much of a pale human face shows (0 = pure black head; grows as he steps into the light).
    cap = police cap. rim = (r,g,b) back-light colour drawn as a thin edge glow behind the body."""
    h = 420*s; ctx.save(); ctx.translate(x, y)
    sw = math.sin(walk*8)*0.06*s*420 if walk else 0
    ctx.set_source_rgb(0.015, 0.018, 0.017)
    # legs
    ctx.move_to(-38*s, -h*0.48); ctx.line_to(-30*s+sw, 0); ctx.line_to(-8*s+sw, 0); ctx.line_to(-2*s, -h*0.45); ctx.close_path(); ctx.fill()
    ctx.move_to(38*s, -h*0.48); ctx.line_to(30*s-sw, 0); ctx.line_to(8*s-sw, 0); ctx.line_to(2*s, -h*0.45); ctx.close_path(); ctx.fill()
    # torso + arms
    ctx.move_to(-62*s, -h*0.80); ctx.curve_to(-70*s, -h*0.6, -58*s, -h*0.5, -44*s, -h*0.44)
    ctx.line_to(44*s, -h*0.44); ctx.curve_to(58*s, -h*0.5, 70*s, -h*0.6, 62*s, -h*0.80); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(sd*60*s, -h*0.79); ctx.line_to(sd*76*s, -h*0.52); ctx.line_to(sd*66*s, -h*0.40); ctx.line_to(sd*52*s, -h*0.55); ctx.close_path(); ctx.fill()
    # neck + head
    ctx.rectangle(-14*s, -h*0.86, 28*s, h*0.08); ctx.fill()
    ctx.save(); ctx.translate(0, -h*0.91); ctx.scale(1, 1.18); ctx.arc(0, 0, 40*s, 0, 2*math.pi); ctx.restore(); ctx.fill()
    if cap:  # flat police cap: crown + brim
        ctx.move_to(-44*s, -h*0.955); ctx.curve_to(-46*s, -h*1.03, 46*s, -h*1.03, 44*s, -h*0.955); ctx.close_path(); ctx.fill()
        ctx.save(); ctx.translate(0, -h*0.952); ctx.scale(1, 0.22); ctx.arc(0, 0, 46*s, 0, 2*math.pi); ctx.restore(); ctx.fill()
    if rim:  # thin back-light edge so the black shape reads against the red room
        ctx.save(); ctx.set_source_rgba(*rim, 0.55); ctx.set_line_width(3*s)
        ctx.save(); ctx.translate(0, -h*0.91); ctx.scale(1, 1.18); ctx.arc(0, 0, 41*s, 0.95*math.pi, 2.05*math.pi); ctx.restore(); ctx.stroke()
        for sd in (-1, 1): ctx.move_to(sd*63*s, -h*0.80); ctx.curve_to(sd*71*s, -h*0.6, sd*77*s, -h*0.55, sd*70*s, -h*0.41); ctx.stroke()
        ctx.restore()
    if facing == "toward" and face > 0:
        if face_style == "double": _double_face(ctx, s, -h*0.915, face, smile, cap)
        elif face_style == "manager": _human_face(ctx, s, -h*0.915, face, smile, cap, who="manager")
        else: (_human_face if face_style == "human" else _face)(ctx, s, -h*0.915, face, smile, cap)
        if cap:  # cap goes back on top of the face
            ctx.set_source_rgb(0.015, 0.018, 0.017)
            cy = (-h*0.915)   # placed from the head centre so the brim sits above the brows
            ctx.move_to(-41*s, cy-26*s); ctx.curve_to(-46*s, cy-66*s, 46*s, cy-66*s, 41*s, cy-26*s); ctx.close_path(); ctx.fill()
            ctx.save(); ctx.translate(0, cy-25*s); ctx.scale(1, 0.2); ctx.arc(0, 0, 46*s, 0, 2*math.pi); ctx.restore(); ctx.fill()
            ctx.set_source_rgba(0.8, 0.7, 0.35, 0.8); ctx.arc(0, cy-40*s, 5*s, 0, 2*math.pi); ctx.fill()   # small cap badge
        smile = 0.0; eyeglow = 0.0; facing = "face_done"
    if facing == "toward":
        hy = -h*0.92
        for dx in (-15*s, 15*s):
            if eyeglow > 0: glow(ctx, dx, hy, 34*s, (1, 1, 0.95), 0.5*eyeglow)
            ctx.set_source_rgba(0.95, 1, 0.95, 0.35 + 0.65*eyeglow); ctx.arc(dx, hy, 5.5*s, 0, 2*math.pi); ctx.fill()
        if smile > 0:
            ctx.set_source_rgba(0.95, 1, 0.95, smile); ctx.set_line_width(4.5*s)
            ctx.arc(0, hy+6*s, 26*s*(0.6+0.4*smile), 0.18*math.pi, 0.82*math.pi); ctx.stroke()
            ctx.set_line_width(2*s)
            for k in range(-3, 4):
                ctx.move_to(k*6*s, hy+22*s); ctx.line_to(k*6*s, hy+30*s*(0.7+0.3*smile)); ctx.stroke()
    ctx.restore()

def _face(ctx, s, hy, a, grin, cap):
    """Pale human face inside the head: dead eyes, a grin far too wide. Drawn at alpha a."""
    ctx.save(); ctx.translate(0, hy); ctx.push_group()
    ctx.save(); ctx.scale(1, 1.2); ctx.arc(0, 0, 35*s, 0, 2*math.pi); ctx.restore()
    g = cairo.RadialGradient(-6*s, -8*s, 4*s, 0, 0, 44*s)
    g.add_color_stop_rgb(0, 0.86, 0.83, 0.77); g.add_color_stop_rgb(0.6, 0.62, 0.58, 0.53); g.add_color_stop_rgb(1, 0.18, 0.16, 0.15)
    ctx.set_source(g); ctx.fill()
    for sd in (-1, 1):  # sunken eye sockets + tiny pupils that stare straight at you
        ctx.save(); ctx.translate(sd*13*s, -6*s); ctx.scale(1, 0.72); ctx.arc(0, 0, 9*s, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.05, 0.04, 0.04, 0.95); ctx.fill()
        ctx.set_source_rgba(0.95, 0.95, 0.9, 1); ctx.arc(sd*13*s, -6*s, 1.8*s, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(0.1, 0.08, 0.07, 0.8); ctx.set_line_width(2.2*s)   # brows pulled up, too calm
        ctx.move_to(sd*5*s, -16*s); ctx.line_to(sd*21*s, -19*s); ctx.stroke()
    ctx.set_source_rgba(0.25, 0.22, 0.2, 0.7); ctx.set_line_width(2*s); ctx.move_to(-2*s, 2*s); ctx.line_to(-4*s, 10*s); ctx.line_to(2*s, 11*s); ctx.stroke()
    w = 22*s + 9*s*grin   # the grin: corners pulled almost to the ears
    ctx.move_to(-w, 14*s); ctx.curve_to(-w*0.5, 30*s+6*s*grin, w*0.5, 30*s+6*s*grin, w, 14*s)
    ctx.curve_to(w*0.5, 22*s, -w*0.5, 22*s, -w, 14*s); ctx.close_path()
    ctx.set_source_rgb(0.07, 0.02, 0.02); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ctx.set_source_rgb(0.9, 0.88, 0.8)
    for k in range(-6, 7): ctx.rectangle(k*3.4*s - 1.3*s, 17*s, 2.6*s, 6*s); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(0.1, 0.05, 0.05, 0.8); ctx.set_line_width(1.6*s)
    for sd in (-1, 1): ctx.move_to(sd*w, 14*s); ctx.line_to(sd*(w+3*s), 10*s); ctx.stroke()
    if cap: ctx.set_source_rgba(0, 0, 0, 0.55); ctx.rectangle(-40*s, -44*s, 80*s, 14*s); ctx.fill()   # brim shadow on the forehead
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def _human_face(ctx, s, hy, a, smile, cap, who="you"):
    """An ordinary human face (the narrator's own): skin, hair, ears, brows, calm eyes, a small smile. Drawn at alpha a."""
    ctx.save(); ctx.translate(0, hy); ctx.push_group()
    skin, shade = (0.84, 0.66, 0.53), (0.62, 0.45, 0.36)
    for sd in (-1, 1):  # ears
        ctx.save(); ctx.translate(sd*37*s, 2*s); ctx.scale(0.5, 1); ctx.arc(0, 0, 10*s, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgb(*shade); ctx.fill()
    ctx.save(); ctx.scale(1, 1.22); ctx.arc(0, 0, 36*s, 0, 2*math.pi); ctx.restore()
    g = cairo.RadialGradient(-8*s, -6*s, 4*s, 0, 4*s, 46*s)
    g.add_color_stop_rgb(0, *skin); g.add_color_stop_rgb(0.75, *shade); g.add_color_stop_rgb(1, 0.35, 0.24, 0.2)
    ctx.set_source(g); ctx.fill()
    if not cap:  # short hair with a side part (grey for the older manager)
        ctx.set_source_rgb(*((0.45, 0.43, 0.4) if who == "manager" else (0.16, 0.11, 0.08)))
        ctx.move_to(-37*s, -8*s); ctx.curve_to(-40*s, -52*s, 40*s, -56*s, 37*s, -8*s); ctx.curve_to(30*s, -30*s, 0, -34*s, -12*s, -28*s)
        ctx.curve_to(-22*s, -24*s, -32*s, -20*s, -37*s, -8*s); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        ctx.set_source_rgb(0.2, 0.14, 0.1); ctx.set_line_width(3*s)   # brows, relaxed
        ctx.move_to(sd*6*s, -15*s); ctx.curve_to(sd*12*s, -18*s, sd*18*s, -18*s, sd*23*s, -15*s); ctx.stroke()
        ctx.save(); ctx.translate(sd*14*s, -5*s); ctx.scale(1, 0.55); ctx.arc(0, 0, 7*s, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgb(0.95, 0.93, 0.9); ctx.fill()
        ctx.set_source_rgb(0.3, 0.2, 0.12); ctx.arc(sd*14*s, -5*s, 3.4*s, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgb(0.05, 0.04, 0.03); ctx.arc(sd*14*s, -5*s, 1.6*s, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(sd*14*s + 1*s, -6*s, 0.8*s, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(*shade, 0.9); ctx.set_line_width(1.6*s)      # upper lid
        ctx.move_to(sd*7*s, -6*s); ctx.curve_to(sd*11*s, -10*s, sd*17*s, -10*s, sd*21*s, -6*s); ctx.stroke()
    ctx.set_source_rgba(*shade, 1); ctx.set_line_width(2*s)               # nose
    ctx.move_to(-1*s, -2*s); ctx.curve_to(-3*s, 6*s, -6*s, 10*s, -3*s, 12*s); ctx.line_to(3*s, 12*s); ctx.stroke()
    w = 11*s + 4*s*smile                                                    # mouth: a small, calm smile
    ctx.set_source_rgb(0.55, 0.3, 0.27); ctx.set_line_width(2.6*s)
    ctx.move_to(-w, 21*s); ctx.curve_to(-w*0.4, 23*s + 4*s*smile, w*0.4, 23*s + 4*s*smile, w, 21*s); ctx.stroke()
    if who == "manager":  # grey moustache + tired lines
        ctx.set_source_rgb(0.42, 0.4, 0.37); ctx.move_to(-14*s, 18*s); ctx.curve_to(-6*s, 12*s, 6*s, 12*s, 14*s, 18*s); ctx.curve_to(6*s, 16*s, -6*s, 16*s, -14*s, 18*s); ctx.fill()
        ctx.set_source_rgba(*shade, 0.8); ctx.set_line_width(1.4*s)
        for sd in (-1, 1): ctx.move_to(sd*9*s, 3*s); ctx.curve_to(sd*13*s, 5*s, sd*17*s, 5*s, sd*21*s, 2*s); ctx.stroke()
    if cap: ctx.set_source_rgba(0, 0, 0, 0.35); ctx.rectangle(-40*s, -24*s, 80*s, 7*s); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def _double_face(ctx, s, hy, a, smile, cap=False):
    """The impostor on the doorbell cam (The Doorbell Clip): an ordinary face in night vision, eyes that shine back,
    and a smile that opens far too wide as smile goes 0 -> 1."""
    ctx.save(); ctx.translate(0, hy); ctx.push_group()
    skin, mid, dark = (0.50, 0.56, 0.52), (0.36, 0.41, 0.38), (0.10, 0.12, 0.11)
    for sd in (-1, 1):  # ears
        ctx.save(); ctx.translate(sd*36*s, 1*s); ctx.scale(0.5, 1); ctx.arc(0, 0, 10*s, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgb(*mid); ctx.fill()
    # head: narrower jaw than a plain oval
    ctx.move_to(-35*s, -6*s); ctx.curve_to(-36*s, -50*s, 36*s, -50*s, 35*s, -6*s)
    ctx.curve_to(35*s, 20*s, 22*s, 43*s, 0, 45*s); ctx.curve_to(-22*s, 43*s, -35*s, 20*s, -35*s, -6*s); ctx.close_path()
    g = cairo.RadialGradient(0, -4*s, 6*s, 0, 2*s, 48*s)
    g.add_color_stop_rgb(0, *skin); g.add_color_stop_rgb(0.62, *mid); g.add_color_stop_rgb(1, *dark); ctx.set_source(g); ctx.fill()
    for sd in (-1, 1):  # hollow cheeks + eye sockets, soft
        for (cx, cy, rr, al) in ((sd*22*s, 14*s, 15*s, 0.35), (sd*14*s, -6*s, 14*s, 0.62)):
            q = cairo.RadialGradient(cx, cy, 0, cx, cy, rr); q.add_color_stop_rgba(0, 0.03, 0.04, 0.035, al); q.add_color_stop_rgba(1, 0.03, 0.04, 0.035, 0)
            ctx.set_source(q); ctx.arc(cx, cy, rr, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.05, 0.055, 0.052)  # hair, side part
    ctx.move_to(-36*s, -4*s); ctx.curve_to(-42*s, -56*s, 42*s, -60*s, 36*s, -4*s); ctx.curve_to(32*s, -26*s, 6*s, -33*s, -10*s, -29*s)
    ctx.curve_to(-22*s, -26*s, -31*s, -20*s, -36*s, -4*s); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        ctx.set_source_rgb(0.07, 0.08, 0.075); ctx.set_line_width(3*s)  # brows: raised a little as it smiles
        by = -17*s - 3*s*smile; ctx.move_to(sd*6*s, by + 1*s); ctx.curve_to(sd*12*s, by - 2*s, sd*18*s, by - 2*s, sd*23*s, by + 2*s); ctx.stroke()
        op = 0.62 + 0.28*smile  # the lids pull back
        ctx.save(); ctx.translate(sd*14*s, -5*s); ctx.scale(1, op); ctx.arc(0, 0, 7.6*s, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgb(0.62, 0.68, 0.64); ctx.fill()
        ctx.set_source_rgb(0.03, 0.035, 0.03); ctx.arc(sd*14*s, -5*s, 4.4*s, 0, 2*math.pi); ctx.fill()
        glow(ctx, sd*14*s, -5*s, 13*s, (0.85, 1, 0.92), 0.55)               # eyeshine: the pupils throw the light back
        ctx.set_source_rgb(0.95, 1, 0.97); ctx.arc(sd*14*s, -5*s, 2.5*s, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgba(0.12, 0.15, 0.13, 0.9); ctx.set_line_width(1.8*s)   # nose
    ctx.move_to(-2*s, -1*s); ctx.curve_to(-4*s, 6*s, -6*s, 10*s, -3*s, 11.5*s); ctx.line_to(4*s, 11.5*s); ctx.stroke()
    w = 10*s + 17*s*smile; up = 13*s*smile; o = 11*s*smile; my = 24*s      # mouth: corners climb toward the ears
    if smile < 0.08:
        ctx.set_source_rgb(0.12, 0.14, 0.13); ctx.set_line_width(2.4*s); ctx.move_to(-w, my); ctx.curve_to(-w*0.4, my + 1*s, w*0.4, my + 1*s, w, my); ctx.stroke()
    else:
        def lips():
            ctx.move_to(-w, my - up); ctx.curve_to(-w*0.5, my - up*0.05, w*0.5, my - up*0.05, w, my - up)
            ctx.curve_to(w*0.62, my + o*1.15, -w*0.62, my + o*1.15, -w, my - up); ctx.close_path()
        ctx.save(); lips(); ctx.clip(); ctx.set_source_rgb(0.02, 0.022, 0.02); ctx.paint()
        ctx.set_source_rgb(0.66, 0.70, 0.64)
        for k in range(-7, 8):  # one row too many teeth, following the curve of the upper lip
            tx = k*3.7*s; ty = my - up*(0.28 + 0.72*(abs(tx)/max(w, 1e-6))**2) + 1.5*s; rrect(ctx, tx - 1.65*s, ty - 2*s, 3.3*s, 8.2*s*min(1, smile*1.3), 1*s); ctx.fill()
        ctx.restore(); lips(); ctx.set_source_rgb(0.10, 0.11, 0.10); ctx.set_line_width(1.8*s); ctx.stroke()
        ctx.set_source_rgba(0.08, 0.10, 0.09, 0.55*smile); ctx.set_line_width(1.5*s)  # short creases outside the corners
        for sd in (-1, 1): ctx.move_to(sd*(w + 2.5*s), my - up - 6*s); ctx.curve_to(sd*(w + 5*s), my - up - 1*s, sd*(w + 4*s), my - up + 5*s, sd*(w + 1*s), my - up + 9*s); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def fig_at(p):
    """driveway position p: 0 = porch (near cam), 1 = end of driveway"""
    y = 1500 + (660-1500)*(1-(1-p)**1.6); s = 1.55*(1-p) + 0.42*p
    return W/2 + 40*(p), y, s

def doorcam(ctx, t, f, fig=None, porch=1.0, clock="12/18  03:02:14", live=True, zoom=1.0, zc=(540, 900)):
    """Fisheye night-vision feed of a front porch + driveway. fig = dict(p=..,facing=..,smile=..,eyeglow=..,walk=..)"""
    bg(ctx, (0.02, 0.025, 0.023))
    ctx.save(); ctx.translate(*zc); ctx.scale(zoom, zoom); ctx.translate(-zc[0], -zc[1])
    # sky + houses across the street
    nvc(ctx, 0.07); ctx.rectangle(-200, -200, W+400, 760); ctx.fill()
    nvc(ctx, 0.035)
    for hx, hw, hh in ((-60, 300, 190), (260, 260, 240), (540, 320, 170), (880, 320, 220)):
        ctx.move_to(hx, 560); ctx.line_to(hx, 560-hh); ctx.line_to(hx+hw/2, 560-hh-90); ctx.line_to(hx+hw, 560-hh); ctx.line_to(hx+hw, 560); ctx.close_path(); ctx.fill()
    nvc(ctx, 0.12); 
    for wx, wy in ((90, 470), (380, 440), (640, 480), (990, 450)): ctx.rectangle(wx, wy, 40, 34); ctx.fill()
    # street
    nvc(ctx, 0.10); ctx.rectangle(-200, 560, W+400, 90); ctx.fill()
    # lawn
    nvc(ctx, 0.06); ctx.rectangle(-200, 650, W+400, 1400); ctx.fill()
    # streetlamp
    nvc(ctx, 0.02); ctx.rectangle(866, 300, 10, 300); ctx.fill()
    glow(ctx, 871, 300, 220, (0.75, 0.85, 0.8), 0.35); glow(ctx, 871, 600, 160, (0.75, 0.85, 0.8), 0.12)
    # driveway (perspective)
    nvc(ctx, 0.16); ctx.move_to(470, 650); ctx.line_to(630, 650); ctx.line_to(1000, 1560); ctx.line_to(80, 1560); ctx.close_path(); ctx.fill()
    nvc(ctx, 0.12, 0.6); ctx.set_line_width(3)
    for k in range(1, 7):
        yy = 650 + (1560-650)*(k/7)**1.5; ww = 80 + 380*(k/7)**1.5
        ctx.move_to(550-ww, yy); ctx.line_to(550+ww, yy); ctx.stroke()
    # bushes
    nvc(ctx, 0.03)
    for bx, by, br in ((90, 900, 120), (960, 950, 140), (30, 1120, 150), (1060, 1200, 170)):
        ctx.arc(bx, by, br, 0, 2*math.pi); ctx.fill()
    # porch floor + step + mat (near camera)
    nvc(ctx, 0.20*porch+0.05); ctx.rectangle(-200, 1560, W+400, 600); ctx.fill()
    nvc(ctx, 0.08); ctx.rectangle(-200, 1555, W+400, 16); ctx.fill()
    nvc(ctx, 0.10); ctx.move_to(330, 1700); ctx.line_to(750, 1700); ctx.line_to(800, 1960); ctx.line_to(280, 1960); ctx.close_path(); ctx.fill()
    if porch > 0: glow(ctx, W/2, 1900, 700, (0.75, 0.85, 0.8), 0.18*porch)
    if fig:
        x, y, s = fig_at(fig.get("p", 0.5))
        ctx.set_source_rgba(0, 0, 0, 0.35); ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.18); ctx.arc(0, 0, 90*s, 0, 2*math.pi); ctx.restore(); ctx.fill()
        figure(ctx, x, y, s, facing=fig.get("facing", "away"), smile=fig.get("smile", 0), eyeglow=fig.get("eyeglow", 0), t=t, walk=fig.get("walk", 0), face=fig.get("face", 0), face_style=fig.get("face_style", "grin"))
    ctx.restore()
    # fisheye darkening + scanlines + noise bands
    g = cairo.RadialGradient(W/2, 900, 380, W/2, 900, 1000)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.85); ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(0, 0, 0, 0.18)
    for yy in range(0, H, 6): ctx.rectangle(0, yy, W, 2)
    ctx.fill()
    r = random.Random(f)
    if r.random() > 0.85:
        by = r.uniform(200, 1700); ctx.set_source_rgba(0.8, 0.9, 0.85, 0.06); ctx.rectangle(0, by, W, r.uniform(8, 40)); ctx.fill()
    # HUD (kept above the caption zone)
    ctx.select_font_face(MONO, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(34)
    ctx.set_source_rgba(0.9, 0.95, 0.9, 0.85); ctx.move_to(70, 200); ctx.show_text("FRONT DOOR")
    if live:
        if int(t*2) % 2 == 0: ctx.set_source_rgba(0.95, 0.12, 0.1, 0.95); ctx.arc(862, 188, 12, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(0.9, 0.95, 0.9, 0.85); ctx.move_to(884, 200); ctx.show_text("LIVE")
    ctx.set_font_size(30); ctx.set_source_rgba(0.9, 0.95, 0.9, 0.8); ctx.move_to(70, 1250); ctx.show_text(clock)
    ctx.set_source_rgba(0.9, 0.95, 0.9, 0.6); ctx.set_line_width(4)
    for (cx_, cy_, dx, dy) in ((50, 140, 1, 1), (1030, 140, -1, 1), (50, 1280, 1, -1), (1030, 1280, -1, -1)):
        ctx.move_to(cx_, cy_+dy*50); ctx.line_to(cx_, cy_); ctx.line_to(cx_+dx*50, cy_); ctx.stroke()

def couch_watch(ctx, t, f, feed=None, zoom=1.0, tv=0.0):
    """Over-the-shoulder: someone on a couch in the dark watching the feed on a phone."""
    bg(ctx, (0.012, 0.014, 0.022))
    ctx.save(); zc = (640, 820); ctx.translate(*zc); ctx.scale(zoom, zoom); ctx.translate(-zc[0], -zc[1])
    # window with blinds (back wall)
    ctx.set_source_rgba(0.22, 0.28, 0.4, 0.45); ctx.rectangle(120, 250, 260, 380); ctx.fill()
    ctx.set_source_rgba(0.012, 0.014, 0.022, 1)
    for i in range(10): ctx.rectangle(120, 250 + i*38 + 24, 260, 14); ctx.fill()
    # front door far right, with a sliver of light under it
    ctx.set_source_rgb(0.04, 0.035, 0.035); ctx.rectangle(820, 330, 220, 520); ctx.fill()
    ctx.set_source_rgba(0.6, 0.7, 0.65, 0.25); ctx.rectangle(820, 846, 220, 5); ctx.fill()
    ctx.set_source_rgb(0.25, 0.22, 0.14); ctx.arc(845, 600, 9, 0, 2*math.pi); ctx.fill()
    # couch back
    ctx.set_source_rgb(0.035, 0.035, 0.05); rrect(ctx, -80, 1020, 1240, 520, 60); ctx.fill()
    ctx.set_source_rgb(0.05, 0.05, 0.068); rrect(ctx, -80, 980, 1240, 120, 50); ctx.fill()
    # phone glow + phone
    px, py = 640, 900
    glow(ctx, px, py, 420, (0.55, 0.7, 0.65), 0.35)
    ctx.save(); ctx.translate(px, py); ctx.rotate(-0.06)
    ctx.set_source_rgb(0.02, 0.02, 0.025); rrect(ctx, -110, -200, 220, 400, 26); ctx.fill()
    ctx.set_source_rgb(0.13, 0.16, 0.14); rrect(ctx, -98, -186, 196, 372, 18); ctx.fill()
    if feed is not None:
        ctx.set_source_rgb(0.2, 0.25, 0.22); ctx.move_to(-20, -120); ctx.line_to(20, -120); ctx.line_to(80, 150); ctx.line_to(-80, 150); ctx.close_path(); ctx.fill()
        fp = feed.get("p", None)
        if fp is not None:
          fy = 150 - 270*fp; fs = 0.32*(1-fp) + 0.1*fp
          figure(ctx, 0, fy, fs, facing=feed.get("facing", "away"), smile=feed.get("smile", 0), eyeglow=feed.get("eyeglow", 0))
    ctx.set_source_rgba(0.95, 0.15, 0.1, 0.9 if int(t*2) % 2 == 0 else 0.2); ctx.arc(-70, -160, 6, 0, 2*math.pi); ctx.fill()
    ctx.restore()
    # head + shoulders silhouette in front of phone (over the shoulder)
    ctx.set_source_rgb(0.005, 0.006, 0.01)
    ctx.save(); ctx.translate(300, 1020); ctx.scale(1, 1.15); ctx.arc(0, 0, 135, 0, 2*math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(-100, 1500); ctx.curve_to(-60, 1180, 80, 1120, 300, 1130); ctx.curve_to(520, 1120, 640, 1180, 700, 1500); ctx.close_path(); ctx.fill()
    ctx.restore()

def door_turn(ctx, t, f, turn_t, shake_amt=0):
    """Front door from inside, all locks engaged; at turn_t the knob and deadbolt start turning."""
    if t > turn_t: shake(ctx, f, shake_amt)
    door_locks(ctx, t, f, [-9, -9, -9])
    a = clamp((t - turn_t)/1.2)
    # deadbolt thumb-turn rotating
    ctx.save(); ctx.translate(760, 420); ctx.rotate(a*math.pi/2)
    ctx.set_source_rgb(0.75, 0.68, 0.45); rrect(ctx, -8, -34, 16, 68, 6); ctx.fill(); ctx.restore()
    # key glint from outside through the keyhole
    if t > turn_t - 0.4:
        glow(ctx, 770, 760, 80, (1, 0.95, 0.8), 0.5*clamp((t-turn_t+0.4)/0.4))
    # thin line of light as the door starts to give
    if a > 0.6:
        ctx.set_source_rgba(0.7, 0.8, 0.75, 0.5*(a-0.6)/0.4); ctx.rectangle(836, 200, 6, 1270); ctx.fill()


# ---------- gas-station "rules" story pieces ----------
def gas_store(ctx, t, f, lit=1.0, fig=None, zoom=1.0, zc=(540, 900), bath_glow=0.0, bath_open=0.0, outside=None, fig2=None):
    """POV from behind the counter of a night gas station. fig=dict(where='aisle'|'counter'|'bathroom', smile=, eyeglow=, p=)
    bath_open 0-1 swings the restroom door open (red light inside); outside=dict(a=) puts a figure behind the glass front."""
    bg(ctx, (0.015, 0.018, 0.02))
    ctx.save(); ctx.translate(*zc); ctx.scale(zoom, zoom); ctx.translate(-zc[0], -zc[1])
    L_ = 0.25 + 0.75*lit
    # back wall + glass front with pumps outside
    ctx.set_source_rgb(0.10*L_, 0.11*L_, 0.10*L_); ctx.rectangle(-200, 300, W+400, 560); ctx.fill()
    ctx.set_source_rgb(0.02, 0.025, 0.04); ctx.rectangle(120, 360, 640, 330); ctx.fill()
    for px in (260, 560):
        ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.rectangle(px, 470, 70, 200); ctx.fill()
        ctx.set_source_rgba(0.9, 0.3, 0.2, 0.6); ctx.rectangle(px+12, 490, 46, 30); ctx.fill()
    glow(ctx, 440, 380, 300, (0.8, 0.85, 1), 0.10)
    if outside and outside.get("a", 1) > 0:
        ctx.save(); ctx.rectangle(120, 360, 640, 330); ctx.clip()
        glow(ctx, outside.get("x", 470), 560, 280, (0.55, 0.65, 0.85), 0.35)  # pump-canopy light behind him
        figure(ctx, outside.get("x", 470), 820, 0.75, facing="toward", eyeglow=outside.get("eyeglow", 0.15))
        ctx.set_source_rgba(0.6, 0.7, 0.85, 0.08); ctx.rectangle(120, 360, 640, 330); ctx.fill()  # glass sheen
        r_ = random.Random(f // 2)
        ctx.set_source_rgba(0.75, 0.8, 0.9, 0.25); ctx.set_line_width(2)
        for _ in range(40):  # rain outside
            x_ = r_.uniform(120, 760); y_ = r_.uniform(360, 690); ctx.move_to(x_, y_); ctx.line_to(x_-4, y_+22); ctx.stroke()
        ctx.restore()
    ctx.set_source_rgb(0.06*L_, 0.065*L_, 0.06*L_); ctx.set_line_width(12)
    for xx in (120, 440, 760): ctx.move_to(xx, 360); ctx.line_to(xx, 690); ctx.stroke()
    ctx.rectangle(120, 360, 640, 330); ctx.stroke()
    # restroom door on the right
    ctx.set_source_rgb(0.13*L_, 0.09*L_, 0.07*L_); ctx.rectangle(840, 420, 190, 440); ctx.fill()
    if bath_glow > 0:
        ctx.set_source_rgba(0.9, 0.25, 0.15, bath_glow); ctx.rectangle(840, 852, 190, 8); ctx.fill()
        glow(ctx, 935, 860, 160, (0.9, 0.2, 0.1), 0.25*bath_glow)
    if bath_open > 0:  # doorway: red-lit room, door leaf swung inward-left
        ctx.set_source_rgb(0.35, 0.05, 0.04); ctx.rectangle(840, 420, 190, 440); ctx.fill()
        glow(ctx, 935, 640, 260, (1, 0.2, 0.1), 0.5*bath_open)
        for fg in [g for g in (fig, fig2) if g and g.get("where") == "bathroom"]:
            figure(ctx, 935, 860, 0.95, facing="toward", smile=fg.get("smile", 0), eyeglow=fg.get("eyeglow", 0),
                   face=fg.get("face", 0), cap=fg.get("cap", False), rim=fg.get("rim"))
        ctx.set_source_rgb(0.13*L_, 0.09*L_, 0.07*L_)
        ctx.move_to(840, 420); ctx.line_to(840+190*(1-0.8*bath_open), 420+30*bath_open); ctx.line_to(840+190*(1-0.8*bath_open), 860-30*bath_open); ctx.line_to(840, 860); ctx.close_path(); ctx.fill()
        glow(ctx, 935, 870, 220, (1, 0.2, 0.1), 0.35*bath_open)
    else:
        ctx.set_source_rgb(0.5*L_, 0.45*L_, 0.3*L_); ctx.arc(1005, 650, 9, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgb(0.75*L_, 0.75*L_, 0.7*L_); ctx.rectangle(855, 450, 160, 40); ctx.fill()
        ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(22); ctx.set_source_rgb(0.1, 0.1, 0.1)
        ctx.move_to(866, 478); ctx.show_text("RESTROOM")
    # ceiling + fluorescent tubes
    ctx.set_source_rgb(0.06*L_, 0.065*L_, 0.07*L_); ctx.move_to(-200, -200); ctx.line_to(W+200, -200); ctx.line_to(W+200, 300); ctx.line_to(-200, 300); ctx.close_path(); ctx.fill()
    for i, (tx, ty, tw_) in enumerate(((140, 120, 300), (640, 120, 300), (280, 240, 220), (600, 240, 220))):
        ctx.set_source_rgb(0.25+0.7*lit, 0.27+0.7*lit, 0.25+0.65*lit); ctx.rectangle(tx, ty, tw_, 16); ctx.fill()
        if lit > 0: glow(ctx, tx+tw_/2, ty+8, 260, (0.85, 1, 0.9), 0.2*lit)
    # floor
    ctx.set_source_rgb(0.08*L_, 0.085*L_, 0.08*L_); ctx.rectangle(-200, 860, W+400, 1200); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for k in range(8): yy = 860 + 40*k*k/2; ctx.move_to(-200, yy); ctx.line_to(W+200, yy); ctx.stroke()
    # aisles (shelves) left + middle, numbered
    for ax, aw, num in ((-40, 230, "3"), (330, 200, "4")):
        ctx.set_source_rgb(0.12*L_, 0.12*L_, 0.13*L_); ctx.rectangle(ax, 600, aw, 360); ctx.fill()
        for sy in range(640, 960, 70):
            ctx.set_source_rgb(0.04, 0.04, 0.045); ctx.rectangle(ax, sy, aw, 8); ctx.fill()
            r = random.Random(sy*7+ax)
            for bx in range(int(ax)+8, int(ax+aw)-20, 26):
                c = r.choice(((0.5, 0.15, 0.12), (0.2, 0.3, 0.5), (0.6, 0.5, 0.15), (0.2, 0.45, 0.25)))
                ctx.set_source_rgb(c[0]*L_, c[1]*L_, c[2]*L_); ctx.rectangle(bx, sy-50, 20, 48); ctx.fill()
        ctx.set_source_rgb(0.85*L_, 0.85*L_, 0.8*L_); ctx.rectangle(ax+aw/2-40, 540, 80, 54); ctx.fill()
        ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(40); ctx.set_source_rgb(0.1, 0.1, 0.1)
        ctx.move_to(ax+aw/2-13, 583); ctx.show_text(num)
    for fg in [g for g in (fig, fig2) if g and g.get("where") == "aisle"]:
        figure(ctx, 640, 1000, 0.75, facing="toward", smile=fg.get("smile", 0), eyeglow=fg.get("eyeglow", 0))
    for fg in [g for g in (fig, fig2) if g and g.get("where") == "counter"]:
        figure(ctx, 540, 1900, 2.6, facing="toward", smile=fg.get("smile", 0), eyeglow=fg.get("eyeglow", 0),
               face=fg.get("face", 0), cap=fg.get("cap", False), face_style=fg.get("face_style", "grin"))
    for fg in [g for g in (fig, fig2) if g and g.get("where") == "walk"]:  # walking from the restroom door (p=0) up to the counter (p=1)
        q = fg.get("p", 0); qq = q*q
        figure(ctx, 935 + (540-935)*q, 860 + (1900-860)*qq, 0.95 + (2.6-0.95)*qq, facing="toward", smile=fg.get("smile", 0),
               face=fg.get("face", 0), cap=fg.get("cap", False), walk=fg.get("walk", 0), rim=fg.get("rim"), face_style=fg.get("face_style", "grin"))
    # counter (foreground) + register
    ctx.set_source_rgb(0.16*L_, 0.11*L_, 0.08*L_); ctx.rectangle(-200, 1240, W+400, 800); ctx.fill()
    ctx.set_source_rgb(0.22*L_, 0.16*L_, 0.11*L_); ctx.rectangle(-200, 1240, W+400, 34); ctx.fill()
    ctx.set_source_rgb(0.05, 0.05, 0.06); rrect(ctx, 40, 1090, 260, 160, 12); ctx.fill()
    ctx.set_source_rgba(0.3, 0.9, 0.5, 0.8); ctx.rectangle(70, 1115, 200, 50); ctx.fill()
    ctx.set_source_rgb(0.92*L_+0.05, 0.9*L_+0.05, 0.75*L_+0.05); ctx.rectangle(110, 1180, 120, 60); ctx.fill()
    ctx.restore()

def rules_note(ctx, t, f, shown, flick=0.0):
    """Close-up of a handwritten note taped to the register. shown = list of (text, t0)."""
    bg(ctx, (0.03, 0.03, 0.035))
    ctx.set_source_rgb(0.06, 0.06, 0.07); rrect(ctx, 40, 200, 1000, 1500, 40); ctx.fill()
    ctx.save(); ctx.translate(W/2, 820); ctx.rotate(-0.025)
    lv = 1 - 0.6*flick
    ctx.set_source_rgb(0.86*lv, 0.82*lv, 0.68*lv); ctx.rectangle(-400, -520, 800, 1000); ctx.fill()
    ctx.set_source_rgba(0.75, 0.75, 0.7, 0.55); ctx.rectangle(-90, -555, 180, 70); ctx.fill()
    ctx.set_source_rgba(0.55, 0.6, 0.75, 0.35*lv); ctx.set_line_width(2)
    for yy in range(-360, 470, 62): ctx.move_to(-360, yy); ctx.line_to(360, yy); ctx.stroke()
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(54)
    ctx.set_source_rgb(0.12, 0.1, 0.1); ctx.move_to(-330, -420); ctx.show_text("NIGHT SHIFT RULES")
    ctx.set_font_size(44); y = -300
    for i, (txt, t0) in enumerate(shown):
        if t < t0: break
        frac = clamp((t-t0)/0.9); lines = wrap(ctx, txt, 680); n = sum(len(l) for l in lines); vis = int(frac*n); used = 0
        col = (0.6, 0.05, 0.05) if i == 2 else (0.12, 0.1, 0.12)
        for ln in lines:
            ctx.set_source_rgb(*col); ctx.move_to(-330, y); ctx.show_text(ln[:max(0, vis-used)]); used += len(ln); y += 62
        if i == 2 and frac >= 1:
            ctx.set_line_width(5); ctx.move_to(-330, y-50); ctx.line_to(300, y-46); ctx.stroke()
        y += 40
    ctx.restore()

def wall_phone(ctx, t, f, ring=False):
    bg(ctx, (0.04, 0.045, 0.045))
    ctx.set_source_rgb(0.09, 0.1, 0.095); ctx.rectangle(0, 0, W, H); ctx.fill()
    glow(ctx, W/2, 600, 700, (0.85, 1, 0.9), 0.12)
    if ring: shake(ctx, f, 6)
    ctx.set_source_rgb(0.55, 0.12, 0.1); rrect(ctx, 340, 420, 400, 620, 40); ctx.fill()
    ctx.set_source_rgb(0.4, 0.08, 0.07); rrect(ctx, 300, 380, 140, 520, 60); ctx.fill()
    ctx.set_source_rgb(0.2, 0.05, 0.05)
    for r_ in range(4):
        for c_ in range(3): ctx.arc(520+c_*70, 600+r_*80, 24, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.05, 0.05, 0.05); ctx.set_line_width(8)
    ctx.move_to(370, 900)
    for k in range(10): ctx.curve_to(340+(k%2)*60, 950+k*40, 400-(k%2)*60, 970+k*40, 370, 990+k*40)
    ctx.stroke()
    if ring and int(t*8) % 2 == 0:
        ctx.set_source_rgba(1, 0.9, 0.7, 0.7); ctx.set_line_width(7)
        for rr in (60, 100):
            ctx.arc(540, 700, 300+rr, -0.6, 0.6); ctx.stroke(); ctx.arc(540, 700, 300+rr, math.pi-0.6, math.pi+0.6); ctx.stroke()

def choice_card(ctx, t, f, a_t, b_t, cta_t, a_txt, b_txt, top="WHAT DO YOU DO?", part=2):
    bg(ctx, (0.01, 0.01, 0.015))
    glow(ctx, W/2, 500, 700, (0.7, 0.05, 0.05), 0.18)
    ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(80)
    tw = ctx.text_extents(top)[4]; jit = random.Random(int(t*30)).uniform(-3, 3)
    ctx.set_source_rgba(0.8, 0.05, 0.05, 0.7); ctx.move_to(W/2-tw/2+5+jit, 404); ctx.show_text(top)
    ctx.set_source_rgb(0.95, 0.92, 0.88); ctx.move_to(W/2-tw/2, 400); ctx.show_text(top)
    for i, (lab, txt, t0, col) in enumerate((("A", a_txt, a_t, (0.75, 0.12, 0.1)), ("B", b_txt, b_t, (0.15, 0.3, 0.6)))):
        p = ease((t-t0)/0.35)
        if p <= 0: continue
        y = 560 + i*340; ctx.save(); ctx.translate(W/2, y+130); s = 0.85+0.15*p; ctx.scale(s, s); ctx.translate(-W/2, -(y+130))
        ctx.set_source_rgba(0.12, 0.12, 0.14, p); rrect(ctx, 90, y, 900, 260, 40); ctx.fill()
        ctx.set_source_rgba(*col, p); rrect(ctx, 90, y, 200, 260, 40); ctx.fill(); ctx.rectangle(250, y, 40, 260); ctx.fill()
        ctx.set_font_size(130); ctx.set_source_rgba(1, 1, 1, p); tw = ctx.text_extents(lab)[4]; ctx.move_to(190-tw/2, y+178); ctx.show_text(lab)
        ctx.set_font_size(54); lines = wrap(ctx, txt, 640)
        for j, ln in enumerate(lines): ctx.move_to(330, y+130-(len(lines)-1)*35+j*70); ctx.show_text(ln)
        ctx.restore()
    p = ease((t-cta_t)/0.35)
    if p > 0:
        pulse = 0.85 + 0.15*abs(math.sin(t*4))
        ctx.set_font_size(66); txt = "COMMENT  A  OR  B"; tw = ctx.text_extents(txt)[4]
        ctx.set_source_rgba(1, 0.85*pulse, 0.3*pulse, p); ctx.move_to(W/2-tw/2, 1360); ctx.show_text(txt)
        ctx.set_font_size(46); txt = f"Part {part} follows the most-voted choice."; tw = ctx.text_extents(txt)[4]
        ctx.set_source_rgba(0.85, 0.83, 0.8, p); ctx.move_to(W/2-tw/2, 1450); ctx.show_text(txt)

def badge_close(ctx, t, f, t0=0.3):
    """Close-up of the counter: a police badge slid onto it by a dark hand."""
    bg(ctx, (0.03, 0.025, 0.02))
    ctx.set_source_rgb(0.18, 0.12, 0.08); ctx.rectangle(0, 500, W, 1420); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for yy in range(560, 1900, 90): ctx.move_to(0, yy); ctx.line_to(W, yy+20); ctx.stroke()
    glow(ctx, W/2, 300, 900, (0.85, 1, 0.9), 0.15)
    p = ease((t-t0)/0.6); bx = W/2 + 500*(1-p); by = 900
    # hand/sleeve sliding in from the right
    ctx.set_source_rgb(0.02, 0.02, 0.025)
    ctx.move_to(bx+120, by-110); ctx.line_to(W+300, by-210); ctx.line_to(W+300, by+190); ctx.line_to(bx+120, by+110); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(bx+150, by); ctx.scale(1.3, 1); ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.restore(); ctx.fill()
    # badge (shield + star)
    ctx.save(); ctx.translate(bx-60, by)
    glow(ctx, 0, 0, 260, (1, 0.85, 0.4), 0.25*p)
    ctx.set_source_rgb(0.78, 0.62, 0.25)
    ctx.move_to(0, -190); ctx.curve_to(70, -150, 130, -160, 160, -170); ctx.curve_to(170, -40, 150, 110, 0, 200)
    ctx.curve_to(-150, 110, -170, -40, -160, -170); ctx.curve_to(-130, -160, -70, -150, 0, -190); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(0.55, 0.42, 0.15); ctx.set_line_width(8)
    ctx.move_to(0, -160); ctx.curve_to(60, -125, 110, -135, 135, -142); ctx.curve_to(142, -35, 125, 90, 0, 168)
    ctx.curve_to(-125, 90, -142, -35, -135, -142); ctx.curve_to(-110, -135, -60, -125, 0, -160); ctx.close_path(); ctx.stroke()
    ctx.set_source_rgb(0.9, 0.78, 0.4)
    for k in range(10):
        r_ = 70 if k % 2 == 0 else 30; a_ = -math.pi/2 + k*math.pi/5
        (ctx.move_to if k == 0 else ctx.line_to)(r_*math.cos(a_), 10+r_*math.sin(a_))
    ctx.close_path(); ctx.fill()
    ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(34); ctx.set_source_rgb(0.35, 0.25, 0.08)
    tw = ctx.text_extents("POLICE")[4]; ctx.move_to(-tw/2, -95); ctx.show_text("POLICE")
    ctx.restore()

def time_card(ctx, t, f, text="ONE HOUR EARLIER\u2026"):
    """Rewind card: black, VHS-style rewind lines, big serif text."""
    bg(ctx, (0.01, 0.01, 0.012))
    r = random.Random(f)
    for k in range(14):
        y = r.uniform(0, H); ctx.set_source_rgba(0.8, 0.85, 0.9, r.uniform(0.03, 0.12)); ctx.rectangle(0, y, W, r.uniform(2, 10)); ctx.fill()
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(78)
    tw = ctx.text_extents(text)[4]
    if tw > 940: ctx.set_font_size(78*940/tw); tw = ctx.text_extents(text)[4]  # fit long cards
    jit = r.uniform(-4, 4)
    ctx.set_source_rgba(0.8, 0.05, 0.05, 0.6); ctx.move_to(W/2-tw/2+6+jit, 966); ctx.show_text(text)
    ctx.set_source_rgb(0.95, 0.93, 0.9); ctx.move_to(W/2-tw/2, 960); ctx.show_text(text)
    ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(40); ctx.set_source_rgba(0.9, 0.95, 0.9, 0.8)
    ctx.move_to(70, 200); ctx.show_text("\u25c0\u25c0 REW")

def hook_text(ctx, t, lines, y=330, size=72, t0=0.0, col=(1, 1, 1), hot=None):
    """Big on-screen hook text at the top (readable with sound off). lines: list of (text, color or None)."""
    a = clamp((t - t0)/0.15)
    if a <= 0: return
    ctx.save(); ctx.select_font_face(SERIF, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    yy = y
    for txt, c in lines:
        for ln in wrap(ctx, txt, 960):
            tw = ctx.text_extents(ln)[4]; x = W/2 - tw/2
            ctx.set_source_rgba(0, 0, 0, 0.9*a)
            for dx, dy in ((5, 5), (-3, 3), (3, -3), (0, 6)): ctx.move_to(x+dx, yy+dy); ctx.show_text(ln)
            ctx.set_source_rgba(*(c or col), a); ctx.move_to(x, yy); ctx.show_text(ln); yy += size*1.2
    ctx.restore()


# ---------- 2026-12-20 finales: backyard (The 3:17 Texts), rules note back side + end card ----------
def backyard(ctx, t, f, door_open=0.0, man=None, eyes_a=0.0, slam=0.0, prints=1.0, zoom=1.0, zc=(540, 900)):
    """POV hiding behind a shed in a snowy backyard at night, looking at the house's back door.
    man = dict(p=0..1 from the doorway toward the shed, beam=0..1 flashlight, a=1 alpha); eyes_a = eyes in the dark doorway."""
    bg(ctx, (0.02, 0.025, 0.05))
    ctx.save(); ctx.translate(*zc); ctx.scale(zoom, zoom); ctx.translate(-zc[0], -zc[1])
    g_ = cairo.LinearGradient(0, 0, 0, 700); g_.add_color_stop_rgb(0, 0.02, 0.03, 0.07); g_.add_color_stop_rgb(1, 0.06, 0.07, 0.12)
    ctx.set_source(g_); ctx.rectangle(-300, -300, W+600, 1000); ctx.fill()
    # house back wall + roof edge + window
    ctx.set_source_rgb(0.07, 0.07, 0.09); ctx.rectangle(280, 330, 900, 600); ctx.fill()
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.move_to(240, 340); ctx.line_to(1200, 340); ctx.line_to(1200, 290); ctx.line_to(280, 290); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(0.85, 0.88, 0.95); ctx.rectangle(240, 330, 960, 12); ctx.fill()   # snow on the gutter
    ctx.set_source_rgb(0.015, 0.015, 0.02); ctx.rectangle(860, 470, 200, 170); ctx.fill()
    ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.set_line_width(8); ctx.rectangle(860, 470, 200, 170); ctx.stroke(); ctx.move_to(960, 470); ctx.line_to(960, 640); ctx.stroke()
    # back door (open = black interior, faint kitchen glow)
    dx0, dy0, dw, dh = 560, 560, 180, 360
    ctx.set_source_rgb(0.005, 0.005, 0.01); ctx.rectangle(dx0, dy0, dw, dh); ctx.fill()
    if door_open > 0 and man:  # dim light from the house so the man's silhouette reads in the doorway
        glow(ctx, dx0+dw/2, dy0+dh*0.6, 200, (0.55, 0.6, 0.75), 0.35*door_open)
    if eyes_a > 0: eyes(ctx, 0.5, dx0+dw/2, dy0+120, eyes_a, s=0.8)
    op = clamp(door_open - slam)
    ctx.set_source_rgb(0.16, 0.12, 0.09)
    ctx.move_to(dx0, dy0); ctx.line_to(dx0+dw*(1-op), dy0+12*op); ctx.line_to(dx0+dw*(1-op), dy0+dh-12*op); ctx.line_to(dx0, dy0+dh); ctx.close_path(); ctx.fill()
    if op < 0.5: ctx.set_source_rgb(0.5, 0.45, 0.3); ctx.arc(dx0+dw*(1-op)-28, dy0+dh*0.55, 8, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.rectangle(dx0-20, dy0+dh, dw+40, 22); ctx.fill()  # step
    # snow ground
    g2 = cairo.LinearGradient(0, 920, 0, 1920); g2.add_color_stop_rgb(0, 0.42, 0.46, 0.56); g2.add_color_stop_rgb(1, 0.2, 0.22, 0.3)
    ctx.set_source(g2); ctx.rectangle(-300, 920, W+600, 1300); ctx.fill()
    # footprints from the door to the shed
    if prints > 0:
        for k in range(14):
            u = k/13; x = 650 + (330-650)*u + (18 if k % 2 else -18)*(0.4+u); y = 950 + (1780-950)*u**1.3; s = 0.5 + 1.6*u
            ctx.save(); ctx.translate(x, y); ctx.scale(s*1.0, s*0.45); ctx.set_source_rgba(0.12, 0.13, 0.2, 0.7*prints)
            ctx.arc(0, 0, 18, 0, 2*math.pi); ctx.fill(); ctx.restore()
    # the man with a flashlight
    if man and man.get("a", 1) > 0:
        p = man.get("p", 0); mx = 650 + (380-650)*p; my = 925 + (1350-925)*p; ms = 0.85 + 0.9*p
        bm = man.get("beam", 0)
        if bm > 0:
            hx, hy = mx + 60*ms, my - 200*ms; tx, ty = 650 + (330-650)*(0.4+0.5*p), 1200 + 500*p
            ctx.set_source_rgba(1, 0.97, 0.85, 0.16*bm)
            ctx.move_to(hx, hy); ctx.line_to(tx-170, ty); ctx.line_to(tx+170, ty+40); ctx.close_path(); ctx.fill()
            ctx.save(); ctx.translate(tx, ty+20); ctx.scale(1, 0.4); glow(ctx, 0, 0, 260, (1, 0.97, 0.85), 0.5*bm); ctx.restore()
        figure(ctx, mx, my, ms, facing="away", walk=man.get("walk", 0))
    # falling snow
    r_ = random.Random(7)
    ctx.set_source_rgba(0.9, 0.92, 1, 0.7)
    for k in range(90):
        x = (r_.uniform(-100, W+100) + 20*math.sin(t*0.8+k)) % (W+200) - 100; y = (r_.uniform(0, H) + t*90*r_.uniform(0.6, 1.4)) % H
        ctx.arc(x, y, r_.uniform(2, 5), 0, 2*math.pi); ctx.fill()
    ctx.restore()
    # shed edge in the foreground (we hide behind it)
    ctx.set_source_rgb(0.035, 0.028, 0.024); ctx.move_to(-10, 0); ctx.line_to(250, 0); ctx.line_to(300, 1920); ctx.line_to(-10, 1920); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(4)
    for xx in (60, 140, 220): ctx.move_to(xx, 0); ctx.line_to(xx + 35*xx/220, 1920); ctx.stroke()
    ctx.set_source_rgba(0.8, 0.85, 0.95, 0.5); ctx.set_line_width(5); ctx.move_to(250, 0); ctx.line_to(300, 1920); ctx.stroke()

def rules_back(ctx, t, f, t0, text="4. If it comes out, don't look at its face.", flip=0.0, extra=None):
    """The back of the rules note: one extra rule written in red, revealed as it's typed."""
    bg(ctx, (0.03, 0.03, 0.035))
    ctx.set_source_rgb(0.06, 0.06, 0.07); rrect(ctx, 40, 200, 1000, 1500, 40); ctx.fill()
    ctx.save(); ctx.translate(W/2, 820); ctx.rotate(0.02); ctx.scale(max(0.05, flip), 1)
    ctx.set_source_rgb(0.8, 0.76, 0.62); ctx.rectangle(-400, -520, 800, 1000); ctx.fill()
    ctx.set_source_rgba(0.75, 0.75, 0.7, 0.55); ctx.rectangle(-90, -555, 180, 70); ctx.fill()
    ctx.set_source_rgba(0.3, 0.25, 0.2, 0.15)
    for k in range(5): ctx.rectangle(-360, -330 + k*62, 640 - 90*k, 6); ctx.fill()  # front-side writing bleeding through
    ctx.select_font_face(SERIF, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    frac = clamp((t - t0)/1.6); lines = wrap(ctx, text, 680); n = sum(len(l) for l in lines); vis = int(frac*n); used = 0; y = -40
    for ln in lines:
        ctx.set_source_rgb(0.6, 0.04, 0.04); ctx.move_to(-330, y); ctx.show_text(ln[:max(0, vis-used)]); used += len(ln); y += 86
    if extra:  # (text, t0): a new rule in fresher, darker ink, typed below
        et, e0 = extra; fr = clamp((t - e0)/1.4); el = wrap(ctx, et, 680); en = sum(len(l) for l in el); ev = int(fr*en); eu = 0; y += 90
        for ln in el:
            ctx.set_source_rgb(0.25, 0.02, 0.02); ctx.move_to(-330, y); ctx.show_text(ln[:max(0, ev-eu)]); eu += len(ln); y += 86
    ctx.restore()

def end_card(ctx, t, t0, big="THE END", sub="New story tomorrow. Follow."):
    bg(ctx, (0, 0, 0))
    glow(ctx, W/2, 860, 600, (0.6, 0.03, 0.03), 0.15*clamp((t-t0)/0.6))
    a = clamp((t - t0)/0.5); b = clamp((t - t0 - 0.6)/0.5)
    ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(130)
    tw = ctx.text_extents(big)[4]; jit = random.Random(int(t*30)).uniform(-3, 3)
    ctx.set_source_rgba(0.8, 0.05, 0.05, 0.7*a); ctx.move_to(W/2-tw/2+7+jit, 907); ctx.show_text(big)
    ctx.set_source_rgba(0.95, 0.92, 0.88, a); ctx.move_to(W/2-tw/2, 900); ctx.show_text(big)
    ctx.set_font_size(56); tw = ctx.text_extents(sub)[4]
    ctx.set_source_rgba(0.9, 0.85, 0.8, b); ctx.move_to(W/2-tw/2, 1040); ctx.show_text(sub)

# ---------- scenes ----------
def title_card(ctx, t, a):
    if a <= 0: return
    ctx.save(); ctx.select_font_face(SERIF, 0, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(90)
    txt = "THE 3:17 TEXTS"; tw = ctx.text_extents(txt)[4]
    jit = random.Random(int(t*30)).uniform(-3, 3)
    ctx.set_source_rgba(0.8, 0.05, 0.05, a*0.6); ctx.move_to(W/2-tw/2+6+jit, 330+4); ctx.show_text(txt)
    ctx.set_source_rgba(0.95, 0.92, 0.88, a); ctx.move_to(W/2-tw/2, 330); ctx.show_text(txt)
    ctx.restore()

def S1(ctx, t, f):  # 0-6.5
    ctx.save(); z = 1 + 0.06*t/6.5; ctx.translate(W/2, 950); ctx.scale(z, z); ctx.translate(-W/2, -950)
    pulse = 0.6 + 0.4*abs(math.sin(t*3)) if t > 2.0 else 0.0
    bedroom(ctx, t, f, phone_on=pulse); ctx.restore()
    title_card(ctx, t, fade(t, 0.3, 6.3, 0.8))
    caption(ctx, "Every night at 3:17 AM, my phone lights up.", t, 1.6, 6.3)

def S2(ctx, t, f):  # 6.5-14.5 (8s)
    phone_close(ctx, t, f, [("You left the hallway light on.", 2.6)])
    caption(ctx, "One message. Unknown number.", t, 0.4, 3.4, y=1560, size=58)
    caption(ctx, "I live alone.", t, 4.8, 8.0, y=1560, size=70, typing=False, col=(0.95, 0.75, 0.7))

def S3(ctx, t, f):  # 14.5-21.5 (7s)
    lit = 0.0
    if 2.0 < t < 4.2:
        lit = 0.8 if random.Random(f).random() > 0.25 else 0.1
    elif t >= 4.2: lit = 0.0
    shake(ctx, f, 2)
    hallway(ctx, t, f, zoom=1 + 0.08*t/7, lit=lit)
    caption(ctx, "I checked. The hallway light was off.", t, 0.3, 2.3, y=1580, size=60)
    caption(ctx, "I turned it on. Nothing there.", t, 2.4, 4.4, y=1580, size=60)
    caption(ctx, "I turned it off and went back to bed.", t, 4.6, 7.0, y=1580, size=60)

def S4(ctx, t, f):  # 21.5-27.5 (6s)
    phone_close(ctx, t, f, [("You checked. Good.", 1.2), ("Now go to sleep.", 3.2)])
    caption(ctx, "The next night...", t, 0.2, 2.0, y=1560, size=60, italic=True)

def S5(ctx, t, f):  # 27.5-34.5 (7s)
    door_locks(ctx, t, f, [1.4, 2.6, 3.8])
    caption(ctx, "So I unplugged everything.", t, 0.2, 3.0, y=1640, size=60)
    caption(ctx, "I locked every door.", t, 3.2, 7.0, y=1640, size=60)

def S6(ctx, t, f):  # 34.5-41.5 (7s)
    on = 0.0 if t < 4.5 else (1.0 if random.Random(f).random() > 0.15 else 0.3)
    ctx.save(); z = 1 + 0.12*ease(t/7); ctx.translate(760, 948); ctx.scale(z, z); ctx.translate(-760, -948)
    shake(ctx, f, 6 if t > 4.5 else 0)
    bedroom(ctx, t, f, phone_on=on, clock=True); ctx.restore()
    caption(ctx, "3:17 AM. The phone was dead.", t, 0.4, 4.3)
    caption(ctx, "It lit up anyway.", t, 4.6, 7.0, col=(1, 0.6, 0.55), typing=False)

def S7(ctx, t, f):  # 41.5-46 (4.5s)
    g = 1 if t > 2.2 else 0
    if g: shake(ctx, f, 10)
    phone_close(ctx, t, f, [("Why did you lock me in?", 0.3)], glitch=g)
    if g and random.Random(f).random() > 0.6:
        ctx.set_source_rgba(0.7, 0, 0, 0.25); ctx.paint()

def S8(ctx, t, f):  # 46-52 (6s)
    hallway(ctx, t, f, zoom=1.0 + 0.5*ease(t/6), lit=0.0)
    eyes(ctx, t, W/2, 800, ease((t-0.8)/1.5), s=1.0 + 0.4*ease(t/6))
    caption(ctx, "I hadn't locked it out.", t, 0.6, 3.6, y=1580, size=58)
    caption(ctx, "I had locked it in. With me.", t, 3.8, 6.0, y=1580, size=58, col=(1, 0.55, 0.5), typing=False)

def S9(ctx, t, f):  # 52-55 end card
    bg(ctx, (0, 0, 0))
    a = fade(t, 0.2, 3.0, 0.5)
    ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(76)
    for txt, y, col in (("PART 2?", 860, (0.85, 0.08, 0.06)), ("Follow so you don't miss it.", 980, (0.9, 0.88, 0.85))):
        if y > 900: ctx.set_font_size(52)
        tw = ctx.text_extents(txt)[4]; ctx.set_source_rgba(*col, a); ctx.move_to(W/2-tw/2, y); ctx.show_text(txt)

SCENES = [("s1", S1, 6.5), ("s2", S2, 8.0), ("s3", S3, 7.0), ("s4", S4, 6.0), ("s5", S5, 7.0),
          ("s6", S6, 7.0), ("s7", S7, 4.5), ("s8", S8, 6.0), ("s9", S9, 3.0)]

def frame(fn, t, f):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.save(); fn(ctx, t, f); ctx.restore()
    vignette(ctx); grain(ctx, f)
    # fade from/to black at scene edges handled by caller
    return surf

def render_scene(name, fn, dur, out, fade_in=True, fade_out=True):
    n = int(round(dur*FPS)); tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        s = frame(fn, t, i + hash(name) % 1000)
        # quick dip to black at scene boundaries
        d = min(clamp(t/0.25) if fade_in else 1.0, clamp((dur - t)/0.25) if fade_out else 1.0)
        if d < 1:
            c = cairo.Context(s); c.set_source_rgba(0, 0, 0, 1-d); c.paint()
        s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        for name, fn, t in [(n, f, float(x)) for n, f, x in [a.split(":") and (a.split(":")[0], dict((s[0], s[1]) for s in SCENES)[a.split(":")[0]], a.split(":")[1]) for a in sys.argv[2:]]]:
            frame(fn, t, 3).write_to_png(f"still_{name}_{t}.png")
    else:
        sel = sys.argv[2:]
        for name, fn, dur in SCENES:
            if name in sel: render_scene(name, fn, dur, f"{name}.mp4")
