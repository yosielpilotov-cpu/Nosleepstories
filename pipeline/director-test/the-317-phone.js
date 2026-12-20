// Test shot for No Sleep Stories (The 3:17 Texts): the clock turns 3:17, the phone on the nightstand wakes up,
// two messages arrive: "Don't turn on the light." then "Run."
film({
  title: '3:17', seconds: 7, stage: '3d', size: [1080, 1920],
  look: { light: 'pool', floor: '#2a1f1a', accent: '#d8343a', key: '#8fa6c8', fill: '#1a2233', rim: '#3a4a6a', backdrop: '#07090d', haze: .05, edge: .32 },
  lens: { blur: .55, bloom: .4, exposure: 1.35, grain: .045, vignette: .55, saturation: .9 },

  moves: {
    'clock': [{ t: 0, v: 0 }, { t: 1.0, v: 0 }, { t: 1.08, v: 1, ease: 'snap', sound: 'tick', db: 2 }],
    'screen': [{ t: 0, v: 0 }, { t: 1.7, v: 0 }, { t: 1.95, v: 1, ease: 'out', sound: 'power-up', db: -6, len: .6 }],
    'msg1': [{ t: 0, v: 0 }, { t: 2.2, v: 0 }, { t: 3.0, v: 1, ease: 'soft', sound: 'pop', db: -4, pitch: 1.3 }],
    'msg2': [{ t: 0, v: 0 }, { t: 4.5, v: 0 }, { t: 5.3, v: 1, ease: 'io', pull: .12, wind: .3, sound: 'knock', db: 1, pitch: .9 }],
    'buzz': [{ t: 0, v: 0 }, { t: 1.75, v: 0 }, { t: 1.9, v: 1, ease: 'snap', sound: 'rumble', db: -4, len: .7 }, { t: 2.6, v: 0, ease: 'out', quiet: 'end of the same buzz' },
             { t: 4.5, v: 0 }, { t: 4.62, v: 1, ease: 'snap', sound: 'rumble', db: 0, len: .8 }, { t: 5.4, v: 0, ease: 'out', quiet: 'end of the same buzz' }],
  },
  follows: { pop: { of: 'msg2', swing: 2.2, damp: .25, gain: .35 }, rock: { of: 'buzz', swing: 1.6, damp: .2, gain: .02 } },
  light: {
    key: [{ t: 0, v: .8 }, { t: 1.7, v: .8 }, { t: 2.1, v: .5 }],
    backdrop: [{ t: 0, v: .6 }, { t: 2, v: .4 }],
    glow: [{ t: 0, v: 0 }, { t: 1.7, v: 0 }, { t: 2.0, v: 1, ease: 'out' }, { t: 4.6, v: 1 }, { t: 5.2, v: 1.2, ease: 'out' }],
  },
  focus: [{ t: 0, on: 'clock' }, { t: 1.6, on: 'phone', over: .5 }],
  camera: [
    { t: 0, look: [-.15, .2, -.05], from: [.15, .55, 1], wide: 2.6 },
    { t: 1.6, look: [.05, .1, .1], from: [.08, .75, 1], wide: 2.1 },
    { t: 7, look: [.18, .05, .22], from: [.02, 1.6, .9], wide: 1.05, ease: 'soft' },
  ],
  sound: { bed: 'tense', hush: [[4.3, 4.95]], cues: [{ t: 5.0, s: 'hit', db: -2, pitch: .7, for: 'Run. lands' }] },

  setup(D) {
    const T = D.THREE; D.floor('#120d0b', { rough: .6, y: -.14 });
    // nightstand top: dark wood plank with a front edge
    const wood = D.mat('#3b2a20', { rough: .85 });
    D.add(D.box(4.2, .12, 3.2, .03), wood, [0, -.06, -.3]);
    D.add(D.box(3.24, .05, .06, .02), D.mat('#2a1d16', { rough: .5 }), [0, -.03, .9]);
    // the phone, lying flat: body, bezel, screen (canvas texture), camera bump, side buttons
    D.phone = D.group([.18, 0, .2]); D.mark('phone', D.phone); D.phone.rotation.y = -.18;
    const body = D.mat('#15171b', { rough: .5, metal: .5, clearcoat: .2 });
    D.add(D.box(.52, .05, 1.06, .07), body, [0, .025, 0], D.phone);
    D.add(D.box(.49, .006, 1.02, .06), D.mat('#050506', { rough: .6, clearcoat: .1 }), [0, .052, 0], D.phone);
    D.cv = document.createElement('canvas'); D.cv.width = 480; D.cv.height = 1000; D.tex = new T.CanvasTexture(D.cv); D.tex.colorSpace = T.SRGBColorSpace;
    D.scr = new T.MeshStandardMaterial({ color: '#000000', emissive: '#ffffff', emissiveMap: D.tex, emissiveIntensity: 0, roughness: .9 });
    const sg = new T.PlaneGeometry(.46, .96); D.add(sg, D.scr, [0, .0565, 0], D.phone).rotation.x = -Math.PI / 2;
    D.add(new T.CylinderGeometry(.012, .012, .004, 20), D.mat('#0c0c0e', { rough: .2 }), [0, .057, -.455], D.phone);
    [[-.262, .05, -.2, .1], [-.262, .05, -.05, .07], [.262, .05, -.12, .14]].forEach(([x, y, z, l]) => D.add(D.box(.012, .02, l, .005), body, [x, y - .02, z], D.phone));
    D.contact(D.phone, .45, 0, .7);
    D.light = new T.PointLight('#bcd2ff', 0, 0, 1.4); D.light.position.set(0, .35, 0); D.phone.add(D.light);
    // the alarm clock: angled body, red seven-segment digits drawn on a canvas
    D.clockG = D.group([-.78, 0, -.3]); D.clockG.rotation.y = .35; D.mark('clock', D.clockG);
    D.add(D.box(.9, .42, .32, .06), D.mat('#1c1d20', { rough: .5 }), [0, .21, 0], D.clockG);
    D.add(D.box(.78, .3, .02, .03), D.mat('#080808', { rough: .1, clearcoat: 1 }), [0, .23, .16], D.clockG);
    D.ccv = document.createElement('canvas'); D.ccv.width = 512; D.ccv.height = 200; D.ctex = new T.CanvasTexture(D.ccv); D.ctex.colorSpace = T.SRGBColorSpace;
    D.cmat = new T.MeshStandardMaterial({ color: '#000000', emissive: '#ffffff', emissiveMap: D.ctex, emissiveIntensity: 2.2 });
    D.add(new T.PlaneGeometry(.72, .27), D.cmat, [0, .23, .172], D.clockG);
    D.add(D.box(.8, .03, .26, .01), D.mat('#111214', { rough: .6 }), [0, .015, 0], D.clockG);
    D.contact(D.clockG, .6, 0, .7);
    D.red = new T.PointLight('#ff2a2a', 1.2, 0, 1.6); D.red.position.set(0, .25, .5); D.clockG.add(D.red);
    // a glass of water and a closed book, soft in the background; dust in the moonlight
    D.add(D.turned([[0, 0], [.16, 0], [.18, .5], [.165, .5], [.145, .02], [0, .02]]), D.mat('#cfd8e6', { transmission: 1, rough: .05, thickness: .2, ior: 1.45 }), [.95, 0, -.55]);
    D.add(D.box(.9, .1, .62, .02), D.mat('#2e1a1d', { rough: .8 }), [-1.15, .05, .5]).rotation.y = .25;
    D.dust(70, [3, 1.5, 2], [0, .6, 0], '#9fb3d6', .3);
  },
  draw(t, m, D) {
    // phone buzz: tiny fast jitter only while buzzing
    const b = m.buzz; D.phone.position.set(.18 + b * .006 * Math.sin(t * 190), 0, .2 + b * .004 * Math.sin(t * 157)); D.phone.rotation.y = -.18 + m.rock;
    // screen
    const g = D.cv.getContext('2d'); g.fillStyle = '#05070c'; g.fillRect(0, 0, 480, 1000);
    g.fillStyle = 'rgba(220,230,255,0.92)'; g.textAlign = 'center'; g.font = '300 150px Helvetica, Arial'; g.fillText('3:17', 240, 250);
    g.font = '28px Helvetica, Arial'; g.fillStyle = 'rgba(200,210,235,0.7)'; g.fillText('Thursday', 240, 300);
    const bubble = (y, a, txt, col, k = 0) => { if (a <= 0) return; g.globalAlpha = Math.min(1, a); g.fillStyle = col; const yy = y + (1 - a) * 40, w = 400 * (1 + k), h = 120 * (1 + k);
      g.beginPath(); g.roundRect(240 - w / 2, yy, w, h, 26); g.fill(); g.fillStyle = '#0b0b0d'; g.font = 'bold 22px Helvetica, Arial'; g.textAlign = 'left'; g.fillText('UNKNOWN · now', 66, yy + 40);
      g.font = '36px Helvetica, Arial'; g.fillText(txt, 66, yy + 92); g.globalAlpha = 1; g.textAlign = 'center'; };
    bubble(420, m.msg1, "Don't turn on the light.", 'rgba(150,156,170,0.95)');
    bubble(570, m.msg2, 'Run.', 'rgba(190,120,120,0.98)', m.pop);
    D.tex.needsUpdate = true; D.scr.emissiveIntensity = .75 * m.screen * Math.max(.4, m['light.glow']);
    D.light.intensity = 4 * m['light.glow'];
    // clock digits
    const c = D.ccv.getContext('2d'); c.fillStyle = '#060404'; c.fillRect(0, 0, 512, 200);
    c.fillStyle = 'rgba(255,40,40,0.12)'; c.font = 'bold 170px Courier New, monospace'; c.textAlign = 'center'; c.fillText('8:88', 256, 165);
    c.fillStyle = '#ff2b2b'; c.fillText(m.clock > .5 ? '3:17' : '3:16', 256, 165); D.ctex.needsUpdate = true;
  },
});
