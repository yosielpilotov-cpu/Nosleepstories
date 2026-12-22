# Detailed drawings for "One Stop Closer" (2026-12-22). The user asked for elaborate backgrounds and detailed faces,
# so this series does NOT use the flat silhouettes of render.py: layered morning street (wooden houses, lit windows,
# bare trees, power lines, wet asphalt with reflections), a glass bus shelter, and a painted human face for the man.
# Everything is vector (cairo), so close-ups stay sharp. All scenes are drawn in "world" coordinates (1080x1920) and
# then framed with a camera transform (zoom on a point), like a real lens.
import math, random
from render import cairo
from render import W, H, SERIF, MONO, clamp, ease, glow, rrect, wrap

def lin(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops: (g.add_color_stop_rgba if len(c) == 4 else g.add_color_stop_rgb)(o, *c)
    return g

def rad(cx, cy, r0, r1, stops, fx=None, fy=None):
    g = cairo.RadialGradient(fx if fx is not None else cx, fy if fy is not None else cy, r0, cx, cy, r1)
    for o, c in stops: (g.add_color_stop_rgba if len(c) == 4 else g.add_color_stop_rgb)(o, *c)
    return g

def ell(ctx, cx, cy, rx, ry):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()

def mix(a, b, k): return tuple(a[i] + (b[i]-a[i])*k for i in range(3))

# ---------------------------------------------------------------- the man
SKIN, SKIN_D, SKIN_DD = (0.88, 0.80, 0.73), (0.68, 0.58, 0.53), (0.38, 0.30, 0.30)   # pale but human
EYE_OPEN = 1.5  # how wide the lids are held open (1 = relaxed); the user wants a wide, unblinking stare
UNCANNY = 0.5   # 0 = ordinary man, 1 = the inhuman version the user asked for (eyes too big and wide apart, pinpoint pupils, grin to the cheekbones)
COAT, COAT_D = (0.30, 0.29, 0.27), (0.16, 0.155, 0.15)

def man_head(ctx, cx, cy, R, look_up=1.0, smile=1.0, blink=0.0, tilt=0.0, uc=None):
    """Painted head of the smiling man. (cx,cy) = centre of the face, R = half face width.
    look_up: irises pushed to the top of the eyes (he stares up at your window). smile 0..1: how far the grin stretches."""
    u = R/40.0; uc = UNCANNY if uc is None else uc
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(tilt + 0.11*uc)   # head cocked to one side
    # neck + shadow under the jaw
    ctx.set_source(lin(ctx, 0, 30*u, 0, 75*u, [(0, SKIN_D), (1, SKIN_DD)])); ctx.rectangle(-17*u, 25*u, 34*u, 50*u); ctx.fill()
    # ears
    for sd in (-1, 1):
        ell(ctx, sd*39*u, 2*u, 8*u, 14*u); ctx.set_source_rgb(*SKIN_D); ctx.fill()
        ell(ctx, sd*40*u, 2*u, 4*u, 9*u); ctx.set_source_rgba(*SKIN_DD, 0.6); ctx.fill()
    # skull / face shape: long, gaunt, narrow chin
    ctx.move_to(0, -56*u)
    ctx.curve_to(26*u, -56*u, 40*u, -38*u, 39*u, -10*u); ctx.curve_to(38*u, 14*u, 30*u, 34*u, 16*u, 46*u)
    ctx.curve_to(8*u, 52*u, -8*u, 52*u, -16*u, 46*u); ctx.curve_to(-30*u, 34*u, -38*u, 14*u, -39*u, -10*u)
    ctx.curve_to(-40*u, -38*u, -26*u, -56*u, 0, -56*u); ctx.close_path()
    ctx.save(); ctx.clip_preserve()
    ctx.set_source(rad(-10*u, -14*u, 4*u, 62*u, [(0, mix(SKIN, (1, 1, 1), 0.08)), (0.55, SKIN), (0.85, SKIN_D), (1, SKIN_DD)])); ctx.fill()
    # cool ambient from the overcast sky on the right side
    ctx.set_source(lin(ctx, -40*u, 0, 40*u, 0, [(0, (0, 0, 0, 0)), (1, (0.35, 0.45, 0.6, 0.18))])); ctx.paint()
    # hollow cheeks + temples + jaw shadow
    for sd in (-1, 1):
        ell(ctx, sd*26*u, 18*u, 9*u, 15*u); ctx.set_source(rad(sd*26*u, 18*u, 0, 15*u, [(0, (*SKIN_DD, 0.45)), (1, (*SKIN_DD, 0))])); ctx.fill()
        ell(ctx, sd*35*u, -22*u, 7*u, 14*u); ctx.set_source(rad(sd*35*u, -22*u, 0, 14*u, [(0, (*SKIN_DD, 0.35)), (1, (*SKIN_DD, 0))])); ctx.fill()
    ctx.set_source(lin(ctx, 0, 30*u, 0, 52*u, [(0, (0, 0, 0, 0)), (1, (*SKIN_DD, 0.5))])); ctx.rectangle(-40*u, 30*u, 80*u, 24*u); ctx.fill()
    # stubble
    r = random.Random(11); ctx.set_source_rgba(0.25, 0.22, 0.2, 0.22)
    for _ in range(int(260)):
        a = r.uniform(0.05, 0.95)*math.pi; rr = r.uniform(26, 47)*u
        x, y = math.cos(a)*rr*0.75, 8*u + math.sin(a)*rr*0.85
        if y > 20*u: ctx.arc(x, y, 0.55*u, 0, 2*math.pi); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*SKIN_DD, 0.5); ctx.set_line_width(1.2*u); ctx.stroke()
    # thin combed hair, receding
    ctx.move_to(-38*u, -14*u); ctx.curve_to(-42*u, -50*u, -20*u, -62*u, 4*u, -60*u); ctx.curve_to(28*u, -60*u, 42*u, -44*u, 38*u, -14*u)
    ctx.curve_to(34*u, -34*u, 24*u, -44*u, 10*u, -44*u); ctx.curve_to(-4*u, -48*u, -20*u, -44*u, -30*u, -34*u); ctx.curve_to(-34*u, -28*u, -36*u, -22*u, -38*u, -14*u)
    ctx.close_path(); ctx.set_source(lin(ctx, 0, -62*u, 0, -20*u, [(0, (0.2, 0.19, 0.18)), (1, (0.33, 0.31, 0.29))])); ctx.save(); ctx.clip_preserve(); ctx.fill()
    ctx.set_source_rgba(0.55, 0.53, 0.5, 0.45); ctx.set_line_width(0.8*u)
    for k in range(9):  # comb lines
        x0 = -30*u + k*7*u; ctx.move_to(x0, -40*u - (k % 3)*2*u); ctx.curve_to(x0 + 6*u, -55*u, x0 + 16*u, -56*u, x0 + 24*u, -52*u); ctx.stroke()
    ctx.restore()
    # forehead wrinkles (brows are raised, too calm)
    ctx.set_source_rgba(*SKIN_DD, 0.35); ctx.set_line_width(0.9*u)
    for k in range(3):
        y = -38*u + k*3.8*u; ctx.move_to(-20*u, y + 2*u); ctx.curve_to(-8*u, y - 2*u, 8*u, y - 2*u, 20*u, y + 2*u); ctx.stroke()
    # eyes
    for sd in (-1, 1):
        ex, ey = sd*(15 + 3.5*uc)*u, -8*u; es = 1 + 0.3*uc; ev = es*EYE_OPEN; dv = (EYE_OPEN - 1)*7*u
        ell(ctx, ex, ey + 1*u, (12 + 4*uc)*u, (8 + 4*uc)*u + dv); ctx.set_source(rad(ex, ey, 0, (13 + 5*uc)*u, [(0, (0.22, 0.15, 0.18, 0.55 + 0.3*uc)), (1, (*SKIN_DD, 0))])); ctx.fill()   # sunken, bruised socket
        ctx.save()
        ctx.move_to(ex - 10*es*u, ey); ctx.curve_to(ex - 4*es*u, ey - 7.5*ev*u, ex + 4*es*u, ey - 7.5*ev*u, ex + 10*es*u, ey)
        ctx.curve_to(ex + 4*es*u, ey + 7*ev*u, ex - 4*es*u, ey + 7*ev*u, ex - 10*es*u, ey); ctx.close_path(); ctx.clip_preserve()
        ctx.set_source(rad(ex, ey, 0, 9*u, [(0, (0.95, 0.93, 0.88)), (1, (0.78, 0.7, 0.66))])); ctx.fill()
        iy = ey + 1.0*u - 4.6*u*look_up; ix = ex - sd*0.6*u
        ir_ = 4.4*u*(1 - 0.15*uc); icol = mix((0.42, 0.36, 0.25), (0.72, 0.74, 0.7), uc)
        ctx.set_source(rad(ix, iy, 0.5*u, ir_, [(0, icol), (0.75, mix(icol, (0.3, 0.3, 0.3), 0.4)), (1, (0.15, 0.15, 0.15))])); ctx.arc(ix, iy, ir_, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgb(0.02, 0.02, 0.02); ctx.arc(ix, iy, 1.9*u*(1 - 0.55*uc), 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(ix - 1.3*u, iy - 1.2*u, 0.9*u, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(0.4, 0.3, 0.28, 0.3*(1 - uc)); ctx.rectangle(ex - 11*u, ey - 8*u, 22*u, 1.5*u + 8*u*blink); ctx.fill()   # upper lid shadow / blink
        ctx.restore()
        ctx.set_source_rgba(0.18, 0.13, 0.12, 0.85); ctx.set_line_width(1.3*u)   # lid line
        ctx.move_to(ex - 10.5*es*u, ey); ctx.curve_to(ex - 4*es*u, ey - 8*ev*u, ex + 4*es*u, ey - 8*ev*u, ex + 10.5*es*u, ey); ctx.stroke()
        ctx.set_source_rgba(0.35, 0.2, 0.2, 0.6); ctx.set_line_width(0.9*u); ctx.move_to(ex - 10*es*u, ey); ctx.curve_to(ex - 4*es*u, ey + 7.2*ev*u, ex + 4*es*u, ey + 7.2*ev*u, ex + 10*es*u, ey); ctx.stroke()   # lower lid
        ctx.set_source_rgba(*SKIN_DD, 0.5); ctx.set_line_width(0.8*u)             # bags under the eyes
        ctx.move_to(ex - 7*u, ey + 6.5*u + dv); ctx.curve_to(ex - 2*u, ey + 9.5*u + dv, ex + 3*u, ey + 9.5*u + dv, ex + 8*u, ey + 6*u + dv); ctx.stroke()
        ctx.set_source_rgb(0.24, 0.22, 0.2); ctx.set_line_width(2.2*u)             # thin raised brows
        ctx.move_to(ex - sd*8*u, ey - 11*u - dv); ctx.curve_to(ex - sd*2*u, ey - 15.5*u - dv, ex + sd*5*u, ey - 16*u - dv, ex + sd*11*u, ey - 12*u - dv*0.8); ctx.stroke()
    # nose
    ctx.set_source_rgba(*SKIN_DD, 0.45); ctx.set_line_width(1.4*u)
    ctx.move_to(-3*u, -6*u); ctx.curve_to(-4*u, 4*u, -6*u, 10*u, -7*u, 13*u); ctx.stroke()
    ell(ctx, 0, 14*u, 8*u, 4*u); ctx.set_source(rad(0, 12*u, 0, 8*u, [(0, (*SKIN, 1)), (1, (*SKIN_D, 0.6))])); ctx.fill()
    for sd in (-1, 1): ell(ctx, sd*3.6*u, 15.5*u, 2*u, 1.1*u); ctx.set_source_rgba(0.25, 0.15, 0.14, 0.8); ctx.fill()
    # the smile: closed lips stretched far too wide, deep folds
    w = 15*u + (9 + 11*uc)*u*smile; lift = 3*u + (6 + 7*uc)*u*smile; my = 27*u
    ctx.set_source_rgba(*SKIN_DD, 0.55); ctx.set_line_width(1.2*u)
    for sd in (-1, 1):   # nasolabial folds
        if uc > 0.3:   # cheeks bunched up above the grin (kept inside the face)
            ctx.set_source_rgba(*SKIN_DD, 0.22); ctx.set_line_width(1.0*u); ctx.move_to(sd*9*u, 14*u); ctx.curve_to(sd*13*u, 15*u, sd*18*u, 13*u, sd*22*u, 9*u); ctx.stroke()
        else:
            ctx.move_to(sd*7*u, 15*u); ctx.curve_to(sd*(w*0.9), 18*u, sd*(w + 2*u), my - 4*u, sd*(w + 3*u), my + 4*u); ctx.stroke()
    ctx.move_to(-w, my - lift); ctx.curve_to(-w*0.5, my + 3*u, w*0.5, my + 3*u, w, my - lift)
    ctx.curve_to(w*0.5, my + 7*u, -w*0.5, my + 7*u, -w, my - lift); ctx.close_path()
    ctx.set_source(lin(ctx, 0, my - 2*u, 0, my + 7*u, [(0, (0.62, 0.38, 0.36)), (1, (0.5, 0.3, 0.29))])); ctx.fill()
    if uc > 0:   # lips parted: a dark gap packed with too many small teeth
        ctx.save(); ctx.move_to(-w*0.97, my - lift + 0.5*u); ctx.curve_to(-w*0.5, my + 1.5*u, w*0.5, my + 1.5*u, w*0.97, my - lift + 0.5*u)
        ctx.curve_to(w*0.5, my + 9*u*uc + 1*u, -w*0.5, my + 9*u*uc + 1*u, -w*0.97, my - lift + 0.5*u); ctx.close_path()
        ctx.set_source_rgb(0.12, 0.04, 0.05); ctx.fill_preserve(); ctx.clip()
        for k in range(-14, 15):
            xx = k*w/14.5; yy = my - lift*(abs(xx)/w)**2 + 1.2*u
            ctx.set_source_rgb(0.9, 0.87, 0.78); rrect(ctx, xx - 1.05*w/14.5*0.8, yy - 2.2*u, 1.7*w/14.5*0.8, 3.2*u, 0.6*u); ctx.fill()
            ctx.set_source_rgb(0.8, 0.76, 0.66); rrect(ctx, xx - 1.05*w/14.5*0.8, yy + 4.2*u, 1.7*w/14.5*0.8, 3.0*u, 0.6*u); ctx.fill()
        ctx.restore()
    ctx.set_source_rgb(0.2, 0.08, 0.08); ctx.set_line_width(1.4*u)
    ctx.move_to(-w, my - lift); ctx.curve_to(-w*0.5, my + 3*u, w*0.5, my + 3*u, w, my - lift); ctx.stroke()
    for sd in (-1, 1):   # dimples at the corners
        ctx.set_source_rgba(*SKIN_DD, 0.7); ctx.set_line_width(1.2*u); ctx.move_to(sd*(w + 0.5*u), my - lift - 3*u); ctx.curve_to(sd*(w + 2.5*u), my - lift, sd*(w + 2*u), my - lift + 3*u, sd*(w + 0.5*u), my - lift + 4*u); ctx.stroke()
    ctx.restore()

def man(ctx, x, y, h, look_up=1.0, smile=1.0, wave=0.0, detail=True, turn=0.0):
    """Full figure, feet at (x,y), height h: an ordinary commuter in a long grey coat. Head drawn with man_head."""
    u = h/400.0
    ctx.save(); ctx.translate(x, y)
    ell(ctx, 0, 0, 60*u, 9*u); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()              # contact shadow on the wet pavement
    for sd in (-1, 1):                                                                      # trousers + shoes
        ctx.set_source_rgb(0.12, 0.12, 0.13); ctx.rectangle(sd*6*u - (16*u if sd < 0 else 0), -150*u, 16*u, 145*u); ctx.fill()
        ell(ctx, sd*15*u, -4*u, 15*u, 6*u); ctx.set_source_rgb(0.05, 0.05, 0.05); ctx.fill()
    # long coat
    ctx.move_to(-48*u, -315*u); ctx.curve_to(-58*u, -250*u, -52*u, -160*u, -50*u, -112*u); ctx.line_to(50*u, -112*u)
    ctx.curve_to(52*u, -160*u, 58*u, -250*u, 48*u, -315*u); ctx.curve_to(30*u, -330*u, -30*u, -330*u, -48*u, -315*u); ctx.close_path()
    ctx.set_source(lin(ctx, -55*u, 0, 55*u, 0, [(0, COAT_D), (0.35, COAT), (0.7, mix(COAT, (0.5, 0.55, 0.6), 0.15)), (1, COAT_D)])); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(1.5*u); ctx.move_to(0, -300*u); ctx.line_to(2*u, -112*u); ctx.stroke()   # front opening
    for k in range(3): ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.arc(-6*u, -270*u + k*45*u, 2.6*u, 0, 2*math.pi); ctx.fill()
    # lapels + shirt + tie
    ctx.set_source_rgb(0.85, 0.84, 0.8); ctx.move_to(-12*u, -322*u); ctx.line_to(12*u, -322*u); ctx.line_to(0, -290*u); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(0.18, 0.1, 0.1); ctx.move_to(-3*u, -318*u); ctx.line_to(3*u, -318*u); ctx.line_to(4*u, -292*u); ctx.line_to(0, -286*u); ctx.line_to(-4*u, -292*u); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        ctx.set_source(lin(ctx, 0, -330*u, 0, -270*u, [(0, mix(COAT, (1, 1, 1), 0.1)), (1, COAT_D)]))
        ctx.move_to(sd*12*u, -326*u); ctx.line_to(sd*30*u, -322*u); ctx.line_to(sd*14*u, -262*u); ctx.line_to(sd*2*u, -290*u); ctx.close_path(); ctx.fill()
    # arms (right arm can wave)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd*48*u, -310*u)
        a = -sd*0.05
        if sd > 0 and wave > 0: a = -2.5*ease(wave) + 0.25*math.sin(wave*14)*ease(wave)
        ctx.rotate(a)
        ctx.set_source(lin(ctx, -12*u, 0, 12*u, 0, [(0, COAT_D), (0.5, COAT), (1, COAT_D)])); rrect(ctx, -12*u, 0, 24*u, 175*u, 11*u); ctx.fill()
        ell(ctx, 0, 186*u, 9*u, 13*u); ctx.set_source_rgb(*SKIN_D); ctx.fill()                       # pale hand
        ctx.set_source_rgba(*SKIN_DD, 0.6); ctx.set_line_width(0.8*u)
        for k in (-1, 0, 1): ctx.move_to(k*3.5*u, 186*u); ctx.line_to(k*3.5*u, 197*u); ctx.stroke()
        ctx.restore()
    # head (slightly tilted back, looking up)
    R = 31*u
    if detail: man_head(ctx, 0 + turn*8*u, -362*u, R, look_up=look_up, smile=smile, tilt=-0.04 + turn*0.1)
    else:
        ell(ctx, 0, -362*u, R*0.95, R*1.3); ctx.set_source_rgb(*SKIN_D); ctx.fill()
    ctx.restore()

def head_pos(x, y, h):  # where man() puts the face centre
    return x, y - 362*h/400.0

# ---------------------------------------------------------------- the street
def sky(ctx, t):
    ctx.set_source(lin(ctx, 0, 0, 0, 900, [(0, (0.17, 0.2, 0.26)), (0.55, (0.36, 0.39, 0.45)), (0.85, (0.55, 0.52, 0.53)), (1, (0.62, 0.56, 0.55))]))
    ctx.rectangle(-2400, -1200, 5600, 2200); ctx.fill()
    r = random.Random(3)   # soft overcast cloud bands drifting
    for k in range(26):
        y = r.uniform(-300, 600); x = ((r.uniform(0, 4600) + t*6*(1 + k % 3)) % 4600) - 1900
        ell(ctx, x, y, r.uniform(260, 520), r.uniform(30, 70)); ctx.set_source_rgba(0.7, 0.72, 0.76, r.uniform(0.05, 0.12)); ctx.fill()

def tree(ctx, x, y, h, seed, col=(0.1, 0.1, 0.11)):
    r = random.Random(seed); ctx.set_source_rgb(*col); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    def br(x0, y0, ang, ln, w, d):
        x1, y1 = x0 + math.cos(ang)*ln, y0 + math.sin(ang)*ln
        ctx.set_line_width(w); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
        if d == 0: return
        for k in range(2 + (r.random() > 0.6)):
            br(x1, y1, ang + r.uniform(-0.65, 0.65), ln*r.uniform(0.6, 0.78), w*0.66, d - 1)
    br(x, y, -math.pi/2 + r.uniform(-0.08, 0.08), h*0.35, h*0.035, 6)

def house(ctx, x, y, w, h, seed, lit=0.5, t=0.0):
    """Two-storey wooden house, base at y. Siding, gable roof, chimney, windows (some lit, curtains), porch."""
    r = random.Random(seed)
    base = r.choice(((0.42, 0.45, 0.5), (0.5, 0.45, 0.4), (0.38, 0.42, 0.4), (0.52, 0.5, 0.48), (0.45, 0.38, 0.36)))
    body = mix(base, (0.25, 0.28, 0.34), 0.35)
    ctx.set_source(lin(ctx, x, 0, x + w, 0, [(0, mix(body, (0, 0, 0), 0.25)), (0.5, body), (1, mix(body, (0, 0, 0), 0.15))])); ctx.rectangle(x, y - h, w, h); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(1.2)
    for yy in range(int(y - h) + 10, int(y), 11): ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.stroke()   # siding
    rh = w*0.38   # gable roof
    ctx.move_to(x - 14, y - h); ctx.line_to(x + w/2, y - h - rh); ctx.line_to(x + w + 14, y - h); ctx.close_path()
    ctx.set_source(lin(ctx, 0, y - h - rh, 0, y - h, [(0, (0.14, 0.13, 0.14)), (1, (0.22, 0.2, 0.2))])); ctx.fill()
    ctx.set_source_rgba(0.9, 0.9, 0.95, 0.12); ctx.set_line_width(3); ctx.move_to(x - 14, y - h); ctx.line_to(x + w/2, y - h - rh); ctx.stroke()
    cx = x + w*r.uniform(0.62, 0.78); ctx.set_source_rgb(0.25, 0.17, 0.15); ctx.rectangle(cx, y - h - rh*0.85, w*0.08, rh*0.5); ctx.fill()   # chimney
    for k in range(4):  # chimney smoke
        sx = cx + w*0.04 + math.sin(t*0.8 + k)*8 + k*10; sy = y - h - rh*0.9 - k*28 - (t*14 % 28)
        ell(ctx, sx, sy, 14 + k*6, 9 + k*4); ctx.set_source_rgba(0.75, 0.75, 0.78, 0.08); ctx.fill()
    ww, wh = w*0.17, h*0.2   # windows: 2 rows
    for row in range(2):
        for col in range(3):
            if row == 1 and col == 1: continue   # door goes here
            wx = x + w*(0.12 + col*0.31); wy = y - h + h*(0.16 + row*0.46)
            on = r.random() < lit
            ctx.set_source_rgb(0.85, 0.85, 0.82); ctx.rectangle(wx - 5, wy - 5, ww + 10, wh + 10); ctx.fill()   # white trim
            if on:
                ctx.set_source(rad(wx + ww/2, wy + wh/2, 2, ww, [(0, (1, 0.86, 0.55)), (1, (0.75, 0.52, 0.3))]))
            else:
                ctx.set_source(lin(ctx, 0, wy, 0, wy + wh, [(0, (0.3, 0.34, 0.4)), (1, (0.12, 0.13, 0.16))]))
            ctx.rectangle(wx, wy, ww, wh); ctx.fill()
            if on:
                glow(ctx, wx + ww/2, wy + wh/2, ww*1.4, (1, 0.8, 0.5), 0.12)
                ctx.set_source_rgba(0.7, 0.4, 0.3, 0.55); ctx.rectangle(wx, wy, ww*0.22, wh); ctx.fill(); ctx.rectangle(wx + ww*0.78, wy, ww*0.22, wh); ctx.fill()
            else:
                ctx.set_source_rgba(0.8, 0.85, 0.95, 0.15); ctx.move_to(wx, wy + wh*0.7); ctx.line_to(wx + ww*0.6, wy); ctx.line_to(wx + ww*0.8, wy); ctx.line_to(wx, wy + wh); ctx.close_path(); ctx.fill()
            ctx.set_source_rgb(0.85, 0.85, 0.82); ctx.rectangle(wx + ww/2 - 2, wy, 4, wh); ctx.fill(); ctx.rectangle(wx, wy + wh/2 - 2, ww, 4); ctx.fill()
    dx = x + w*0.43; dw = w*0.14; dh = h*0.34   # door + steps + porch light
    ctx.set_source_rgb(*r.choice(((0.35, 0.1, 0.1), (0.12, 0.2, 0.3), (0.1, 0.1, 0.1)))); ctx.rectangle(dx, y - dh, dw, dh); ctx.fill()
    ctx.set_source_rgb(0.75, 0.65, 0.3); ctx.arc(dx + dw*0.8, y - dh*0.5, 2.5, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.4, 0.4, 0.42)
    for k in range(3): ctx.rectangle(dx - 8 - k*6, y - 8*k - 8, dw + 16 + k*12, 8); ctx.fill()
    if r.random() < 0.6: glow(ctx, dx + dw + 14, y - dh - 6, 40, (1, 0.85, 0.55), 0.35); ctx.set_source_rgb(1, 0.9, 0.7); ctx.arc(dx + dw + 14, y - dh - 6, 4, 0, 2*math.pi); ctx.fill()

def shelter(ctx, x, y, w=330, h=250, stop="9", lit=1.0, scratch=True):
    """Glass bus shelter on the far sidewalk, base at y, left edge x. Lit ad panel on the right, bench, route sign."""
    ctx.set_source_rgb(0.15, 0.16, 0.17)
    for px in (x, x + w): ctx.rectangle(px - 5, y - h, 10, h); ctx.fill()          # posts
    ctx.set_source(lin(ctx, 0, y - h - 20, 0, y - h + 6, [(0, (0.3, 0.31, 0.33)), (1, (0.12, 0.12, 0.13))])); ctx.rectangle(x - 22, y - h - 18, w + 44, 24); ctx.fill()   # roof
    ctx.set_source_rgba(0.75, 0.82, 0.9, 0.13); ctx.rectangle(x + 5, y - h + 6, w - 90, h - 40); ctx.fill()   # back glass
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(4)
    for k in range(3): ctx.move_to(x + 20 + k*70, y - 40); ctx.line_to(x + 70 + k*70, y - h + 12); ctx.stroke()   # reflections
    if scratch:  # the scratched warning (far: just pale marks)
        ctx.set_source_rgba(0.9, 0.9, 0.95, 0.35); ctx.set_line_width(1.5); r = random.Random(4)
        for k in range(18): xx = x + 40 + k*7; ctx.move_to(xx, y - h*0.6 + r.uniform(-4, 4)); ctx.line_to(xx + 5, y - h*0.6 + r.uniform(-8, 8)); ctx.stroke()
    ax = x + w - 85   # ad panel, lit
    ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.rectangle(ax - 6, y - h + 2, 86, h - 30); ctx.fill()
    ctx.set_source(lin(ctx, 0, y - h, 0, y - 30, [(0, (0.85*lit, 0.88*lit, 0.9*lit)), (1, (0.6*lit, 0.65*lit, 0.72*lit))])); ctx.rectangle(ax, y - h + 8, 74, h - 44); ctx.fill()
    glow(ctx, ax + 37, y - h/2, 120, (0.8, 0.9, 1), 0.18*lit)
    ctx.set_source_rgba(0.3, 0.3, 0.4, 0.5); ell(ctx, ax + 37, y - h*0.6, 20, 26); ctx.fill(); ctx.rectangle(ax + 15, y - h*0.38, 44, 6); ctx.fill()   # vague poster
    ctx.set_source_rgb(0.2, 0.2, 0.21); ctx.rectangle(x + 30, y - 62, w - 140, 10); ctx.fill(); ctx.rectangle(x + 40, y - 52, 8, 52); ctx.fill(); ctx.rectangle(x + w - 120, y - 52, 8, 52); ctx.fill()   # bench
    sx = x - 50   # route sign pole
    ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.rectangle(sx - 3, y - h - 40, 6, h + 40); ctx.fill()
    ctx.set_source_rgb(0.1, 0.35, 0.6); rrect(ctx, sx - 30, y - h - 80, 60, 80, 8); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.arc(sx, y - h - 52, 20, 0, 2*math.pi); ctx.fill()
    ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(26); ctx.set_source_rgb(0.1, 0.35, 0.6)
    tw = ctx.text_extents(stop)[4]; ctx.move_to(sx - tw/2, y - h - 42); ctx.show_text(stop)
    ctx.set_font_size(13); ctx.set_source_rgb(1, 1, 1); ctx.move_to(sx - 20, y - h - 12); ctx.show_text("BUS")

def lamp(ctx, x, y):
    """Street lamp still on in the grey morning, with its halo."""
    ctx.set_source(lin(ctx, x - 6, 0, x + 6, 0, [(0, (0.1, 0.11, 0.12)), (0.5, (0.27, 0.29, 0.31)), (1, (0.1, 0.11, 0.12))])); ctx.rectangle(x - 5, y - 520, 10, 520); ctx.fill(); ctx.rectangle(x - 11, y - 60, 22, 60); ctx.fill()
    ctx.set_source_rgb(0.18, 0.19, 0.2); ctx.set_line_width(8); ctx.move_to(x, y - 516); ctx.curve_to(x + 10, y - 556, x + 50, y - 560, x + 84, y - 552); ctx.stroke()
    rrect(ctx, x + 66, y - 562, 58, 16, 7); ctx.fill(); ctx.set_source_rgb(1, 0.9, 0.68); ell(ctx, x + 95, y - 544, 22, 5); ctx.fill(); glow(ctx, x + 95, y - 540, 210, (1, 0.82, 0.5), 0.3)

def car(ctx, x, y, seed):
    """Parked car in profile, wheels on y: shaded body, chrome line, glass with sky reflection, wet highlights."""
    r = random.Random(seed*31 + 5); col = ((0.34, 0.12, 0.12), (0.15, 0.22, 0.34), (0.38, 0.39, 0.41), (0.12, 0.13, 0.14), (0.22, 0.3, 0.26), (0.52, 0.5, 0.44))[seed % 6]
    ctx.save(); ctx.translate(x, y)
    if r.random() < 0.5: ctx.translate(310, 0); ctx.scale(-1, 1)
    ell(ctx, 155, 2, 165, 10); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
    ctx.move_to(8, -22); ctx.curve_to(2, -50, 8, -62, 32, -66); ctx.line_to(78, -72); ctx.curve_to(102, -100, 118, -110, 142, -111); ctx.line_to(196, -110); ctx.curve_to(222, -108, 238, -90, 254, -70)
    ctx.curve_to(286, -66, 304, -58, 305, -40); ctx.line_to(304, -20); ctx.line_to(8, -18); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -112, 0, -15, [(0, mix(col, (0.8, 0.86, 0.95), 0.45)), (0.4, col), (0.62, mix(col, (1, 1, 1), 0.14)), (1, mix(col, (0, 0, 0), 0.6))])); ctx.fill()
    for pts in (((92, -72), (116, -99), (150, -102), (150, -72)), ((158, -72), (158, -102), (196, -101), (232, -72))):
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); ctx.set_source(lin(ctx, 0, -102, 0, -72, [(0, (0.5, 0.56, 0.64)), (1, (0.1, 0.12, 0.15))])); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.45); ctx.set_line_width(1.5); ctx.move_to(154, -72); ctx.line_to(152, -24); ctx.stroke(); ctx.move_to(90, -70); ctx.line_to(94, -26); ctx.stroke()
    ctx.set_source_rgba(0.9, 0.93, 1, 0.35); ctx.move_to(14, -52); ctx.line_to(300, -50); ctx.stroke(); rrect(ctx, 162, -62, 16, 4, 2); ctx.fill()
    ctx.set_source_rgb(0.7, 0.1, 0.08); rrect(ctx, 6, -56, 12, 14, 4); ctx.fill(); ctx.set_source_rgb(0.9, 0.9, 0.82); ell(ctx, 296, -48, 8, 7); ctx.fill()
    for wx in (66, 246):
        ctx.set_source_rgb(0.04, 0.04, 0.045); ctx.arc(wx, -22, 25, 0, 2*math.pi); ctx.fill(); ctx.set_source(rad(wx, -22, 2, 15, [(0, (0.7, 0.71, 0.73)), (1, (0.3, 0.31, 0.33))])); ctx.arc(wx, -22, 15, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(0.1, 0.1, 0.1, 0.8); ctx.set_line_width(2)
        for k in range(5): a = k*2*math.pi/5; ctx.move_to(wx, -22); ctx.line_to(wx + 14*math.cos(a), -22 + 14*math.sin(a)); ctx.stroke()
    ctx.restore()

def dog_walker(ctx, x, y, t):
    """Your neighbour in a green rain jacket, in profile, walking right with his dog. Feet at (x, y). He looks straight ahead."""
    ctx.save(); ctx.translate(x, y); sw = math.sin(t*7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ell(ctx, 40, 0, 110, 8); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    for sd in (-1, 1):   # jeans + boots
        ctx.save(); ctx.translate(0, -122); ctx.rotate(sd*0.27*sw)
        ctx.set_source(lin(ctx, -10, 0, 10, 0, [(0, (0.12, 0.15, 0.22)), (0.5, (0.22, 0.27, 0.37)), (1, (0.11, 0.14, 0.2))])); rrect(ctx, -10, 0, 20, 112, 7); ctx.fill()
        ctx.set_source_rgb(0.2, 0.14, 0.1); rrect(ctx, -10, 104, 32, 16, 6); ctx.fill(); ctx.restore()
    # jacket: shaded, zip, hem, pocket
    ctx.move_to(-22, -262); ctx.curve_to(-36, -220, -34, -150, -33, -112); ctx.line_to(33, -112); ctx.curve_to(36, -160, 36, -220, 24, -262); ctx.close_path()
    ctx.set_source(lin(ctx, -36, 0, 36, 0, [(0, (0.12, 0.2, 0.14)), (0.55, (0.27, 0.42, 0.3)), (1, (0.17, 0.28, 0.2))])); ctx.fill()
    ctx.set_source_rgba(0.06, 0.1, 0.07, 0.8); ctx.set_line_width(1.6); ctx.move_to(22, -258); ctx.curve_to(31, -210, 31, -160, 28, -114); ctx.stroke(); ctx.move_to(-2, -150); ctx.line_to(16, -154); ctx.stroke()
    ctx.set_line_width(1); ctx.set_source_rgba(0.7, 0.85, 0.75, 0.25)
    for k in range(4): ctx.move_to(-26 + k*9, -245 + k*12); ctx.curve_to(-24 + k*9, -215, -28 + k*9, -190, -25 + k*8, -165); ctx.stroke()   # folds
    # head in profile inside the hood
    ell(ctx, -2, -290, 25, 29); ctx.set_source(lin(ctx, -26, 0, 24, 0, [(0, (0.12, 0.2, 0.14)), (1, (0.25, 0.39, 0.28))])); ctx.fill()
    ctx.move_to(4, -311); ctx.curve_to(16, -312, 21, -303, 20, -297); ctx.curve_to(21, -294, 27, -288, 26, -286); ctx.line_to(21, -284.5)   # forehead, nose
    ctx.curve_to(23, -281, 22, -279, 21, -278); ctx.curve_to(23, -275, 20, -268, 12, -267); ctx.curve_to(4, -267, 0, -272, -1, -280); ctx.curve_to(-3, -296, -2, -308, 4, -311); ctx.close_path()
    ctx.set_source(lin(ctx, -2, 0, 26, 0, [(0, (0.42, 0.28, 0.22)), (0.6, (0.74, 0.55, 0.44)), (1, (0.82, 0.63, 0.51))])); ctx.fill()
    ctx.set_source_rgb(0.95, 0.93, 0.9); ell(ctx, 15.5, -295, 3.2, 1.9); ctx.fill(); ctx.set_source_rgb(0.12, 0.08, 0.06); ctx.arc(17.2, -295, 1.5, 0, 2*math.pi); ctx.fill()   # eye: straight ahead
    ctx.set_line_width(1.5); ctx.set_source_rgb(0.2, 0.13, 0.09); ctx.move_to(11, -300); ctx.curve_to(14, -302, 17, -301.5, 19, -300); ctx.stroke()
    ctx.set_line_width(1.1); ctx.set_source_rgb(0.4, 0.2, 0.17); ctx.move_to(21, -279.6); ctx.line_to(14.5, -279); ctx.stroke()
    ctx.set_source_rgba(0.25, 0.18, 0.14, 0.45); ctx.move_to(20, -276); ctx.curve_to(20, -269, 10, -266, 3, -271); ctx.curve_to(6, -274, 12, -276, 20, -276); ctx.close_path(); ctx.fill()   # beard shadow
    ctx.set_source_rgba(0.08, 0.13, 0.09, 0.8); ctx.set_line_width(3); ctx.move_to(3, -315); ctx.curve_to(-6, -300, -6, -280, 1, -266); ctx.stroke()   # hood edge
    # dog, in front: body, chest, legs, ear, eye, collar
    F, FD = (0.6, 0.42, 0.24), (0.36, 0.23, 0.13)
    ctx.set_source_rgb(*FD)
    for k, lx in enumerate((92, 104, 134, 146)): ctx.save(); ctx.translate(lx, -34); ctx.rotate(0.35*math.sin(t*11 + k*2.1)); rrect(ctx, -3.5, 0, 7, 34, 3); ctx.fill(); ctx.restore()
    ctx.set_line_width(5); ctx.move_to(86, -50); ctx.curve_to(74, -56, 70, -68, 72 + 5*math.sin(t*14), -76); ctx.stroke()
    ctx.move_to(84, -52); ctx.curve_to(96, -62, 126, -60, 144, -62); ctx.curve_to(156, -56, 154, -36, 144, -30); ctx.curve_to(126, -26, 100, -30, 88, -32); ctx.curve_to(80, -38, 80, -46, 84, -52); ctx.close_path()
    ctx.set_source(lin(ctx, 0, -62, 0, -28, [(0, F), (1, FD)])); ctx.fill()
    ctx.move_to(138, -60); ctx.curve_to(142, -82, 156, -84, 164, -76); ctx.line_to(178, -70); ctx.curve_to(180, -65, 176, -63, 166, -62); ctx.curve_to(158, -56, 150, -50, 142, -50); ctx.close_path(); ctx.set_source_rgb(*F); ctx.fill()
    ctx.set_source_rgb(*FD); ell(ctx, 150, -70, 5, 10); ctx.fill(); ctx.set_source_rgb(0.05, 0.04, 0.04); ctx.arc(163, -73, 1.8, 0, 2*math.pi); ctx.fill(); ctx.arc(178, -69, 2.4, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.7, 0.12, 0.1); ctx.set_line_width(4); ctx.move_to(139, -66); ctx.line_to(149, -51); ctx.stroke()
    # near arm holding the leash
    ctx.set_source_rgba(0.15, 0.1, 0.08, 1); ctx.set_line_width(2); ctx.move_to(44, -168); ctx.curve_to(80, -130, 110, -80, 143, -60); ctx.stroke()
    ctx.set_line_width(19); ctx.set_source_rgb(0.2, 0.33, 0.23); ctx.move_to(-4, -246); ctx.line_to(6, -196); ctx.line_to(34, -172); ctx.stroke()
    ctx.set_line_width(2); ctx.set_source_rgba(0.06, 0.1, 0.07, 0.6); ctx.move_to(-14, -244); ctx.line_to(-3, -192); ctx.line_to(30, -163); ctx.stroke()
    ell(ctx, 43, -168, 7.5, 6.5); ctx.set_source_rgb(0.76, 0.57, 0.46); ctx.fill()
    ctx.restore()

def street(ctx, t, f, seed=1, man_x=None, man_h=330, look_up=1.0, smile=1.0, wave=0.0, police=0.0, neighbor=None,
           shelter_x=560, near=True, rain=0.6, lit=0.45, stop="9", cam_x=None):
    """The whole street seen from across the road (your window, or the bus): sky, far roofs, a row of houses,
    trees, power lines, far sidewalk with the shelter, wet asphalt with reflections, near sidewalk."""
    ox = 0 if cam_x is None else cam_x - 540   # parallax: the far layers follow the camera, so they slide by more slowly
    ctx.save(); ctx.translate(ox*0.8, 0); sky(ctx, t); ctx.restore()
    r = random.Random(seed)
    ctx.save(); ctx.translate(ox*0.45, 0); ctx.set_source_rgb(0.3, 0.32, 0.37)   # far roofs in the haze
    x = -1500
    while x < 2600:
        ww = r.uniform(120, 200); hh = r.uniform(80, 200); ctx.move_to(x, 760); ctx.line_to(x, 760 - hh); ctx.line_to(x + ww/2, 760 - hh - 50); ctx.line_to(x + ww, 760 - hh); ctx.line_to(x + ww, 760); ctx.close_path(); ctx.fill(); x += ww - 10
    ctx.set_source(lin(ctx, 0, 480, 0, 790, [(0, (0.55, 0.55, 0.6, 0)), (0.5, (0.55, 0.55, 0.6, 0.35)), (1, (0.55, 0.55, 0.6, 0.35))])); ctx.rectangle(-1800, 480, 4800, 520); ctx.fill(); ctx.restore()   # haze
    ctx.set_source(lin(ctx, 0, 780, 0, 1000, [(0, (0.2, 0.23, 0.22)), (1, (0.1, 0.12, 0.12))])); ctx.rectangle(-1900, 800, 4600, 200); ctx.fill()   # hedges and yards behind the gaps
    hr = random.Random(77)
    for k in range(150): ell(ctx, -1900 + k*31, 806 + hr.uniform(-8, 10), 24, 18); ctx.fill()
    ctx.set_source_rgb(0.4, 0.38, 0.36)
    for k in range(190): fx = -1900 + k*24; ctx.move_to(fx, 1000); ctx.line_to(fx, 884); ctx.line_to(fx + 9, 872); ctx.line_to(fx + 18, 884); ctx.line_to(fx + 18, 1000); ctx.close_path(); ctx.fill()   # picket fence
    ctx.rectangle(-1900, 905, 4600, 7); ctx.fill(); ctx.rectangle(-1900, 965, 4600, 7); ctx.fill()
    for k, tx in enumerate((-1130, -430, r.uniform(40, 200), 1420)): tree(ctx, tx, 1000, 740 + 40*(k % 2), seed*7 + 1 + k, col=(0.12, 0.12, 0.13))
    x = -60
    for k in range(6): ww = r.uniform(300, 360); house(ctx, x, 1000, ww, r.uniform(340, 400), seed*13 + k, lit=lit, t=t); x += ww + r.uniform(20, 60)
    x = -60
    for k in range(4): ww = r.uniform(300, 360); x -= ww + r.uniform(20, 60); house(ctx, x, 1000, ww, r.uniform(330, 420), seed*13 + 20 + k, lit=lit, t=t)   # the rest of the block, to the left
    tree(ctx, r.uniform(900, 1000), 1010, 820, seed*7 + 9)
    poles = (-1510, -680, 150, 980, 1810)   # power poles + sagging lines
    for px in poles:
        ctx.set_source_rgb(0.14, 0.12, 0.1); ctx.rectangle(px - 7, 300, 14, 720); ctx.fill(); ctx.rectangle(px - 60, 330, 120, 10); ctx.fill()
    ctx.set_source_rgba(0.08, 0.08, 0.09, 0.9); ctx.set_line_width(2)
    for a_, b_ in zip(poles, poles[1:]):
        for k in range(3): ctx.move_to(a_ - 50 + k*50, 334); ctx.curve_to(a_ + 250, 420 + k*5, b_ - 250, 420 + k*5, b_ - 50 + k*50, 334); ctx.stroke()
    for lx in (-1240, -330, 1290): lamp(ctx, lx, 1010)
    # far sidewalk + curb
    ctx.set_source(lin(ctx, 0, 990, 0, 1040, [(0, (0.36, 0.36, 0.38)), (1, (0.28, 0.28, 0.3))])); ctx.rectangle(-1900, 990, 4600, 50); ctx.fill()
    ctx.set_source_rgb(0.5, 0.5, 0.52); ctx.rectangle(-1900, 1036, 4600, 8); ctx.fill()
    shelter(ctx, shelter_x, 1012, h=340, stop=stop)
    if man_x is not None:
        man(ctx, man_x, 1018, man_h, look_up=look_up, smile=smile, wave=wave)
    if neighbor is not None: dog_walker(ctx, -80 + (W + 160)*neighbor, 1030, t)
    # the road: wet asphalt, reflections of lit windows and the shelter light, lane dashes
    ctx.set_source(lin(ctx, 0, 1044, 0, 1600, [(0, (0.16, 0.17, 0.19)), (1, (0.09, 0.095, 0.11))])); ctx.rectangle(-1900, 1044, 4600, 600); ctx.fill()
    rr = random.Random(seed*5)
    for k in range(36):
        x = rr.uniform(-1800, 2500); ctx.set_source(lin(ctx, 0, 1050, 0, 1400, [(0, (1, 0.8, 0.5, 0.12)), (1, (1, 0.8, 0.5, 0))])); ctx.rectangle(x, 1050, rr.uniform(10, 30), 350); ctx.fill()
    ctx.set_source(lin(ctx, 0, 1050, 0, 1450, [(0, (0.8, 0.9, 1, 0.22)), (1, (0.8, 0.9, 1, 0))])); ctx.rectangle(shelter_x + 245, 1050, 74, 400); ctx.fill()
    if man_x is not None:   # his dark reflection in the wet road, upside down
        ctx.set_source(lin(ctx, 0, 1050, 0, 1300, [(0, (0, 0, 0, 0.4)), (1, (0, 0, 0, 0))])); ctx.rectangle(man_x - 30*man_h/330, 1050, 60*man_h/330, 260); ctx.fill()
    for k in range(20):
        x = -1900 + k*230; ctx.set_source_rgba(0.85, 0.8, 0.5, 0.5); ctx.move_to(x, 1300); ctx.line_to(x + 120, 1300); ctx.line_to(x + 128, 1316); ctx.line_to(x + 6, 1316); ctx.close_path(); ctx.fill()
    for k in range(18):   # puddles with ring ripples
        px, py = rr.uniform(-1700, 2400), rr.uniform(1120, 1500); ell(ctx, px, py, rr.uniform(60, 140), rr.uniform(10, 18)); ctx.set_source_rgba(0.5, 0.55, 0.65, 0.15); ctx.fill()
        ph = (t*1.3 + k*0.37) % 1; ctx.set_source_rgba(0.8, 0.85, 0.95, 0.25*(1 - ph)); ctx.set_line_width(1.5); ell(ctx, px + 10, py, 6 + 30*ph, 2 + 6*ph); ctx.stroke()
    for k, cx_ in enumerate((-1420, -960, -560, -170, 985, 1480)): car(ctx, cx_, 1092, seed*3 + k)   # parked cars along the far curb
    if near:
        ctx.set_source(lin(ctx, 0, 1600, 0, 1920, [(0, (0.3, 0.3, 0.32)), (1, (0.2, 0.2, 0.22))])); ctx.rectangle(-1900, 1600, 4600, 1000); ctx.fill()
        ctx.set_source_rgb(0.45, 0.45, 0.47); ctx.rectangle(-1900, 1596, 4600, 10); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
        for k in range(24): gx = -1900 + k*200; ctx.move_to(gx, 1606); ctx.line_to(gx - 60, 2600); ctx.stroke()   # paving joints
        ctx.set_source_rgba(0.6, 0.66, 0.76, 0.1)
        for k in range(8): ell(ctx, rr.uniform(-1800, 2400), rr.uniform(1660, 1900), rr.uniform(80, 200), rr.uniform(12, 26)); ctx.fill()   # wet patches
    if police > 0:   # red/blue flashes washing over everything
        ph = int(t*4) % 2   # 2 flashes a second: under the 3 Hz photosensitivity limit
        ctx.set_source_rgba(*((0.9, 0.1, 0.1) if ph else (0.1, 0.25, 1.0)), 0.22*police); ctx.paint()
        glow(ctx, W*(0.2 if ph else 0.8), 1200, 700, (1, 0.1, 0.1) if ph else (0.2, 0.3, 1), 0.3*police)
    if rain > 0:
        rr2 = random.Random(f); ctx.set_source_rgba(0.85, 0.9, 1, 0.22*rain); ctx.set_line_width(1.3)
        for k in range(int(140*rain)):
            x, y = rr2.uniform(-100, W + 100), rr2.uniform(0, H); ctx.move_to(x, y); ctx.line_to(x - 6, y + 34); ctx.stroke()

def rain_over(ctx, f, amt=0.6):
    """Rain drawn in screen space (so close-ups don't get giant streaks)."""
    r = random.Random(f); ctx.set_source_rgba(0.85, 0.9, 1, 0.2*amt); ctx.set_line_width(1.4)
    for k in range(int(130*amt)):
        x, y = r.uniform(-100, W + 100), r.uniform(0, H); ctx.move_to(x, y); ctx.line_to(x - 6, y + 36); ctx.stroke()

def text_band(ctx, y0, y1, a=0.6):
    """Dark band behind big hook text so it reads over any picture."""
    ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, (0, 0, 0, 0)), (0.2, (0, 0, 0, a)), (0.8, (0, 0, 0, a)), (1, (0, 0, 0, 0))])); ctx.rectangle(0, y0, W, y1 - y0); ctx.fill()

