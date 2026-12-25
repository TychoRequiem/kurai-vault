# Fetch generated pictures into raw/ and make one look-over picture.
# python get.py <lookover.png> <name>=<asset id> ...   (name such as 5-hd, 5-hd-garments, 5-hd-accessories; suffix ! = overwrite)
import os, sys, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); BG = (203, 193, 180)
def load(p):
    im = Image.open(p).convert('RGBA'); return Image.alpha_composite(Image.new('RGBA', im.size, BG + (255,)), im).convert('RGB')
if __name__ == '__main__':
    ims = []
    for a in sys.argv[2:]:
        n, i = a.split('='); p = os.path.join(D, 'raw', n + '.png'); k = 1
        while os.path.exists(p):
            q = os.path.join(D, 'raw', f'{n}-try{k}.png'); k += 1
            if not os.path.exists(q): os.rename(p, q)
        subprocess.run(['curl.exe', '-s', '-f', '-L', '-o', p, f'https://www.figma.com/api/mcp/asset/{i}.png'], check=True)
        im = load(p); ims.append(im)
        if '+' in n:  # 2+3-acc: top row belongs to the first outfit, bottom row to the second
            from fix import mask
            import numpy as np
            c = np.convolve(mask(im).sum(1), np.ones(9), 'same'); lo, hi = int(im.height * .4), int(im.height * .6); y = lo + int(np.argmin(c[lo:hi])); two = n.split('-')[0].split('+')
            for m, box in zip(two, ((0, 0, im.width, y), (0, y, im.width, im.height))): im.crop(box).save(os.path.join(D, m + '-hd-accessories.png'))
        else: im.save(os.path.join(D, n + '.png'))
    tall = [i for i in ims if i.height > i.width]; wide = [i for i in ims if i.width >= i.height]
    W = 1500; rows = []; H = 0
    for group, per in ((tall, 3), (wide, 2)):
        for k in range(0, len(group), per):
            w = W // per; r = [i.resize((w, i.height * w // i.width), Image.LANCZOS) for i in group[k:k + per]]; rows.append((r, w)); H += r[0].height
    o = Image.new('RGB', (W, H)); y = 0
    for r, w in rows:
        for c, i in enumerate(r): o.paste(i, (c * w, y))
        y += r[0].height
    o.save(sys.argv[1]); print(o.size)
