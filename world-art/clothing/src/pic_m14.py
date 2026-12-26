"""pic_m14.py: progress/clothing/mist-14-wip.jpg from the drawing and checks/m14.jpg (8 views), m14b.jpg (4), m14s.jpg (without the skirt)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\14-hd.png').convert('RGB'); a, t, n = (Image.open(K + f).convert('RGB') for f in ('m14.jpg', 'm14b.jpg', 'm14s.jpg')); cell = lambda i, k: i.crop((k % 4 * w, k // 4 * h, k % 4 * w + w, k // 4 * h + h))
H = h * 3 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
for k, (i, c, s) in enumerate(((a, 0, 'Standing, front'), (a, 1, 'Side'), (a, 2, 'Back'), (n, 0, 'fogshort: no skirt'), (a, 3, 'Walk'), (t, 2, 'Walk, other side'), (a, 5, 'Sprint'), (a, 4, 'Sprint, side'), (a, 6, 'Sprint, behind'), (a, 7, 'Slide'), (t, 0, 'Slide, front'), (t, 1, 'Slide, side'))): put(cell(i, c), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\mist-14-wip.jpg', quality=90); print(o.size)
