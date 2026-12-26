"""white_c66.py: takes 70% of the warm cast out of the whole colour map of hq_cloudshared, as white() in cloud_25hd.py, but also where nothing is dyed (the painted white and light grey stripes).
Reads the dated copy, so running it twice does no harm. Run again after a new "build_clshared.ps1 -Paint" (delete the two dated copies first)."""
import os, shutil, subprocess, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models/hq_cloudshared_color_game'; k = .70
for e in ('.png', '_1k.png'): os.path.exists(M + '_2026-12-26' + e) or shutil.copyfile(M + e, M + '_2026-12-26' + e)
a = np.array(Image.open(M + '_2026-12-26.png')).astype(float); l = a[..., :3].max(-1, keepdims=True) * .985; a[..., :3] = a[..., :3] * (1 - k) + l * k
Image.fromarray(np.clip(a + .5, 0, 255).astype('u1'), 'RGBA').save(M + '.png'); subprocess.run([sys.executable, H + '/half.py', 'cloudshared'], check=True)
