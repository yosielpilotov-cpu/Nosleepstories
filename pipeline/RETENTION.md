# Retention: the channel's main goal (user, 2026-12-22)

Goal: raise the retention curve and keep it as flat as possible until the end. Every decision (script, shots, mix) is judged by it. No curve is perfectly flat; the aim is fewer people leaving at every point.

## What our curves say (first reading, 2026-12-22; small samples: 30-145 TikTok views per video)
| TikTok | 1 s | 3 s | 5 s | 10 s | 20 s | 30 s |
|---|---|---|---|---|---|---|
| Night Shift P1 (slow opening) | 65 | 29 | 21 | 15 | 7 | 6 |
| 3:17 P1 | 70 | 30 | 20 | 12 | 9 | 7 |
| Night Shift P2 (climax first) | 78 | 42 | 31 | 19 | 14 | 9 |
| 3:17 P2 (climax first) | 77 | 43 | 39 | 11 | 7 | 7 |
| Night Shift finale (climax first) | 79 | 48 | 32 | 19 | 9 | 8 |
| 3:17 finale (vote card + black time card at 5-11 s) | 82 | 45 | 35 | 16 | 10 | 9 |
| Night Shift ENDING A (contrast hook) | 80 | 48 | 33 | 21 | 14 | 12 |
| One Stop Closer (3D, closed story, rewind jump) | 84 | 54 | 45 | 24 | 20 | 19 |

Read 2026-12-24 (TikTok 175-273 views for the last four videos, still small). Ending A read 50/22/13 at 3/10/30 s a day earlier.

1. LEAK 1, seconds 0-3: half or more leave. Our hook images stay almost still for ~5 s.
2. LEAK 2, seconds 5-10: the jump back in time. 3:17 P2 held 39% through second 6, then the black "TEN MINUTES EARLIER" card + a black frame + a very dark hallway took it to 14% by second 9. The full-screen vote cards sit on the same kind of slope (Night Shift P2 on YouTube: 96% at 6 s -> 67% at 9.7 s).
3. After ~12 s the curve is nearly flat: people who get into the story stay. So fix the first 10 s first.
4. YouTube loses a last chunk in the final seconds (31% -> 19%) under the long A/B card.

## Targets (TikTok; today's best in brackets)
3 s >= 60% (48) · 10 s >= 35% (19) · 30 s >= 15% (9) · Instagram skip rate <= 35% (39 for an interactive episode). Raise them once they are met.

## What the 2026-12-23 reading adds
- The 3:17 finale (made before the rules) confirms LEAK 2: its worst scene is s3, 7.0-8.5 s = the dark "TWO MINUTES EARLIER" card right after the full-screen "YOU VOTED / A WINS" card (27% -> 19% in 1.5 s, 19% of viewers lost per second). Its IG skip rate was 60%, the worst of the climax-first videos. Nothing new to fix: rule 2 already bans both cards, and every video made since follows it.
- Ending A (contrast hook) is the best curve on every checkpoint: 50% at 3 s, 22% at 10 s, 13% at 30 s (all three targets still unmet, but closest), IG skip 31%, IG avg watch 21 s, YouTube 903 views (~4.3x the normal of 211). Its own worst drop is at 5.3-8.7 s (its vote-tag scene + "Five minutes earlier", 37% -> 24%): even a short jump costs viewers. Next test: shorten or drop the jump entirely and let the past start under the hook's last line.
- The first second is now 82% on the two newest videos (64-79% before): the sharp first frame with text works. Seconds 1-3 are now the biggest single loss (82 -> 45-50): change what moves in those 2 seconds, not the first frame.

## What the 2026-12-24 reading adds (One Stop Closer, best curve so far)
- 3 s 55%, 30 s 18%: the 30 s target (15%) is met for the first time. From 10 s to 40 s it only goes 23% -> 15%: the story holds. The leak is all in the first 10 s.
- Worst scene: s2, the rewind "FIVE DAYS EARLIER", 5.2-6.6 s: 45% -> 33%, 19% of viewers lost per second. It isn't black and it moves, and it still leaks. So the JUMP ITSELF costs viewers, not only the black card. s3 after it (calm bus, empty stop) loses 33% -> 23%.
- TEST for the next closed stories: NO time jump. Open on the strongest image and go forward from there. It Only Watches already does this: compare its 5-10 s with One Stop Closer's 45% -> 23%.
- Shares are close to zero (Instagram: 2 shares over 12 reels; TikTok: 4 over 8 videos). Judge every idea also by "who would you send this to, and why?".

## What the 2026-12-24 afternoon reading adds (One Stop Closer at 246 TikTok views)
- Same shape as the morning: s2, the rewind, is still the worst scene (17% of viewers lost per second).
- NEW LEAK, THE EPILOGUE: the last scene (49.7-55.3 s) loses 7.6% per second, more than any scene after second 10. The twist was already spoken at 47.5 s, then 5.6 s of "Monday again" followed. Once the twist lands, people leave. RULE: after the spoken twist, the loop beat is 3 s at most (one image, one short line) and the film ends.
- YouTube (Ending A) agrees with TikTok: its steepest fall is the jump at 5-8.5 s.

