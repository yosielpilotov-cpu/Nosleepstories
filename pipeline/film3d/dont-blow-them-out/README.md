# Don't Blow Them Out (75.2 s, drawn style)
- `film.js` holds every shot, the captions and the cover (each frame depends only on the time). `nurse.js`, `kid.js`, `man.js`, `calm.js`, `ink.js` draw the characters.
- `node anim.mjs stills "1.9,7.2" out` makes stills; `node anim.mjs video 0 18.5 v_a.mp4` renders a part.
- `audio.py` cuts the voices with `words.json`, mixes voices, recorded effects and music, and writes `timeline.json` (captions and mouths). It expects the files in `sounds/` as wav: voices, music, puff, scratch, ice and wind in `nur/`; drip in `hst/`; door in `ord/sfx/`; heart in `poo/sfx/`; slow1 and slow2 in `fou/`.
- `fin.sh` joins the four parts and encodes.
- `preview.mp4` is the light copy (720x1280).