def camera(ctx, zoom, zc, out=(540, 960)):
    """Frame the world: zoom around world point zc and place it at screen point out."""
    ctx.translate(out[0], out[1]); ctx.scale(zoom, zoom); ctx.translate(-zc[0], -zc[1])

# ---------------------------------------------------------------- frames around the world
def window_frame(ctx, t, curtains=0.0, fog=0.25, fly=1.0, anchor=(540, 880)):
    """Your bedroom window, seen from inside: dark wall, painted sash with cross bars, heavy curtains (0 = open, 1 = shut), condensation.
    fly > 1 scales the whole frame around the screen centre: the camera passing through the window."""
    if fly > 12: return
    ctx.save(); ctx.translate(*anchor); ctx.scale(fly, fly); ctx.translate(-anchor[0], -anchor[1])
    ctx.set_source(lin(ctx, 0, 0, W, 0, [(0, (0.06, 0.055, 0.06)), (0.5, (0.1, 0.09, 0.09)), (1, (0.05, 0.05, 0.055))]))
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.rectangle(-3000, -3000, W + 6000, H + 6000); ctx.rectangle(90, 220, W - 180, 1320); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    ctx.set_source(lin(ctx, 0, 1540, 0, 1620, [(0, (0.75, 0.74, 0.7)), (1, (0.45, 0.44, 0.42))])); ctx.rectangle(60, 1530, W - 120, 60); ctx.fill()   # sill
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, (0, 0, 0, 0)), (0.75, (0, 0, 0, 0)), (1, (0.85, 0.9, 0.95, fog*0.5))])); ctx.rectangle(90, 220, W - 180, 1320); ctx.fill()   # condensation
    ctx.set_source_rgb(0.82, 0.8, 0.76)
    ctx.rectangle(80, 210, W - 160, 22); ctx.fill(); ctx.rectangle(80, 1518, W - 160, 22); ctx.fill(); ctx.rectangle(80, 210, 22, 1330); ctx.fill(); ctx.rectangle(W - 102, 210, 22, 1330); ctx.fill()
    ctx.rectangle(80, 860, W - 160, 26); ctx.fill(); ctx.rectangle(W/2 - 9, 210, 18, 1330); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.rectangle(80, 884, W - 160, 6); ctx.fill()
    ctx.set_source_rgb(0.6, 0.55, 0.4); rrect(ctx, W/2 - 22, 850, 44, 14, 5); ctx.fill()   # latch
    for sd in (-1, 1):   # curtains with folds
        cw = 80 + (W/2 - 60)*curtains; x0 = 0 if sd < 0 else W - cw
        g = cairo.LinearGradient(x0, 0, x0 + cw, 0)
        for k in range(13): g.add_color_stop_rgb(k/12, *((0.32, 0.12, 0.12) if k % 2 else (0.18, 0.06, 0.07)))
        ctx.set_source(g); ctx.move_to(x0, 150); ctx.line_to(x0 + cw, 150)
        ctx.curve_to(x0 + cw + sd*-20, 800, x0 + cw + sd*-10, 1400, x0 + cw, H); ctx.line_to(x0, H); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(0.2, 0.18, 0.15); ctx.rectangle(0, 140, W, 16); ctx.fill()   # rod
    ctx.restore()

