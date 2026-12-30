# Drawn style test (not approved, not the default)
Flat illustrated characters drawn in code over dark photos of the 3D set of The Empty Bed.
- `ink.js` brush lines, hard shadows, rim light. `man.js` head, limbs, hands. `nurse.js` head. `scenes.js` the four shots. `bg/` set renders without characters.
- Render: `node shot.mjs face,bed,door,nurse out`
- To animate: `manHead` takes look, wide, jaw, fear; `nurseHead` takes look; `hand` takes curl and spread per finger.

## Animated test: anim/candle-test.mp4 (15.2 s, 24 fps, rendered in the cloud)
- `candle.js` holds every shot, pose and the uneven timing as functions of t; `ink.js` `turn()` warps the flat face over a rounded volume so the head really turns and nods.
- Frames: `node anim.mjs stills "7.4,12.6" out` or `node anim.mjs video 0 15.2 out.mp4` (split it into parts to use all cores). Sound: `python3 anim/candle_audio.py anim/ward.mp3 anim/blow.mp3 mix.wav`.
- `calm.js` got softer candle shading for this, so re-rendering the `candle` still gives a slightly richer face than monsters/2-the-candle.jpg.
