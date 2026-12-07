#!/usr/bin/env python3
"""Programmatic QA gate for A.R.T Shorts (run before any Drive upload). 21 checks.

Checks: 1080x1920 / 30 fps / 20-25 s, H.264 + AAC stereo, high bitrate,
exact file name, captions == brief lines in order with the first one on screen
in the first second, logo present (static, semi-transparent) in the top-right,
no credit/tool/music strings in the container or SEO copy.

Owner rules added Dec 5 (checks 18-20):
  * music_steady_no_pauses          - the final mix has no pause, sag or beat drop-out (music_steady.py)
  * smooth_transitions_no_hard_cuts - every cut is a >=0.5 s dissolve/zoom-blur, no frame inside a
                                      transition carries >20 % of its change, and outside transitions
                                      nothing jumps more than camera motion does
  * watermark_on_every_frame        - the owner's watermark is detected in the top-right of EVERY frame
  * end_card_thank_you_subscribe    - the last ~3 s are the end card (THANK YOU FOR WATCHING + red SUBSCRIBE
                                      button + hook), the hook is the brief's pinned-comment question, and the
                                      last caption was readable for >= 2 s before the card
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import music_steady  # noqa: E402

# Smoothness is measured on 108x192 luma, mean |frame-to-frame| change (0-255):
MAX_FRAME_SHARE = 0.20  # inside a transition no single frame may carry >20 % of its total change
                        # (a hard cut puts ~100 % on one frame; our dissolves/whooshes measure 6-7 %)
MAX_JUMP_OUTSIDE = 8.0  # outside transitions only camera motion is allowed (measures 2-5);
                        # a hidden hard cut measures 40-60 (reference video)
WATERMARK_MIN_CORR = 0.8   # calibrated: logo frames 0.92-1.00, logo-free area <= 0.28

BANNED = re.compile(r"\b(?:envato|music by|song|track:|stock|footage|credit|courtesy|pexels|pixabay|storyblocks|"
                    r"capcut|x264|lavf|lavc|ffmpeg|midjourney|generated|ai tool)\b", re.I)
# signatures that real tools write into the media payload (case-sensitive, long enough that random
# compressed bytes do not hit them - a plain "song" can and did appear by chance in 22 Mbps H.264 data)
PAYLOAD_SIGS = re.compile(rb"x264 - core|Lavf\d|Lavc\d|Envato|envato|ENVATO|CapCut|Midjourney")


def file_has_credit_text(video: Path) -> bool:
    """True if the MP4 carries credit/tool/source text. All boxes except the media payload (mdat) -
    i.e. every place metadata, tags, encoder names and handler names live - are scanned with the
    full case-insensitive BANNED list; the mdat payload is scanned for real tool signatures."""
    data = video.read_bytes()
    meta, payload, i = bytearray(), b"", 0
    while i + 8 <= len(data):
        size = int.from_bytes(data[i:i + 4], "big")
        kind = data[i + 4:i + 8]
        hdr = 8
        if size == 1:
            size, hdr = int.from_bytes(data[i + 8:i + 16], "big"), 16
        elif size == 0:
            size = len(data) - i
        if kind == b"mdat":
            payload = data[i + hdr:i + size]
        else:
            meta += data[i:i + size]
        i += max(size, 8)
    text = re.findall(rb"[\x20-\x7e]{4,}", bytes(meta))
    return bool(BANNED.search(" ".join(t.decode() for t in text))) or bool(PAYLOAD_SIGS.search(payload))


def probe(path: Path) -> str:
    return subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr


END_CARD_MIN_RED = 15000  # saturated-red pixels in the SUBSCRIBE band of the last frame (button ~45k)


def end_card_red_pixels(video: Path, dur: float) -> int:
    """Count YouTube-red pixels in the button band (46-60 % of height) near the final frame."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{max(dur - 0.5, 0):.2f}", "-i", str(video),
                          "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).astype(np.int16)[int(0.46 * 1920):int(0.60 * 1920)]
    r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
    return int(((r > 180) & (g < 80) & (b < 80)).sum())


