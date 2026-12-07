#!/usr/bin/env python3
"""Build an A.R.T 30 s travel Short as 3 x 10 s parts + one stitched final file.

    python3 scripts/shorts/build_parts_short.py projects/art-waitomo/storyboard.json --out-dir projects/art-waitomo/renders

Owner spec (Dec 6, Waitomo prompt):
  * 1080x1920, 30 fps; Part 1 = 0-10 s, Part 2 = 10-20 s, Part 3 = 20-30 s; final = exactly 30 s
  * music only, ONE continuous steady bed (~120 BPM) across all 30 s, never restarted, no pauses
  * a different scene for every caption, slow drone-style moves (slow push / pan / tilt), no fast cuts
  * smooth transitions only: gentle cross dissolves inside a part, 0.3 s dissolve between parts
  * captions: bold condensed sans, ALL CAPS, white with thick black outline, centred, max 2 lines,
    slide up + scale in, hold still, glide out; ONE at a time, each fully gone before the next appears
  * end card only in the last 3 s of Part 3: THANK YOU FOR WATCHING + SUBSCRIBE button (play icon, bell) + hook
  * CLEAN picture: no watermark / logo (owner adds his own in his editor)

How the parts and the stitch fit together exactly:
  every part is rendered with a few frames of extra picture ("handles") on its inner edges; the
  0.3 s (9 frame) dissolve between two parts is centred on the 10 s / 20 s mark, so
  305 + 309 + 304 - 2 * 9 = 900 frames = exactly 30.000 s. The delivered part files are exactly the
  300 frames of their own 10 s window. The final file's audio is the music bed itself (0-30 s), so the
  music is continuous and never restarts at a part boundary.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_art_short import render_view, smoothstep  # noqa: E402
from end_card import EndCard, _smooth  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
W, H, FPS = 1080, 1920, 30
ENC = ["-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-maxrate", "24M", "-bufsize", "48M", "-g", "60",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
       "-bsf:v", "filter_units=remove_types=6,h264_metadata=colour_primaries=1:transfer_characteristics=1:"
                 "matrix_coefficients=1:video_full_range_flag=0",
       "-metadata:s:v:0", "encoder=", "-metadata:s:a:0", "encoder=",
       "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
       "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
       "-movflags", "+faststart"]
VF_OUT = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"


def ease_out_cubic(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def ease_in_cubic(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u ** 3


# ------------------------------------------------------------------ captions
class Caption:
    """One caption block: bold condensed caps, white, thick black outline, soft shadow, slight italic lean
    (the owner's reference look). Auto-sized so it never needs more than 2 lines."""

    def __init__(self, text: str, st: dict, forced_lines: list[str] | None = None):
        """forced_lines: optional display line break for a 2-line caption (must join back to the exact text)."""
        self.text = text
        if forced_lines and " ".join(forced_lines) != text:
            raise SystemExit(f"forced lines {forced_lines} do not match the caption text {text!r}")
        font_path = str(REPO / st["font"])
        maxw = st.get("max_width_px", 960)
        shear = st.get("shear", 0.12)
        px = st.get("font_px", 104)
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        while True:
            font = ImageFont.truetype(font_path, px)
            lim = maxw - shear * px * 2.4
            if forced_lines:
                lines = forced_lines if max(tmp.textlength(l, font=font) for l in forced_lines) <= lim else None
            else:
                lines = self._wrap(text, font, lim, tmp)
            if lines is not None or px <= st.get("min_font_px", 64):
                break
            px -= 2
        if lines is None:
            raise SystemExit(f"caption does not fit in 2 lines: {text}")
        self.lines, self.px = lines, px
        stroke, shadow = st.get("stroke_px", 9), st.get("shadow_px", 6)
        lh = int(px * st.get("line_height", 1.08))
        widths = [tmp.textlength(l, font=font) for l in lines]
        pad = stroke + shadow + 10
        bw, bh = int(max(widths)) + 2 * pad, lh * (len(lines) - 1) + int(px * 1.25) + 2 * pad
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        sh = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        sd, d = ImageDraw.Draw(sh), ImageDraw.Draw(im)
        for i, (l, lw) in enumerate(zip(lines, widths)):
            x, y = (bw - lw) / 2, pad + i * lh
            sd.text((x + shadow * 0.6, y + shadow), l, font=font, fill=(0, 0, 0, 160), stroke_width=stroke,
                    stroke_fill=(0, 0, 0, 160))
            d.text((x, y), l, font=font, fill=(255, 255, 255, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow * 0.7)), im)
        if shear:  # lean right like the reference captions: top rows shift right by shear * height
            nw = int(bw + shear * bh) + 2
            im = im.transform((nw, bh), Image.AFFINE, (1, shear, -shear * bh, 0, 1, 0), resample=Image.BICUBIC)
        self.im = im
        self.width = im.width

    @staticmethod
    def _wrap(text, font, maxw, d) -> list[str] | None:
        if d.textlength(text, font=font) <= maxw:
            return [text]
        words, best = text.split(), None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            wmax = max(d.textlength(a, font=font), d.textlength(b, font=font))
            if wmax <= maxw and (best is None or wmax < best[0]):
                best = (wmax, [a, b])
        return best[1] if best else None


