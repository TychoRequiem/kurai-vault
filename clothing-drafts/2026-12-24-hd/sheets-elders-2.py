# Sheets of the elder outfits without robes (75-79): python sheets-elders-2.py
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); PAPER, INK = (226, 220, 212), (38, 34, 32)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', s)
def tag(d, x, y, n, s=40):
    w = d.textlength(str(n), font=F(s)); d.rounded_rectangle((x, y, x + w + 28, y + s + 16), 10, fill=INK); d.text((x + 14, y + 1), str(n), font=F(s), fill=PAPER)
N = [(75, 'Leaf'), (76, 'Sand'), (77, 'Mist'), (78, 'Stone'), (79, 'Cloud')]
load = lambda n: Image.open(os.path.join(D, n + '.png')).convert('RGB')
o = Image.new('RGB', (2400, 2490), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), 'Elders HD 2', font=F(48), fill=INK)
for i, (n, v) in enumerate(N):
    x, y = i % 3 * 800, 90 + i // 3 * 1200
    o.paste(load(f'{n}-hd').resize((800, 1200), Image.LANCZOS), (x, y)); tag(d, x + 330, y + 1134, f'{n} {v}')
o.save(os.path.join(D, 'sheet-elders-hd-2.jpg'), quality=90)
a = [load(f'{n}-hd-accessories') for n, v in N]; a = [i.resize((1200, i.height * 1200 // i.width), Image.LANCZOS) for i in a]
col = [90, 90]; pos = []
for i in a: c = col.index(min(col)); pos.append((c * 1208, col[c])); col[c] += i.height + 8
o = Image.new('RGB', (2408, max(col)), PAPER); d = ImageDraw.Draw(o); d.text((30, 14), 'Elders HD 2: accessories', font=F(48), fill=INK)
for (n, v), i, p in zip(N, a, pos):
    o.paste(i, p); tag(d, p[0] + 8, p[1] + 8, f'{n} {v}', 30)
o.save(os.path.join(D, 'accessories-elders-hd-2.jpg'), quality=90); print('done')