## Rules for every new episode
1. FIRST 3 SECONDS: villain/danger + hook text readable on frame one, and something visibly changes at ~0.7, 1.5 and 2.3 s (he moves, a cut, a new object, a word lands). The hook is over by ~3.5 s, 5 s at most.
2. NO DEAD CARDS. Never a full-screen black "X earlier..." card, vote card or black gap. Keep the climax-first structure, but the time jump is a small overlay over a moving, bright shot: the hook rewinding (`pipeline/tools/rewind_card.sh`) or the first shot of the past already running. 1 s or less for new episodes. The vote result is a small tag on the hook shot ("YOU VOTED B"), never a scene.
3. THE SHOT AFTER THE JUMP is the second hook: bright, close, already strange, and its line opens a new question. No dark empty room there. Check brightness (signalstats YAVG): don't go below ~35 in the first 12 s.
4. ONE PROMISE, ONE PAYOFF (P): write in one sentence what the viewer is waiting to see and the exact second they see it. Every part pays something off before the A/B question; the vote is about the next step.
5. A TICKING ELEMENT from the scene (stops away, minutes, battery, floors) visible from the first story shot until P. It must lead to P.
6. Something new every 1.5-2 s (cut, angle, object, sound); no gap without voice over ~1.2 s. Every scene ends on an unanswered question. If a line can go without breaking the story, cut it.
7. Music gains a layer at each turn and drops out at P. Zooms: at most one clear zoom every 6-8 s.
8. ENDING: the A/B tiles go over the running scene, 6 s or less, each option read once. The last image and line lead back into the first frame, so it loops.
9. Center column: text and focal point inside x 145-935, y 230-1650.

## Five rules added 2026-12-23 (user approved)
Taken from the open-source library coreyhaines31/marketingskills (MIT: ad-creative hook system, social, ab-testing), kept only where they match our own data.
1. READ THE DROP BEFORE FIXING. Lost before second 3 = the picture failed: change the opening image and nothing else. Lost between 3 and 15 = what follows the hook failed: rewrite those seconds and leave the hook alone.
2. WHAT FOLLOWS CONTINUES THE HOOK'S PROMISE. Ending A opened on "open your eyes" / "don't" and then cut to a vote card about something else: TikTok went 50% at 3 s -> 16% at 15 s. The next shot has to answer or deepen the hook (same place, same threat), never a card, a recap or channel business.
3. VOICE, PICTURE AND TEXT SPLIT THE WORK. None repeats another. E.g. The Doorbell Clip: the voice says "it says you're the fake", the text shows what it says ("The one inside isn't me."), the picture shows the smile.
4. CONTRAST HOOK FIRST. Two real options or two statements that can't both be true, readable without knowing the series. Our best so far: Ending A, "He says: open your eyes. / The bathroom says: don't." (805 YouTube views in 9 h, ~4x the channel's normal; Instagram skip 29%, the best of the two interactive series). One hit is a hint, not proof: keep testing it.
5. FOUR AND ONE. About four of every five videos repeat what already works; one tests something new. Change one thing per test and write in stories.md which one.

## Every day
1. Pull the curves (TikTok: `video_view_retention_second/percentage`; YouTube: `elapsed_video_time_ratio` + `audience_watch_ratio`, filtered to one video per request) and run `pipeline/tools/retention.py` with the episode's timeline.json.
2. Name the scene with the worst drop in each new video, look at its frames, write the likely cause in stories.md, and state the ONE thing today's episode changes because of it.
3. Compare with the previous video. Averages (watch time) don't show where people leave: never report them as if they did.
4. Under ~200 views a curve is a hint, not proof. Say so.

## Before delivering: check the finished file
Contact sheet of the first 12 s at 2 fps (no black or static stretch), YAVG per second, payoff second, loop.

## What the 2026-12-26 reading adds
- The spoken hook + face close on frame one fixed the 2-second leak: TikTok 1/2/3 s = 76/60/50 for The House Was Cheap vs 74/43/36 for The Fire Went Out (128 and 211 views, hints). Its 10 s (26%) is the best yet.
- NEW LEAK, REPEATED BEATS: The House Was Cheap loses 43% -> 28% in 4-8 s while three photos show the same reveal ("He's in the yard / kitchen / behind the lamp", same pose, plain view). RULE: in 4-10 s each beat escalates (closer, bigger, new fact); no list of three equal reveals.
- YouTube curve of The Fire Went Out (584 analytics views): all the loss is in 2-10 s (watch ratio 168% -> 108%), then nearly flat to the end. Same lesson as TikTok: fix the opening, not the build-up.
- Standalone vs A/B (full test review in stories.md): TikTok full watch 1.5-4.6% -> 10-18%, IG skip 48-64% -> 36-47%. Keep closed stories.

## What the 2026-12-27 reading adds (The Empty Chair, TikTok, a hint until reach arrives)
- 63% at 3 s, 43% at 10 s, 24% at 30 s: all three targets met for the first time. Raise them: 3 s >= 65, 10 s >= 45, 30 s >= 25.
- NEW LEAK, THE EMPTY BEAT: "You turn around. / Nobody." over a still empty chair for ~2.5 s loses 7 points in one second (6-7 s). A beat whose answer is "nothing" must still change something on screen.
- NEW LEAK, THE EARLY FULL REVEAL: the creature's whole face at 17.5-19 s (55% of the film) is followed by 37% -> 30% in three seconds. Once the mystery is fully seen, people go. RULE: reveal in stages and keep the full face for P in the last third.
