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
- Its end card ("Thank you for watching" plus a subscribe button) and 22–45 s length come from a separate creative brief. They are not part of the batch 2 MASTER SPEC, which requires 20–25 s and loops back to the opening shot.
