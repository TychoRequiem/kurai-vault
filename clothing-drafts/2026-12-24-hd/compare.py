# Old and new drawing side by side, figures at the same height: python compare.py <nr> [picture]
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(os.path.dirname(D), '2026-12-24', 'sheet-leaf.png')
OLD = {1: (0, 110, 482, 930), 4: (62, 1130, 460, 1810), 5: (462, 1130, 915, 1810), 6: (962, 1120, 1450, 1810)}

def trim(im):
    a = np.asarray(im).astype(int); bg = a[:8].reshape(-1, 3).mean(0); on = abs(a - bg).sum(2) > 90
    ys = np.where(on.sum(1) > 3)[0]; xs = np.where(on.sum(0) > 3)[0]
    return im.crop((max(0, xs[0] - 8), max(0, ys[0] - 8), min(im.width, xs[-1] + 9), min(im.height, ys[-1] + 9)))

n = int(sys.argv[1]); pic = sys.argv[2] if len(sys.argv) > 2 else f'{n}-hd.png'
new = trim(Image.open(os.path.join(D, pic)).convert('RGB')); old = trim(Image.open(S).convert('RGB').crop(OLD[n]))
h = new.height; old = old.resize((old.width * h // old.height, h), Image.LANCZOS)
o = Image.new('RGB', (old.width + new.width + 60, h + 70), (207, 199, 186)); o.paste(old, (15, 60)); o.paste(new, (old.width + 45, 60))
d = ImageDraw.Draw(o); f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 36)
d.text((20, 6), f'{n}  old', font=f, fill=(38, 34, 32)); d.text((old.width + 50, 6), f'{n}  new', font=f, fill=(38, 34, 32))
o.save(os.path.join(D, f'compare-leaf-{n}.jpg'), quality=92); print(o.size)
