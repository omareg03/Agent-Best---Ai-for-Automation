"""Remove the flat green background from the Bonneville School crest.

The crest sits on a single flat green (#2CA436). Every pixel close to that
colour becomes transparent, with a soft alpha ramp on anti-aliased edges and
colour "un-mixing" so no green fringe is left around the black outlines.

Usage:  python remove_background.py [input] [output]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "assets" / "logo_original.webp"
DST = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "assets" / "logo_transparent.png"

BG = np.array([44, 164, 54], dtype=np.float32)
T_IN, T_OUT = 14.0, 60.0  # colour distance: <= T_IN fully clear, >= T_OUT fully opaque

img = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32)
dist = np.linalg.norm(img - BG, axis=2)

# Only treat pixels as background if they belong to a green region that
# actually touches the background (protects any similar greens inside artwork).
core = dist <= 30
labels, _ = ndimage.label(core)
sizes = ndimage.sum(core, labels, index=np.arange(labels.max() + 1))
bg_regions = np.isin(labels, np.where(sizes > 400)[0]) & core
near_bg = ndimage.binary_dilation(bg_regions, iterations=4)

alpha = np.clip((dist - T_IN) / (T_OUT - T_IN), 0, 1)
alpha = np.where(near_bg, alpha, 1.0)

# Un-premultiply the background colour out of semi-transparent edge pixels.
a = np.maximum(alpha, 1e-3)[..., None]
fg = (img - (1 - a) * BG) / a
fg = np.where(alpha[..., None] > 0.999, img, fg)
fg = np.clip(fg, 0, 255)

rgba = np.dstack([fg, alpha * 255]).astype(np.uint8)
out = Image.fromarray(rgba, "RGBA")
out = out.crop(out.getbbox())
out.save(DST, optimize=True)
print(f"saved {DST} size={out.size}")
