// THE FILM — "Night Shift Rules" Part 2. Every frame is a pure function of t, timed from score.js.
(function () {
  const U = globalThis.U, G = globalThis.G, Ch = globalThis.Ch, S = globalThis.SCORE, Studio = globalThis.Studio, UI = globalThis.UI, Subs = globalThis.Subs;
  const { ev, shots } = S;
  const { clamp, lerp, ease, pulse } = U;
  const W = G.W, H = G.H, SAFE = G.SAFE;
  const inShot = (t, k) => t >= shots[k][0] && t < shots[k][1];
  const local = (t, k) => t - shots[k][0];
  const lastPound = (t) => { let p = -9; for (const x of ev.pounds) if (x <= t) p = x; return t - p; };

  // ---------- characters ----------
  const MANAGER = { skin: '#C99A7A', hair: '#2B2420', hairStyle: 'short', facialHair: 'stubble', outfit: 'shirt', shirt: '#5B6B4E', collar: '#3E4A35', bottoms: 'pants', shorts: '#2A2C33', build: 'regular', name: '' };
  const COP = { skin: '#B9876A', hair: '#1E1A18', hairStyle: 'buzz', facialHair: 'none', outfit: 'shirt', shirt: '#26314F', collar: '#1B2340', bottoms: 'pants', shorts: '#1B2034', build: 'broad', headwear: 'cap', headwearColor: '#1B2340' };
  globalThis.CAST = { manager: MANAGER, cop: COP };

  // ---------- shared pieces ----------
  function darkRoom(ctx, top = '#1A1D22', bottom = '#0B0C0F') {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bottom);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }
  function light(ctx, cx, cy, r, inner, outer) { // multiply-light: lit centre, dark edges
    ctx.save(); ctx.globalCompositeOperation = 'multiply';
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, inner); g.addColorStop(1, outer);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  }
  function glow(ctx, cx, cy, r, col) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(cx - r, cy - r, 2 * r, 2 * r); ctx.restore();
  }
  function rainStreaks(ctx, t, x0, y0, x1, y1, n = 70, seed = 1) {
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    ctx.strokeStyle = 'rgba(170,190,220,0.35)'; ctx.lineWidth = 3;
    for (let i = 0; i < n; i++) {
      const sp = 1400 + 600 * G.rnd(seed, i, 1);
      const x = x0 + (x1 - x0) * G.rnd(seed, i, 2) - 40 * ((t * 0.7) % 1);
      const y = y0 + (((G.rnd(seed, i, 3) * (y1 - y0) + t * sp) % (y1 - y0 + 200)) - 100);
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 10, y + 60); ctx.stroke();
    }
    // drips on the pane
    ctx.fillStyle = 'rgba(190,210,235,0.25)';
    for (let i = 0; i < 26; i++) { const x = x0 + (x1 - x0) * G.rnd(seed, i, 7); const y = y0 + ((G.rnd(seed, i, 8) * (y1 - y0) + t * 60 * (1 + G.rnd(seed, i, 9))) % (y1 - y0)); ctx.beginPath(); ctx.ellipse(x, y, 5, 9, 0, 0, Math.PI * 2); ctx.fill(); }
    ctx.restore();
  }
  function bigText(ctx, lines, y, { size = 66, color = '#F5F1E8', alpha = 1, fam = 'Bungee', lh = 1.18 } = {}) {
    lines.forEach((ln, i) => G.text(ctx, ln, W / 2, y + i * size * lh, { size, fam, weight: 400, color, align: 'center', stroke: '#000000', strokeW: size * 0.22, boil: 0.3, alpha }));
  }

  // ---------- the glass door with the manager outside (hook + climax) ----------
  function glassScene(ctx, t, tl, { zoom = 1, keysShot = false } = {}) {
    const jolt = Math.max(0, 1 - lastPound(t) / 0.12);
    ctx.save();
    ctx.translate(W / 2, H * 0.48); ctx.scale(zoom, zoom); ctx.translate(-W / 2, -H * 0.48);
    ctx.translate(U.noise1(t * 60, 3) * 10 * jolt, U.noise1(t * 60, 4) * 6 * jolt);
    // outside: wet night, a streetlight
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0E1730'); g.addColorStop(1, '#05070F'); ctx.fillStyle = g; ctx.fillRect(-200, -200, W + 400, H + 400);
    glow(ctx, W * 0.82, H * 0.12, 420, 'rgba(255,190,120,0.35)');
    // the manager, chest up, hands flat on the glass
    const flat = jolt > 0.2;
    Ch.person(ctx, {
      x: W / 2 + 10, y: H * 1.06, pose: 'stand', s: 2.45, style: MANAGER,
      eyes: 'wide', brows: 'worried', mouth: { open: 0.45 + 0.35 * Math.abs(Math.sin(t * 7)), wide: 0.05, talking: true },
      sweat: 0.8, handL: [-150, flat ? -430 : -400], handR: [150, flat ? -430 : -390], headRot: U.noise1(t * 3, 9) * 0.05,
    });
    // rain running over him (he's soaked)
    ctx.restore();
    // the door: steel frame + glass pane (we are inside)
    const fx0 = SAFE.x - 40, fx1 = W - 60, fy0 = 120, fy1 = H - 80;
    rainStreaks(ctx, t, fx0, fy0, fx1, fy1, 90, 4);
    ctx.save(); ctx.fillStyle = 'rgba(120,150,190,0.08)'; ctx.fillRect(fx0, fy0, fx1 - fx0, fy1 - fy0);
    // reflections on the glass
    ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.lineWidth = 26; ctx.beginPath(); ctx.moveTo(fx0 + 120, fy0); ctx.lineTo(fx0 + 420, fy1); ctx.stroke();
    ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(fx0 + 200, fy0); ctx.lineTo(fx0 + 500, fy1); ctx.stroke(); ctx.restore();
    G.rrect(ctx, fx0 - 30, fy0 - 30, fx1 - fx0 + 60, fy1 - fy0 + 60, 8, { fill: null, stroke: '#3B3F47', lw: 46, seed: 7 });
    G.rrect(ctx, fx0 - 60, H * 0.56, 70, 36, 8, { fill: '#8F959E', lw: 4, seed: 8 }); // push bar handle
    // cold fluorescent light from the store on the glass, dark edges
    light(ctx, W / 2, H * 0.42, H * 0.75, '#E8EEF8', '#2A3040');
  }

  // ---------- inside the store: bathroom door ----------
  function bathroomDoor(ctx, t, { open = 0, cop = null, glowRed = 0.4, handleTurn = 0, zoom = 1, cx = W / 2, cy = H * 0.5 } = {}) {
    ctx.save(); ctx.translate(cx, cy); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy);
    darkRoom(ctx, '#2A2E33', '#121418');
    // tiled wall + floor
    for (let y = 0; y < H * 0.78; y += 90) ctx.fillRect && (ctx.fillStyle = 'rgba(255,255,255,0.025)', ctx.fillRect(0, y, W, 2));
    G.poly(ctx, [[-50, H * 0.78], [W + 50, H * 0.78], [W + 50, H + 50], [-50, H + 50]], { fill: '#1C1E21', lw: 4, seed: 31, hatch: { color: 'rgba(255,255,255,0.05)', gap: 14, angle: 0.3 } });
    const dx = W / 2 - 230, dy = H * 0.2, dw = 460, dh = H * 0.58;
    // dark doorway behind the door
    G.rrect(ctx, dx, dy, dw, dh, 6, { fill: '#050506', lw: 6, seed: 32 });
    if (cop) cop(ctx);
    // door leaf swings open (narrows towards the hinge on the left)
    const leafW = dw * (1 - 0.82 * open);
    G.poly(ctx, [[dx, dy], [dx + leafW, dy + 18 * open], [dx + leafW, dy + dh - 18 * open], [dx, dy + dh]], { fill: '#6B4A33', lw: 6, seed: 33, hatch: { color: 'rgba(0,0,0,0.25)', gap: 9 } });
    if (open < 0.3) {
      // sign + lever handle
      G.rrect(ctx, dx + 110, dy + 70, 240, 70, 10, { fill: '#D8D3C4', lw: 4, seed: 34 });
      G.text(ctx, 'RESTROOM', dx + 230, dy + 120, { size: 36, fam: 'Bungee', weight: 400, color: '#2A2320', align: 'center', boil: 0.3 });
      const hx = dx + dw - 70, hy = dy + dh * 0.52;
      G.ellipse(ctx, hx, hy, 26, 26, { fill: '#B8B2A2', lw: 4, seed: 35 });
      ctx.save(); ctx.translate(hx, hy); ctx.rotate(0.9 * handleTurn);
      G.rrect(ctx, -110, -14, 110, 28, 12, { fill: '#C9C3B3', lw: 4, seed: 36 }); ctx.restore();
      G.ellipse(ctx, hx, hy + 70, 9, 14, { fill: '#111', lw: 3, seed: 37 }); // keyhole
    }
    // red light leaking under the door
    if (glowRed > 0) { glow(ctx, W / 2, dy + dh + 10, 360, `rgba(220,40,30,${0.5 * glowRed})`); ctx.fillStyle = `rgba(255,60,40,${0.7 * glowRed})`; ctx.fillRect(dx + 10, dy + dh - 6, dw - 20, 8); }
    light(ctx, W / 2, H * 0.12, H * 0.95, '#F2F6FF', '#1D2230');
    ctx.restore();
  }

  // ---------- shots ----------
  function hook(ctx, t) {
    glassScene(ctx, t, t);
    bigText(ctx, ['YOUR MANAGER IS', 'POUNDING ON THE GLASS.'], SAFE.y + 90, { size: 62 });
    if (t > 2.6) bigText(ctx, ['BEGGING YOU', 'TO LET HIM IN.'], SAFE.y + SAFE.h - 170, { size: 58, color: '#FF6A5C', alpha: clamp((t - 2.6) / 0.15) });
  }

  function vote(ctx, t) {
    const u = local(t, 'vote');
    darkRoom(ctx, '#15171C', '#07080A');
    bigText(ctx, ['NOBODY VOTED…'], SAFE.y + 170, { size: 74, alpha: clamp(u / 0.2) });
    if (t > ev.chooseA - 0.9) bigText(ctx, ['SO I CHOSE:'], SAFE.y + 300, { size: 58, color: '#C9C2B4', alpha: clamp((t - ev.chooseA + 0.9) / 0.2) });
    const cards = [['A', 'GIVE THE OFFICER THE KEY', '#B8342A'], ['B', 'KEEP IT LOCKED', '#2C4F8E']];
    cards.forEach(([lab, txt, col], i) => {
      const y = SAFE.y + 440 + i * 300;
      const chosen = lab === 'A' && t >= ev.chooseA;
      const dim = t >= ev.chooseA && lab === 'B';
      const pop = chosen ? 1 + 0.08 * pulse(t, ev.chooseA, 6) : 1;
      ctx.save(); ctx.translate(W / 2, y + 110); ctx.scale(pop, pop); ctx.translate(-W / 2, -(y + 110)); ctx.globalAlpha = dim ? 0.3 : 1;
      G.rrect(ctx, SAFE.x + 20, y, SAFE.w - 40, 220, 26, { fill: chosen ? '#2E2A26' : '#22252B', lw: chosen ? 10 : 5, stroke: chosen ? '#F2B84B' : undefined, seed: 50 + i });
      G.rrect(ctx, SAFE.x + 20, y, 190, 220, 26, { fill: col, lw: 5, seed: 60 + i });
      G.text(ctx, lab, SAFE.x + 115, y + 150, { size: 120, fam: 'Bungee', weight: 400, color: '#FFFFFF', align: 'center', boil: 0.2 });
      const words = txt.split(' '); const half = Math.ceil(words.length / 2);
      [words.slice(0, half).join(' '), words.slice(half).join(' ')].forEach((ln, k) => G.text(ctx, ln, SAFE.x + 240, y + 100 + k * 58, { size: 44, fam: 'Bungee', weight: 400, color: '#F5F1E8', boil: 0.2 }));
      ctx.restore();
    });
    if (t >= ev.chooseA) glow(ctx, W / 2, SAFE.y + 550, 500, `rgba(242,184,75,${0.18 * pulse(t, ev.chooseA, 3)})`);
  }

  function keyShot(ctx, t) {
    const u = local(t, 'key');
    darkRoom(ctx, '#23262B', '#0E0F12');
    // the cop, chest up, across the counter
    Ch.person(ctx, { x: W / 2 + 40, y: H * 0.85, pose: 'stand', s: 2.1, style: COP, eyes: 'normal', brows: 'neutral', mouth: 'flat', handR: [40, -150 + 20 * ease.inOutQuad(clamp((t - ev.keyHand) / 0.5))], look: 0, lookY: 1 });
    // badge on his chest
    G.star(ctx, W / 2 + 140, H * 0.85 - 2.1 * 250, 26, { fill: '#E8C25A', seed: 71 });
    // counter
    G.poly(ctx, [[-50, H * 0.56], [W + 50, H * 0.56], [W + 50, H + 50], [-50, H + 50]], { fill: '#5A3E2B', lw: 6, seed: 72, hatch: { color: 'rgba(0,0,0,0.25)', gap: 10 } });
    // your hand slides the key across the counter
    const p = ease.outCubic(clamp((t - shots.key[0] - 0.2) / 0.9));
    const hx = lerp(W * 0.18, W * 0.42, p), hy = lerp(H * 0.66, H * 0.6, p);
    G.limb(ctx, [[-60, H * 0.72], [lerp(W * 0.02, W * 0.2, p), H * 0.66], [hx, hy]], { color: '#C99A7A', lw: 70 });
    G.rrect(ctx, hx - 10, hy - 22, 120, 30, 10, { fill: '#C8C8C8', lw: 4, seed: 73 }); // the key (a big brass-and-steel key with a tag)
    G.rrect(ctx, hx + 100, hy - 36, 70, 58, 12, { fill: '#E0703E', lw: 4, seed: 74 });
    G.text(ctx, 'WC', hx + 135, hy + 6, { size: 28, fam: 'Bungee', weight: 400, color: '#2A2320', align: 'center', boil: 0.2 });
    light(ctx, W / 2, H * 0.35, H * 0.8, '#F0F4FF', '#20242E');
  }

  function enterShot(ctx, t) {
    const open = ease.inOutQuad(clamp((t - ev.doorOpen) / 0.7));
    const walk = clamp((t - ev.doorOpen - 0.4) / 1.2);
    bathroomDoor(ctx, t, {
      open, glowRed: 0.6,
      cop: (c) => {
        if (walk >= 1) return;
        c.save(); c.globalAlpha = 1 - walk * 0.9;
        Ch.person(c, { x: W / 2 + 60 - 40 * walk, y: H * 0.79 - 30 * walk, pose: 'stand', s: 1.55 * (1 - 0.25 * walk), style: COP, eyes: 'normal', mouth: 'flat', handR: t < ev.doorOpen ? [150, -170] : undefined, headRot: -0.1 });
        c.restore();
      },
    });
    if (t > ev.unlock - 0.1 && t < ev.unlock + 0.4) glow(ctx, W / 2 + 160, H * 0.5, 120, 'rgba(255,240,200,0.6)');
  }

  function quietShot(ctx, t) {
    const u = local(t, 'quiet');
    bathroomDoor(ctx, t, { open: 0.18, glowRed: 0.9, zoom: 1 + 0.06 * u / 1.8 });
  }

  function shutShot(ctx, t) {
    const u = local(t, 'shut');
    const slam = clamp((t - ev.shut + 0.25) / 0.25);
    const shake = Math.max(0, 1 - (t - ev.shut) / 0.25) * (t >= ev.shut ? 1 : 0) + Math.max(0, 1 - (t - ev.lock) / 0.2) * (t >= ev.lock ? 0.8 : 0);
    ctx.save(); ctx.translate(U.noise1(t * 50, 5) * 14 * shake, 0);
    bathroomDoor(ctx, t, { open: 0.18 * (1 - slam), glowRed: 1.0, zoom: 1.12 + 0.05 * u / 4 });
    ctx.restore();
    // the deadbolt indicator turns to red "OCCUPIED"
    if (t >= ev.lock) {
      const p = clamp((t - ev.lock) / 0.15);
      G.rrect(ctx, W / 2 - 150, SAFE.y + 60, 300, 90, 20, { fill: '#B8342A', lw: 5, seed: 81, alpha: p });
      G.text(ctx, 'LOCKED', W / 2, SAFE.y + 125, { size: 54, fam: 'Bungee', weight: 400, color: '#FFFFFF', align: 'center', boil: 0.2, alpha: p });
    }
  }

  function phoneShot(ctx, t) {
    const u = local(t, 'phone');
    darkRoom(ctx, '#121418', '#060708');
    const shake = t >= ev.buzz && t < ev.buzz + 0.7 ? U.noise1(t * 80, 6) * 8 : (t >= ev.msg - 0.1 && t < ev.msg + 0.6 ? U.noise1(t * 80, 7) * 8 : 0);
    glow(ctx, W / 2, H * 0.45, 700, 'rgba(120,150,255,0.25)');
    UI.phone(ctx, W / 2 + shake, H * 0.45, 1250, (c, w, h, tt) => {
      c.fillStyle = '#0F1115'; c.fillRect(0, 0, w, h);
      UI.text(c, 'Manager', w / 2, 120, { size: 30, weight: 700, color: '#F2F2F6', align: 'center' });
      UI.text(c, 'Today 3:26 AM', w / 2, 158, { size: 18, weight: 500, color: '#A0A4AE', align: 'center' });
      UI.chat(c, w, [{ t: ev.msg, who: 'them', text: 'Look at the front door.' }], tt, { y0: 210, size: 30 });
    }, t, { dark: true, time: '3:26' });
    light(ctx, W / 2, H * 0.45, H * 0.8, '#FFFFFF', '#40444F');
  }

  function glassShot(ctx, t) {
    const u = local(t, 'glass');
    glassScene(ctx, t, u + 1, { zoom: 1 + 0.08 * u / 6 });
    if (t >= 26.8) bigText(ctx, ['“LET ME IN.', 'BEFORE IT COMES OUT.”'], SAFE.y + 90, { size: 56, color: '#FF6A5C', alpha: clamp((t - 26.8) / 0.15) });
  }

  function keysShot(ctx, t) {
    const u = local(t, 'keys');
    // close on his belt through the wet glass: a fat ring of store keys
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0E1730'); g.addColorStop(1, '#05070F'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    G.rrect(ctx, -40, H * 0.18, W + 80, H * 0.3, 20, { fill: '#5B6B4E', lw: 6, seed: 91, hatch: { color: 'rgba(0,0,0,0.2)', gap: 9 } }); // shirt
    G.rrect(ctx, -40, H * 0.46, W + 80, 90, 10, { fill: '#2A2320', lw: 6, seed: 92 }); // belt
    G.rrect(ctx, W / 2 - 70, H * 0.46 + 10, 140, 70, 10, { fill: '#9A9DA3', lw: 5, seed: 93 }); // buckle
    G.rrect(ctx, -40, H * 0.46 + 90, W + 80, H * 0.5, 10, { fill: '#2A2C33', lw: 6, seed: 94 }); // trousers
    const sw = Math.sin((t - ev.keysJingle) * 14) * Math.exp(-Math.max(0, t - ev.keysJingle) * 2.5) * (t >= ev.keysJingle ? 1 : 0);
    const rx = W * 0.68, ry = H * 0.52;
    G.ellipse(ctx, rx, ry, 60, 60, { fill: null, stroke: '#C8C8C8', lw: 10, seed: 95 });
    for (let k = 0; k < 6; k++) {
      ctx.save(); ctx.translate(rx, ry + 50); ctx.rotate(-0.5 + k * 0.2 + sw * 0.35);
      G.rrect(ctx, -12, 10, 24, 150 + 10 * (k % 3), 8, { fill: k % 2 ? '#C9A44A' : '#BFC3C9', lw: 4, seed: 96 + k }); ctx.restore();
    }
    rainStreaks(ctx, t, 0, 0, W, H, 90, 6);
    light(ctx, rx, ry, H * 0.55, '#F4F7FF', '#20263A');
    bigText(ctx, ['HE HAS HIS', 'OWN KEYS.'], SAFE.y + 120, { size: 64, alpha: clamp((t - 29.6) / 0.15) });
  }

  function handleShot(ctx, t) {
    const u = local(t, 'handle');
    const turn = ease.inOutQuad(clamp((t - ev.handleTurn) / 1.6));
    const shake = t >= ev.sting ? 10 * Math.exp(-(t - ev.sting) * 4) : 0;
    ctx.save(); ctx.translate(U.noise1(t * 40, 8) * shake, U.noise1(t * 40, 9) * shake);
    bathroomDoor(ctx, t, { open: 0, glowRed: 0.7 + 0.3 * Math.sin(t * 6), handleTurn: turn, zoom: 1.9 + 0.4 * u / 3.5, cx: W / 2 + 160, cy: H * 0.52 });
    ctx.restore();
    if (t >= ev.sting) { ctx.fillStyle = `rgba(120,0,0,${0.25 * Math.exp(-(t - ev.sting) * 3)})`; ctx.fillRect(0, 0, W, H); }
  }

  function choiceShot(ctx, t) {
    darkRoom(ctx, '#14100F', '#060505');
    glow(ctx, W / 2, SAFE.y + 260, 700, 'rgba(160,20,20,0.22)');
    bigText(ctx, ['WHAT DO YOU DO?'], SAFE.y + 170, { size: 72 });
    const cards = [['A', ['LET YOUR', 'MANAGER IN'], '#B8342A', ev.cardA], ['B', ['KEEP IT LOCKED.', 'CALL 911.'], '#2C4F8E', ev.cardB]];
    cards.forEach(([lab, lines, col, t0], i) => {
      const p = ease.outBack(clamp((t - t0 + 0.1) / 0.35), 2);
      if (p <= 0) return;
      const y = SAFE.y + 320 + i * 290;
      ctx.save(); ctx.translate(W / 2, y + 110); ctx.scale(0.85 + 0.15 * p, 0.85 + 0.15 * p); ctx.translate(-W / 2, -(y + 110)); ctx.globalAlpha = clamp(p);
      G.rrect(ctx, SAFE.x + 20, y, SAFE.w - 40, 220, 26, { fill: '#22252B', lw: 5, seed: 110 + i });
      G.rrect(ctx, SAFE.x + 20, y, 190, 220, 26, { fill: col, lw: 5, seed: 120 + i });
      G.text(ctx, lab, SAFE.x + 115, y + 150, { size: 120, fam: 'Bungee', weight: 400, color: '#FFFFFF', align: 'center', boil: 0.2 });
      lines.forEach((ln, k) => G.text(ctx, ln, SAFE.x + 240, y + 100 + k * 58, { size: 44, fam: 'Bungee', weight: 400, color: '#F5F1E8', boil: 0.2 }));
      ctx.restore();
    });
    if (t >= ev.cta - 0.1) {
      const a = clamp((t - ev.cta + 0.1) / 0.3), puls = 0.85 + 0.15 * Math.abs(Math.sin(t * 4));
      bigText(ctx, ['COMMENT  A  OR  B'], SAFE.y + 1000, { size: 64, color: `rgba(255,${Math.round(210 * puls)},90,1)`, alpha: a });
      G.text(ctx, 'Part 3 follows the most-voted choice.', W / 2, SAFE.y + 1080, { size: 40, fam: 'Patrick Hand', weight: 400, color: '#D9D2C4', align: 'center', boil: 0.3, alpha: a });
    }
  }

  const ORDER = [['hook', hook], ['vote', vote], ['key', keyShot], ['enter', enterShot], ['quiet', quietShot], ['shut', shutShot], ['phone', phoneShot], ['glass', glassShot], ['keys', keysShot], ['handle', handleShot], ['choice', choiceShot]];

  Studio.film({
    draw(ctx, t) {
      const cur = ORDER.find(([k]) => inShot(t, k)) || ORDER[ORDER.length - 1];
      cur[1](ctx, t);
      // hard cuts with a 2-frame dip so each cut reads as a hit
      const k = cur[0], t0 = shots[k][0];
      if (k !== 'hook' && t - t0 < 0.066) { ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(0, 0, W, H); }
      Subs.draw(ctx, t, S.subtitles, { style: 'pop', size: 56, y: SAFE.y + SAFE.h - 110, maxW: SAFE.w - 40, highlight: '#FFD76A' });
    },
    post: { paper: 0.25, vignette: 0.6, grain: 0.08 },
    fadeOut: 0.8,
  });
})();