def bus_frame(ctx, t, f, sign="NEXT: ELM ST"):
    """Inside the bus: dark interior, rounded window with rain running down, the seat in front, an LED sign."""
    ctx.set_source(lin(ctx, 0, 0, 0, H, [(0, (0.07, 0.075, 0.08)), (1, (0.03, 0.03, 0.035))]))
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.rectangle(0, 0, W, H); rrect(ctx, 50, 420, W - 100, 980, 60); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    ctx.set_source_rgba(0.6, 0.62, 0.65, 0.8); ctx.set_line_width(14); rrect(ctx, 50, 420, W - 100, 980, 60); ctx.stroke()
    r = random.Random(5)   # drops running down the glass
    for k in range(40):
        x = r.uniform(70, W - 70); y = 430 + ((r.uniform(0, 980) + t*r.uniform(30, 120)) % 960); ln = r.uniform(10, 60)
        ctx.set_source_rgba(0.85, 0.9, 1, 0.25); ctx.set_line_width(r.uniform(1.5, 3.5)); ctx.move_to(x, y); ctx.line_to(x + 2, y + ln); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.4); ctx.arc(x + 2, y + ln, 2.5, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(0.1, 0.1, 0.11); rrect(ctx, 120, 300, W - 240, 80, 14); ctx.fill()   # LED sign
    ctx.select_font_face(MONO, 0, 1); ctx.set_font_size(40); ctx.set_source_rgb(1, 0.55, 0.1)
    tw = ctx.text_extents(sign)[4]; ctx.move_to(W/2 - tw/2, 354); ctx.show_text(sign); glow(ctx, W/2, 340, 300, (1, 0.5, 0.1), 0.12)
    ctx.set_source(lin(ctx, 0, 1430, 0, 1920, [(0, (0.2, 0.22, 0.32)), (1, (0.08, 0.08, 0.12))])); rrect(ctx, 100, 1440, W - 200, 600, 60); ctx.fill()   # seat back
    ctx.set_source_rgba(0.8, 0.8, 0.9, 0.12); ctx.set_line_width(3)
    for k in range(8): ctx.move_to(140 + k*110, 1470); ctx.line_to(180 + k*110, 1900); ctx.stroke()
    ctx.set_source_rgb(0.6, 0.6, 0.62); rrect(ctx, 80, 1410, W - 160, 26, 13); ctx.fill()   # grab rail

def bus_view(ctx, t, f, seed, stop, scroll, man_x=None, sign="NEXT: ELM ST", look_up=0.3, smile=0.6, zoom=1.0, zc=None):
    """The street through the bus window; scroll moves the world left as the bus drives."""
    ctx.save(); rrect(ctx, 50, 420, W - 100, 980, 60); ctx.clip()
    ctx.translate(-scroll, 0); ctx.translate(0, -150)
    if zoom != 1.0: camera(ctx, zoom, zc, out=(540 + scroll, 1060))
    street(ctx, t, f, seed=seed, man_x=man_x, look_up=look_up, smile=smile, stop=stop, near=False, rain=0.3)
    ctx.restore()
    bus_frame(ctx, t, f, sign=sign)

# ---------------------------------------------------------------- overlays
def counter_badge(ctx, t, label, value, prev=None, t_flip=0.0, day=None, hot=False):
    """Top-left counter that flips when it changes (e.g. STOPS AWAY 5 -> 4)."""
    x, y = 44, 455
    ctx.set_source_rgba(0.05, 0.05, 0.06, 0.85); rrect(ctx, x, y, 290, 170, 22); ctx.fill()
    ctx.set_source_rgba(*((0.9, 0.15, 0.1) if hot else (0.9, 0.9, 0.9)), 0.9); ctx.set_line_width(3); rrect(ctx, x, y, 290, 170, 22); ctx.stroke()
    ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(26); ctx.set_source_rgba(0.8, 0.8, 0.8, 1)
    ctx.move_to(x + 22, y + 40); ctx.show_text(label)
    if day: ctx.set_font_size(21); ctx.set_source_rgba(1, 0.7, 0.3, 1); ctx.move_to(x + 20, y + 150); ctx.show_text(day)
    p = clamp((t - t_flip)/0.35); v = value if (prev is None or p >= 0.5) else prev
    sc = abs(1 - 2*p) if prev is not None and p < 1 else 1
    ctx.save(); ctx.translate(x + 238, y + 108); ctx.scale(1, max(0.05, sc))
    ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(110); txt = str(v); tw = ctx.text_extents(txt)[4]
    ctx.set_source_rgb(*((1, 0.25, 0.2) if hot else (1, 1, 1))); ctx.move_to(-tw/2, 38); ctx.show_text(txt); ctx.restore()

def route_map(ctx, t, n_from, n_to, t0, today="TUE"):
    """Small route map: 5 stops, HOME at the end; the man's marker slides one stop closer."""
    ctx.set_source_rgba(0.04, 0.04, 0.05, 0.92); rrect(ctx, 90, 560, 900, 560, 30); ctx.fill()
    ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(34); ctx.set_source_rgb(0.85, 0.85, 0.85); ctx.move_to(140, 700); ctx.show_text("ROUTE 9")
    ctx.set_source_rgb(0.3, 0.5, 0.8); ctx.set_line_width(10); ctx.move_to(160, 860); ctx.line_to(920, 860); ctx.stroke()
    for k in range(6):
        x = 160 + k*152; ctx.set_source_rgb(1, 1, 1) if k < 5 else ctx.set_source_rgb(1, 0.7, 0.3)
        ctx.arc(x, 860, 18 if k < 5 else 26, 0, 2*math.pi); ctx.fill()
        ctx.set_font_size(26); ctx.set_source_rgb(0.7, 0.7, 0.7); lab = str(5 - k) if k < 5 else "HOME"; tw = ctx.text_extents(lab)[4]; ctx.move_to(x - tw/2, 930); ctx.show_text(lab)
    p = ease((t - t0)/0.8); n = n_from + (n_to - n_from)*p; x = 160 + (5 - n)*152
    glow(ctx, x, 800, 70, (1, 0.2, 0.15), 0.5); ctx.set_source_rgb(0.95, 0.2, 0.15)
    ctx.move_to(x, 836); ctx.line_to(x - 18, 800); ctx.arc(x, 792, 20, math.pi*0.85, math.pi*2.15); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.arc(x, 792, 8, 0, 2*math.pi); ctx.fill()
    ctx.set_font_size(30); ctx.set_source_rgb(1, 0.4, 0.35); ctx.move_to(140, 1060); ctx.show_text(f"{today}: HE IS {int(round(n))} STOPS AWAY")

def scratched_glass(ctx, t, f, t_type, t_word, pan=0.0, t_len=1.6):
    """Close-up of the shelter's back glass: a warning scratched with a key, its last word gouged out."""
    ctx.save(); ctx.translate(-pan*120, 0)
    ctx.save(); camera(ctx, 2.2, (700, 820)); street(ctx, t, f, seed=1, near=False, rain=0.0, lit=0.4); ctx.restore()
    ctx.restore()
    ctx.set_source_rgba(0.08, 0.1, 0.13, 0.55); ctx.paint()                     # out of focus behind the glass
    ctx.set_source_rgba(0.7, 0.8, 0.9, 0.06); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.08); ctx.set_line_width(30)
    for k in range(3): ctx.move_to(100 + k*300 - pan*60, 1500); ctx.line_to(400 + k*300 - pan*60, 300); ctx.stroke()
    ctx.set_source_rgb(0.1, 0.35, 0.6); rrect(ctx, 140, 380, 450, 90, 12); ctx.fill()
    ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(40); ctx.set_source_rgb(1, 1, 1); ctx.move_to(170, 440); ctx.show_text("ROUTE 9 \u00b7 STOP 1")
    lines = ["IF HE REACHES", "YOUR STOP,", "DON'T"]
    ctx.select_font_face("DejaVu Sans Mono", 0, 0); ctx.set_font_size(92)
    n_tot = sum(len(l) for l in lines); vis = int(clamp((t - t_type)/t_len)*n_tot); used = 0
    r = random.Random(9)
    for i, ln in enumerate(lines):
        y = 700 + i*150; x = 150
        for ch in ln:
            if used >= vis: break
            used += 1
            ctx.save(); ctx.translate(x + r.uniform(-3, 3), y + r.uniform(-4, 4)); ctx.rotate(r.uniform(-0.06, 0.06))
            ctx.move_to(0, 0); ctx.text_path(ch); ctx.set_source_rgba(0.95, 0.97, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgba(0.97, 0.98, 1, 0.95); ctx.set_line_width(3.2); ctx.stroke()
            ctx.restore(); x += 58
        used += 0
    p = clamp((t - t_word)/0.6)
    if p > 0:   # the gouged-out last word
        x0, y0 = 150 + 6*58 + 40, 1000
        for k in range(int(70*p)):
            a = r.uniform(-0.6, 0.6); cx, cy = x0 + r.uniform(0, 380), y0 - 40 + r.uniform(-40, 30)
            ctx.set_source_rgba(0.95, 0.97, 1, r.uniform(0.3, 0.8)); ctx.set_line_width(r.uniform(1.5, 4))
            ctx.move_to(cx - 60*math.cos(a), cy - 60*math.sin(a)); ctx.line_to(cx + 60*math.cos(a), cy + 60*math.sin(a)); ctx.stroke()

def phone_call(ctx, t, f, t0):
    """Phone screen: calling 911, timer running."""
    ctx.set_source_rgb(0.02, 0.02, 0.03); ctx.paint(); glow(ctx, W/2, 900, 700, (0.3, 0.4, 0.6), 0.15)
    ctx.set_source_rgb(0.08, 0.08, 0.1); rrect(ctx, 210, 330, 660, 1240, 70); ctx.fill()
    ctx.set_source(lin(ctx, 0, 350, 0, 1550, [(0, (0.1, 0.16, 0.22)), (1, (0.03, 0.05, 0.08))])); rrect(ctx, 228, 348, 624, 1204, 56); ctx.fill()
    ctx.select_font_face("DejaVu Sans", 0, 0); ctx.set_font_size(30); ctx.set_source_rgb(0.85, 0.85, 0.9); ctx.move_to(270, 400); ctx.show_text("7:58")
    ctx.set_font_size(90); ctx.select_font_face("DejaVu Sans", 0, 1); tw = ctx.text_extents("911")[4]; ctx.move_to(W/2 - tw/2, 640); ctx.show_text("911")
    e = max(0, t - t0); txt = "calling\u2026" if e < 1.0 else f"00:{int(e):02d}"
    ctx.select_font_face("DejaVu Sans", 0, 0); ctx.set_font_size(40); ctx.set_source_rgb(0.7, 0.75, 0.8); tw = ctx.text_extents(txt)[4]; ctx.move_to(W/2 - tw/2, 710); ctx.show_text(txt)
    for k, (lab, col) in enumerate((("mute", (0.25, 0.27, 0.3)), ("keypad", (0.25, 0.27, 0.3)), ("speaker", (0.25, 0.27, 0.3)))):
        x = 330 + k*210; ctx.set_source_rgb(*col); ctx.arc(x, 1050, 62, 0, 2*math.pi); ctx.fill()
        ctx.set_font_size(26); ctx.set_source_rgb(0.8, 0.8, 0.85); tw = ctx.text_extents(lab)[4]; ctx.move_to(x - tw/2, 1150); ctx.show_text(lab)
    ctx.set_source_rgb(0.9, 0.2, 0.2); ctx.arc(W/2, 1360, 72, 0, 2*math.pi); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(W/2 - 30, 1366); ctx.line_to(W/2 + 30, 1366); ctx.stroke()

def ab_tiles(ctx, t, t0, a_txt, b_txt, part=2, t_cta=None, y0=1000, dy=200, t1=None, icons=("cam", "911")):
    """Two small picture cards over the running scene (bottom-left), the scene keeps moving under them."""
    for i, (lab, txt, col, icon) in enumerate((("A", a_txt, (0.75, 0.12, 0.1), icons[0]), ("B", b_txt, (0.15, 0.3, 0.6), icons[1]))):
        p = ease((t - (t0 + i*0.25 if t1 is None or i == 0 else t1))/0.35)
        if p <= 0: continue
        x, y = 50 - 80*(1 - p), y0 + i*dy
        ctx.save(); ctx.set_source_rgba(0.06, 0.06, 0.07, 0.9*p); rrect(ctx, x, y, 640, 170, 26); ctx.fill()
        ctx.set_source_rgba(*col, p); rrect(ctx, x, y, 130, 170, 26); ctx.fill(); ctx.rectangle(x + 100, y, 30, 170); ctx.fill()
        ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(90); ctx.set_source_rgba(1, 1, 1, p); tw = ctx.text_extents(lab)[4]; ctx.move_to(x + 65 - tw/2, y + 118); ctx.show_text(lab)
        ix, iy = x + 200, y + 85   # tiny picture: phone camera (REC) or phone with 911
        if icon != "run":
            ctx.set_source_rgba(0.85, 0.85, 0.88, p); rrect(ctx, ix - 30, iy - 52, 60, 104, 10); ctx.fill()
            ctx.set_source_rgba(0.1, 0.12, 0.15, p); rrect(ctx, ix - 25, iy - 45, 50, 90, 7); ctx.fill()
        else:   # a figure running out of the door
            ctx.set_source_rgba(0.95, 0.75, 0.35, p); ctx.rectangle(ix - 40, iy - 50, 40, 100); ctx.fill(); ctx.set_source_rgba(0.95, 0.95, 0.97, p); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.set_line_width(10)
            ctx.arc(ix + 18, iy - 36, 11, 0, 2*math.pi); ctx.fill(); sw = 6*math.sin(t*9)
            for pts in (((12, -20), (2, 12)), ((12, -18), (28 + sw, -4), (40, -14)), ((12, -18), (-6 - sw, -10), (-12, 6)), ((2, 12), (22 + sw, 22), (16, 46)), ((2, 12), (-6, 28), (-26 - sw, 36))):
                ctx.move_to(ix + pts[0][0], iy + pts[0][1]); [ctx.line_to(ix + a, iy + b) for a, b in pts[1:]]; ctx.stroke()
        if icon == "cam": ctx.set_source_rgba(1, 0.15, 0.1, p*(0.5 + 0.5*abs(math.sin(t*4)))); ctx.arc(ix, iy - 20, 8, 0, 2*math.pi); ctx.fill(); ctx.set_source_rgba(0.6, 0.65, 0.7, p); ell(ctx, ix, iy + 12, 14, 18); ctx.fill()
        elif icon == "911": ctx.select_font_face("DejaVu Sans", 0, 1); ctx.set_font_size(18); ctx.set_source_rgba(1, 1, 1, p); ctx.move_to(ix - 16, iy + 6); ctx.show_text("911")
        ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(40); ctx.set_source_rgba(1, 1, 1, p)
        ls = wrap(ctx, txt, 345)
        for j, ln in enumerate(ls): ctx.move_to(x + 260, y + 92 - (len(ls) - 1)*24 + j*48); ctx.show_text(ln)
        ctx.restore()
    if t_cta is not None:
        p = ease((t - t_cta)/0.35)
        if p > 0:
            pulse = 0.85 + 0.15*abs(math.sin(t*4))
            ctx.select_font_face(SERIF, 0, 1); ctx.set_font_size(56); txt = "COMMENT  A  OR  B"
            ctx.set_source_rgba(0, 0, 0, 0.6*p); rrect(ctx, 40, 880, 740, 100, 20); ctx.fill()
            ctx.set_source_rgba(1, 0.85*pulse, 0.3*pulse, p); ctx.move_to(70, 950); ctx.show_text(txt)
            ctx.set_font_size(32); txt = f"Part {part} follows the most-voted choice."
            ctx.set_source_rgba(0, 0, 0, 0.7*p); rrect(ctx, 40, 1386, ctx.text_extents(txt)[4] + 44, 62, 16); ctx.fill()
            ctx.set_source_rgba(0.9, 0.88, 0.85, p); ctx.move_to(60, 1430); ctx.show_text(txt)
