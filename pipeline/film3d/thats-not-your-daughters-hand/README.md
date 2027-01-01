# That's Not Your Daughter's Hand

Drawn style, 87 s, 24 fps, 1080x1920. Every frame is a pure function of t.

- `face/smiles.py`: the monster's face in the film (design B, three grinning mouths and no eyes). Sculpts it as a height map, lights it and writes every state to `sp/`: run `python3 face/smiles.py 1000` from this folder before rendering (about 3 minutes, 200 MB, not kept in the repo). `mon.js` picks the state for each frame: main mouth, the two socket mouths, stretch, head turn and twitches.
- `face/designs.py`: the two designs the user chose from (A and B). `face/mon.py`: shared sculpting tools and the first version (eye in the mouth).
- `thing.js`: its arm with any number of elbows and its long gripping hand. `film.js`: places, shots, captions.
- `ink.js`, `man.js`, `calm.js`, `kid.js`: drawing engine and people, from `dont-blow-them-out/`.
- `audio.py`: cuts the voices, mixes effects and music, writes `timeline.json` (captions and mouths). `sounds/`: voices and the grip sound made for this film; the rest comes from earlier films. `hits.json`: where each crack and squeeze sits in its recording.
- Stills: `node anim.mjs stills "0,3.2" out/`. Video: `node anim.mjs video 0 21.5 v_a1.mp4`, in parts, then `fin.sh`.
- `thumbs.js`: append to a copy of `film.js`; `thumb(c,0..3)` draws the three thumbnails and the cover.
