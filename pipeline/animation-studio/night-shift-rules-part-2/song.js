// THE SONG — "Night Shift Rules" Part 2: synthesized horror score + natural SFX + the user's narration.
//   node song.js            (STEMS=1 also writes out/stem-*.wav; LUFS=-14 masters to -14 LUFS)
const path = require('path');
const { SR, Bus, reverb, rng, SVF, OnePole } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments');
const MIX = require('./engine/audio/mix');
const sc = require('./score');
const { DURATION, m, ev, shots, VO_AT } = sc;

const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const pad = bus(), keys = bus(), low = bus(), fx = bus(), amb = bus(), verb = bus();

// ---------- small natural SFX built from noise, clicks and thuds ----------
const buf = (s) => new Float32Array(Math.ceil(s * SR));
function glassPound(seed) { // fist on a glass door: low body thump + short rattle of the pane
  const out = buf(0.5), w = rng(seed), lp = new OnePole(), bp = new SVF();
  let ph = 0;
  for (let i = 0; i < out.length; i++) {
    const t = i / SR;
    ph += (70 + 60 * Math.exp(-t / 0.02)) / SR;
    const body = Math.sin(2 * Math.PI * ph) * Math.exp(-t / 0.09);
    const knock = lp.lp(w(), 600) * Math.exp(-t / 0.03) * 2.2;
    const rattle = bp.bp(w(), 3200, 0.8) * Math.exp(-t / 0.12) * 0.35 * (0.6 + 0.4 * Math.sin(2 * Math.PI * 38 * t));
    out[i] = Math.tanh((body + knock + rattle) * 1.4);
  }
  return out;
}
function metalClick(seed, bright = 1) { // key in a lock / deadbolt: tiny band-passed transient + small thump
  const out = buf(0.14), w = rng(seed), bp = new SVF(), lp = new OnePole();
  for (let i = 0; i < out.length; i++) {
    const t = i / SR;
    out[i] = bp.bp(w(), 4200 * bright, 1.2) * Math.exp(-t / 0.006) * 1.4 + lp.lp(w(), 400) * Math.exp(-t / 0.025) * 0.8;
  }
  return out;
}
function jingle(seed, len = 0.9) { // a ring of keys shaken: many short metallic grains
  const out = buf(len), r = rng(seed);
  for (let k = 0; k < 26; k++) {
    const at = Math.floor(((r() + 1) / 2) * (len - 0.1) * SR), g = metalClick(seed + k, 1 + 0.4 * r());
    const amp = 0.3 + 0.3 * (r() + 1) / 2;
    for (let i = 0; i < g.length && at + i < out.length; i++) out[at + i] += g[i] * amp;
  }
  return out;
}
function rattleHandle(seed, len = 1.6) { // a door handle slowly turning: irregular tiny clicks + a soft scrape
  const out = buf(len), r = rng(seed), w = rng(seed + 1), bp = new SVF();
  for (let i = 0; i < out.length; i++) { const t = i / SR; out[i] = bp.bp(w(), 1800, 0.7) * 0.05 * Math.sin(Math.PI * t / len); }
  let x = 0.05;
  while (x < len - 0.1) { const g = metalClick(seed + Math.floor(x * 100), 0.6), at = Math.floor(x * SR); for (let i = 0; i < g.length && at + i < out.length; i++) out[at + i] += g[i] * 0.5; x += 0.12 + 0.18 * (r() + 1) / 2; }
  return out;
}
function rain(len, seed) { // steady rain on glass: filtered noise with random drops
  const out = buf(len), w = rng(seed), d = rng(seed + 7), lp = new OnePole(), hp = new SVF();
  for (let i = 0; i < out.length; i++) {
    const n = hp.hp(lp.lp(w(), 6000), 400, 0.7) * 0.25;
    const drop = d() > 0.9993 ? 1 : 0;
    out[i] = n + drop * 0.6;
  }
  return out;
}
function buzz(len = 0.7) { // phone vibrating on a counter (a phone sound is fine as a tone)
  const out = buf(len), lp = new OnePole();
  for (let i = 0; i < out.length; i++) { const t = i / SR; const on = (t % 0.35) < 0.22 ? 1 : 0; out[i] = lp.lp(Math.sign(Math.sin(2 * Math.PI * 165 * t)) * on, 900) * 0.8 * Math.min(1, t / 0.01); }
  return out;
}

// ---------- ambience: fluorescent hum inside, rain outside ----------
const hum = buf(DURATION);
{ const w = rng(3), lp = new OnePole(); for (let i = 0; i < hum.length; i++) { const t = i / SR; hum[i] = Math.sin(2 * Math.PI * 120 * t) * 0.06 + Math.sin(2 * Math.PI * 240 * t) * 0.02 + lp.lp(w(), 300) * 0.25; } }
amb.addMono(hum, 0, 0.35);
const outside = (t0, t1, g) => amb.addMono(rain(t1 - t0, Math.round(t0 * 10)), t0, g);
outside(shots.hook[0], shots.hook[1], 0.9);
outside(shots.glass[0], shots.keys[1], 0.9);

