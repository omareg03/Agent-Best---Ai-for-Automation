#!/usr/bin/env python3
"""QA for a 3-part A.R.T Short (build_parts_short.py): the 3 delivered parts + the stitched final.

    python3 scripts/shorts/qa_parts_short.py projects/art-waitomo/storyboard.json projects/art-waitomo/renders

Every check must pass before delivery. Writes <renders>/<slug>.qa.json.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import music_steady  # noqa: E402
from qa_art_short import file_has_credit_text  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
W, H, FPS = 1080, 1920, 30
SW, SH = 108, 192           # analysis size (luma)
MAX_JUMP = 12.0             # mean |frame diff| (0-255) above this = a hard cut / glitch (dissolves here measure < 4)
BLACK_MEAN, BLACK_P99 = 6.0, 30.0
FREEZE_DIFF = 0.02          # two consecutive frames this similar = a repeated frame


def probe(path: Path) -> dict:
    info = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    v = re.search(r"Video: .*?, (\d+)x(\d+)[ ,].*?([\d.]+) fps", info)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+), .*?bitrate: (\d+) kb/s", info)
    return {"w": int(v[1]), "h": int(v[2]), "fps": float(v[3]), "has_audio": "Audio:" in info,
            "container_s": int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]), "kbps": int(d[4])}


def luma_frames(path: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", f"scale={SW}:{SH},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SH, SW).astype(np.float32)


def red_band(path: Path) -> np.ndarray:
    """Saturated YouTube-red pixels in the SUBSCRIBE band (46-60 % height), per frame, at 1/4 size."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", "scale=270:480", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270, 3).astype(np.int16)[:, int(0.46 * 480):int(0.60 * 480)]
    # button red is (230, 18, 18): G/B stay under ~20 after encoding. Orange-red roofs (e.g. Bled, G ~70) must not count.
    return ((f[..., 0] > 180) & (f[..., 1] < 45) & (f[..., 2] < 45)).sum((1, 2))


def audio(path: Path, sr: int = 22050) -> np.ndarray:
    return music_steady.load_mono(path, sr)