def paste(frame: np.ndarray, im: Image.Image, cx: float, cy: float, scale: float, alpha: float) -> None:
    if alpha <= 0.003:
        return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) / 255.0
    h, w = a.shape[:2]
    x, y = int(round(cx - w / 2)), int(round(cy - h / 2))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    a = a[y0 - y:y1 - y, x0 - x:x1 - x]
    reg = frame[y0:y1, x0:x1]
    al = a[..., 3:4] * alpha
    reg[:] = reg * (1 - al) + a[..., :3] * 255.0 * al


# ------------------------------------------------------------------ timeline
def beat_times(music: Path) -> np.ndarray:
    import librosa
    y, sr = librosa.load(str(music), sr=22050, mono=True)
    _, b = librosa.beat.beat_track(y=y, sr=sr, start_bpm=120, tightness=400)
    bt = librosa.frames_to_time(b, sr=sr)
    step = float(np.median(np.diff(bt)))
    while bt[0] - step > -0.05:
        bt = np.concatenate([[bt[0] - step], bt])
    return bt


def plan(sb: dict, bt: np.ndarray) -> dict:
    part_s, nparts = sb["part_seconds"], sb["parts"]
    card_s = sb["end_card"]["seconds"]
    total = part_s * nparts
    per = sb["captions_per_part"]
    bounds = []  # scene k: [a, b) picture time (inside its part)
    for p in range(nparts):
        p0, p1 = p * part_s, (p + 1) * part_s
        cap_end = p1 - card_s if p == nparts - 1 else p1
        # scene lengths follow optional per-scene weights (longer captions get a little more time)
        wts = [sb["scenes"][p * per + j].get("weight", 1.0) for j in range(per)]
        cum = np.concatenate([[0], np.cumsum(wts)]) / sum(wts)
        ideal = [p0 + (cap_end - p0) * c for c in cum]
        grid = np.sort(np.concatenate([bt, (bt[1:] + bt[:-1]) / 2]))  # beats + half beats
        snapped = [ideal[0]]
        for x in ideal[1:-1]:  # inner caption changes land on the music grid (max 0.13 s shift)
            b = grid[np.argmin(np.abs(grid - x))]
            snapped.append(float(b) if abs(b - x) <= 0.13 else x)
        snapped.append(cap_end)
        for j in range(per):
            a, b = snapped[j], snapped[j + 1]
            bounds.append({"part": p, "a": a, "b": b, "cap_end": b,
                           "pic_end": p1 if (j == per - 1) else b})
    return {"total": total, "scenes": bounds, "card_start": total - card_s}


# ------------------------------------------------------------------ real footage + grade
def clip_info(path: Path) -> tuple[int, int, float, float]:
    info = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    import re
    v = re.search(r"Video: .*?, (\d+)x(\d+)[ ,\[].*?([\d.]+) fps", info)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    return int(v[1]), int(v[2]), float(v[3]), int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3])