// ---------- music: dread pads in D minor, a cluster when it's tense ----------
const padChord = (notes, t0, t1, g, o = {}) => { for (const n of notes) { const { L, R } = I.padNote(m(n), t1 - t0, { cutoff: 900, attack: 0.6, release: 1.2, ...o }); pad.addStereo(L, R, t0, g); } };
padChord(['D3', 'Eb3', 'A3'], 0, shots.hook[1] + 0.3, 0.11, { attack: 0.02 }); // cold open: dissonant cluster
padChord(['D3', 'F3', 'A3'], shots.vote[0], shots.enter[0] + 0.5, 0.1);
padChord(['Bb2', 'D3', 'F3'], shots.enter[0], shots.quiet[0] + 0.3, 0.1);
// near-silence while "the knocking stops" (shots.quiet), then it creeps back
padChord(['G2', 'Bb2', 'D3'], shots.shut[0], shots.phone[0] + 0.6, 0.09);
padChord(['A2', 'C#3', 'E3'], shots.phone[0], shots.glass[0] + 0.4, 0.1);
padChord(['D3', 'Eb3', 'Ab3', 'A3'], shots.glass[0], shots.choice[0] + 0.5, 0.12, { attack: 0.05, cutoff: 1300 });
padChord(['D3', 'F3', 'Ab3'], shots.choice[0], DURATION, 0.08, { attack: 1.0 });
// low drone under everything
for (const [t0, t1, n] of [[0, shots.quiet[0], 'D1'], [shots.shut[0], DURATION, 'D1']]) low.addMono(I.bass(m(n), t1 - t0, { bright: 0, sub: 1 }), t0, 0.22);

// music box motif (D minor with a sour note), the channel's signature; broken and detuned at the end
const motif = ['D5', 'F5', 'A5', 'G#5', 'F5', 'D5', 'C#5', 'D5'];
const playMotif = (t0, step, g, det = 0) => motif.forEach((n, k) => { const b = I.musicBox(m(n) + det); keys.addMono(b, t0 + k * step, g); verb.addMono(b, t0 + k * step, g * 0.8); });
playMotif(shots.vote[0] + 0.1, 0.42, 0.13);
playMotif(shots.phone[0] + 0.2, 0.5, 0.1, -0.15);
motif.slice(0, 6).forEach((n, k) => { const b = I.musicBox(m(n) - 0.3 - 0.12 * k, { decay: 2.2 }); keys.addMono(b, shots.choice[0] + 0.6 + k * 0.9, 0.12); verb.addMono(b, shots.choice[0] + 0.6 + k * 0.9, 0.1); });

// heartbeat from the glass to the handle, speeding up
{ let x = shots.glass[0] + 0.3; while (x < ev.sting - 0.2) { const p = (x - shots.glass[0]) / (ev.sting - shots.glass[0]); low.addMono(I.heartbeat(), x, 0.55 + 0.3 * p); x += 1.0 - 0.5 * p; } }

// ---------- SFX tied to the score's events ----------
fx.addMono(I.subBoom(1.6, 60, 30), 0.0, 0.55); // frame-one hit
ev.pounds.forEach((t, k) => { fx.addMono(glassPound(40 + k), t, 0.75); verb.addMono(glassPound(40 + k), t, 0.15); });
fx.addMono(I.paperFwip(0.7), ev.voteCard, 0.25);
fx.addMono(I.thud(140, 0.05), ev.chooseA, 0.35);
fx.addMono(jingle(5, 0.6), ev.keyHand, 0.45);
fx.addMono(metalClick(11), ev.unlock, 0.8); fx.addMono(metalClick(12), ev.unlock + 0.18, 0.6);
fx.addMono(I.thud(110, 0.06), ev.shut, 0.7); // door clicks shut
fx.addMono(metalClick(13, 0.8), ev.lock, 1.0); fx.addMono(I.thud(90, 0.05), ev.lock + 0.02, 0.6); // the deadbolt
fx.addMono(buzz(0.75), ev.buzz, 0.45); fx.addMono(buzz(0.75), ev.msg - 0.1, 0.35);
fx.addMono(jingle(9, 0.9), ev.keysJingle, 0.5);
fx.addMono(rattleHandle(21, 1.7), ev.handleTurn, 0.9);
fx.addMono(I.subBoom(2.4, 55, 26), ev.sting, 0.7);
fx.addMono(I.noiseSweep(1.2, 300, 3000, { q: 0.8, pink: true }), ev.sting - 1.1, 0.18);
for (let x = shots.choice[0] + 0.3; x < DURATION - 0.6; x += 0.5) fx.addMono(I.woodTick(0.6), x, 0.12); // ticking clock under the choice
fx.addMono(I.thud(150, 0.04), ev.cardA, 0.3); fx.addMono(I.thud(130, 0.04), ev.cardB, 0.3);

// ---------- the narration: the user's cloned voice ----------
const vo = MIX.loadAudio(path.join(__dirname, 'assets', 'vo.mp3'), { at: VO_AT, length: DURATION });
MIX.duck([pad, keys, low, amb], vo, { depth: 0.55, release: 0.35 });

// ---------- mix ----------
const stems = { pad, keys, low, fx, amb, verb: reverb(verb, { room: 0.88, damp: 0.4 }), vo };
const GAIN = { pad: 2.2, keys: 1.0, low: 0.8, fx: 0.4, amb: 0.5, verb: 0.8, vo: 1.7 };
const out = path.join(__dirname, 'out');
const mix = MIX.mixdown(stems, GAIN, { stemDir: process.env.STEMS ? out : null });
MIX.highpass(mix, 25);
MIX.fadeOut(mix, DURATION - 1.2, DURATION);
const M = MIX.master(mix, parseFloat(process.env.DRIVE || '0.8'), undefined, { lufs: process.env.LUFS ? parseFloat(process.env.LUFS) : -14 });
MIX.writeWav(path.join(out, 'music.wav'), mix);
console.log(`wrote out/music.wav (${DURATION.toFixed(2)}s${M.lufs !== undefined ? `, ${M.lufs.toFixed(1)} LUFS at drive ${M.drive.toFixed(2)}` : ''})`);
