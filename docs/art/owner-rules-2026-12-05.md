# A.R.T Shorts: owner rules added Dec 5, 2026

The owner's standing instruction, effective for every video from now on:

> Keep the music steady, upbeat, no pauses, make the transitions smooth.
> Also use only my watermark on the entire video.
> Reference video: `assets/reference-video.mp4` (on `main`).

These rules sit on top of the batch MASTER SPEC. How the pipeline enforces each one:

| Rule | Build (`scripts/shorts/`) | QA gate (`qa_art_short.py`) |
|---|---|---|
| Music steady and upbeat, no pauses | `cut_music.py` checks every beat-aligned window in the licensed track and keeps the steadiest one. It refuses a track that has no steady window. The loop fade is only 0.15 s, a de-click. | Check 18, `music_steady_no_pauses`, runs on the final MP4 and fails on any of: a 250 ms pause (below 35 % of median level), a 1 s sag (below 60 %), or a 1 s beat drop-out (below 35 % of median onset energy). |
| Smooth transitions | Every cut is a soft 0.6 s dissolve or a 0.7 s zoom-blur "whoosh", the reference video's transition at 3.6 s. There is no hard-cut option. Captions cross-dissolve with the pictures, and camera motion keeps going through every transition. | Check 19, `smooth_transitions_no_hard_cuts`: each cut must declare a transition of at least 0.5 s. Inside a transition, no single frame may carry more than 20 % of its change; a hard cut puts about 100 % on one frame, and our transitions measure 6–7 %. Outside transitions, no frame-to-frame jump may exceed 8/255. Camera motion measures 2–5, a hard cut 40–60. |
| Only the owner's watermark, on the entire video | Only `assets/art/art_logo.png` is used. It is md5-pinned (`9157dd6b…`) and identical to the owner's `art-yt-watermark-300.png`. It is placed top right at 140 px and 72 % opacity, composited last on every frame, transitions included. Source images must contain no other logo, lettering or watermark; this is confirmed in the frame-by-frame look. | Check 20, `watermark_on_every_frame`: every frame's top-right patch must correlate at least 0.8 with the logo. Calibrated values: logo frames 0.92–1.00, logo-free area 0.28 or lower. |

Notes from the reference video (29.2 s, 720x1280):
- There is one track at a steady level all the way through.
- The circular A.R.T logo sits top right and is the only mark.
- Long, continuously moving shots are joined by a zoom-blur whoosh or by cuts in motion.
- Its 22–45 s length comes from a separate creative brief. Batch 2 stays at 20–25 s.

## End card (owner correction, Dec 5): mandatory on every video

> "You didn't follow the rules of the subscribe options at the end."

Every video must end the way `docs/reference-video-guidelines.md` says: **"Thank you for watching" + a SUBSCRIBE
button + a hook**. This is a rule to apply, not something to ask about.

| Rule | Build | QA gate |
|---|---|---|
| End card on every video | `end_card.py` draws a 3.0 s card over the final shot. The picture blurs and dims, then three things pop in: "THANK YOU / FOR WATCHING", a red SUBSCRIBE pill with a play icon and bell, and the hook plus "Comment below". The hook is the question from the video's own pinned comment. `build_art_short.py` adds the card as a hold on the loop shot, so the content still has 2–3 s beat cuts and the total stays 20–25 s. The music plays on under the card. The watermark is still composited last. For a video that has already shipped, `end_card.py in.mp4 out.mp4 --hook "..."` re-encodes only the card frames. The audio is stream-copied bit for bit and the duration does not change. | Check 21, `end_card_thank_you_subscribe`: the hook must be a verbatim substring of `seo.pinned_comment`. The card must last 2.5–3.5 s. The last caption must get at least 2 s on screen before the card. At 0.5 s from the end, at least 15 000 SUBSCRIBE-red pixels must be measured in the 46–60 % band (real cards measure about 52 700; a video with no card measures 0). Files that shipped before this rule are re-checked with `qa_art_short.py <sb> <mp4> --delivered "<hook>"`, which runs every check that can be measured from the file. The end card's own 1 s build-in is measured like a transition in check 19. |

## Meteora redo (owner, Dec 5): owner photos, stomp drums, slow and steady, copy the reference

> "Redo Meteora ... Check what is the sweet spot from 22-35 seconds. Dont make the movement so fast of the
> images, keep it steady movement and slow for appreciation of the video. ... use the epic upbeat stomp
> drums ... Copy the reference and stick to it."

What the reference video does, and how the Meteora redo copies it. All of this is set in
`projects/art-meteora/storyboard.json`; the other videos keep the defaults unless the owner asks.

| Reference video | Meteora redo |
|---|---|
| 29.2 s long | About 30 s: 6 shots x 8 beats, a 4-beat loop shot, and a 3.5 s end card. QA reads the 22–35 s window from the storyboard. |
| Each shot holds about 3.5–4 s | Each shot holds 8 beats, 4.1 s at 117.5 BPM (`cut_spacing_s` [1.9, 4.3], `beats_per_cut` 8). |
| Slow, steady camera | `motion_zoom` 1.06 (was 1.14) and `pan_span` 0.03 (was 0.12), at constant speed. The median frame-to-frame change is 0.47, against 3.49 for the reference footage. |
| One zoom-blur whoosh near the start (3.5 s), soft dissolves after it | A zoom-blur at the first cut (4.2 s), then 0.8 s dissolves. |
| Bold condensed white capitals, dark outline and shadow, revealed word by word | Anton (OFL, `assets/fonts/`), 104 px, uppercase, 6 px stroke and a soft shadow, `reveal: words`. The old caption clears before the new one types in. The words are the exact brief lines, only drawn in capitals. |
| Blurred end card with THANK YOU FOR WATCHING, a red SUBSCRIBE button and a question that types in | Same, in Anton, with the pinned-comment hook typed in. `end_card.style`. |
| Logo top right | Unchanged: the official `art_logo.png`, 140 px, 72 % opacity. |
| One steady track | Epic Upbeat Stomp Drums Background (long version). The steadiest 31 s window, from 0:54.149, was chosen by `cut_music.py` (worst 250 ms level 0.79 of median). The 30 s and 1 min edits have stomp breaks that fail the no-pause rule. |

Pictures: the owner's own Meteora photos from Drive (6 of the 9 used). A 10th photo uploaded with them,
"pedras-negras mountains", is not Meteora and is not used.
