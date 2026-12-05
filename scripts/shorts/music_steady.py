#!/usr/bin/env python3
"""Music steadiness analysis for A.R.T Shorts (owner rule, Dec 5: "keep the music steady
and upbeat, no pauses").

A bed fails if, anywhere except the final loop fade, it has
  * a PAUSE    - a 250 ms window quieter than 35 % of the bed's median loudness (shorter
                 gaps are just the space between kicks in a punchy beat, not a pause),
  * a SAG      - a 1 s stretch whose mean loudness is below 60 % of the median, or
  * a DROP-OUT - a 1 s stretch whose beat/onset energy is below 35 % of the median
                 (drums stop in a breakdown even though pads keep the level up).

Usage:  python3 scripts/shorts/music_steady.py <audio-or-video> [--tail 0.4]
The same functions are used by qa_art_short.py (check "music_steady_no_pauses")
and by cut_music.py (to pick a bed window that is steady from start to end).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

import numpy as np

SR = 22050
HOP = 512  # ~23 ms
PAUSE_RATIO, SAG_RATIO, DROPOUT_RATIO = 0.35, 0.60, 0.35
PAUSE_WIN_S = 0.25


def load_mono(path: Path, sr: int = SR) -> np.ndarray:
    """Decode any audio/video file to mono float32 via ffmpeg (works for MP4 renders too)."""
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(path), "-vn", "-ac", "1",
                        "-ar", str(sr), tmp.name], check=True)
        import soundfile as sf
        y, _ = sf.read(tmp.name, dtype="float32")
    return y


def curves(y: np.ndarray, sr: int = SR) -> tuple[np.ndarray, np.ndarray]:
    """Per-hop RMS loudness and onset (beat) strength."""
    import librosa
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=HOP)[0]
    onset = librosa.onset.onset_strength(y=y, sr=sr, hop_length=HOP)
    n = min(len(rms), len(onset))
    return rms[:n], onset[:n]


def rolling_mean(x: np.ndarray, w: int) -> np.ndarray:
    if len(x) < w:
        return np.array([x.mean()])
    c = np.cumsum(np.insert(x, 0, 0.0))
    return (c[w:] - c[:-w]) / w


def analyse(y: np.ndarray, sr: int = SR, tail_s: float = 0.4) -> dict:
    """Steadiness report for a whole bed (ignores the last `tail_s` seconds = loop fade)."""
    rms, onset = curves(y, sr)
    keep = max(1, len(rms) - int(tail_s * sr / HOP))
    rms, onset = rms[:keep], onset[:keep]
    med_r, med_o = float(np.median(rms)) + 1e-9, float(np.median(onset)) + 1e-9
    w100, w1s = max(1, int(PAUSE_WIN_S * sr / HOP)), max(1, int(1.0 * sr / HOP))
    r100 = rolling_mean(rms, w100) / med_r
    r1s = rolling_mean(rms, w1s) / med_r
    o1s = rolling_mean(onset, w1s) / med_o
    t = lambda i: round(i * HOP / sr, 2)  # noqa: E731
    rep = {
        "min_250ms_loudness_ratio": round(float(r100.min()), 3), "at_s": t(int(r100.argmin())),
        "min_1s_loudness_ratio": round(float(r1s.min()), 3), "sag_at_s": t(int(r1s.argmin())),
        "min_1s_beat_ratio": round(float(o1s.min()), 3), "dropout_at_s": t(int(o1s.argmin())),
    }
    rep["pause"] = rep["min_250ms_loudness_ratio"] < PAUSE_RATIO
    rep["sag"] = rep["min_1s_loudness_ratio"] < SAG_RATIO
    rep["dropout"] = rep["min_1s_beat_ratio"] < DROPOUT_RATIO
    rep["steady"] = not (rep["pause"] or rep["sag"] or rep["dropout"])
    return rep


def window_score(rms: np.ndarray, onset: np.ndarray, start: int, length: int,
                 ref_r: float, ref_o: float) -> float:
    """Worst-case steadiness of one candidate window, using EXACTLY the QA rules
    (dips relative to the window's own median). Score >= 1 means it passes all three
    rules; the window must also be at least 85 % as loud as the track's median, so a quiet
    intro/breakdown cannot win just because it is evenly quiet."""
    r = rms[start:start + length]
    o = onset[start:start + length]
    med_r, med_o = float(np.median(r)) + 1e-9, float(np.median(o)) + 1e-9
    w250, w1s = max(1, int(PAUSE_WIN_S * SR / HOP)), max(1, int(1.0 * SR / HOP))
    score = min(rolling_mean(r, w250).min() / (PAUSE_RATIO * med_r),
                rolling_mean(r, w1s).min() / (SAG_RATIO * med_r),
                rolling_mean(o, w1s).min() / (DROPOUT_RATIO * med_o))
    if med_r < 0.85 * ref_r:  # clearly quieter than the track as a whole -> not "upbeat"
        score *= med_r / (0.85 * ref_r)
    return float(score)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("path", type=Path)
    ap.add_argument("--tail", type=float, default=0.4, help="seconds at the end to ignore (loop fade)")
    a = ap.parse_args()
    print(json.dumps(analyse(load_mono(a.path), tail_s=a.tail), indent=2))
