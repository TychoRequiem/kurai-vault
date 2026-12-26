"""The whole Leaf Village in one large picture: six captures from one spot, turned only, joined by their exact camera angles."""
import sys, glob, cv2, numpy as np
from brand import calm, OUT
SRC = sys.argv[1]
E = np.array((4, 472, 24312.)); BASE = np.array((4, 326, 24060.))
T = {'231l37': (-101, 458.21, 24204.42), 'eydw3n': (4, 458.21, 24204.42), 'osw6jz': (109, 458.21, 24204.42),
     'w8an7h': (-101, 385.53, 24246.52), 'slgabr': (4, 385.53, 24246.52), 'hmyzlq': (109, 385.53, 24246.52)}
def axes(t):
    f = np.array(t, float) - E; f /= np.linalg.norm(f); r = np.cross(f, (0, 1, 0)); r /= np.linalg.norm(r); return r, np.cross(r, f), f
W, H = 2560, 1440; XH = 1.52; YH = XH * H / W; Y0 = .07      # half width of the view, and where its middle lies
xx, yy = np.meshgrid(np.linspace(-XH, XH, W), np.linspace(YH, -YH, H) + Y0)
r, u, f = axes(BASE); D = xx[..., None] * r + yy[..., None] * u + f
acc = np.zeros((H, W, 3)); wt = np.zeros((H, W)); low = []
for k, t in T.items():
    im = cv2.imread(glob.glob(SRC + f'/*{k}.jpg')[0])[:, :, ::-1].astype(np.float32) / 255; h, w = im.shape[:2]
    r2, u2, f2 = axes(t); z = D @ f2; foc = (h / 2) / np.tan(np.radians(27)); z = np.where(z > .05, z, np.nan)
    px = w / 2 - .5 + foc * (D @ r2) / z; py = h / 2 - .5 - foc * (D @ u2) / z
    ok = (px > 34) & (px < w - 3) & (py > 8) & (py < h - 3) & ~np.isnan(px)
    s = cv2.remap(im, np.nan_to_num(px, nan=-9).astype(np.float32), np.nan_to_num(py, nan=-9).astype(np.float32), cv2.INTER_LANCZOS4)
    e = np.minimum(np.minimum(px - 34, w - 3 - px) / w, np.minimum(py - 8, h - 3 - py) / h); e = np.where(ok, np.clip(e, 1e-4, None), 0) ** 5
    acc += np.nan_to_num(s * e[..., None]); wt += np.nan_to_num(e)
print('not covered:', int((wt <= 0).sum()))
a = (acc / np.maximum(wt, 1e-30)[..., None]).astype(np.float32)
a = calm(np.clip(a, 0, 1), sat=.97, red=.85, con=1.05, exp=1.05, vig=.22)
a = np.clip(a + .3 * (a - cv2.GaussianBlur(a, (0, 0), 1.1)), 0, 1)
cv2.imwrite(OUT + r'sneak-peeks\villages\leaf-6-whole-village.jpg', (a[:, :, ::-1] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
