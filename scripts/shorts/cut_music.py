#!/usr/bin/env python3
"""Cut a beat-aligned music bed for an A.R.T Short from a full licensed track.

Most stock tracks open with a soft intro. The Shorts spec wants energy from second 1,
so we start the bed on the strongest beat near the drop (``--near``), keep ``--length``
seconds, and add a 15 ms fade-in so the first frame does not click. The builder
re-detects beats on the excerpt, so cuts stay on the beat.

    python3 scripts/shorts/cut_music.py track.wav projects/<slug>/audio/music.wav --near 16
"""
from __future__ import annotations

import argparse
import subprocess

import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--near", type=float, required=True, help="approximate drop time in seconds")
    ap.add_argument("--window", type=float, default=2.5, help="search +/- seconds around --near")
    ap.add_argument("--length", type=float, default=30.0)
    a = ap.parse_args()

    import librosa

    y, sr = librosa.load(a.src, sr=22050, mono=True)
    onset = librosa.onset.onset_strength(y=y, sr=sr)
    _, beats = librosa.beat.beat_track(onset_envelope=onset, sr=sr)
    bt = librosa.frames_to_time(beats, sr=sr)
    cand = [i for i, t in enumerate(bt) if abs(t - a.near) <= a.window]
    if not cand:
        raise SystemExit("no beat near --near")
    # strongest onset among candidate beats = the drop hit
    best = max(cand, key=lambda i: onset[beats[i]])
    start = float(bt[best])
    if start + a.length > len(y) / sr:
        raise SystemExit("excerpt runs past the end of the track")

    seg = y[int(start * sr): int((start + a.length) * sr)]
    rms = librosa.feature.rms(y=seg)[0]
    fps = sr / 512
    head, body = rms[: int(2 * fps)].mean(), rms.mean()
    print(f"start={start:.3f}s  head_rms={head:.3f}  body_rms={body:.3f}  ratio={head / body:.2f}")

    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{start:.3f}", "-t", f"{a.length:.3f}",
        "-i", a.src, "-af", "afade=t=in:st=0:d=0.015", "-ac", "2", "-ar", "44100", "-map_metadata", "-1", a.dst,
    ], check=True)


if __name__ == "__main__":
    main()