def qa(sb_path: Path, renders: Path) -> dict:
    sb = json.loads(sb_path.read_text())
    rep = json.loads((renders / f"{sb['slug']}.render.json").read_text())
    stem = Path(sb["output_filename"]).stem
    parts = [renders / f"{stem} - Part {p + 1}.mp4" for p in range(sb["parts"])]
    final = renders / sb["output_filename"]
    ps, n_part = sb["part_seconds"], sb["part_seconds"] * FPS
    total_s = ps * sb["parts"]
    checks = {}

    def chk(name, ok, detail):
        checks[name] = {"pass": bool(ok), "detail": detail}

    # 1-2) format + exact durations
    infos = {p.name: probe(p) for p in parts + [final]}
    lf = {p.name: luma_frames(p) for p in parts + [final]}
    chk("format_1080x1920_30fps", all(i["w"] == W and i["h"] == H and abs(i["fps"] - FPS) < 0.01 for i in infos.values()),
        {k: f"{v['w']}x{v['h']} {v['fps']}fps" for k, v in infos.items()})
    chk("parts_exactly_10s", all(len(lf[p.name]) == n_part for p in parts),
        {p.name: f"{len(lf[p.name])} frames = {len(lf[p.name]) / FPS:.3f}s" for p in parts})
    chk("final_exactly_30s", len(lf[final.name]) == total_s * FPS,
        f"{len(lf[final.name])} frames = {len(lf[final.name]) / FPS:.3f}s (container {infos[final.name]['container_s']}s)")
    chk("audio_present", all(i["has_audio"] for i in infos.values()), "music track in every file")

    # 3) no black frames, no frozen/repeated frames, no hard cuts
    fin = lf[final.name]
    black = [i for i, f in enumerate(fin) if f.mean() < BLACK_MEAN and np.percentile(f, 99) < BLACK_P99]
    chk("no_black_frames", not black, f"black frames: {black[:10]}")
    d = np.abs(np.diff(fin, axis=0)).mean((1, 2))
    frozen = [i + 1 for i, x in enumerate(d) if x < FREEZE_DIFF]
    chk("no_repeated_frames", not frozen, f"min frame-to-frame change {d.min():.3f} (frames {frozen[:10]})")
    chk("smooth_no_hard_cuts", d.max() < MAX_JUMP,
        f"max mean frame change {d.max():.2f} at {np.argmax(d) / FPS:.2f}s (limit {MAX_JUMP}); "
        f"around 10s: {d[295:306].max():.2f}, around 20s: {d[595:606].max():.2f}")

    # 4) stitch order + content: final == Part 1 / 2 / 3 outside the 0.3 s dissolves
    hl, hr = sb["handle_frames"]
    errs = []
    for p in range(sb["parts"]):
        a = p * n_part + (hr if p > 0 else 0)
        b = (p + 1) * n_part - (hl if p < sb["parts"] - 1 else 0)
        e = np.abs(fin[a:b] - lf[parts[p].name][a - p * n_part:b - p * n_part]).mean()
        errs.append(round(float(e), 3))
    chk("final_is_part1_part2_part3_in_order", max(errs) < 1.5, f"mean |final - part| per part: {errs}")
    xf = [(p * n_part - hl, p * n_part + hr) for p in range(1, sb["parts"])]
    chk("part_dissolves_0p3s", (hl + hr) / FPS == 0.3, f"dissolve frames {[list(x) for x in xf]} = {(hl + hr) / FPS}s")

    # 5) music: ONE continuous bed (never restarted), steady, no pauses
    bed = audio(REPO / sb["music"]["path"])
    fa = audio(final)
    n = min(len(fa), int(29.8 * 22050))
    corr = float(np.corrcoef(fa[:n], bed[:n])[0, 1])
    seams = []
    for s in (10, 20):
        a, b = int((s - 1) * 22050), int((s + 1) * 22050)
        seams.append(round(float(np.corrcoef(fa[a:b], bed[a:b])[0, 1]), 4))
    chk("music_continuous_not_restarted", corr > 0.98 and min(seams) > 0.98,
        f"final audio vs bed corr {corr:.4f}; at the 10 s / 20 s seams {seams}")
    an = music_steady.analyse(fa, tail_s=0.3)
    chk("music_steady_no_pauses", an["steady"], an)
    for p, path in enumerate(parts):
        pa = audio(path)
        a = int(p * ps * 22050)
        m = min(len(pa), int((ps - 0.05) * 22050))
        c = float(np.corrcoef(pa[int(0.05 * 22050):m], bed[a + int(0.05 * 22050):a + m])[0, 1])
        checks.setdefault("parts_use_same_bed_slice", {"pass": True, "detail": {}})
        checks["parts_use_same_bed_slice"]["detail"][path.name] = round(c, 4)
        checks["parts_use_same_bed_slice"]["pass"] &= c > 0.98

    # 6) captions: exact text, one at a time, fully out before the next, max 2 lines, clear of dissolves + card
    sc = rep["scenes"]
    texts_ok = [s["caption"] for s in sc] == [s["caption"] for s in sb["scenes"]]
    gaps = [round(b["caption_on_s"][0] - a["caption_on_s"][1], 3) for a, b in zip(sc, sc[1:])]
    chk("captions_exact_and_in_order", texts_ok and len(sc) == 9, [s["caption"] for s in sc])
    chk("one_caption_at_a_time", min(gaps) >= 0.2, f"empty gap between captions (s): {gaps}")
    chk("captions_max_2_lines", all(len(s["lines"]) <= 2 for s in sc), {s["caption"]: s["lines"] for s in sc})
    part_ok = all(int(s["caption_on_s"][0] // ps) == s["part"] - 1 and s["caption_on_s"][1] <= s["part"] * ps for s in sc)
    chk("captions_in_their_part", part_ok, "captions 1-3 in Part 1, 4-6 in Part 2, 7-9 in Part 3")
    dis_clear = all(not (s["caption_on_s"][0] < b / FPS and s["caption_on_s"][1] > a / FPS) for s in sc for a, b in xf)
    chk("no_caption_during_part_dissolve", dis_clear, "part-to-part dissolves are caption free")
    card0 = rep["end_card"]["start_s"]
    chk("last_caption_clears_before_end_card", sc[-1]["caption_on_s"][1] <= card0, f"last caption off {sc[-1]['caption_on_s'][1]}s, card {card0}s")

    # 7) end card only in the last 3 s of Part 3 / final
    rf, r_parts = red_band(final), [red_band(p) for p in parts]
    c0 = int(card0 * FPS)
    early = int(rf[:c0].max())
    late = int(rf[-15:].min())
    p12 = max(int(r.max()) for r in r_parts[:-1])
    chk("end_card_last_3s_only", early < 300 and late > 2000 and p12 < 300 and card0 == total_s - 3,
        f"button-red px (1/4 size): before {card0}s max {early}, last 0.5 s min {late}, Parts 1-2 max {p12}")

    # 8) clean picture + clean metadata
    chk("no_watermark_or_logo", sb.get("watermark") is None and rep.get("watermark") is None,
        "rendered clean: no logo / watermark layer (owner adds his own)")
    chk("no_credit_or_tool_text", not any(file_has_credit_text(p) for p in parts + [final]), "metadata + payload scan")
    chk("high_bitrate", all(i["kbps"] > 8000 for i in infos.values()), {k: f"{v['kbps']} kb/s" for k, v in infos.items()})

    out = {"pass": all(c["pass"] for c in checks.values()), "n_checks": len(checks),
           "n_pass": sum(c["pass"] for c in checks.values()), "checks": checks}
    (renders / f"{sb['slug']}.qa.json").write_text(json.dumps(out, indent=2, default=str))
    return out


if __name__ == "__main__":
    res = qa(Path(sys.argv[1]), Path(sys.argv[2]))
    for k, v in res["checks"].items():
        print(("PASS " if v["pass"] else "FAIL ") + k + ": " + json.dumps(v["detail"], default=str)[:220])
    print(f"QA {res['n_pass']}/{res['n_checks']} {'PASS' if res['pass'] else 'FAIL'}")
    sys.exit(0 if res["pass"] else 1)
