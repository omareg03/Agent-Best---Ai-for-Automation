#!/usr/bin/env python3
"""Render the round A.R.T badge used as the top-right watermark on Shorts.

This is a clean, deterministic recreation (white ring + "A.R.T" on a dark disc)
used because no official logo file was found in the repo or Drive. If an
official round PNG exists, drop it at assets/art/art_logo.png and re-run the
build; the builder only needs a square RGBA image.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def make_logo(size: int = 512) -> Image.Image:
    ss = 4  # supersample for smooth edges
    s = size * ss
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = int(s * 0.02)
    ring = int(s * 0.055)
    d.ellipse([pad, pad, s - pad, s - pad], fill=(255, 255, 255, 255))
    d.ellipse([pad + ring, pad + ring, s - pad - ring, s - pad - ring], fill=(14, 16, 22, 255))
    inner = pad + ring + int(s * 0.03)
    d.ellipse([inner, inner, s - inner, s - inner], outline=(255, 196, 0, 255), width=int(s * 0.012))
    font = ImageFont.truetype(FONT, int(s * 0.25))
    text = "A.R.T"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((s - tw) / 2 - bbox[0], (s - th) / 2 - bbox[1]), text, font=font, fill=(255, 255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="assets/art/art_logo.png")
    a = ap.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    make_logo().save(a.out)
    print(a.out)
