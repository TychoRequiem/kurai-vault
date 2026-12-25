"""board_stone.py: notice board atlas (models1/board, mist) in the colours of Stone Village -> tex/board_color_stone.png"""
import os, numpy as np
from PIL import Image
W = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(W)
src = Image.open(R + '/models1/board/board_color_mist.png').convert('RGB'); a = np.asarray(src).astype(float); lum = a.mean(-1, keepdims=True)
h = np.asarray(src.convert('HSV')).astype(float) / 255; H, S, V = h[..., 0], h[..., 1], h[..., 2]
m = np.maximum(np.clip((S - .18) / .1, 0, 1) * ((H > .40) & (H < .62)), ((H > .19) & (H < .62) & (S > .10)) * 1.0)[..., None]
w = ((m[..., 0] == 0) & (S < .30) & (V < .45))[..., None]
wood = lum * 1.12 * np.array([1.06, .92, .78]); slate = lum * 1.75 * np.array([.96, 1.0, 1.06]); plank = lum * 1.95 * np.array([1.10, .96, .80])
yy, xx = np.mgrid[0:1024, 0:1024]; P = ((xx > 400) & (xx < 722) & (yy > 330))[..., None]
r = np.where(w, wood, a); r = r * (1 - m) + np.where(P, plank, slate) * m
# foundation stones: where the Cloud atlas is neutral grey and the Mist one is not wood
c = np.asarray(Image.open(W + '/tex/board_color_cloud3.png').convert('RGB')).astype(float); b = np.asarray(Image.open(W + '/tex/board_color_cloud2.png').convert('RGB')).astype(float)
st = (np.abs(c - b).sum(-1) > 12) & (np.ptp(c, -1) < 40); r[st] = c[st] * .92
im = Image.fromarray(np.clip(r, 0, 255).astype('uint8')); im.save(W + '/tex/board_color_stone.png')
s = Image.new('RGB', (1200, 600)); s.paste(src.resize((600, 600)), (0, 0)); s.paste(im.resize((600, 600)), (600, 0)); s.save(W + '/chk/reuse.jpg')
