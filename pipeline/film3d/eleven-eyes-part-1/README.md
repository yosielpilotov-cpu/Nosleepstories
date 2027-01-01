# Eleven Eyes, Part 1 ("It Has Eleven Eyes")

Drawn style, 71.5 s, 24 fps, 1080x1920. Every frame is a pure function of t.

- `face/eleven.py`: sculpts the creature's face (13 stitched skins, 11 eyes that don't match, a 12th socket that opens empty), lit from two sides. Writes every state to `sp/`: run `python3 face/eleven.py 1000` from this folder before rendering (about 90 s, not kept in the repo). It also bakes big close-ups of the child's, make-up, crying and empty eyes. `face/face.py`, `face/mon.py`: shared sculpting tools.
- `mon.js`: `face()` moves each eye, lid, the mouth and the empty socket on its own and blends the two lights, so the swinging bulb sweeps across the face. `ecu()` fills the screen with one eye.
- `film.js`: room, cage, keys, hands, shots, captions. `ink.js`, `man.js`, `calm.js`, `kid.js`, `thing.js`: drawing engine and people from earlier films.
- `audio.py`: cuts the voices, mixes effects and music, writes `timeline.json` (captions and mouth). `sounds/`: the two voices (vn narrator, vc creature). The rest of the sounds come from earlier films.
- Stills: `node anim.mjs stills "0,3.2" out/`. Video: `node anim.mjs video 0 17.5 v_a.mp4`, in parts, then `fin.sh`.
- `thumbs.js`: append to a copy of `film.js`; `thumb(c,1..4)` draws the three thumbnails and the cover.
