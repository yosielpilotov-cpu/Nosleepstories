// THE SCORE — "Night Shift Rules" Part 2 (No Sleep Stories). Single source of truth for music AND picture.
// Timeline = the narration (assets/vo.mp3, the user's cloned voice from ElevenLabs) placed at t = 0.
// Branch: nobody voted on Part 1, so the narrator chose A (give the officer the key).
(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const { m, makeClock } = MU;

  const FPS = 30;
  const FORMAT = U.pickFormat('9:16');
  const [W, H] = U.formatSize(FORMAT);
  const SAFE = U.safeArea(W, H);
  const WIDE = W / H > 1.2;
  const clock = makeClock({ bpm: 66, offset: 0 }); // slow, dread tempo for the pulse
  const { T, BEAT } = clock;
  const VO_AT = 0; // narration starts at t = 0 (its first word is at ~0.18 s)
  const DURATION = 45.0;

  // ---------- narration lines (seconds in the take, measured with ffmpeg silencedetect) ----------
  const vo = [
    { t: 0.18, end: 3.96, text: 'Your manager is pounding on the glass. Begging you to let him in.' },
    { t: 5.12, end: 7.71, text: 'Nobody voted. So I chose A.' },
    { t: 8.79, end: 10.31, text: 'You gave the officer the key.' },
    { t: 11.04, end: 13.52, text: 'He unlocks the bathroom. And steps inside.' },
    { t: 14.25, end: 15.39, text: 'The knocking stops.' },
    { t: 15.98, end: 19.38, text: 'The door clicks shut. Locked. From the inside.' },
    { t: 20.04, end: 21.29, text: 'Then your phone buzzes.' },
    { t: 21.90, end: 22.84, text: '“Look at the front door.”' },
    { t: 23.45, end: 26.23, text: 'Your manager is there. Soaked. Pale.' },
    { t: 26.89, end: 28.98, text: '“Let me in. Before it comes out.”' },
    { t: 29.58, end: 30.83, text: 'But he has his own keys.' },
    { t: 31.35, end: 34.22, text: 'And behind you, the bathroom handle starts to turn.' },
    { t: 34.88, end: 35.46, text: 'What do you do?' },
    { t: 36.14, end: 37.96, text: 'A. Let your manager in.' },
    { t: 38.55, end: 41.83, text: 'B. Keep every door locked. Call 911.' },
    { t: 42.37, end: 43.73, text: 'Comment A or B.' },
  ];
  // on-screen subtitles: every line except the ones the picture already spells out (hook text, vote card, choice card)
  const subtitles = vo.filter((l, i) => i >= 2 && i <= 11).map((l) => ({ t: l.t, end: l.end + 0.25, text: l.text }));

  // ---------- shots (cuts sit in the gaps between lines) ----------
  const shots = {
    hook: [0, 4.55], // CLIMAX FIRST: manager pounding on the glass door, rain
    vote: [4.55, 8.5], // "Nobody voted. So I chose A."
    key: [8.5, 10.7], // your hand gives the officer the key
    enter: [10.7, 13.9], // he unlocks the bathroom and steps inside
    quiet: [13.9, 15.7], // the knocking stops
    shut: [15.7, 19.7], // door clicks shut, locked from the inside
    phone: [19.7, 23.15], // phone buzzes: "Look at the front door."
    glass: [23.15, 29.3], // back at the climax: manager at the glass
    keys: [29.3, 31.1], // his own keys on his belt
    handle: [31.1, 34.6], // the bathroom handle starts to turn
    choice: [34.6, DURATION], // A / B
  };

  const ev = {
    pounds: [0.02, 0.85, 1.6, 2.5, 3.25, 23.4, 24.4, 25.3, 27.1, 28.05], // fists on the glass (picture jolts, sound thumps)
    voteCard: shots.vote[0],
    chooseA: 6.75, // the A card lights up as he says "A"
    keyHand: 9.2,
    unlock: 11.6, // key turns in the bathroom lock
    doorOpen: 12.3,
    knockEnd: 14.0,
    shut: 16.55, // "clicks shut"
    lock: 17.65, // "Locked." — the deadbolt
    buzz: 20.04,
    msg: 21.85,
    glass: shots.glass[0],
    keysJingle: 29.9,
    handleTurn: 32.6,
    sting: 33.5,
    choice: shots.choice[0],
    cardA: 36.1,
    cardB: 38.5,
    cta: 42.3,
  };

  const markers = {
    hook: 0.0,
    vote: { t: ev.voteCard, sync: 'v' },
    unlock: ev.unlock,
    lock: ev.lock,
    buzz: ev.buzz,
    glass: ev.glass, // the 2-frame dip at each cut makes the measured change land 2f late, so no sync check here
    handle: ev.handleTurn,
    choice: { t: ev.choice, sync: 'v' },
  };

  // sections for engine/tools/levels.js
  const S = { hook: shots.hook, flashback: [shots.vote[0], shots.glass[0]], climax: [shots.glass[0], shots.choice[0]], choice: shots.choice };

  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, m, VO_AT, vo, subtitles, shots, ev, markers, S, STYLE: 'paper' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
