---
name: horror-short-video
description: Make animated vertical horror-story Shorts (TikTok/Reels/YouTube Shorts) for the user's faceless channel, with on-screen text, an original score, SFX and an ElevenLabs narrator, and handle posting via Windsor.ai.
---

# Horror Short video (faceless channel)

Pipeline that produced "The 3:17 Texts" (the user loved it). Reuse it for every new story, Part 2s included.

## Defaults the user chose
- Vertical 9:16, 1080x1920, 30 fps, ~55-60 s.
- Story text in **English**; talk to the user in Spanish (rioplatense).
- Original stories unless the user sends a script.
- Format since 2026-12-18: interactive "choose your own adventure" series in second person. Each episode ends on an A/B `choice_card` ("Comment A or B"), and the next episode opens with the vote result and follows the winning option. Each series runs 3-5 parts at most. The finale ends with "THE END", not with a choice. Both options must be logical, things a sensible person would really consider (no absurd option just to bait comments).
- Look: dark, flat vector scenes drawn with cairo (bedroom with 3:17 clock, phone chat close-up, one-point hallway, door with locks, glowing eyes), grain + vignette, subtitles typed letter by letter at mid-height (y≈1330-1640, clear of the TikTok/Shorts UI), "PART 2? Follow…" end card.
- Music: original synthesized score (music box motif in D minor with a sour tritone, low string pads, accelerating piano pulse + heartbeat in the build, dissonant cluster, near-silence before the reveal, broken detuned music box at the end). Copyright-safe. The user said "me encantó la música".
- Voice (from 2026-12-19): **the user's own cloned voice** on ElevenLabs (its voice_id is kept in the scheduled task's instructions, not in this public repo), model `eleven_v4`. A unique voice keeps the channel from looking like the many faceless channels that share stock AI voices. The previous stock voice was Jack – Deep Dark Horror Narrator (`BVPhWQykET1TSvfGzrUr`). Always narrate with a NEUTRAL, calm, steady delivery: only [pause] tags (optionally one [calm, steady] at the start). The user disliked the whispering / raised-voice changes from [whispering] and [frightened] (2026-12-18), so don't use them. Kokoro `am_onyx` (free, local) was rejected as too monotone; keep it only as a fallback (`scripts/narrate_kokoro.py`, model files from the kokoro-onnx GitHub release).

