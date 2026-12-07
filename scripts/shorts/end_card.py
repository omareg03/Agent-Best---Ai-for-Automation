#!/usr/bin/env python3
"""A.R.T end card: "Thank you for watching" + YouTube SUBSCRIBE button + comment hook.

Owner rule (reference brief on main, `Reference Video` / assets/reference-video.mp4):
"Finish the video with 'Thank you for watching', and add a subscribe button, with a hook."

Layout and motion follow the reference video's end card (26-29 s):
  * the picture keeps moving but blurs and dims behind the card (0.4 s ramp);
  * THANK YOU / FOR WATCHING pops in (ease-out-back), centred in the caption band;
  * a red SUBSCRIBE pill with play icon and bell pops in 0.25 s later and pulses gently;
  * the hook (the brief's own pinned-comment question, so no invented facts) and
    "Comment below" slide up 0.5 s after the title;
  * the owner's watermark stays crisp, top right, on every frame (composited last by the
    builder; restored from the original pixels when the card is added to a finished MP4).

Two ways to use it:
  1. build_art_short.py draws it natively when the storyboard has an "end_card" block.
  2. Add it to an already-rendered MP4 (audio copied untouched, duration unchanged):
       python3 scripts/shorts/end_card.py in.mp4 out.mp4 --hook "Would you ...?"
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
FONT = next((str(p) for p in (Path(__file__).resolve().parents[2] / "assets/fonts/DejaVuSans-Bold.ttf",
                              Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")) if p.exists()),
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
CARD_S = 3.0          # end card length (reference: ~3 s)
BG_RAMP_S = 0.4       # blur/dim ramp at the start of the card
BG_DIM = 0.52         # background brightness under the card
BG_BLUR = 22          # gaussian radius (on a half-size frame)
TITLE_Y, BUTTON_Y = 0.385, 0.525   # centre lines (fraction of height)
HOOK_TOP = 0.575                    # hook block hangs below the button, so long questions grow downwards
YT_RED = (230, 18, 18)


# ------------------------------------------------------------------ layers
def _text_block(lines: list[str], px: int, stroke: int, fill=(255, 255, 255), font_path: str = FONT,
                lh_k: float = 1.16) -> Image.Image:
    font = ImageFont.truetype(font_path, px)
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    widths = [tmp.textlength(l, font=font) for l in lines]
    lh = int(px * lh_k)
    bw, bh = int(max(widths)) + 2 * stroke + 10, lh * len(lines) + 2 * stroke + 10 + int(px * 0.2)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (l, lw) in enumerate(zip(lines, widths)):
        d.text(((bw - lw) / 2, stroke + 5 + i * lh), l, font=font, fill=fill + (255,),
               stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return im


def _wrap(text: str, px: int, maxw: int, font_path: str = FONT) -> list[str]:
    font = ImageFont.truetype(font_path, px)
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tmp.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def _subscribe_button() -> Image.Image:
    """Red pill: white play icon, SUBSCRIBE, bell (drawn 2x then downsampled = smooth edges)."""
    s = 2
    font = ImageFont.truetype(FONT, 58 * s)
    label = "SUBSCRIBE"
    lw = ImageDraw.Draw(Image.new("RGBA", (8, 8))).textlength(label, font=font)
    # pill width = pad + play icon + gap + label + gap + bell + pad (so nothing sticks out)
    bw, bh = int(52 * s + 78 * s + 26 * s + lw + 30 * s + 58 * s + 52 * s), 124 * s
    im = Image.new("RGBA", (bw + 24 * s, bh + 24 * s), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))                       # soft drop shadow
    ImageDraw.Draw(sh).rounded_rectangle((12 * s, 18 * s, 12 * s + bw, 18 * s + bh), radius=bh // 2,
                                         fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8 * s)))
    d = ImageDraw.Draw(im)
    x0, y0 = 12 * s, 10 * s
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=bh // 2, fill=YT_RED + (255,),
                        outline=(255, 255, 255, 255), width=4 * s)
    # play icon
    px0, py0, pw, ph = x0 + 52 * s, y0 + 34 * s, 78 * s, 56 * s
    d.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=16 * s, fill=(255, 255, 255, 255))
    cx, cy = px0 + pw / 2 + 3 * s, py0 + ph / 2
    d.polygon([(cx - 11 * s, cy - 15 * s), (cx - 11 * s, cy + 15 * s), (cx + 16 * s, cy)], fill=YT_RED + (255,))
    # label
    d.text((px0 + pw + 26 * s, y0 + bh / 2 - 36 * s), label, font=font, fill=(255, 255, 255, 255))
    # bell
    bx, by = px0 + pw + 26 * s + lw + 34 * s, y0 + 27 * s
    d.pieslice((bx, by, bx + 50 * s, by + 70 * s), 180, 360, fill=(255, 255, 255, 255))
    d.rectangle((bx, by + 34 * s, bx + 50 * s, by + 54 * s), fill=(255, 255, 255, 255))
    d.polygon([(bx - 8 * s, by + 62 * s), (bx + 58 * s, by + 62 * s), (bx + 50 * s, by + 50 * s),
               (bx, by + 50 * s)], fill=(255, 255, 255, 255))
    d.ellipse((bx + 17 * s, by + 62 * s, bx + 33 * s, by + 76 * s), fill=(255, 255, 255, 255))
    d.ellipse((bx + 20 * s, by - 7 * s, bx + 30 * s, by + 3 * s), fill=(255, 255, 255, 255))
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)


def _arr(im: Image.Image) -> np.ndarray:
    return np.asarray(im).astype(np.float32) / 255.0


def _ease_out_back(u: float, k: float = 1.70158) -> float:
    u = min(max(u, 0.0), 1.0) - 1
    return 1 + (k + 1) * u ** 3 + k * u ** 2


def _smooth(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


class EndCard:
    def __init__(self, hook: str, cta: str = "Comment below", seconds: float = CARD_S, style: dict | None = None):
        """style (optional, reference-video look): font (repo-relative), uppercase, title_px, hook_px,
        dim (background brightness), type_hook (hook types itself in, letter by letter)."""
        st = style or {}
        self.seconds = seconds
        self.hook, self.cta = hook, cta
        repo = Path(__file__).resolve().parents[2]
        self.font = str(repo / st["font"]) if st.get("font") else FONT
        self.dim = st.get("dim", BG_DIM)
        up = (lambda x: x.upper()) if st.get("uppercase") else (lambda x: x)
        tpx, hpx = st.get("title_px", 92), st.get("hook_px", 60)
        lh_k = 1.08 if st.get("font") else 1.16
        self.title = _text_block(["THANK YOU", "FOR WATCHING"], tpx, 7, font_path=self.font, lh_k=lh_k)
        self.button = _subscribe_button()
        self.hook_lines = _wrap(up(hook), hpx, st.get("hook_max_width_px", 900), self.font) + [up(cta)]
        self.hook_px, self.lh_k = hpx, lh_k
        self.hook_im = _text_block(self.hook_lines, hpx, 6, font_path=self.font, lh_k=lh_k)
        self.type_hook = bool(st.get("type_hook"))
        self._typed: dict[int, Image.Image] = {}

    def _typed_hook(self, n: int) -> Image.Image:
        """The hook block with only its first n letters drawn, each line keeping its final centred position."""
        if n not in self._typed:
            full = self.hook_im
            font = ImageFont.truetype(self.font, self.hook_px)
            tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
            im = Image.new("RGBA", full.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            lh, left = int(self.hook_px * self.lh_k), n
            for i, l in enumerate(self.hook_lines):
                if left <= 0:
                    break
                lw = tmp.textlength(l, font=font)
                d.text(((full.width - lw) / 2, 6 + 5 + i * lh), l[:left], font=font, fill=(255, 255, 255, 255),
                       stroke_width=6, stroke_fill=(0, 0, 0, 255))
                left -= len(l)
            self._typed[n] = im
        return self._typed[n]

    # -- background: blur + dim the moving picture behind the card
    def background(self, frame: np.ndarray, tc: float) -> np.ndarray:
        k = _smooth(tc / BG_RAMP_S)
        if k <= 0:
            return frame
        small = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8)).resize((W // 2, H // 2), Image.BILINEAR)
        bl = small.filter(ImageFilter.GaussianBlur(BG_BLUR)).resize((W, H), Image.BILINEAR)
        bg = np.asarray(bl, np.float32) * self.dim
        return frame * (1 - k) + bg * k

    @staticmethod
    def _paste(frame: np.ndarray, im: Image.Image, cy_frac: float, scale: float, alpha: float, dy: float = 0,
               top: bool = False):
        if alpha <= 0.002 or scale <= 0.01:
            return
        if abs(scale - 1) > 1e-3:
            im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
        a = _arr(im)
        h, w = a.shape[:2]
        x, y = (W - w) // 2, int(cy_frac * H - (0 if top else h / 2) + dy)
        reg = frame[y:y + h, x:x + w]
        al = a[..., 3:4] * alpha
        reg[:] = reg * (1 - al) + a[..., :3] * 255.0 * al

    # -- animated card layers (call after background, before the watermark)
    def overlay(self, frame: np.ndarray, tc: float) -> None:
        t1 = tc - 0.15
        self._paste(frame, self.title, TITLE_Y, 0.78 + 0.22 * _ease_out_back(t1 / 0.35), _smooth(t1 / 0.2))
        t2 = tc - 0.40
        pulse = 1 + 0.035 * math.sin(2 * math.pi * 1.6 * max(t2 - 0.35, 0)) if t2 > 0.35 else 1.0
        self._paste(frame, self.button, BUTTON_Y, (0.6 + 0.4 * _ease_out_back(t2 / 0.35)) * pulse, _smooth(t2 / 0.18))
        t3 = tc - 0.65
        if self.type_hook:  # reference video: the question types itself in (done ~1.1 s after it starts)
            total = sum(len(l) for l in self.hook_lines)
            n = int(min(max(t3, 0) * max(22.0, total / 1.1), total))  # fully typed ~1.1 s after it starts
            if t3 > 0 and n > 0:
                self._paste(frame, self._typed_hook(n), HOOK_TOP, 1.0, 1.0, top=True)
            return
        self._paste(frame, self.hook_im, HOOK_TOP, 1.0, _smooth(t3 / 0.3), dy=36 * (1 - _smooth(t3 / 0.3)), top=True)


# ------------------------------------------------- add to a finished MP4
def _probe_duration(path: Path) -> float:
    info = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


def add_to_video(src: Path, dst: Path, hook: str, cta: str, seconds: float, logo_cfg: dict) -> dict:
    """Re-encode `src` with the end card over its last `seconds`. Audio is stream-copied, so the
    music is bit-identical (still steady, no pauses). The watermark pixels are taken from the
    original frame through the logo's own alpha mask, so it stays crisp on top of the card."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from build_art_short import logo_layer  # md5-checks the official file

    card = EndCard(hook, cta, seconds)
    la, lx, ly = logo_layer(logo_cfg)
    m = np.clip(la[..., 3:4] / max(logo_cfg.get("opacity", 0.72), 1e-6), 0, 1)  # 1 inside the badge
    m = np.asarray(Image.fromarray((m[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)),
                   np.float32)[..., None] / 255.0
    dur = _probe_duration(src)
    nframes = int(round(dur * FPS))
    start = nframes - int(round(seconds * FPS))
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(src), "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-shortest",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high",
        "-maxrate", "24M", "-bufsize", "48M", "-g", "60",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
        "-bsf:v", "filter_units=remove_types=6,h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
        "-metadata:s:v:0", "encoder=", "-metadata:s:a:0", "encoder=",
        "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:v", "+bitexact",
        "-movflags", "+faststart", str(dst)], stdin=subprocess.PIPE)
    fsz = W * H * 3
    f = 0
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        if f >= start:
            orig = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
            tc = (f - start) / FPS
            fr = card.background(orig.copy(), tc)
            card.overlay(fr, tc)
            reg = fr[ly:ly + la.shape[0], lx:lx + la.shape[1]]
            reg[:] = reg * (1 - m) + orig[ly:ly + la.shape[0], lx:lx + la.shape[1]] * m
            buf = np.clip(fr, 0, 255).astype(np.uint8).tobytes()
        enc.stdin.write(buf)
        f += 1
    enc.stdin.close()
    dec.wait()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg encode failed")
    return {"output": str(dst), "frames": f, "end_card": {"start_s": round(start / FPS, 3), "seconds": seconds,
                                                          "hook": hook, "cta": cta}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src", type=Path)
    ap.add_argument("dst", type=Path)
    ap.add_argument("--hook", required=True, help="the brief's pinned-comment question")
    ap.add_argument("--cta", default="Comment below")
    ap.add_argument("--seconds", type=float, default=CARD_S)
    ap.add_argument("--logo", default='{"path": "assets/art/art_logo.png", "md5": "9157dd6bc087338235ebafd1d4d4454b", '
                                      '"diameter_px": 140, "opacity": 0.72}')
    a = ap.parse_args()
    print(json.dumps(add_to_video(a.src, a.dst, a.hook, a.cta, a.seconds, json.loads(a.logo)), indent=2))
