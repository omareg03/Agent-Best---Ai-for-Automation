# A.R.T Shorts pipeline (music-only, 20-25 s vertical)

Use this for Amazing Random Things Shorts. The long-form `video_pipeline` targets
narrated films. These are short music beds with a few clips, so this pipeline is
much smaller.

```
projects/<slug>/storyboard.json   # brief -> storyboard (validated by schemas/art_short.schema.json)
projects/<slug>/keyframes/*.png   # 4-5 source shots (git-ignored)
projects/<slug>/clips/*.mp4       # optional REAL footage per shot, named k1..k5 (git-ignored)
projects/<slug>/audio/music.wav   # claim-cleared Envato bed licensed to the channel (git-ignored)
projects/<slug>/renders/          # final MP4 + render report (git-ignored)
```

```bash
python scripts/shorts/build_art_short.py projects/art-socotra/storyboard.json
python scripts/shorts/qa_art_short.py projects/art-socotra/storyboard.json "projects/art-socotra/renders/Socotra.mp4"
```

Real footage: if `projects/<slug>/clips/<key>.mp4` exists for a shot, that shot is rendered from
the clip instead of the still. The clip is centre-cropped to 1080x1920 at 30 fps and keeps its own
camera motion (no synthetic push or pan is added); a clip longer than the shot is used at its own
speed, a shorter one is stretched across the shot. Stills stay as the fallback for any shot without
a clip, so footage can arrive one place at a time. The shot list for every video is in
`docs/art/batch2-footage-brief.md`.

What the builder enforces (MASTER SPEC):
- 1080x1920, 30 fps, 20-25 s, H.264 at about 20 Mb/s plus AAC 320k at 48 kHz.
- Cuts snap to the detected musical beat grid, every 2-3 s.
- 0.36 s smoothstep crossfades between shots.
- The opening shot is the strongest, and the last segment resolves back to the
  opening frame so the Short loops.
- Captions are burned in, white DejaVu Sans Bold with a black outline and no box.
  They are centred 37.5 % down the frame, and each one fades in over 120 ms.
  The first caption is on screen from frame 0.
- The logo is the official `assets/art/art_logo.png` (the file from the Drive upload
  folder, md5-pinned in each storyboard; the build refuses any other file). It goes
  top-right, 140 px, at 72 % opacity.
- No x264 SEI, encoder tags or metadata are written. QA greps the file for
  credit, tool and music strings.

Every caption string comes from the brief word for word. Never edit captions or
facts in the storyboard without a source.
