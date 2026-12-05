#!/usr/bin/env python3
"""Cut a beat-aligned, STEADY music bed for an A.R.T Short from a full licensed track.

Owner rules: energy from second 1, and "keep the music steady and upbeat, no pauses"
(Dec 5). Stock tracks often open with a soft intro and have breakdowns, fills or
stops in the middle, so:

  * every beat in the track (or within +/- --window of --near) is a candidate start;
  * each candidate window of --length seconds is scored by music_steady.window_score,
    i.e. its WORST 250 ms loudness, worst 1 s loudness and worst 1 s beat energy,
    all measured against the whole track's median (a quiet section cannot pass);
  * the steadiest window wins (ties go to the stronger opening hit);
  * a 15 ms fade-in stops the first frame from clicking.

The builder re-detects beats on the excerpt, so cuts stay on the beat, and
qa_art_short.py re-checks steadiness on the final MP4.

    python3 scripts/shorts/cut_music.py track.wav projects/<slug>/audio/music.wav            # search whole track
    python3 scripts/shorts/cut_music.py track.wav projects/<slug>/audio/music.wav --near 16  # prefer around 16 s
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import music_steady as ms  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--near", type=float, default=None, help="optional preferred start (s); default: whole track")
    ap.add_argument("--window", type=float, default=6.0, help="search +/- seconds around --near")
    ap.add_argument("--length", type=float, default=30.0, help="bed length; must cover the video (<= 25 s) plus margin")
    a = ap.parse_args()

    import librosa

    y, sr = librosa.load(a.src, sr=ms.SR, mono=True)
    rms, onset = ms.curves(y, sr)
    ref_r, ref_o = float(np.median(rms)), float(np.median(onset))
    _, beats = librosa.beat.beat_track(onset_envelope=onset, sr=sr, hop_length=ms.HOP)
    bt = librosa.frames_to_time(beats, sr=sr, hop_length=ms.HOP)
    length_h = int(a.length * sr / ms.HOP)
    cand = [i for i, t in enumerate(bt)
            if t + a.length <= len(y) / sr - 0.2 and (a.near is None or abs(t - a.near) <= a.window)]
    if not cand:
        raise SystemExit("no candidate beat (track too short or --near out of range)")
    scored = [(ms.window_score(rms, onset, int(beats[i]), length_h, ref_r, ref_o), onset[beats[i]], i) for i in cand]
    score, _, best = max(scored, key=lambda s: (round(s[0], 2), s[1]))
    start = float(bt[best])

    seg = y[int(start * sr): int((start + a.length) * sr)]
    rep = ms.analyse(seg, sr, tail_s=0.0)
    print(f"start={start:.3f}s  steadiness_score={score:.2f}  "
          f"min250ms={rep['min_250ms_loudness_ratio']}  min1s={rep['min_1s_loudness_ratio']}  "
          f"beat1s={rep['min_1s_beat_ratio']}  steady={rep['steady']}")
    if score < 1.0 or not rep["steady"]:
        raise SystemExit("no steady window of this length in the track - pick another track")

    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{start:.3f}", "-t", f"{a.length:.3f}",
        "-i", a.src, "-af", "afade=t=in:st=0:d=0.015", "-ac", "2", "-ar", "44100", "-map_metadata", "-1", a.dst,
    ], check=True)


if __name__ == "__main__":
    main()
