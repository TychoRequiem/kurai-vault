"""pic_s07.py: progress/clothing/sand-07-wip.jpg from the drawing, checks/s07.jpg (12 views, 4 across) and checks/s07t.jpg (trousers alone)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\7-hd.png').convert('RGB'); a, t = (Image.open(K + f).convert('RGB') for f in ('s07.jpg', 's07t.jpg')); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 3 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
for k, (i, n, s) in enumerate(((a, 0, 'Standing, front'), (a, 1, 'Side'), (a, 2, 'Back'), (a, 3, 'Walk'), (a, 4, 'Sprint'), (a, 6, 'Sprint, side'), (a, 5, 'Sprint, low behind'), (a, 7, 'Slide'), (a, 9, 'Slide, low behind'), (a, 10, 'High kick'), (t, 0, 'Trousers alone'), (t, 2, 'Trousers alone, sprint'))): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-07-wip.jpg', quality=90); print(o.size)
