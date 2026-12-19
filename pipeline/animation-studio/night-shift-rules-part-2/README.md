# Night Shift Rules – Part 2 (animation-studio test, 2026-12-19)

Made with the free **animation-studio** plugin: every frame is drawn on a canvas in code, and the score and SFX are synthesized in JavaScript. The only paid service is ElevenLabs, for the narration in the user's cloned voice.

To rebuild:
1. Scaffold a project with the plugin's `scripts/new-project.js <dir> --format 9:16`.
2. Copy these files into it and put the narration at `assets/vo.mp3`.
3. Run `node song.js && node engine/render.js video && node engine/render.js mux`.

The engine folder and the voice file are not stored here. `score.js` holds every timing, measured from the narration with silencedetect.
