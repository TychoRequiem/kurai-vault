# Kurai village symbols 2026-12-23: rogue scratch (white, transparent) and the clean plate + cloth texture for the old headband meshes.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
here = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
# scratch: one ragged stroke across the middle
S = 512; a = np.zeros((S, S)); xs = np.arange(20, 492)
t = (xs - 20) / 472
mid = 262 - 14 * t + 3 * np.sin(t * 9); half = 9 * np.minimum(1, np.minimum(t, 1 - t) * 9) * (0.8 + 0.2 * np.sin(t * 23))
for x, m, h in zip(xs, mid, half):
    y = np.arange(S); a[:, x] = np.clip(h - np.abs(y - m) + 0.5, 0, 1)
streak = np.repeat(rng.random((S, 1)), S, 1) * 0.35 + rng.random((S, S)) * 0.15
im = Image.fromarray(np.dstack([np.full((S, S, 3), 255, np.uint8), (np.clip(a * (1.05 - streak), 0, 1) * 255).astype(np.uint8)]), "RGBA")
im.save(os.path.join(here, "scratch.png"))
# band: top 52.7 % cloth = shade only (transparent, the part colour shows), below = steel plate with six rivets
W = 512; cut = int(W * 0.527); out = np.zeros((W, W, 4))
def noise(h, w, ch, cw):
    n = Image.fromarray((rng.random((ch, cw)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(n) / 255.0
folds = noise(cut, W, 3, 26) * 0.6 + noise(cut, W, 5, 70) * 0.4
weave = (np.indices((cut, W)).sum(0) % 4 < 2) * 0.04
shade = np.clip((0.75 - folds) * 0.9, 0, 0.55) + weave
edge = np.minimum(np.arange(cut), np.arange(cut)[::-1])[:, None]; shade += np.clip(1 - edge / 14, 0, 1) * 0.25
out[:cut, :, 3] = np.clip(shade, 0, 0.8)
h = W - cut; brush = noise(h, W, h, 10) * 0.10 + noise(h, W, h // 2, 40) * 0.06
yy = np.linspace(0, 1, h)[:, None]
steel = 0.60 + 0.16 * (1 - np.abs(yy - 0.35) * 1.6) + brush - 0.08
e = np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]; steel -= np.clip(1 - e / 7, 0, 1) * 0.28
out[cut:, :, 0] = steel * 0.97; out[cut:, :, 1] = steel * 0.99; out[cut:, :, 2] = steel * 1.03; out[cut:, :, 3] = 1
img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(img)
for fx, fy in ((0.105, 0.29), (0.105, 0.69), (0.035, 0.49), (0.865, 0.29), (0.865, 0.69), (0.94, 0.49)):
    x, y = fx * W, cut + fy * h
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(70, 72, 78, 255)); d.ellipse((x - 7, y - 8, x + 7, y + 6), fill=(178, 180, 186, 255)); d.ellipse((x - 4, y - 6, x + 1, y - 1), fill=(228, 230, 234, 255))
img.save(os.path.join(here, "band_clean.png"))
for v in ("leaf", "sand", "mist", "cloud", "stone", "whirlpool"):
    m = Image.open(os.path.join(here, "..", "..", "ui-v3", "t", f"mark_{v}.png")); al = np.asarray(m)[:, :, 3]; ys, xs2 = np.where(al > 40); print(v, m.size, xs2.min(), xs2.max(), ys.min(), ys.max()); m.save(os.path.join(here, f"{v}.png"))
b = Image.new("RGB", (1060, 530), (130, 50, 50)); b.paste(img, (0, 0), img); b.paste((40, 60, 90), (530, 0, 1060, 530)); b.paste(im, (530, 0), im); b.save(os.path.join(os.environ["TEMP"], "claude", "s", "295178654616", "scratchpad", "kurai_symbols_agent", "chk.jpg"))
