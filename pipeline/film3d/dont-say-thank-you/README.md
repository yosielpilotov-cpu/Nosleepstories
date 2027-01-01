# Don't Say Thank You ("Something Is Standing on Your Porch")

Drawn style, 65 s, 24 fps, 1080x1920. Every frame is a pure function of t.

- `face/bake.py`: sculpts the upside-down face (mouth on the forehead, eyes on the jaw), lit from two sides, with 6 lid positions and 12 mouth steps. Run `python3 face/bake.py 1000 C` from this folder before rendering: it writes `sp/` (not kept in the repo). `face/concept-*.jpg` are the three designs, C is the one used.
- `mon.js`: `face()` blends lids, irises, mouth steps and the two lights. `ecu()` fills the screen with one eye.
- `film.js`: porch, street, hall, the gift (`gift()`, one drawing for every shot), people, dog, shots, captions. `cover(c,t)` with t=-1..-4 draws the three thumbnails and the cover. `ink.js`, `man.js`, `calm.js`, `kid.js`, `thing.js`: drawing engine and people from earlier films.
- `audio.py` + `cues.py`: cut the single voice take, raise it for the grandmother, add recorded effects and music, write `timeline.json`. `sounds/vg.mp3` is the whole take; the other sounds come from earlier films.
- Stills: `node anim.mjs stills "0,3.2" out/`. Video: `node anim.mjs video 0 16 v_a.mp4`, in parts, then `fin.sh`.