def qa(storyboard: Path, video: Path) -> dict:
    sb = json.loads(storyboard.read_text())
    render = json.loads((video.parent / f"{sb['slug']}.render.json").read_text())
    info = probe(video)
    res = {}
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    br = int(re.search(r"bitrate: (\d+) kb/s", info)[1])
    res["file_name_exact"] = video.name == sb["output_filename"]
    res["1080x1920"] = "1080x1920" in info
    res["30fps"] = " 30 fps" in info
    # MASTER SPEC 20-25 s; the storyboard may widen it only on the owner's request (schema caps at 35 s)
    res["duration_in_spec"] = sb.get("duration_min_s", 20.0) <= dur <= sb.get("duration_max_s", 25.0)
    res["h264_aac_stereo_48k"] = "Video: h264" in info and "Audio: aac" in info and "48000 Hz, stereo" in info
    res["high_bitrate_>=12Mbps"] = br >= 12000
    res["4_5_clips_or_owner_shot_list"] = 4 <= len(render["clips_used"]) <= sb.get("max_clips", 5)
    seg = render["segment_lengths_s"]
    lo, hi = sb.get("cut_spacing_s", [1.9, 3.1])
    res["cut_spacing_on_beat"] = all(lo <= s <= hi for s in seg)  # default 2-3 s; owner-set for slow edits
    tl = render["captions_timeline"]
    res["captions_exact_in_order"] = [c["caption"] for c in tl] == sb["captions"]
    res["hook_caption_under_1s"] = tl[0]["start_s"] < 1.0
    res["caption_35_40pct"] = 0.35 * 1920 <= render["caption_center_y_px"] <= 0.40 * 1920
    res["loops_to_open"] = sb["segments"][0]["image"] == sb["segments"][-1]["image"]

    # logo: top-right patch should be far more stable over time than the frame overall
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf", "fps=4,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080).astype(np.float32)
    d = sb["logo"]["diameter_px"]
    x0, y0 = 1080 - d - 44, 96
    core = fr[:, y0 + d // 2 - 12:y0 + d // 2 + 12, x0 + d // 2 - 40:x0 + d // 2 + 40]  # A.R.T text
    ring = fr[:, y0 + 2:y0 + 10, x0 + d // 2 - 10:x0 + d // 2 + 10]
    bg = fr[:, 300:1500, 100:980]
    res["logo_top_right_static"] = float(ring.std(0).mean()) < 0.6 * float(bg.std(0).mean()) and core.mean() > 0
    import hashlib
    logo_file = Path(__file__).resolve().parents[2] / sb["logo"]["path"]
    res["logo_is_official_file"] = hashlib.md5(logo_file.read_bytes()).hexdigest() == sb["logo"].get("md5")
    res["no_credit_strings_in_file"] = not file_has_credit_text(video)
    seo = sb["seo"]
    seo_text = " ".join([seo["title"], seo["description"], seo["pinned_comment"], *seo["hashtags"]])
    res["no_credit_lines_in_seo"] = not BANNED.search(seo_text)
    res["voiceover_none"] = sb.get("voiceover") is False

    # 18. steady upbeat music, no pauses (ignores only the short de-click fade on the last frames)
    steady = music_steady.analyse(music_steady.load_mono(video), tail_s=render.get("audio_end_fade_s", 0.35) + 0.05)
    res["music_steady_no_pauses"] = steady["steady"]

    # 19. smooth transitions: declared (>= 0.5 s, no hard-cut type) and measured (no big jumps)
    trs = render.get("transitions", [])
    declared = len(trs) == len(sb["segments"]) - 1 and all(
        t["type"] in ("crossfade", "zoom_blur") and t["duration_s"] >= 0.5 for t in trs)
    small = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf", "scale=108:192,format=gray",
                            "-f", "rawvideo", "-"], capture_output=True).stdout
    sm = np.frombuffer(small, np.uint8).reshape(-1, 192, 108).astype(np.float32)
    jumps = np.abs(np.diff(sm, axis=0)).mean((1, 2))
    inside = np.zeros(len(jumps), bool)
    worst_share = 0.0
    card = render.get("end_card")
    # the end card's 0.4 s blur/dim ramp + pop-ins are measured like a transition (spread, not a cut)
    measured = trs + ([{"at_s": card["start_s"] + 0.5, "duration_s": 1.0}] if card else [])
    for t in measured:
        a = max(0, int((t["at_s"] - t["duration_s"] / 2) * 30) - 1)
        b = min(len(jumps), int((t["at_s"] + t["duration_s"] / 2) * 30) + 2)
        inside[a:b] = True
        w = jumps[a:b]
        worst_share = max(worst_share, float(w.max() / (w.sum() + 1e-6)))
    max_jump = float(jumps[~inside].max()) if (~inside).any() else 0.0
    res["smooth_transitions_no_hard_cuts"] = declared and worst_share <= MAX_FRAME_SHARE and max_jump <= MAX_JUMP_OUTSIDE

    # 20. the owner's watermark on EVERY frame: correlate each frame's logo area with the logo itself
    crop = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf",
                           f"crop={d}:{d}:{x0}:{y0},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    patches = np.frombuffer(crop, np.uint8).reshape(-1, d, d).astype(np.float32)
    lg = Image.open(logo_file).convert("RGBA").resize((d, d), Image.LANCZOS)
    lum = np.asarray(lg.convert("L"), np.float32)
    mask = np.asarray(lg, np.float32)[..., 3] > 128
    ref = lum[mask] - lum[mask].mean()
    pv = patches[:, mask]
    pv = pv - pv.mean(1, keepdims=True)
    corr = (pv @ ref) / (np.linalg.norm(pv, axis=1) * np.linalg.norm(ref) + 1e-6)
    res["watermark_on_every_frame"] = len(corr) >= int(dur * 30) - 1 and float(corr.min()) >= WATERMARK_MIN_CORR

    # 21. end card: declared, hook taken from the brief, and the red SUBSCRIBE button really on screen
    ec = render.get("end_card") or {}
    last_cap_start = tl[-1]["start_s"] if tl else 0.0
    hook_ok = bool(ec) and ec.get("hook", "#") in seo.get("pinned_comment", "")
    timing_ok = bool(ec) and 2.5 <= ec["seconds"] <= 3.5 and ec["start_s"] - last_cap_start >= 2.0
    red_px = end_card_red_pixels(video, dur)
    res["end_card_thank_you_subscribe"] = hook_ok and timing_ok and red_px >= END_CARD_MIN_RED
    return {"video": str(video), "duration_s": round(dur, 2), "bitrate_kbps": br,
            "music": steady, "max_jump_outside_transitions": round(max_jump, 2),
            "worst_transition_frame_share": round(worst_share, 3), "end_card_red_px": red_px,
            "watermark_min_corr": round(float(corr.min()), 3), "frames_checked": int(len(corr)),
            "checks": {k: bool(v) for k, v in res.items()}, "pass": bool(all(res.values()))}


