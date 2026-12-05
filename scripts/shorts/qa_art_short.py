#!/usr/bin/env python3
"""Programmatic QA gate for A.R.T Shorts (run before any Drive upload).

Checks: 1080x1920 / 30 fps / 20-25 s, H.264 + AAC stereo, high bitrate,
exact file name, captions == brief lines in order with the first one on screen
in the first second, logo present (static, semi-transparent) in the top-right,
no credit/tool/music strings in the container or SEO copy.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

BANNED = re.compile(r"\b(?:envato|music by|song|track:|stock|footage|credit|courtesy|pexels|pixabay|storyblocks|"
                    r"capcut|x264|lavf|lavc|ffmpeg|midjourney|generated|ai tool)\b", re.I)


def probe(path: Path) -> str:
    return subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr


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
    res["duration_20_25"] = 20.0 <= dur <= 25.0
    res["h264_aac_stereo_48k"] = "Video: h264" in info and "Audio: aac" in info and "48000 Hz, stereo" in info
    res["high_bitrate_>=12Mbps"] = br >= 12000
    res["4_5_clips_or_owner_shot_list"] = 4 <= len(render["clips_used"]) <= sb.get("max_clips", 5)
    seg = render["segment_lengths_s"]
    res["cuts_every_2_3s"] = all(1.9 <= s <= 3.1 for s in seg)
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
    res["no_credit_strings_in_file"] = not BANNED.search(
        subprocess.run(["strings", "-n", "6", str(video)], capture_output=True, text=True).stdout[:20_000_000])
    seo = sb["seo"]
    seo_text = " ".join([seo["title"], seo["description"], seo["pinned_comment"], *seo["hashtags"]])
    res["no_credit_lines_in_seo"] = not BANNED.search(seo_text)
    res["voiceover_none"] = sb.get("voiceover") is False
    return {"video": str(video), "duration_s": round(dur, 2), "bitrate_kbps": br,
            "checks": {k: bool(v) for k, v in res.items()}, "pass": bool(all(res.values()))}


if __name__ == "__main__":
    out = qa(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(out, indent=2))
    sys.exit(0 if out["pass"] else 1)