class ClipSource:
    """A scene cut from real footage. scene keys: clip (repo/workspace path), clip_in (s), speed
    (0.5 = half-speed slow motion; 59.94 fps sources give true slow motion, every source frame used),
    optional max_width (working resolution). The used source window is decoded once to JPEG frames."""

    def __init__(self, sc: dict, span: tuple[float, float], work_dir: Path):
        path = REPO / sc["clip"]
        w, h, fps, dur = clip_info(path)
        self.speed, self.t_in = float(sc.get("speed", 1.0)), float(sc.get("clip_in", 0.0))
        need = (span[1] - span[0]) * self.speed
        if self.t_in + need > dur - 0.05:
            raise SystemExit(f"{sc['clip']}: needs {self.t_in:.2f}+{need:.2f}s but the clip is {dur:.2f}s")
        mw = min(int(sc.get("max_width", 2160)), w)
        mw -= mw % 2
        tag = f"{Path(sc['clip']).stem[:40]}_{self.t_in:.3f}_{need:.3f}_{mw}"
        self.dir = work_dir / "clips" / tag
        if not (self.dir / "done").exists():
            self.dir.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{self.t_in:.3f}", "-i", str(path),
                            "-t", f"{need + 0.25:.3f}", "-vf", f"scale={mw}:-2:flags=lanczos,format=yuvj420p",
                            "-q:v", "2", str(self.dir / "f%05d.jpg")], check=True)
            (self.dir / "done").write_text("ok")
        self.files = sorted(self.dir.glob("f*.jpg"))
        self.fps = fps
        self.size = Image.open(self.files[0]).size
        self._cache: dict[int, Image.Image] = {}

    def _img(self, i: int) -> Image.Image:
        i = min(max(i, 0), len(self.files) - 1)
        if i not in self._cache:
            if len(self._cache) > 2:
                self._cache.pop(next(iter(self._cache)))
            self._cache[i] = Image.open(self.files[i]).convert("RGB")
        return self._cache[i]

    def frame_at(self, t_rel: float) -> Image.Image:
        x = t_rel * self.speed * self.fps
        i, a = int(math.floor(x)), x - math.floor(x)
        if a < 0.08 or i + 1 >= len(self.files):
            return self._img(i)
        if a > 0.92:
            return self._img(i + 1)
        return Image.blend(self._img(i), self._img(i + 1), a)   # 30 fps sources: blend, no judder


class Grade:
    """One consistent cinematic look over every clip (colour-match first, then the look):
    gentle S-curve contrast, a little saturation, warm highlights / cool shadows, soft vignette."""

    def __init__(self, cfg: dict | None):
        self.cfg = cfg or {}
        if not self.cfg:
            return
        x = np.arange(256, dtype=np.float32) / 255.0
        c = self.cfg.get("contrast", 0.0)
        s_curve = x + c * (x - 0.5) * (1 - np.abs(2 * x - 1)) * 2       # S-curve, endpoints fixed
        warm = self.cfg.get("split_tone", 0.0)
        r = np.clip(s_curve + warm * (x - 0.35).clip(0) * 0.6, 0, 1)
        b = np.clip(s_curve + warm * (0.45 - x).clip(0) * 0.6 - warm * (x - 0.6).clip(0) * 0.4, 0, 1)
        self.lut = np.stack([r, np.clip(s_curve, 0, 1), b], 1) * 255.0
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
        self.vig = (1 - self.cfg.get("vignette", 0.0) * np.clip((d - 0.45) / 0.55, 0, 1) ** 2)[..., None]
        self.sat = self.cfg.get("saturation", 1.0)

    def __call__(self, fr: np.ndarray) -> np.ndarray:
        if not self.cfg:
            return fr
        idx = np.clip(fr, 0, 255).astype(np.uint8)
        out = np.stack([self.lut[idx[..., i], i] for i in range(3)], -1)
        if abs(self.sat - 1) > 1e-3:
            lum = out @ np.array([0.2126, 0.7152, 0.0722], np.float32)
            out = lum[..., None] + (out - lum[..., None]) * self.sat
        return out * self.vig


