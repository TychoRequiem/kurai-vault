# Three finished stone colours of the wall's neutral paint: earth, sand, grey. Used as plain mesh textures (no SurfaceAppearance needed).
from PIL import Image
import numpy as np, os
O = r'C:\Users\matvo\Documents\Claude Game\jutsufx\ink\wall\neutral'
SETS = {'earth': (.82, .70, .585), 'sand': (.95, .79, .58), 'grey': (.72, .71, .70)}
for n in 'ABC':
    a = np.asarray(Image.open(os.path.join(O, f'wall{n}_paint.png')).convert('RGB')).astype(float) / 255
    L = a.mean(2, keepdims=True)
    for k, c in SETS.items():
        t = a * np.array(c)
        # deep parts lean to a cool dark brown, so the stone keeps depth in bright light
        deep = np.clip((.55 - L) / .4, 0, 1)
        t = t * (1 - .45 * deep) + np.array((.16, .12, .11)) * .45 * deep
        Image.fromarray((np.clip(t, 0, 1) * 255).astype('uint8')).save(os.path.join(O, f'{k}{n}.png'))
