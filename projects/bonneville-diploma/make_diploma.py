"""Render a traditional U.S. high-school diploma for Bonneville School.

Output: 11 x 8.5 in landscape at 300 DPI (3300 x 2550 px), PNG + PDF.

Elements (modelled on real high-school diplomas):
  * parchment stock with subtle mottling and fibres
  * engraved guilloche security border in the school colour
  * school crest (green background removed) at the head
  * Old-English school name, recipient name and the word "Diploma"
  * traditional conferral wording and date line
  * two printed signatures over rules
  * embossed gold-foil seal at the bottom centre

Usage:  python make_diploma.py
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

HERE = Path(__file__).parent
FONTS = HERE / "fonts"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# ----------------------------------------------------------------- content --
SCHOOL = "Bonneville School"
RECIPIENT = "Omar E. García"
YEAR_WORDS = "two thousand two"
DATE_LINE = f"Given this thirty-first day of May, in the year {YEAR_WORDS}."
BODY = [
    "has satisfactorily completed the Course of Study prescribed for Graduation",
    "from this High School and is therefore entitled to this",
]
# (printed name, title) — name may be "" to print the title only
SIGNERS = [("Nilda Rivera", "Director"), ("Raul Ramos", "Principal")]
SIG_STYLES = ["round", "sharp"]  # a different hand for each signer
ADDRESS = "Carretera 8176, Km 2.9 · Cupey Alto, San Juan, Puerto Rico 00926"

# ------------------------------------------------------------------ canvas --
DPI = 300
W, H = int(11 * DPI), int(8.5 * DPI)
CX = W // 2
SS = 2  # supersampling for line art

INK = (22, 20, 18)
GREEN = (24, 78, 40)
GREEN_LIGHT = (70, 120, 80)
GOLD = (168, 132, 52)

rng = np.random.default_rng(2002)
random.seed(2002)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


OLD_ENGLISH = "UnifrakturMaguntia.woff"
SCRIPT = "PinyonScript.woff"
SERIF = "EBGaramond-Regular.woff"
SERIF_I = "EBGaramond-Italic.woff"
CAPS = "Cinzel-Bold.woff"
CAPS_M = "Cinzel-Medium.woff"


# --------------------------------------------------------------- parchment --
def smooth_noise(shape, sigma):
    n = rng.standard_normal(shape).astype(np.float32)
    n = ndimage.gaussian_filter(n, sigma)
    return n / (np.abs(n).max() + 1e-6)


def parchment():
    base = np.array([247, 241, 224], np.float32)
    small = (H // 4, W // 4)
    mott = (smooth_noise(small, 40) * 0.6 + smooth_noise(small, 12) * 0.4)
    mott = np.array(Image.fromarray(mott).resize((W, H), Image.BICUBIC))
    grain = rng.standard_normal((H, W)).astype(np.float32)
    grain = ndimage.gaussian_filter(grain, 0.7)

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vign = np.clip(r - 0.75, 0, None) ** 2 * 18

    img = base[None, None, :] + mott[..., None] * np.array([7, 8, 10]) \
        + grain[..., None] * 2.2 - vign[..., None] * np.array([1.0, 1.15, 1.6])
    img = np.clip(img, 0, 255).astype(np.uint8)
    paper = Image.fromarray(img, "RGB")

    # faint paper fibres
    fib = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(fib)
    for _ in range(900):
        x, y = random.uniform(0, W), random.uniform(0, H)
        ang = random.uniform(0, math.pi)
        ln = random.uniform(15, 60)
        pts = []
        for k in range(6):
            t = k / 5 * ln
            pts.append((x + math.cos(ang) * t + random.uniform(-2, 2),
                        y + math.sin(ang) * t + random.uniform(-2, 2)))
        d.line(pts, fill=random.randint(8, 20), width=1)
    fib = fib.filter(ImageFilter.GaussianBlur(0.6))
    tint = Image.new("RGB", (W, H), (190, 172, 135))
    paper = Image.composite(tint, paper, fib)
    return paper


# --------------------------------------------------------- guilloche border --
def draw_border(img):
    """Engraved security border: double outer rule, straight guilloche bands,
    square corner blocks holding rosettes, and an inner gold rule."""
    layer = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    s = SS

    m_out = 105          # outer rule distance from paper edge
    gap = 16             # space between outer rules and band
    band_w = 92          # guilloche band width
    b0 = m_out + gap               # band outer edge
    b1 = b0 + band_w               # band inner edge
    bc = (b0 + b1) / 2             # band centre line
    half = band_w / 2 - 4

    def rect(inset, width, color):
        d.rectangle([inset * s, inset * s, (W - inset) * s, (H - inset) * s],
                    outline=color, width=max(1, int(round(width * s))))

    def poly(P, color, width):
        d.line([(x * s, y * s) for x, y in P], fill=color, width=max(1, int(round(width * s))))

    # outer double rule
    rect(m_out - 10, 5, GREEN + (255,))
    rect(m_out, 1.6, GREEN + (255,))

    def band(p, q):
        """Guilloche rope between points p and q (axis aligned)."""
        L = math.dist(p, q)
        ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        nx, ny = -uy, ux
        t = np.linspace(0, L, int(L * 1.5))
        k = 2 * math.pi * round(L / 42) / L
        k2 = 2 * math.pi * round(L / 126) / L
        for i in range(12):
            ph = 2 * math.pi * i / 12
            off = half * (0.66 * np.sin(k * t + ph) + 0.22 * np.sin(2 * k * t - 2 * ph))
            P = np.stack([p[0] + ux * t + nx * off, p[1] + uy * t + ny * off], 1)
            poly(P, GREEN + (235,), 1.15)
        for i in range(6):
            ph = 2 * math.pi * i / 6
            env = half * (0.3 + 0.7 * np.abs(np.sin(k2 * t + ph)))
            for sg in (1, -1):
                P = np.stack([p[0] + ux * t + nx * env * sg, p[1] + uy * t + ny * env * sg], 1)
                poly(P, GREEN_LIGHT + (190,), 0.9)

    band((b1, bc), (W - b1, bc))
    band((b1, H - bc), (W - b1, H - bc))
    band((bc, b1), (bc, H - b1))
    band((W - bc, b1), (W - bc, H - b1))

    # band edge rules
    rect(b0, 2.2, GREEN + (255,))
    rect(b1, 2.2, GREEN + (255,))

    # corner blocks
    for (x, y) in [(b0, b0), (W - b1, b0), (b0, H - b1), (W - b1, H - b1)]:
        d.rectangle([x * s, y * s, (x + band_w) * s, (y + band_w) * s],
                    fill=(247, 241, 224, 255), outline=GREEN + (255,), width=int(2.2 * s))
        i = 9
        d.rectangle([(x + i) * s, (y + i) * s, (x + band_w - i) * s, (y + band_w - i) * s],
                    outline=GREEN + (255,), width=int(1.2 * s))
        draw_rosette(d, (x + band_w / 2) * s, (y + band_w / 2) * s, (band_w / 2 - 15) * s, s)

    # inner fine gold rule + green hairline
    inner = b1 + 16
    rect(inner, 2.6, GOLD + (255,))
    rect(inner + 9, 1.0, GREEN + (220,))

    layer = layer.resize((W, H), Image.LANCZOS)
    img.paste(layer, (0, 0), layer)


def draw_rosette(d, cx, cy, R, s):
    a = np.linspace(0, 2 * math.pi, 600)
    for i in range(12):
        ph = 2 * math.pi * i / 12
        r = R * (0.45 + 0.55 * np.abs(np.cos(4 * (a + ph / 4))))
        rr = r * (0.75 + 0.25 * np.cos(a + ph))
        P = np.stack([cx + rr * np.cos(a), cy + rr * np.sin(a)], 1)
        d.line([tuple(p) for p in P], fill=GREEN + (210,), width=max(1, int(0.9 * s)))
    d.ellipse([cx - R * 0.18, cy - R * 0.18, cx + R * 0.18, cy + R * 0.18], fill=GOLD + (255,))


# -------------------------------------------------------------------- text --
def text_center(img, y, text, fnt, fill=INK, anchor="ms", tracking=0):
    d = ImageDraw.Draw(img)
    if tracking == 0:
        d.text((CX, y), text, font=fnt, fill=fill, anchor=anchor)
        return
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = CX - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill, anchor="ls")
        x += w + tracking


def fit_font(name, text, max_w, size):
    while size > 10:
        f = font(name, size)
        if f.getlength(text) <= max_w:
            return f
        size -= 2
    return font(name, size)


# --------------------------------------------------------------- signatures --
def catmull_rom(pts, n=24):
    pts = np.asarray(pts, np.float64)
    P = np.vstack([pts[0], pts, pts[-1]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                          + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2][None])
    return np.vstack(out)


def _pen(d, s, curve, w_max, w_min):
    """Draw a stroke whose width varies with pen speed and tapers at both ends."""
    curve = np.asarray(curve, np.float64)
    seg = np.linalg.norm(np.diff(curve, axis=0), axis=1)
    speed = ndimage.uniform_filter1d(seg, 15)
    wv = w_max - (w_max - w_min) * np.clip((speed - speed.min()) / (np.ptp(speed) + 1e-6), 0, 1)
    n = len(curve)
    idx = np.arange(n - 1)
    wv = wv * np.minimum(1, np.minimum(idx / 25 + 0.3, (n - 1 - idx) / 40 + 0.15))
    for i in range(n - 1):
        w = max(0.7, wv[i]) * s
        (x0, y0), (x1, y1) = curve[i] * s, curve[i + 1] * s
        d.line([(x0, y0), (x1, y1)], fill=255, width=max(1, int(w)))
        d.ellipse([x1 - w / 2, y1 - w / 2, x1 + w / 2, y1 + w / 2], fill=255)


def _slant(P, base, k):
    P = np.asarray(P, np.float64).copy()
    P[:, 0] += (base - P[:, 1]) * k
    return P


def signature(width, height, style, seed, ink=(26, 28, 48)):
    """Procedural, illegible pen signature (not a reproduction of anyone's
    real signature). `style` selects a distinct hand:
      "round"  - upright, wide rounded letters, big oval capital, looped paraph
      "sharp"  - strongly slanted, tall narrow spiky letters, angular capital,
                 finished with a rising slash and short double underline
    """
    r = random.Random(seed)
    s = 3
    im = Image.new("L", (width * s, height * s), 0)
    d = ImageDraw.Draw(im)
    base = height * 0.62

    if style == "round":
        xh, k = height * 0.20, 0.12
        x = width * 0.05
        # big open oval capital that runs straight into the name
        # start top-right, sweep over the top, down the left, round the bottom
        a = np.linspace(-0.25 * math.pi, -2.05 * math.pi, 240)
        ocx, ocy, rx, ry = x + 62, base - height * 0.22, 60, height * 0.25
        cap = np.stack([ocx + rx * np.cos(a), ocy + ry * np.sin(a)], 1)
        tail = catmull_rom([tuple(cap[-1]), (x + 135, base - xh * 0.2), (x + 150, base - xh * 0.5)], 20)
        _pen(d, s, _slant(np.vstack([cap, tail]), base, k), 4.4, 1.6)
        # rounded body: wide arches and open loops, one connected stroke
        x += 150
        pts = [(x, base - xh * 0.4)]
        step = (width * 0.80 - x) / 8
        for li in range(8):
            kind = r.random()
            if li == 3:                          # tall rounded ascender
                pts += [(x + step * 0.5, base - height * 0.44), (x + step * 0.15, base - xh),
                        (x + step * 0.55, base)]
            elif kind < 0.5:                      # wide arch
                pts += [(x + step * 0.3, base - xh * r.uniform(0.95, 1.2)),
                        (x + step * 0.7, base - xh * r.uniform(0.9, 1.1)), (x + step, base - 3)]
            else:                                  # round open loop (o / a)
                pts += [(x + step * 0.7, base - xh * 1.1), (x + step * 0.15, base - xh * 0.7),
                        (x + step * 0.45, base), (x + step, base - xh * 0.5)]
            x += step
        _pen(d, s, _slant(catmull_rom(pts, 24), base, k), 3.8, 1.4)
        # looped paraph: underline that swings back in a loop
        para = [(width * 0.86, base - xh * 0.2), (width * 0.95, base + height * 0.10),
                (width * 0.80, base + height * 0.22), (width * 0.40, base + height * 0.20),
                (width * 0.12, base + height * 0.14), (width * 0.18, base + height * 0.24),
                (width * 0.55, base + height * 0.26)]
        _pen(d, s, catmull_rom(para, 50), 3.0, 1.2)

    else:  # "sharp"
        xh, k = height * 0.14, 0.55
        x = width * 0.10
        # angular capital: tall downstroke, top loop, kicked leg
        cap = [(x + 30, base - height * 0.50), (x + 22, base - height * 0.20), (x + 14, base + 4),
               (x + 8, base - height * 0.30), (x + 40, base - height * 0.52), (x + 66, base - height * 0.38),
               (x + 30, base - height * 0.22), (x + 64, base - 2), (x + 84, base - xh * 0.6)]
        _pen(d, s, _slant(catmull_rom(cap, 26), base, k), 4.0, 1.3)
        # compact spiky body with tall narrow peaks
        x += 100
        pts = [(x, base - xh * 0.5)]
        n = 11
        step = (width * 0.78 - x) / n
        for li in range(n):
            if li in (2, 7):                       # tall spike (l / t)
                pts += [(x + step * 0.4, base - height * r.uniform(0.40, 0.48)), (x + step * 0.6, base)]
            elif li == 5:                          # deep descender
                pts += [(x + step * 0.4, base - xh), (x + step * 0.5, base + height * 0.26),
                        (x + step * 0.2, base + height * 0.12), (x + step * 0.9, base - xh * 0.6)]
            else:                                  # narrow zig-zag minims
                pts += [(x + step * 0.45, base - xh * r.uniform(0.9, 1.3)), (x + step * 0.9, base - 1)]
            x += step
        _pen(d, s, _slant(catmull_rom(pts, 14), base, k), 3.2, 1.0)
        # rising slash finish + short double underline
        _pen(d, s, catmull_rom([(width * 0.70, base + height * 0.06), (width * 0.84, base - height * 0.10),
                                (width * 0.97, base - height * 0.36)], 40), 3.0, 1.0)
        _pen(d, s, catmull_rom([(width * 0.20, base + height * 0.17), (width * 0.48, base + height * 0.15),
                                (width * 0.70, base + height * 0.12)], 40), 2.8, 1.2)
        _pen(d, s, catmull_rom([(width * 0.30, base + height * 0.24), (width * 0.52, base + height * 0.22),
                                (width * 0.64, base + height * 0.20)], 30), 2.2, 1.0)

    im = im.filter(ImageFilter.GaussianBlur(0.5 * s)).resize((width, height), Image.LANCZOS)
    out = Image.new("RGBA", (width, height), ink + (0,))
    out.putalpha(im.point(lambda v: min(255, int(v * 1.2))))
    return out


# --------------------------------------------------------------- gold seal --
def emboss_shade(height_map, light=(-1, -1.3, 1.6), strength=4.0):
    gy, gx = np.gradient(height_map)
    nx, ny, nz = -gx * strength, -gy * strength, np.ones_like(height_map)
    norm = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    L = np.array(light, np.float32)
    L /= np.linalg.norm(L)
    return (nx * L[0] + ny * L[1] + nz * L[2]) / norm


def text_on_circle(mask, text, fnt, cx, cy, radius, center_angle, upright=True):
    d = ImageDraw.Draw(mask)
    widths = [d.textlength(ch, font=fnt) for ch in text]
    spacing = fnt.size * 0.12
    total = sum(widths) + spacing * (len(text) - 1)
    ang_total = total / radius
    sign = 1 if upright else -1
    a = center_angle - sign * ang_total / 2
    for ch, w in zip(text, widths):
        a_mid = a + sign * (w / 2) / radius
        size = int(fnt.size * 2)
        g = Image.new("L", (size, size), 0)
        ImageDraw.Draw(g).text((size / 2, size / 2), ch, font=fnt, fill=255, anchor="mm")
        rot = -math.degrees(a_mid) - 90 if upright else -math.degrees(a_mid) + 90
        g = g.rotate(rot, resample=Image.BICUBIC)
        x = cx + radius * math.cos(a_mid)
        y = cy + radius * math.sin(a_mid)
        mask.paste(255, (int(x - size / 2), int(y - size / 2)), g)
        a += sign * (w + spacing) / radius


def gold_seal(D, logo):
    R = D / 2
    yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
    dx, dy = xx - R, yy - R
    r = np.sqrt(dx ** 2 + dy ** 2)
    th = np.arctan2(dy, dx)

    # serrated foil edge (like a notarial foil seal)
    teeth = 72
    saw = np.abs(((th / (2 * np.pi) * teeth) % 1.0) - 0.5) * 2  # 0..1
    edge_r = R * 0.985 - saw * R * 0.055
    shape = np.clip(edge_r - r + 0.5, 0, 1)

    # height map
    h = np.zeros((D, D), np.float32)
    h += np.clip((edge_r - r) / 6, 0, 1) * 0.4
    # radial crimp lines in the outer serrated band
    crimp = (r > R * 0.80) & (r < R * 0.93)
    h += crimp * (0.25 * (0.5 + 0.5 * np.cos(th * teeth * 2)))

    def ring(rad, w, amt):
        return np.exp(-((r - rad) / w) ** 2) * amt
    h += ring(R * 0.80, R * 0.012, 0.9)
    h += ring(R * 0.775, R * 0.006, 0.5)
    h += ring(R * 0.565, R * 0.010, 0.9)
    h += ring(R * 0.54, R * 0.005, 0.5)

    # lettering
    tm = Image.new("L", (D, D), 0)
    f_top = font(CAPS, int(R * 0.135))
    f_bot = font(CAPS, int(R * 0.115))
    text_on_circle(tm, "BONNEVILLE SCHOOL", f_top, R, R, R * 0.635, -math.pi / 2, upright=True)
    text_on_circle(tm, "OFFICIAL SEAL", f_bot, R, R, R * 0.705, math.pi / 2, upright=False)
    # stars at 9 and 3 o'clock
    sd = ImageDraw.Draw(tm)
    for ang in (math.pi, 0):
        sx, sy = R + R * 0.67 * math.cos(ang), R + R * 0.67 * math.sin(ang)
        star = []
        for i in range(10):
            rr = R * 0.05 if i % 2 == 0 else R * 0.02
            a = -math.pi / 2 + i * math.pi / 5
            star.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
        sd.polygon(star, fill=255)
    tmask = ndimage.gaussian_filter(np.asarray(tm, np.float32) / 255, 1.0)
    h += tmask * 0.9

    # embossed crest in the centre (from crest luminance)
    lw = int(R * 0.98)
    lh = int(lw * logo.height / logo.width)
    lg = logo.resize((lw, lh), Image.LANCZOS)
    lum = np.asarray(lg.convert("L"), np.float32) / 255
    la = np.asarray(lg.getchannel("A"), np.float32) / 255
    relief = la * (0.55 + 0.45 * (1 - lum))
    relief = ndimage.gaussian_filter(relief, 1.2)
    ox, oy = int(R - lw / 2), int(R - lh / 2 + R * 0.02)
    h[oy:oy + lh, ox:ox + lw] += relief * 0.8

    shade = emboss_shade(ndimage.gaussian_filter(h, 0.8) * 6, strength=3.5)

    # metallic gold with conic sheen
    sheen = 0.5 + 0.5 * np.cos(2 * th + 0.6) * 0.7 + 0.15 * np.cos(5 * th)
    dark = np.array([122, 88, 26], np.float32)
    mid = np.array([201, 160, 64], np.float32)
    light = np.array([248, 226, 150], np.float32)
    t = np.clip(0.35 * sheen + 0.75 * (shade - 0.45), 0, 1)
    col = np.where(t[..., None] < 0.5,
                   dark + (mid - dark) * (t[..., None] * 2),
                   mid + (light - mid) * ((t[..., None] - 0.5) * 2))
    spec = np.clip(shade - 0.93, 0, 1) * 9
    col = np.clip(col + spec[..., None] * 60, 0, 255)

    rgba = np.dstack([col, shape * 255]).astype(np.uint8)
    seal = Image.fromarray(rgba, "RGBA")
    # soft drop shadow
    pad = 30
    out = Image.new("RGBA", (D + 2 * pad, D + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", out.size, 0)
    sh.paste(seal.getchannel("A"), (pad + 5, pad + 8))
    sh = sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.35))
    out.paste((60, 45, 20, 255), (0, 0), sh)
    out.alpha_composite(seal, (pad, pad))
    return out


# ------------------------------------------------------------------- build --
def main():
    img = parchment()
    draw_border(img)

    logo = Image.open(HERE / "assets" / "logo_transparent.png").convert("RGBA")

    # --- crest at the head
    lh = 405
    lw = int(logo.width * lh / logo.height)
    crest = logo.resize((lw, lh), Image.LANCZOS)
    # printed look: a hair less saturated than screen colours
    img.paste(crest, (CX - lw // 2, 288), crest)

    # --- school name
    text_center(img, 855, SCHOOL, font(OLD_ENGLISH, 176))

    # --- "This certifies that"
    text_center(img, 935, ADDRESS, font(SERIF, 40), fill=(60, 56, 50), tracking=1)

    # --- "This certifies that"
    text_center(img, 1050, "This Certifies That", font(SCRIPT, 92))

    # --- recipient
    text_center(img, 1240, RECIPIENT, fit_font(OLD_ENGLISH, RECIPIENT, 2100, 168))

    # --- conferral wording
    f_body = font(SERIF_I, 60)
    text_center(img, 1356, BODY[0], f_body)
    text_center(img, 1428, BODY[1], f_body)

    # --- the word Diploma
    text_center(img, 1598, "Diploma", font(OLD_ENGLISH, 158))

    # --- date line
    text_center(img, 1708, DATE_LINE, font(SERIF_I, 54))

    # --- signatures
    d = ImageDraw.Draw(img)
    line_y = 2055
    half_w = 330
    f_name = font(SERIF, 50)
    f_title = font(SERIF_I, 46)
    for i, (x, (name, title)) in enumerate(zip((CX - 920, CX + 920), SIGNERS)):
        sig = signature(560, 210, SIG_STYLES[i], seed=17 + i * 31)
        img.paste(sig, (x - 280 + (i * 20 - 10), line_y - 205), sig)
        d.line([(x - half_w, line_y), (x + half_w, line_y)], fill=INK, width=3)
        if name:
            d.text((x, line_y + 62), name, font=f_name, fill=INK, anchor="ms")
            d.text((x, line_y + 118), title, font=f_title, fill=INK, anchor="ms")
        else:
            d.text((x, line_y + 62), title, font=f_name, fill=INK, anchor="ms")

    # --- gold seal
    seal = gold_seal(450, logo)
    img.paste(seal, (CX - seal.width // 2, 1792), seal)

    # gentle overall print softness
    img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=30, threshold=2))

    png = OUT / "Bonneville_School_Diploma_Omar_E_Garcia_2002.png"
    pdf = OUT / "Bonneville_School_Diploma_Omar_E_Garcia_2002.pdf"
    img.save(png, dpi=(DPI, DPI), optimize=True)
    img.save(pdf, "PDF", resolution=DPI)
    preview = img.resize((W // 3, H // 3), Image.LANCZOS)
    preview.save(OUT / "preview.jpg", quality=90)
    print("saved", png, pdf)


if __name__ == "__main__":
    main()