## Steps
1. Write the story as short lines grouped into ~9 scenes (hook in the first 3 s, a twist, a Part 2 tease). Mark lines that appear as phone messages (`msg`) vs captions (`cap`).
2. Generate the narration with the ElevenLabs connector (`creative_generate_speech`, it makes 2 takes and spends the user's credits; say how many). Let the user pick a take.
3. Download the take: `creative_get_generations` → `preview_url`, then curl. Needs `elevenlabsusercontent.com` allowed in the user's network settings (it worked once they allowed it).
4. Find line boundaries: `ffmpeg -i take.mp3 -af silencedetect=noise=-38dB:d=0.35 -f null -`, map speech segments to the lines (split merged lines with a finer pass, d=0.12). Put the segments into `scripts/build_tl.py` → writes `n_<key>.wav` per line and `timeline.json` (lead 0.5 s, gap 0.55 s, 0.9 s typing dots before each phone message).
5. Write the scene functions in `scripts/render2.py` (drawing helpers live in `scripts/render.py`); each scene reads its line times from `timeline.json`. Render 2-3 stills at busy moments and look at them before the full render. Render scenes in two parallel processes (`python3 render2.py video s1 s3 s5 s7 s9 & … s2 s4 s6 s8`).
6. `scripts/audio3.py` mixes voice + score + ambience + SFX (phone buzz/ping, flicker, lock clicks, heartbeat, stings, glitch), ducking the bed under the voice; events are keyed to scene offsets and line times.
7. Concat scenes with `-c copy`, mux audio, final encode `-crf 25 -preset veryfast`, AAC 192k, `+faststart` (~50 MB). Send the MP4 and also offer caption + hashtags.

## Posting
Posting details and account info are kept out of this public repo; they are in the scheduled task's instructions.

## Caption template
Title: "<hook line>… 😨 #shorts"
Caption: two lines of hook + "Part 2? Follow so you don't miss it." + #horrorstory #scarystories #creepypasta #horror #3am #scary #horrortok #shorts

## Notes per story
- The 3:17 Texts: scene/timeline/mix files are in git history (commit dae4a9e).
- The Doorbell Clip (2026-12-18): new reusable drawings in render.py: `doorcam` (night-vision doorbell feed with HUD), `figure` (silhouette that can turn and smile), `couch_watch` (over-the-shoulder phone feed), `door_turn` (lock turning). `phone_close` now takes `ts` and `icon`. render2.py / build_tl.py / audio3.py hold the latest story; older versions are in git history.
- Retention lesson: The 3:17 Texts (~55 s) had a ~1% TikTok full-watch rate, so keep Shorts ~45 s with the hook spoken from t≈0.15 s.
- Final encode adds `-af loudnorm=I=-14:TP=-1.5` for social loudness.
- Night Shift Rules (2026-12-18): first interactive "choose your own adventure" Part 1. Second-person narration ("you"), rules-format horror, ends on a `choice_card` (A/B cards + "COMMENT A OR B"). Part 2 must open with the result, e.g. "62% SAID: B" in the first second, and continue the most-voted branch. New drawings in render.py: `gas_store`, `rules_note`, `wall_phone`, `badge_close`, `choice_card`. Revised the same day: the man shows a police badge ("someone called 911 from that bathroom"), the manager calls ("don't open it, no matter who asks"), someone knocks. That gives both options a real reason. Scenes s5-s8 use a neutral re-take (take3).

## What drives views (learned 2026-12-18, cross-checked)
From a creator's analysis of ~3,000 Shorts; the dataset can't be checked independently, but the advice fits other research.
- The idea/format and the first second matter far more than posting time, length or hashtags. Keep one format people get in one second (second-person interactive horror with an A/B choice), repeat it with fresh ideas, and don't retell famous legends.
- The first frame must work with the sound off: open on the most striking image plus on-screen text that states the strange situation, and explain later. No slow establishing shot before the hook.
- Make each video as long as the story needs, nothing more, and cut filler lines.
- Hits come in streaks. "Normal" = median views of the last ~20 shorts per platform, and a hit is ≥3x normal. After a hit, keep the same format and kind of idea with a new twist. After a run of flops, change the idea, not the posting time. Don't judge a format before ~10 shorts; with no hit after 20-30, change the format.
- Stay original: YouTube's July 2026 "inauthentic content" wording says generic or template-made repetitive videos can't be monetized.
- Monetization (official YouTube help page): from Feb 1, 2027, new channels need 1,000 subs + 8,000 watch hours (365 days) or 20M Shorts views (90 days). Shorts ad revenue requires keeping 10M Shorts views per 90 days. Long-form earnings are not affected by that threshold.
- Night Shift Rules Part 1 early data (first hours): it lost viewers in the first 6-9 s (TikTok avg watch 6.7 s, 1.5% full watch; Instagram 65% skip rate). Since 2026-12-19 the target is 35-45 s, with a cold open (striking image + shocking first line, no dark establishing shot). A series continues even with zero votes: the narrator picks the branch and the episode opens with "Nobody dared to choose… so I did."
- Hook structure (user's idea, 2026-12-19): climax first. Open on a flash-forward to the episode's most tense moment (striking image + one punchy line, without revealing the outcome), then a "Three hours earlier…" card, then the story up to that moment and the A/B choice. Hook styles vary between episodes (question, forbidden rule, number/offer, direct threat, visual shock). stories.md records each video's hook type and first line, so first-seconds retention can be compared by hook type.
- Per-story script copies live in `pipeline/stories/<slug>/` (render2.py, build_tl.py, audio3.py), so a Part 2 can reuse its series' scenes. The top-level pipeline/ files hold the latest story. New helpers: `time_card` (rewind "X earlier…" card), `hook_text` (big on-screen hook text). `render_scene(..., fade_in=False)` keeps frame one sharp for the cold open.
- From 2026-12-19 (one-week test): 2 videos a day, one new episode of each ongoing series, posted the same day (~6 PM and ~9 PM NY). Sound effects must sound natural: filtered noise, clicks and thuds, no synthetic whines. See the lockpick scrape in `pipeline/stories/the-317-texts-part-2/audio3.py`.
- animation-studio test (2026-12-19): Night Shift Rules Part 2 was made with the free animation-studio plugin (canvas drawings, synthesized score) plus the user's ElevenLabs voice. Its sources are in `pipeline/animation-studio/night-shift-rules-part-2/`. Paid video/animation generators (e.g. ManyMotions) are never used.
- Lockpick v2 (2026-12-19, user disliked the first one): in pipeline/stories/the-317-texts-part-2/audio3.py. Each pin tick is a 1.5 ms noise tap through four very short resonators (2.1-6.3 kHz, 2-6 ms ring, ±15% random pitch) so it sounds dry, not tonal. Raking = bursts of ticks 30-70 ms apart over quiet 0.7-3.2 kHz friction, plus an occasional heavier "pin set" (lower tick + small tock). The whole lock track is low-passed at 5 kHz with a short room tail so it sounds like it comes from the front door. Re-mixed onto the existing picture (video stream copied).
- Lockpick v3 (2026-12-19, the user wants "multiple clicks"): clear, separate pin clicks (a sharp tap, a 2-6 ms metallic ring, and a small 300-900 Hz knock) in irregular runs of 3-6, about 0.09-0.2 s apart, with some double clicks and almost no friction. Low-passed at 8 kHz with a very short room. The lock track is mixed on its own, after the bed is normalized, and ducked only 30% under the voice, so the clicks stay clear (peaks ~8 dB under the voice). Replaced by v4.
- Lockpick v4 (2026-12-19, the user said v3 sounded "like a marble in a can" and wants short ticks): each tick is a dry noise burst about 3 ms long, high-passed at 2.5 kHz, plus a tiny 4.5 kHz ring (0.8 ms). There's no body, knock, room or double clicks. Ticks come in steady runs of 3-5, 0.11-0.17 s apart, with short pauses between runs, and the track is mixed on its own. Replaced: the user chose a real recorded sound (below).
- LOCKPICK SOUND = the user's choice (2026-12-19): "Lockpicking / Picking a Lock" by Jochi SFX (YouTube XZkjYpF7-Dk; free pack on the author's Bandcamp). License: free to use in video projects, but you may not re-distribute it or claim it as your own. So the file is never committed (it's in .gitignore). Save it next to audio3.py as `lockpick_ref.wav` (mono, 44.1 kHz). It has two passes: A = 1.20-5.50 s and B = 6.50-8.78 s. audio3.py (the-317-texts-part-2) shows how to place them, and it falls back to the synthetic ticks if the file is missing. This is the only outside SFX the channel uses; everything else is still made in code.
