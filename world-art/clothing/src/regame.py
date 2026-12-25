"""Re-export the upload versions (game light compensation) from the design PNGs."""
import glob, os, numpy as np
from PIL import Image
from cloth import pre
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\serve'
n = 0
for f in glob.glob(R + '/templates/*.png') + [R + '/models/kurai_cloth_%s_color.png' % k for k in 'abc']:
    a = np.asarray(Image.open(f).convert('RGBA')).astype(float) / 255; o = np.dstack([pre(a[..., :3]), a[..., 3]])
    b = os.path.basename(f); g = R + '/templates/game/' + b if 'templates' in f else f.replace('_color.png', '_color_game.png')
    im = Image.fromarray((o * 255 + .5).astype('u1'), 'RGBA'); im.save(g); im.save(S + '/' + os.path.basename(g)); n += 1
    if 'templates' in f: assert im.size == (585, 559), f
print(n)