def qa_delivered(storyboard: Path, video: Path, hook: str) -> dict:
    """Re-check an already-delivered MP4 whose render report is gone (e.g. after a sandbox reset),
    after end_card.py was added to it. Runs every check that can be MEASURED from the file itself:
    format, duration, bitrate, credit strings, steady music, watermark on every frame, end card.
    (Shot/caption timing checks need the render report; those passed when the video first shipped.)"""
    sb = json.loads(storyboard.read_text())
    info = probe(video)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    br = int(re.search(r"bitrate: (\d+) kb/s", info)[1])
    res = {"file_name_exact": video.name == sb["output_filename"], "1080x1920": "1080x1920" in info,
           "30fps": " 30 fps" in info, "duration_20_25": 20.0 <= dur <= 25.0,
           "h264_aac_stereo_48k": "Video: h264" in info and "Audio: aac" in info and "48000 Hz, stereo" in info,
           "high_bitrate_>=12Mbps": br >= 12000,
           "no_credit_strings_in_file": not file_has_credit_text(video)}
    steady = music_steady.analyse(music_steady.load_mono(video), tail_s=0.4)
    res["music_steady_no_pauses"] = steady["steady"]
    d = sb["logo"]["diameter_px"]
    x0, y0 = 1080 - d - 44, 96
    logo_file = Path(__file__).resolve().parents[2] / sb["logo"]["path"]
    crop = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf",
                           f"crop={d}:{d}:{x0}:{y0},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    patches = np.frombuffer(crop, np.uint8).reshape(-1, d, d).astype(np.float32)
    lg = Image.open(logo_file).convert("RGBA").resize((d, d), Image.LANCZOS)
    lum = np.asarray(lg.convert("L"), np.float32)
    mask = np.asarray(lg, np.float32)[..., 3] > 128
    ref = lum[mask] - lum[mask].mean()
    pv = patches[:, mask] - patches[:, mask].mean(1, keepdims=True)
    corr = (pv @ ref) / (np.linalg.norm(pv, axis=1) * np.linalg.norm(ref) + 1e-6)
    res["watermark_on_every_frame"] = len(corr) >= int(dur * 30) - 1 and float(corr.min()) >= WATERMARK_MIN_CORR
    red_px = end_card_red_pixels(video, dur)
    res["end_card_thank_you_subscribe"] = hook in sb["seo"]["pinned_comment"] and red_px >= END_CARD_MIN_RED
    return {"video": str(video), "mode": "delivered (measured from file)", "duration_s": round(dur, 2),
            "bitrate_kbps": br, "music": steady, "watermark_min_corr": round(float(corr.min()), 3),
            "frames_checked": int(len(corr)), "end_card_red_px": red_px,
            "checks": {k: bool(v) for k, v in res.items()}, "pass": bool(all(res.values()))}


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[3] == "--delivered":
        out = qa_delivered(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[4])
        print(json.dumps(out, indent=2))
        sys.exit(0 if out["pass"] else 1)
    out = qa(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(out, indent=2))
    sys.exit(0 if out["pass"] else 1)
