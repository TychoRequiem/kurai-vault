# Repairs without a new picture. python fix.py <nr> front|back        mirror one figure (sleeve or strap on the wrong side)
#                                 python fix.py <name> clear c,r [cols,rows]  empty one cell of a parts sheet
import os, sys
import numpy as np
from PIL import Image, ImageOps
D = os.path.dirname(os.path.abspath(__file__))
def mask(im):
    a = np.asarray(im).astype(int); bg = np.median(np.concatenate([a[:, :6].reshape(-1, 3), a[:6].reshape(-1, 3)]), 0)
    return abs(a - bg).sum(2) > 60
def split(im):
    """x between the two figures"""
    c = mask(im).sum(0); w = im.width; lo, hi = int(w * .42), int(w * .58); return lo + int(np.argmin(np.convolve(c, np.ones(9), 'same')[lo:hi]))
def mirror(im, side):
    s = split(im); box = (0, 0, s, im.height) if side == 'front' else (s, 0, im.width, im.height)
    part = im.crop(box); m = np.where(mask(part).sum(0) > 2)[0]; l, r = m[0], m[-1]
    f = ImageOps.mirror(part.crop((l, 0, r + 1, im.height))); out = im.copy(); out.paste(f, (box[0] + l, 0)); return out
if __name__ == '__main__':
    n, what = sys.argv[1], sys.argv[2]
    if what == 'clear':
        p = os.path.join(D, n + '.png'); im = Image.open(p).convert('RGB'); c, r = map(int, sys.argv[3].split(','))
        cols, rows = map(int, sys.argv[4].split(',')) if len(sys.argv) > 4 else (4, 2); w, h = im.width // cols, im.height // rows
        im.paste(im.crop((4, 4, 12, 12)).resize((w, h)), (c * w, r * h)); im.save(p)
    else:
        p = os.path.join(D, n + '-hd.png'); mirror(Image.open(p).convert('RGB'), what).save(p)
