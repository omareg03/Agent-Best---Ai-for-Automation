#!/usr/bin/env python3
"""Build an A.R.T (Amazing Random Things) music-only vertical Short.

Flow (mirrors the repo pipeline, sized for 20-25 s Shorts):
  storyboard JSON -> schema + spec validation -> keyframes/clips -> beat grid
  -> per-frame render (motion, smooth transitions, captions, watermark) -> FFmpeg encode/mux
  -> QA report.

Usage:
  python scripts/shorts/build_art_short.py projects/art-socotra/storyboard.json \
      --out-dir /path/to/renders

MASTER SPEC enforced here:
  * 1080x1920, 30 fps, 20-25 s, high-bitrate H.264 + AAC 48 kHz stereo
  * 4-5 source clips, cuts on the musical beat every 2-3 s, smooth transitions only
    (0.6 s dissolve or 0.7 s zoom-blur whoosh; captions cross-dissolve too; no hard cuts)
  * steady upbeat music with no pauses (bed chosen with music_steady.py; QA re-checks it)
  * strongest shot first, last shot resolves back to the opening frame (loop)
  * burned-in captions: white bold, black outline, no box, centred 35-40 % down
  * ends with "THANK YOU FOR WATCHING" + SUBSCRIBE button + the brief's comment hook (end_card.py)
  * ONLY the owner's watermark (official A.R.T logo, md5-pinned), top-right, on every frame
  * no credit/tool/music lines in the picture or container metadata
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[2]
FONT = next((str(p) for p in (REPO / "assets/fonts/DejaVuSans-Bold.ttf",
                              Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")) if p.exists()),
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
W, H, FPS = 1080, 1920, 30
ZOOM = 1.14


# ----------------------------------------------------------------- validate
def load_storyboard(path: Path) -> dict:
    sb = json.loads(path.read_text())
    try:
        import jsonschema

        schema = json.loads((REPO / "schemas/art_short.schema.json").read_text())
        jsonschema.validate(sb, schema)
    except ImportError:  # pragma: no cover
        print("warning: jsonschema not installed, skipping schema validation", file=sys.stderr)
    caps = [s["caption"] for s in sb["segments"]]
    if caps[0] != 0 or any(b < a for a, b in zip(caps, caps[1:])) or sorted(set(caps)) != list(range(len(sb["captions"]))):
        raise SystemExit("segments must use every caption, in brief order")
    used = {s["image"] for s in sb["segments"]}
    if not 4 <= len(used) <= sb.get("max_clips", 5):
        raise SystemExit(f"spec needs 4-5 clips, storyboard uses {len(used)}")
    if sb["segments"][0]["image"] != sb["segments"][-1]["image"]:
        raise SystemExit("last segment must return to the opening shot (loop)")
    return sb


# ----------------------------------------------------------------- beat grid
def beat_grid(music: Path, nseg: int, bpc: int, dmin: float, dmax: float, first: int | None = None,
              cut_beats: list[int] | None = None, bpm_hint: float | None = None,
              spacing: tuple[float, float] = (1.9, 3.1), last_beats: int | None = None) -> tuple[list[float], float]:
    import librosa

    y, sr = librosa.load(str(music), sr=22050, mono=True)
    if bpm_hint:  # syncopated beds can fool the tracker; lock it to the known tempo with a tight, even grid
        _, beats = librosa.beat.beat_track(y=y, sr=sr, start_bpm=bpm_hint, tightness=400)
    else:
        _, beats = librosa.beat.beat_track(y=y, sr=sr)
    bt = librosa.frames_to_time(beats, sr=sr)
    track_len = len(y) / sr
    # the tracker can need a few seconds to lock on; back-fill the grid to 0 s at the detected tempo
    step0 = float(np.median(np.diff(bt)))
    while bt[0] - step0 > -0.05:
        bt = np.concatenate([[max(bt[0] - step0, 0.0)], bt])
    first = bpc if first is None else first
    if cut_beats:
        if len(cut_beats) != nseg - 1:
            raise SystemExit(f"cut_beats needs {nseg - 1} entries")
        need = cut_beats[-1] + (last_beats or bpc)
    else:
        cut_beats = [first + (k - 1) * bpc for k in range(1, nseg)]
        need = cut_beats[-1] + (last_beats or bpc)
    if len(bt) <= need:
        # extend the grid at the detected tempo; the final cut is capped at the track end
        step = float(np.median(np.diff(bt)))
        bt = np.concatenate([bt, bt[-1] + step * np.arange(1, need - len(bt) + 2)])
    cuts = [float(bt[b]) for b in cut_beats]
    end = float(bt[need])
    if end > track_len - 0.05:
        end = track_len - 0.05
    if not dmin <= end <= dmax:
        raise SystemExit(f"beat-aligned duration {end:.2f}s outside {dmin}-{dmax}s")
    bounds = [0.0] + cuts + [end]
    seglens = np.diff(bounds)
    if seglens.min() < spacing[0] or seglens.max() > spacing[1]:
        raise SystemExit(f"cut spacing {seglens.round(2).tolist()} outside {spacing[0]}-{spacing[1]} s")
    return bounds, end


# ----------------------------------------------------------------- motion
def motion_params(seg: dict, zoom: float = ZOOM, pan: float = 0.12) -> tuple[tuple, tuple]:
    """Start/end (zoom, cx, cy) of a shot. `zoom` = push-in amount, `pan` = total pan travel as a
    fraction of the image (default 0.12 = 0.56 -> 0.44). A shot's own "zoom" sets its base framing;
    for push/pull the move is base -> base*(zoom), so a framing zoom never speeds the camera up."""
    m = seg["motion"]
    cx, cy = seg.get("center", [0.5, 0.5])
    base = seg.get("base_zoom", 1.0)
    z = seg.get("zoom", zoom)  # optional per-shot zoom, e.g. to move a subject clear of the caption band
    h = pan / 2
    if m == "push_in":
        return (base, cx, cy), (base * z, cx, cy)
    if m == "pull_out":
        return (base * z, cx, cy), (base, cx, cy)
    if m == "pan_left":
        return (z, cx + h, cy), (z, cx - h, cy)
    if m == "pan_right":
        return (z, cx - h, cy), (z, cx + h, cy)
    if m == "rise":
        return (z, cx, cy + h), (z, cx, cy - h)
    if m == "sink":
        return (z, cx, cy - h), (z, cx, cy + h)
    raise ValueError(m)


CLIP_SUFFIXES = (".mp4", ".mov", ".m4v", ".webm", ".mkv")


class ClipSegment:
    """One shot taken from real footage instead of a still.

    The clip is centre-cropped to 1080x1920 at 30 fps and decoded to a raw memmap so the
    renderer can step through it without holding the whole shot in RAM (a 4 s shot at
    1080x1920 is ~750 MB as uint8). If the clip is longer than the shot, its first frames
    are used at their own speed, so real camera motion is kept. If it is shorter, its
    frames are spread evenly across the shot, which reads as a slow, steady move.
    """

    def __init__(self, path: Path, n_frames: int, key: str):
        self.path = path
        self.n = max(int(n_frames), 2)
        self._dir = Path(tempfile.gettempdir()) / "art_shorts_clips"
        self._dir.mkdir(parents=True, exist_ok=True)
        self._raw = self._dir / f"{key}.raw"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(path), "-t", f"{self.n / FPS + 1.0:.3f}",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
            "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", str(self._raw)], check=True)
        size = self._raw.stat().st_size // (W * H * 3)
        if size < 2:
            raise SystemExit(f"{path}: no usable frames after decode")
        self._mm = np.memmap(self._raw, dtype=np.uint8, mode="r", shape=(size, H, W, 3))
        if size >= self.n:
            self._idx = np.arange(self.n, dtype=np.int32)          # keep the footage's own pace
        else:
            self._idx = np.clip(np.round(np.linspace(0, size - 1, self.n)), 0, size - 1).astype(np.int32)

    def frame(self, k: int) -> np.ndarray:
        return np.asarray(self._mm[self._idx[min(max(k, 0), self.n - 1)]], np.float32)

    def close(self) -> None:
        self._mm = None
        try:
            self._raw.unlink()
        except OSError:
            pass


def render_view(img: Image.Image, z: float, cx: float, cy: float) -> Image.Image:
    iw, ih = img.size
    bw = min(iw, ih * W / H)
    cw = bw / z
    ch = cw * H / W
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    s = cw / W
    return img.transform((W, H), Image.AFFINE, (s, 0, x0, 0, s, y0), resample=Image.BICUBIC)


# ----------------------------------------------------------------- overlays
def wrap(text: str, font, maxw: int, draw) -> list[str]:
    if draw.textlength(text, font=font) <= maxw:
        return [text]
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    # balance two-line captions so they look compact
    if len(lines) == 2:
        best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            wmax = max(draw.textlength(a, font=font), draw.textlength(b, font=font))
            if wmax <= maxw and (best is None or wmax < best[0]):
                best = (wmax, [a, b])
        if best:
            lines = best[1]
    return lines


def caption_layer(text: str, style: dict) -> tuple:
    """Return (RGBA float array, x, y, word_map, n_words) for the caption block.
    word_map gives every pixel the index of the word it belongs to (for the word-by-word reveal).
    The words are always the exact brief line; style "uppercase" only changes how they are drawn."""
    fpx, stroke = style.get("font_px", 60), style.get("stroke_px", 6)
    font = ImageFont.truetype(str(REPO / style["font"]) if style.get("font") else FONT, fpx)
    shown = text.upper() if style.get("uppercase") else text
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(shown, font, style.get("max_width_px", 900), tmp)
    lh = int(fpx * style.get("line_height", 1.18))
    widths = [tmp.textlength(l, font=font) for l in lines]
    shadow = style.get("shadow_px", 0)
    pad = stroke + 8 + shadow
    bw = int(max(widths)) + 2 * pad
    bh = lh * len(lines) + 2 * pad + int(fpx * 0.25)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    wmap = np.zeros((bh, bw), np.int16)
    d = ImageDraw.Draw(im)
    if shadow:  # soft drop shadow like the reference video's captions
        sh = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        for i, (l, lw) in enumerate(zip(lines, widths)):
            sd.text(((bw - lw) / 2 + shadow * 0.5, pad + i * lh + shadow), l, font=font, fill=(0, 0, 0, 170),
                    stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(shadow * 0.6)))
        d = ImageDraw.Draw(im)
    wi = 0
    for i, (l, lw) in enumerate(zip(lines, widths)):
        x = (bw - lw) / 2
        y = pad + i * lh
        d.text((x, y), l, font=font, fill=(255, 255, 255, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        for w in l.split(" "):
            ww = tmp.textlength(w, font=font)
            x0 = int(x - stroke - shadow - 2)
            wmap[int(i * lh):int(i * lh + lh + 2 * pad), max(x0, 0):int(x + ww + stroke + shadow + 4)] = wi
            x += ww + tmp.textlength(" ", font=font)
            wi += 1
    a = np.asarray(im).astype(np.float32) / 255.0
    cy = style.get("center_y_frac", 0.375) * H
    return a, int((W - bw) / 2), int(cy - bh / 2), wmap, wi


REVEAL_STEP_S = 0.09   # word-by-word reveal: delay between words
REVEAL_FADE_S = 0.16   # each word fades in over this long


def reveal_layer(cap: tuple, t_rel: float) -> tuple | None:
    """Caption with words faded in one after another (t_rel = seconds since the caption started)."""
    a, x, y, wmap, n = cap
    if t_rel >= (n - 1) * REVEAL_STEP_S + REVEAL_FADE_S:
        return a, x, y
    k = np.clip((t_rel - np.arange(n) * REVEAL_STEP_S) / REVEAL_FADE_S, 0, 1).astype(np.float32)
    if k.max() <= 0:
        return None
    b = a.copy()
    b[..., 3] *= k[wmap]
    return b, x, y


def logo_layer(cfg: dict) -> tuple[np.ndarray, int, int]:
    import hashlib

    path = REPO / cfg["path"]
    digest = hashlib.md5(path.read_bytes()).hexdigest()
    if cfg.get("md5") and digest != cfg["md5"]:
        raise SystemExit(f"logo {path} is not the official A.R.T file (md5 {digest} != {cfg['md5']})")
    dia = cfg.get("diameter_px", 140)
    im = Image.open(path).convert("RGBA").resize((dia, dia), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    a[..., 3] *= cfg.get("opacity", 0.72)
    margin_x, margin_y = 44, 96
    return a, W - dia - margin_x, margin_y


def _scrub_compressor_name(path: Path) -> None:
    """Blank the encoder name ffmpeg writes into the avc1 sample entry ("Lavc libx264").

    The owner rule is no tool, source or credit lines anywhere, file metadata included.
    -metadata:s:v:0 encoder= and +bitexact clear the tags but not this fixed 32-byte field.
    A zero-length compressor name is valid, so the field is emptied in place (size unchanged).
    """
    data = bytearray(path.read_bytes())
    for needle in (b"Lavc libx264", b"Lavf"):
        i = data.find(needle)
        if i > 0 and data[i - 1] == len(needle):
            data[i - 1] = 0
            data[i:i + 31] = b"\x00" * 31
    path.write_bytes(bytes(data))


def composite(frame: np.ndarray, layer: tuple, opacity: float = 1.0) -> None:
    a, x, y = layer[:3]
    h, w = a.shape[:2]
    region = frame[y:y + h, x:x + w]
    al = a[..., 3:4] * opacity
    region[:] = region * (1 - al) + a[..., :3] * 255.0 * al


# ----------------------------------------------------------------- build
CROSSFADE_S = 0.6        # soft dissolve length (owner rule: smooth transitions)
ZOOM_BLUR_S = 0.7        # reference-video style "whoosh" (zoom punch + radial blur)
ZOOM_BLUR_PUNCH = 0.08   # extra zoom at the middle of a zoom_blur transition
ZOOM_BLUR_STRENGTH = 0.14
END_FADE_S = 0.15        # de-click only; the music plays at full level to the last frame


def zoom_blur(frame: np.ndarray, punch: float, strength: float, taps: int = 14) -> np.ndarray:
    """Zoom the frame by (1+punch) about its centre and add a radial zoom blur by averaging
    `taps` copies scaled progressively further (up to +strength). Mimics the whoosh in
    assets/reference-video.mp4 at 3.6 s."""
    if punch < 1e-3 and strength < 1e-3:
        return frame
    img = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
    acc = np.zeros_like(frame)
    for k in range(taps):
        f = 1 + punch + strength * k / (taps - 1)
        w, h = int(W * f + 0.5), int(H * f + 0.5)
        x0, y0 = (w - W) // 2, (h - H) // 2
        acc += np.asarray(img.resize((w, h), Image.BILINEAR).crop((x0, y0, x0 + W, y0 + H)), np.float32)
    return acc / taps


def smoothstep(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def build(sb_path: Path, out_dir: Path) -> dict:
    sb = load_storyboard(sb_path)
    segs = sb["segments"]
    music = REPO / sb["music"]["path"]
    # the end card is a 3 s hold appended to the last (loop) shot, so the content itself keeps its
    # 2-3 s beat cuts and the total still lands inside the 20-25 s spec
    card_s = float(sb["end_card"].get("seconds", 3.0)) if sb.get("end_card") else 0.0
    spacing = tuple(sb.get("cut_spacing_s", [1.9, 3.1]))
    bounds, dur = beat_grid(music, len(segs), sb["music"]["beats_per_cut"], sb["duration_min_s"] - card_s,
                            sb["duration_max_s"] - card_s, sb["music"].get("first_cut_beat"),
                            sb["music"].get("cut_beats"), sb["music"].get("bpm_hint"), spacing,
                            sb["music"].get("last_seg_beats"))
    if card_s:
        import soundfile as sf
        if dur + card_s > sf.info(str(music)).duration - 0.05:
            raise SystemExit("music bed too short for the end card")
        bounds[-1] += card_s
        dur += card_s
    style = sb.get("caption_style", {})
    # Owner (Dec 7): real footage instead of AI stills. Any shot whose clip is present in
    # projects/<slug>/clips/<key>.mp4 is rendered from that clip; the rest fall back to stills.
    clips_dir = REPO / "projects" / sb["slug"] / "clips"
    clip_files = {f.stem: f for f in sorted(clips_dir.iterdir())
                  if clips_dir.is_dir() and f.suffix.lower() in CLIP_SUFFIXES}
    imgs = {k: Image.open(REPO / v["path"]).convert("RGB") for k, v in sb["keyframes"].items()
            if k not in clip_files}
    for sg in segs:
        if sg["image"] not in clip_files and sg["image"] not in imgs:
            raise SystemExit(f"shot {sg['image']}: no clip in {clips_dir} and no still at its keyframe path")
    caps = [caption_layer(c, style) for c in sb["captions"]]
    logo = logo_layer(sb["logo"]) if sb.get("logo") else None
    # owner rule: finish with "Thank you for watching" + SUBSCRIBE button + hook (end_card.py)
    from end_card import EndCard, BG_RAMP_S, _smooth
    ec_cfg = sb.get("end_card")
    card = (EndCard(ec_cfg["hook"], ec_cfg.get("cta", "Comment below"), ec_cfg.get("seconds", 3.0), ec_cfg.get("style"))
            if ec_cfg else None)
    sharpen = ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2)

    # One transition per cut. Segment k (k >= 1) may set "transition": "crossfade" | "zoom_blur";
    # the owner rule (Dec 5) is smooth transitions only - there is deliberately no hard-cut option.
    trans = []
    for k in range(1, len(segs)):
        kind = segs[k].get("transition", "crossfade")
        d = sb.get("zoom_blur_s", ZOOM_BLUR_S) if kind == "zoom_blur" else sb.get("crossfade_s", CROSSFADE_S)
        trans.append({"at": bounds[k], "type": kind, "dur": d})

    # extended time span for each segment (it keeps moving through both of its transitions)
    spans = []
    for i in range(len(segs)):
        s = bounds[i] - (trans[i - 1]["dur"] / 2 if i > 0 else 0)
        e = bounds[i + 1] + (trans[i]["dur"] / 2 if i < len(segs) - 1 else 0)
        spans.append((s, e))
    params = [motion_params(s, sb.get("motion_zoom", ZOOM), sb.get("pan_span", 0.12)) for s in segs]
    reveal = style.get("reveal") == "words"
    # each caption "starts" when the transition into its first shot begins (or at 0 s)
    cap_t0 = {}
    for k, sg in enumerate(segs):
        if sg["caption"] not in cap_t0:
            # word reveal: the new caption starts at the cut, after the old one has faded out
            cap_t0[sg["caption"]] = 0.0 if k == 0 else (bounds[k] if reveal else bounds[k] - trans[k - 1]["dur"] / 2)

    def c_is_new(ci: int, mix: list) -> bool:
        # the incoming (or only) caption: reveal it word by word; an outgoing caption just fades
        return ci == mix[-1][0]

    clip_cache: dict[int, ClipSegment] = {}

    def clip_for(i: int) -> ClipSegment:
        c = clip_cache.get(i)
        if c is None:
            for old in [j for j in clip_cache if j < i - 1]:
                clip_cache.pop(old).close()  # only the current shot and the incoming one are alive
            c = ClipSegment(clip_files[segs[i]["image"]],
                            int(round((spans[i][1] - spans[i][0]) * FPS)) + 2, f"{sb['slug']}_s{i}")
            clip_cache[i] = c
        return c

    def seg_frame(i: int, t: float) -> np.ndarray:
        s, e = spans[i]
        if segs[i]["image"] in clip_files:
            # real footage already moves: no synthetic push or pan on top of it
            return clip_for(i).frame(int(round((t - s) * FPS)))
        (z0, x0, y0), (z1, x1, y1) = params[i]
        u = min(max((t - s) / (e - s), 0), 1)  # linear = constant camera speed, no stall at the cuts
        v = render_view(imgs[segs[i]["image"]], z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
        return np.asarray(v.filter(sharpen)).astype(np.float32)

    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / sb["output_filename"]
    nframes = int(round(dur * FPS))
    vf = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(music),
        "-map", "0:v", "-map", "1:a", "-t", f"{nframes / FPS:.3f}",
        "-vf", vf,
        # only a very short de-click fade at the loop point: the music must not dip or pause
        "-af", f"afade=t=out:st={nframes / FPS - END_FADE_S:.3f}:d={END_FADE_S}",
        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high",
        "-maxrate", "24M", "-bufsize", "48M", "-g", "60",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-bsf:v", "filter_units=remove_types=6,h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
        "-metadata:s:v:0", "encoder=", "-metadata:s:a:0", "encoder=",
        "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
        "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
        "-movflags", "+faststart", str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    caption_track = []
    last_cap = -1
    for f in range(nframes):
        t = f / FPS
        i = max(k for k in range(len(segs)) if bounds[k] <= t) if t < dur else len(segs) - 1
        # is a transition (centred on cut k) active right now?
        act = next((k for k in range(1, len(segs)) if abs(t - trans[k - 1]["at"]) < trans[k - 1]["dur"] / 2), None)
        if act is None:
            frame = seg_frame(i, t)
            cap_mix = [(segs[i]["caption"], 1.0)]
        else:
            tr = trans[act - 1]
            u = (t - (tr["at"] - tr["dur"] / 2)) / tr["dur"]          # 0 -> 1 across the transition
            if tr["type"] == "zoom_blur":
                a = smoothstep((u - 0.2) / 0.6)                       # swap images under the blur
                frame = seg_frame(act - 1, t) * (1 - a) + seg_frame(act, t) * a
                bump = np.sin(np.pi * u) ** 2                         # 0 -> 1 -> 0, eases in AND out
                frame = zoom_blur(frame, ZOOM_BLUR_PUNCH * bump, ZOOM_BLUR_STRENGTH * bump)
            else:
                a = smoothstep(u)
                frame = seg_frame(act - 1, t) * (1 - a) + seg_frame(act, t) * a
            c_old, c_new = segs[act - 1]["caption"], segs[act]["caption"]
            # captions cross-dissolve with the pictures (no pop-off / pop-on)
            if c_old == c_new:
                cap_mix = [(c_new, 1.0)]
            elif reveal:  # old caption clears in the first half, new one types in from the cut: never overlapping
                cap_mix = [(c_old, 1 - smoothstep(u * 2)), (c_new, 1.0)]
            else:
                cap_mix = [(c_old, 1 - a), (c_new, a)]
        tc = t - (nframes / FPS - card.seconds) if card else -1.0
        if tc >= 0:  # end card: picture blurs/dims, the last caption fades out under it
            frame = card.background(frame, tc)
            fade = 1 - _smooth(tc / BG_RAMP_S)
            cap_mix = [(c, op * fade) for c, op in cap_mix]
        for ci, op in cap_mix:
            if op > 0.002:
                if reveal and c_is_new(ci, cap_mix):
                    lay = reveal_layer(caps[ci], t - cap_t0[ci])
                    if lay is not None:
                        composite(frame, lay, op if tc >= 0 else 1.0)
                else:
                    composite(frame, caps[ci], op)
        if tc >= 0:
            card.overlay(frame, tc)
        if logo:  # the owner's watermark, on top of every single frame (incl. transitions)
            composite(frame, logo)
        ci = segs[i]["caption"]
        if ci != last_cap:
            cap_start = bounds[next(k for k in range(len(segs)) if segs[k]["caption"] == ci)]
            caption_track.append({"caption": sb["captions"][ci], "start_s": round(cap_start, 3)})
            last_cap = ci
        proc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg failed")
    for c in clip_cache.values():
        c.close()
    _scrub_compressor_name(out)
    report = {
        "output": str(out),
        "duration_s": round(nframes / FPS, 3),
        "cuts_s": [round(b, 3) for b in bounds[1:-1]],
        # content shots only (the end-card hold on the last shot is reported separately)
        "segment_lengths_s": [round(x, 3) for x in np.diff(bounds) - np.r_[np.zeros(len(segs) - 1), card_s]],
        "end_card_hold_s": card_s,
        "clips_used": sorted({s["image"] for s in segs}),
        "captions_timeline": caption_track,
        "transitions": [{"at_s": round(x["at"], 3), "type": x["type"], "duration_s": x["dur"]} for x in trans],
        "audio_end_fade_s": END_FADE_S,
        "end_card": ({"start_s": round(nframes / FPS - card.seconds, 3), "seconds": card.seconds,
                      "title": "THANK YOU FOR WATCHING", "button": "SUBSCRIBE", "hook": card.hook, "cta": card.cta}
                     if card else None),
        "caption_center_y_px": int(style.get("center_y_frac", 0.375) * H),
        "cut_spacing_s": list(spacing),
    }
    (out_dir / (sb["slug"] + ".render.json")).write_text(json.dumps(report, indent=2, ensure_ascii=False))
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("storyboard", type=Path)
    ap.add_argument("--out-dir", type=Path, default=None)
    a = ap.parse_args()
    od = a.out_dir or a.storyboard.parent / "renders"
    print(json.dumps(build(a.storyboard, od), indent=2, ensure_ascii=False))
