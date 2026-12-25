# Sheets of the elder outfits (72 Leaf, 73 Sand, 74 Cloud): python sheets-elders.py
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); PAPER, INK = (226, 220, 212), (38, 34, 32)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', s)
def tag(d, x, y, n, s=40):
    w = d.textlength(str(n), font=F(s)); d.rounded_rectangle((x, y, x + w + 28, y + s + 16), 10, fill=INK); d.text((x + 14, y + 1), str(n), font=F(s), fill=PAPER)
N = [(72, 'Leaf'), (73, 'Sand'), (74, 'Cloud')]
load = lambda n: Image.open(os.path.join(D, n + '.png')).convert('RGB')
o = Image.new('RGB', (2400, 1290), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), 'Elders HD', font=F(48), fill=INK)
for i, (n, v) in enumerate(N):
    o.paste(load(f'{n}-hd').resize((800, 1200), Image.LANCZOS), (i * 800, 90)); tag(d, i * 800 + 330, 1224, f'{n} {v}')
o.save(os.path.join(D, 'sheet-elders-hd.jpg'), quality=90)
a = [load(f'{n}-hd-accessories') for n, v in N]; a = [i.resize((1200, i.height * 1200 // i.width), Image.LANCZOS) for i in a]
o = Image.new('RGB', (2408, 90 + max(a[0].height + 8 + a[1].height, a[2].height)), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), 'Elders HD: accessories', font=F(48), fill=INK)
for (n, v), i, p in zip(N, a, ((0, 90), (0, 98 + a[0].height), (1208, 90))):
    o.paste(i, p); tag(d, p[0] + 8, p[1] + 8, f'{n} {v}', 30)
o.save(os.path.join(D, 'accessories-elders-hd.jpg'), quality=90); print('done')
