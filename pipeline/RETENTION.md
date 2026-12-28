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
| One Stop Closer (3D, closed story, rewind jump) | 86 | 55 | 45 | 23 | 19 | 18 |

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

## The narrator says the hook (user, 2026-12-25; RULE FOR EVERY NEXT VIDEO)
- The FIRST spoken line is the unsettling one, said by the narrator from the first second. Hook text on screen is not enough, and no calm set-up line ("You're camping with your friends.") goes before it.
- Why: The Fire Went Out on YouTube, first 7 hours (YouTube Studio's AI review, pasted by the user): 558 views, 42% stayed to watch, average view 25 s of 48 s, 5 likes, no comments or shares. More than half swiped away. Likely causes, not proven: dark first frame, he is small in the fog, calm first line. Its curve has not been read yet.
- TikTok curve of The Fire Went Out (user's screenshot, read by eye): about 40% left at 2 s, 20% at 7 s, 14% at 14 s, 11% at 25 s, 7% at the end. The loss is the first 2 seconds; after 14 s it is nearly flat, so don't speed up the build-up, fix the opening. First test of the fix: the new opening of The House Was Cheap (face close + spoken hook from frame one).
- Read 2026-12-25 ~12:15 PM NY, The Fire Went Out (~12-16 h old): YouTube 788 (3.3x the median 238 of the other shorts; One Stop Closer 1,221, Ending A 1,084), Instagram 219 (normal 204; avg watch 29.0 s = best ever, skip 45% vs One Stop Closer 36%), TikTok 180 (avg 8.3 s, 9.6% full watch). TikTok still watching at 2/3/10/30 s: Fire 39/33/17/9, One Stop Closer 64/54/25/18, Ending A 60/48/21/12. Of those still there at 3 s, about 21% reach the end (One Stop Closer and Ending A about 15%): the story holds, the opening loses them. The per-second TikTok curve can be read directly (video_view_retention_second / _percentage); no screenshots needed.

## Titles (2026-12-26)
YouTube: "The Watcher/Onlooker [House Listing]" had 11 views after 15 h; the three before it, titled with a hook, had about 1000 or more ("If he reaches your stop, don't ____" 1226). Not proof (Christmas night, scheduled upload), but titles are now a hook line with #shorts, never a series name in brackets. On 12-26 at about 11 AM NY the title was changed to "He's in every photo of this house. 📺 #shorts": check whether views move.
Same video on Instagram: skip rate 38% (The Fire Went Out 47%) but 15 s average watch (29 s): the opening holds, the middle loses people.

## The reference look (2026-12-27, user: "las animaciones de paralisisaldormir estan a otro nivel")
Measured on the user's screen recording of "Te despiertas en una sala con dos..." (116 s, 61.4K likes, 2K comments, 641 reposts, 1.7K shares, 5.1K saves):
- 3D that looks code-made: simple bodies, but every surface has a texture (concrete, knit, beard hairs, wrinkles), one motivated light, blurred background.
- At least 22 hard cuts in 116 s; close-ups of objects (hand, lock, numbers) between the faces. Faces act: brows, blinks, tears, mouth.
- Colour tells the story: red = somebody lied, cold green = calm. A number on the wall counts down (12, 11...).
- Captions word by word at the top, current word white, old words grey, key words in a black box. A/B as two picture tiles over the running scene.
- Our answer: pipeline/film3d/quality-test (physical materials, sculpted head, strand hair, shadows, depth of field, grade). Don't copy their story, characters or look.

## No awkward pauses (user, 2026-12-27)

"Hay pausas incomodas": in "Under You" v2 the voice stopped for 1 to 2 s while nothing new happened. Rule: between lines leave at most about 0.4 s. A longer silence is allowed only while something happens on screen (the shadow opens its arms, the chase, it dissolves). Before sending a film, print the gaps between the voice lines and cut the dead air next to the picture cuts (pipeline/film3d/under-you/poo_map.py does it for picture, voice and sound together).

## The synthesized music is out (user, 2026-12-27)

"Ya se lo que no me gusta. Es la musica." The scores drawn in code sound artificial. For "Under You" three sound versions were sent to compare: A recorded-sounding piano and strings, B an old summer record that dies when the shadow grips you, C no music. Whatever the user picks is the default from then on. The same goes for the effects ("los sfx son medio raros tambien"): no more effects drawn in code. Use generated realistic sounds (eleven_text_to_sound_v3, one sound per prompt, 2 to 33 credits each), few of them, only where something is seen on screen. See under-you/poo_sfx.py and under-you/sound/.

## Start bright, then switch (user, 2026-12-27)

For a story in a happy place: the voice starts a bit more lively (pitch about 140 Hz against the usual 100; 210 was too much) over a cheerful tune, and at the twist the tune dies and real horror music comes in, so the twist is felt more. First used in "Under You"; compare its curve at the twist with the other films before making it the default.

## The monster (user, 2026-12-27)

- It must not die quickly or easily: give it one more turn (it waits, the protection runs out) and a cost at the end.
- No angry slanted eyes (they look childish) and no more smiles for a while: "The Empty Chair" already used them twice. Small round eyes, and a strange shape instead of a face.
- Check every face up close, turned to the side too: eyes must follow the curve of the head and lean with it.

## Estructura de la regla

### Origen
Comparación de 2 Reels de @paralisisaldormir: "El payaso ciego, parte 1" (8,3 M de vistas) y "La misa del gallo" (1,1 M). Son solo 2 videos: es una hipótesis por probar, no una regla demostrada.

### Qué se vio
- El fuerte se entiende sin contexto. El flojo empieza a mitad de serie.
- El fuerte muestra al monstruo desde el primer instante. En el flojo, la amenaza visible llega hacia el segundo 82.
- El fuerte usa una amenaza y una regla. El flojo mezcla demasiadas ideas.
- El fuerte se compartió unas 12 veces más por cada mil vistas.
- Ambos cambian de plano cada 3-4 s: los cortes no explican la diferencia.

### Estructura para 40 segundos (adaptación nuestra)
| Tiempo | Qué pasa |
|---|---|
| 0-5 s | Monstruo en primer plano, una sola regla y tú rompiéndola |
| 5-15 s | Vuelta atrás: de dónde salió la regla |
| 15-30 s | Otra persona la rompe y paga |
| 30-40 s | El objeto del inicio regresa y te delata |

### Revisar antes de producir
- ¿La regla cabe en una frase?
- ¿Se entiende sin haber visto otro video?
- ¿Se ve la amenaza en el primer segundo?
- ¿Hay un solo monstruo y un solo objeto clave?
- ¿La historia es original? No copiar tramas, frases ni personajes.

### Prueba pendiente
3 historias cerradas contra 3 con votación A/B, con duración y horario parecidos. Comparar compartidos y guardados por cada mil vistas.

BUCLES ABIERTOS (técnica de @seo.bros, por probar)
- Cada frase contesta la pregunta anterior y abre otra.
- Al lado de cada frase del guion se escribe qué se pregunta el espectador. Si no se pregunta nada, se cambia o se saca.
- Nunca contestar la pregunta grande antes del final.
- Se permite UN alivio de 1 s o menos, justo antes del peor golpe.
- La pregunta puede abrirla la imagen, no solo la voz.
- La última respuesta abre la pregunta que lleva a la votación o al primer fotograma.