# ------------------------------------------------------------------ render
class Renderer:
    def __init__(self, sb: dict, tl: dict, work_dir: Path | None = None):
        self.sb, self.tl = sb, tl
        st = sb["caption_style"]
        self.st = st
        self.caps = [Caption(sc["caption"], st, sc.get("lines")) for sc in sb["scenes"]]
        hl, hr = sb["handle_frames"]
        self.handles = (hl / FPS, hr / FPS)
        self.xf = sb.get("scene_crossfade_s", 0.8)
        self.imgs, self.clips = {}, {}
        for k, sc in enumerate(sb["scenes"]):
            if sc.get("clip"):            # real footage: frames of the used source window, extracted once
                self.clips[k] = ClipSource(sc, self.span(k), work_dir)
                continue
            im = Image.open(REPO / sc["image"]).convert("RGB")
            # 2x Lanczos master so the slow camera never samples the source below its own resolution
            im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
            self.imgs[sc["image"]] = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=40, threshold=2))
        self.grade = Grade(sb.get("grade"))
        # every camera key must sit inside the image at its zoom, or the move would stall against the
        # edge (a frozen-looking stretch, then a lurch); linear moves between valid keys stay valid
        for i, sc in enumerate(sb["scenes"]):
            iw, ih = self.clips[i].size if i in self.clips else self.imgs[sc["image"]].size
            bw = min(iw, ih * W / H)
            for key in ("from", "to"):
                z, cx, cy = sc[key]
                hx, hy = bw / z / 2 / iw, bw / z * H / W / 2 / ih
                if not (hx - 1e-6 <= cx <= 1 - hx + 1e-6 and hy - 1e-6 <= cy <= 1 - hy + 1e-6):
                    raise SystemExit(f"scene {i + 1} {key} {sc[key]} leaves the image: cx in [{hx:.3f},{1 - hx:.3f}], "
                                     f"cy in [{hy:.3f},{1 - hy:.3f}]")
        ec = sb["end_card"]
        self.card = EndCard(ec["hook"], ec.get("cta", "Comment below"), ec["seconds"], ec.get("style"))
        self.sharpen = ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2)
        self.sharpen_clip = ImageFilter.UnsharpMask(radius=1.0, percent=30, threshold=2)

    # caption windows (absolute time) - fully separate, never overlapping
    def cap_window(self, k: int) -> tuple[float, float]:
        sc = self.tl["scenes"][k]
        lead = 0.0 if k == 0 else float(self.st.get("lead_s", 0.15))
        return sc["a"] + lead, sc["cap_end"] - self.st.get("tail_s", 0.2)

    def span(self, k: int) -> tuple[float, float]:
        sc, scs = self.tl["scenes"][k], self.tl["scenes"]
        first_in_part = k == 0 or scs[k - 1]["part"] != sc["part"]
        last_in_part = k == len(scs) - 1 or scs[k + 1]["part"] != sc["part"]
        s = sc["a"] - (self.handles[0] if first_in_part else self.xf / 2)
        e = sc["pic_end"] + (self.handles[1] if last_in_part else self.xf / 2)
        return s, e

    def scene_pic(self, k: int, t: float) -> np.ndarray:
        sc = self.sb["scenes"][k]
        (z0, x0, y0), (z1, x1, y1) = sc["from"], sc["to"]
        s, e = self.span(k)
        u = min(max((t - s) / (e - s), 0.0), 1.0)
        u = 0.5 - 0.5 * math.cos(math.pi * u) if sc.get("ease") else u  # linear = constant drone speed
        z, cx, cy = z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        if k in self.clips:
            v = render_view(self.clips[k].frame_at(t - s), z, cx, cy)
            v = v.filter(self.sharpen_clip) if z > 1.25 else v   # 4K reframes stay crisp; no over-sharpening
            return np.asarray(v).astype(np.float32)
        v = render_view(self.imgs[sc["image"]], z, cx, cy)
        return np.asarray(v.filter(self.sharpen)).astype(np.float32)

    def caption(self, frame: np.ndarray, k: int, t: float) -> None:
        t0, t1 = self.cap_window(k)
        if not t0 <= t < t1:
            return
        st = self.st
        tin, tout, slide = st.get("in_s", 0.35), st.get("out_s", 0.3), st.get("slide_px", 70)
        cy = self.sb["scenes"][k].get("caption_y", st.get("center_y_frac", 0.5)) * H
        if t - t0 < tin:                       # slide up + scale in
            u = (t - t0) / tin
            e = ease_out_cubic(u)
            alpha, scale, dy = smoothstep(u * 1.4), 0.84 + 0.16 * e, slide * (1 - e)
        elif t1 - t < tout:                    # glide out (up and away)
            u = 1 - (t1 - t) / tout
            e = ease_in_cubic(u)
            alpha, scale, dy = 1 - smoothstep(u), 1 + 0.04 * e, -slide * 0.8 * e
        else:                                  # hold perfectly still
            alpha, scale, dy = 1.0, 1.0, 0.0
        paste(frame, self.caps[k].im, W / 2, cy + dy, scale, alpha)

    def frame(self, part: int, n: int) -> np.ndarray:
        t = n / FPS
        scs = self.tl["scenes"]
        ks = [k for k, s in enumerate(scs) if s["part"] == part]
        k = ks[0]
        for kk in ks:
            if t >= scs[kk]["a"]:
                k = kk
        # gentle cross dissolve between scenes inside the part
        fr = None
        for kk in ks[1:]:
            c = scs[kk]["a"]
            if abs(t - c) < self.xf / 2:
                a = smoothstep((t - (c - self.xf / 2)) / self.xf)
                fr = self.scene_pic(kk - 1, t) * (1 - a) + self.scene_pic(kk, t) * a
        if fr is None:
            fr = self.scene_pic(k, t)
        fr = self.grade(fr)
        tc = t - self.tl["card_start"]
        if part == self.sb["parts"] - 1 and tc >= 0:
            fr = self.card.background(fr, tc)
        for kk in ks:   # at most one caption is ever inside its window (asserted in plan_report)
            self.caption(fr, kk, t)
        if part == self.sb["parts"] - 1 and tc >= 0:
            self.card.overlay(fr, tc)
        return fr


