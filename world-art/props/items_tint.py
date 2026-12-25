# items_ninja colour map whose kunai grip takes the part colour (Overlay): black at 1-shade = part colour x shade
import os, sys, re
import numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.argv = ['x']
src = open(D + '/items_ninja.py', encoding='utf8').read()
P = eval(re.search(r'^P\s*=\s*(dict\(.*?\)\))', src, re.S | re.M).group(1))
im = np.asarray(Image.open(D + '/items_ninja_color.png').convert('RGB')).astype('f4') / 255
out = np.dstack([im, np.ones(im.shape[:2], 'f4')])
for k, gain in (('wrap', 1.0), ('cord', .38)):
    x, y, w, h = P[k]; m = 4; a = (slice(max(0, y - m), y + h + m), slice(max(0, x - m), x + w + m))
    l = im[a].max(-1); s = np.clip(l / np.percentile(im[y:y+h, x:x+w].max(-1), 92), .12, 1) ** 1.15 * gain
    out[a] = np.dstack([np.zeros(s.shape + (3,), 'f4') + np.array([.02, .018, .016]), 1 - s])
Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8'), 'RGBA').save(D + '/items_kunai_color.png'); print('tint ok', {k: P[k] for k in ('wrap', 'cord')})
