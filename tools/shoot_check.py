# Finds failed pictures of the photo round (tools/shoot.ps1): something against the lens, one flat colour, or a frozen camera.
# python -I tools\shoot_check.py Leaf   -> numbers per reason; writes world-art\inspect-2026-12-23\<Village>\failed.txt
import sys, glob, os
from PIL import Image, ImageFilter, ImageStat, ImageChops

village = sys.argv[1]
folder = rf"world-art\inspect-2026-12-23\{village}"
bad, last = {}, None
files = sorted(glob.glob(folder + r"\[0-9]*.jpg"))
for f in files:
    im = Image.open(f).convert("RGB")
    w, h = im.size
    im = im.crop((0, int(h * 0.09), w, h))  # without the label
    g = im.convert("L")
    # share of 8 x 5 tiles with hardly any detail; sky counts too, so only a large share is suspicious
    e = g.filter(ImageFilter.FIND_EDGES)
    W, H = e.size
    flat = 0
    for x in range(8):
        for y in range(5):
            t = e.crop((x * W // 8 + 2, y * H // 5 + 2, (x + 1) * W // 8 - 2, (y + 1) * H // 5 - 2))
            flat += ImageStat.Stat(t).mean[0] < 5.0
    why = None
    if flat >= 27:
        why = "flat"
    elif ImageStat.Stat(g).mean[0] < 14:
        why = "black"
    small = im.resize((64, 36))
    if last is not None and ImageStat.Stat(ImageChops.difference(small, last)).mean[0] < 0.6:
        why = "same as the one before"
    last = small
    if why:
        bad.setdefault(why, []).append(int(os.path.basename(f)[:4]))
out = "\n".join(f"{k}: {' '.join(map(str, v))}" for k, v in bad.items()) or "none"
open(folder + r"\failed.txt", "w").write(out)
print(f"{len(files)} pictures, failed {sum(map(len, bad.values()))}\n{out}")
