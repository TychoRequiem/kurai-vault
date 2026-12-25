"""stripe_v51.py: brings the painted wine stripe of Sand 51 to what a dye #5f3944 looks like in the game (set 8). Run after build_s51.ps1 -Paint, before the upload; writes hq_v51_color_game.png and _1k.png"""
import os, subprocess, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)); Q = os.path.dirname(H) + '/models/hq_v51_'
a = np.asarray(Image.open(Q + 'color.png')).astype(float); i = Image.open(Q + 'color_game.png'); g = np.asarray(i).astype(float)
s = (a[..., 3] < 5) & (a[..., 0] > 1.3 * a[..., 1]) & (a[..., 2] > a[..., 1])
cloth = g[g[..., 3] > 250][:, :3].mean(0); want = np.array([95, 57, 68]) * cloth / 255      # dye times the light base of the cloth
k = want / g[s][:, :3].mean(0); w = np.clip(gaussian_filter(s.astype(float), .6), 0, 1)[..., None]
if abs(k - 1).max() < .03: sys.exit('already done')
g[..., :3] = g[..., :3] * (1 + (k - 1) * w); Image.fromarray(np.clip(g + .5, 0, 255).astype('u1'), i.mode).save(Q + 'color_game.png')
print('stripe times', k.round(3), 'now', g[s][:, :3].mean(0).round(1)); subprocess.run([sys.executable, H + '/half.py', 'v51'], check=True)
