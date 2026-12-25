"""Mock-up: the layers on an R6 head (classic rounded block head), any skin tone."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi


def tint(im, c):
    a = np.asarray(im, np.float32).copy()
    a[..., :3] *= np.array(c, np.float32) / 255
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def stack(layers, skin, size=512):
    im = Image.new("RGBA", (512, 512), tuple(skin) + (255,))
    for l in layers:
        im = Image.alpha_composite(im, l)
    return im.convert("RGB").resize((size, size), Image.LANCZOS)


def head(face, size=360, turn=0.0, bg=(74, 70, 66)):
    """Wrap the flat face on a rounded head; width:height 1.2:1.2, face covers the front half."""
    S = size * 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    hw, hh = S * 0.44, S * 0.44
    u = (xx - S / 2) / hw
    v = (yy - S / 2) / hh
    r = 0.30
    qx, qy = np.maximum(np.abs(u) - (1 - r), 0), np.maximum(np.abs(v) - (1 - r), 0)
    inside = np.hypot(qx, qy) <= r
    ang = np.arcsin(np.clip(u, -1, 1))
    fu = np.sin(ang * 0.93) / np.sin(np.pi / 2 * 0.93)
    fx = np.clip((fu + turn) * 0.5 + 0.5, 0, 1) * 511
    fy = np.clip(v * 0.5 + 0.5, 0, 1) * 511
    f = np.asarray(face, np.float32)
    out = np.dstack([ndi.map_coordinates(f[..., c], [fy, fx], order=1) for c in range(3)])
    shade = 1.04 - 0.42 * np.abs(u) ** 3.2 - 0.10 * (v > 0.75) * (v - 0.75) * 4 - 0.05 * u
    out = out * shade[..., None]
    b = np.zeros_like(out) + np.array(bg, np.float32)
    nk = (np.abs(u) < 0.52) & (v > 0.9)
    b[nk] = np.array([40, 38, 42])
    m = ndi.gaussian_filter(inside.astype(np.float32), 0.8)[..., None]
    res = out * m + b * (1 - m)
    return Image.fromarray(res.clip(0, 255).astype(np.uint8)).resize((size, size), Image.LANCZOS)


def far(face, px=34, zoom=5):
    """How it reads at ~15 studs (about 34 px tall head)."""
    return head(face, 340).resize((px, px), Image.LANCZOS).resize((px * zoom, px * zoom), Image.NEAREST)