def part_frame_range(p: int, sb: dict) -> tuple[int, int]:
    """Timeline frames [n0, n1) rendered for part p, including the inner handles."""
    pf = sb["part_seconds"] * FPS
    hl, hr = sb["handle_frames"]
    n0 = p * pf - (hl if p > 0 else 0)
    n1 = (p + 1) * pf + (hr if p < sb["parts"] - 1 else 0)
    return n0, n1


def ff_writer(path: Path, audio: list[str] | None, af: str | None, lossless: bool = False):
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if lossless:
        cmd += ["-c:v", "libx264rgb", "-preset", "ultrafast", "-qp", "0", str(path)]
    else:
        cmd += audio + ["-map", "0:v", "-map", "1:a", "-vf", VF_OUT]
        if af:
            cmd += ["-af", af]
        cmd += ENC + ["-shortest", str(path)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def ff_reader(path: Path):
    return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)


def read_frame(proc) -> np.ndarray | None:
    buf = proc.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        return None
    return np.frombuffer(buf, np.uint8).reshape(H, W, 3)


def build(sb_path: Path, out_dir: Path, only: str | None = None) -> dict:
    sb = json.loads(sb_path.read_text())
    music = REPO / sb["music"]["path"]
    tl = plan(sb, beat_times(music))
    out_dir.mkdir(parents=True, exist_ok=True)
    r = Renderer(sb, tl, out_dir / "work")
    # --- spec assertions on the plan
    wins = [r.cap_window(k) for k in range(len(tl["scenes"]))]
    for (a0, a1), (b0, b1) in zip(wins, wins[1:]):
        assert a1 + 0.2 <= b0 + 1e-6, "captions must be fully gone before the next one appears"
    assert wins[-1][1] <= tl["card_start"], "last caption must clear before the end card"
    assert all(len(c.lines) <= 2 for c in r.caps)
    out_dir.mkdir(parents=True, exist_ok=True)
    work = out_dir / "work"
    work.mkdir(exist_ok=True)
    stem = Path(sb["output_filename"]).stem
    nparts = sb["parts"]
    # --- 1) render every part (with handles) to a lossless RGB intermediate
    for p in range(nparts):
        if only and only != f"p{p + 1}":
            continue
        n0, n1 = part_frame_range(p, sb)
        w = ff_writer(work / f"part{p + 1}_handles.mkv", None, None, lossless=True)
        for n in range(n0, n1):
            w.stdin.write(np.clip(r.frame(p, n), 0, 255).astype(np.uint8).tobytes())
            if (n - n0) % 60 == 0:
                print(f"part {p + 1}: frame {n - n0}/{n1 - n0}", flush=True)
        w.stdin.close()
        assert w.wait() == 0
    if only:
        return {}
    pf = sb["part_seconds"] * FPS
    hl, hr = sb["handle_frames"]
    xfn = hl + hr  # dissolve length in frames between parts (9 = 0.3 s)
    outputs = {}
    # --- 2) the three delivered parts: exactly their own 300 frames + the matching slice of the same bed
    for p in range(nparts):
        dst = out_dir / f"{stem} - Part {p + 1}.mp4"
        ss = p * sb["part_seconds"]
        w = ff_writer(dst, ["-ss", f"{ss:.3f}", "-t", f"{sb['part_seconds']:.3f}", "-i", str(music)],
                      f"afade=t=in:d=0.01,afade=t=out:st={sb['part_seconds'] - 0.01:.3f}:d=0.01")
        rd = ff_reader(work / f"part{p + 1}_handles.mkv")
        skip = hl if p > 0 else 0
        for i in range(skip + pf):
            f = read_frame(rd)
            if i >= skip:
                w.stdin.write(f.tobytes())
        rd.stdout.close()
        rd.wait()
        w.stdin.close()
        assert w.wait() == 0
        outputs[f"part{p + 1}"] = str(dst)
    # --- 3) stitch: Part 1 -> Part 2 -> Part 3 with 0.3 s dissolves, ONE continuous music bed (0-30 s)
    dst = out_dir / sb["output_filename"]
    total_f = int(round(tl["total"] * FPS))
    w = ff_writer(dst, ["-t", f"{tl['total']:.3f}", "-i", str(music)],
                  f"afade=t=out:st={tl['total'] - 0.1:.3f}:d=0.1")
    readers = [ff_reader(work / f"part{p + 1}_handles.mkv") for p in range(nparts)]
    starts = [part_frame_range(p, sb)[0] for p in range(nparts)]
    ends = [part_frame_range(p, sb)[1] for p in range(nparts)]
    cur = {}
    for n in range(total_f):
        live = [p for p in range(nparts) if starts[p] <= n < ends[p]]
        frs = {}
        for p in live:
            frs[p] = read_frame(readers[p])
        if len(live) == 1:
            out = frs[live[0]]
        else:  # inside a part-to-part dissolve
            p, q = live
            a = smoothstep((n - starts[q] + 1) / (xfn + 1))
            out = np.clip(frs[p].astype(np.float32) * (1 - a) + frs[q].astype(np.float32) * a + 0.5, 0, 255).astype(np.uint8)
        w.stdin.write(out.tobytes())
    for rd in readers:
        rd.stdout.close()
        rd.wait()
    w.stdin.close()
    assert w.wait() == 0
    outputs["final"] = str(dst)
    report = {
        "outputs": outputs,
        "duration_s": {"part": sb["part_seconds"], "final": tl["total"]},
        "part_dissolve_s": xfn / FPS,
        "scene_crossfade_s": r.xf,
        "scenes": [{"caption": sc["caption"], "lines": c.lines, "font_px": c.px, "source": sc.get("clip") or sc.get("image"),
                    "picture_s": [round(t["a"], 3), round(t["pic_end"], 3)],
                    "caption_on_s": [round(x, 3) for x in r.cap_window(k)], "part": t["part"] + 1}
                   for k, (sc, c, t) in enumerate(zip(sb["scenes"], r.caps, tl["scenes"]))],
        "end_card": {"start_s": tl["card_start"], "seconds": sb["end_card"]["seconds"],
                     "title": "THANK YOU FOR WATCHING", "button": "SUBSCRIBE (play icon + bell)",
                     "hook": sb["end_card"]["hook"], "cta": sb["end_card"].get("cta")},
        "watermark": None,
    }
    (out_dir / f"{sb['slug']}.render.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("storyboard", type=Path)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--only", default=None, help="render one part intermediate only: p1 | p2 | p3")
    a = ap.parse_args()
    print(json.dumps(build(a.storyboard, a.out_dir or a.storyboard.parent / "renders", a.only), indent=2,
                     ensure_ascii=False))
