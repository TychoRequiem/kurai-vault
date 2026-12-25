# Only the painted cracks, shade and light edges of the wall, see-through elsewhere: the ground's own material shows underneath.
from PIL import Image
import numpy as np, os
O = r'C:\Users\matvo\Documents\Claude Game\jutsufx\ink\wall\neutral'
for n in 'ABC':
    L = np.asarray(Image.open(os.path.join(O, f'wall{n}_paint.png')).convert('L')).astype(float) / 255
    m = np.median(L); dark = np.clip((m - .03 - L) / m * 1.25, 0, .92); lite = np.clip((L - m - .05) / (1 - m) * .75, 0, .42)
    a = np.maximum(dark, lite); rgb = np.where((dark >= lite)[..., None], np.array([30, 23, 21.]), np.array([255, 246, 230.]))
    Image.fromarray(np.dstack([rgb, a * 255]).round().astype('uint8'), 'RGBA').save(os.path.join(O, f'lines{n}.png')); print(n, m, (a > .1).mean())