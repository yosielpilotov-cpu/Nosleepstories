# That's Not Your Daughter's Hand

Drawn style, 87 s, 24 fps, 1080x1920. Every frame is a pure function of t.

- `face/mon.py`: sculpts the monster's face as a height map, lights it and writes the layers to `sp/` (run `python3 face/mon.py 1000` from this folder before rendering; about a minute). `mon.js` puts the layers together: mouth opening and where the eye looks. `face/three-concepts.jpg`: the three faces tried.
- `thing.js`: its arm with any number of elbows and its long gripping hand. `film.js`: places, shots, captions.
- `ink.js`, `man.js`, `calm.js`, `kid.js`: drawing engine and people, from `dont-blow-them-out/`.
- `audio.py`: cuts the voices, mixes effects and music, writes `timeline.json` (captions and mouths). `sounds/`: voices and the grip sound made for this film; the rest comes from earlier films. `hits.json`: where each crack and squeeze sits in its recording.
- Stills: `node anim.mjs stills "0,3.2" out/`. Video: `node anim.mjs video 0 21.5 v_a1.mp4`, in parts, then `fin.sh`.
- `thumbs.js`: append to a copy of `film.js`; `thumb(c,0..3)` draws the three thumbnails and the cover.
