"""pic_t19.py: progress/clothing/stone-19-wip.jpg from the drawing, checks/t19.jpg (12 views, 4 across) and t19z.jpg (close)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
a, z = (Image.open(K + n).convert('RGB') for n in ('t19.jpg', 't19z.jpg')); d, g = (Image.open(W + r'\clothing-drafts\2026-12-24-hd\19-hd' + e + '.png').convert('RGB') for e in ('', '-garments'))
H = 3 * (h + 8) - 8; dw = round((H - 8) / (d.height / d.width + g.height / g.width)); d, g = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d, 0, 0, 'Drawing'); put(g, 0, d.height + 8, 'Drawing, garments')
L = [(0, 'Standing, front'), (8, 'Side with the cloth'), (2, 'Back'), (3, 'Walk'), (4, 'Sprint'), (5, 'Sprint, side'), (6, 'Sprint, low behind'), (7, 'Slide'), (1, 'Other side'), (9, 'Sprint, other leg')]
for k, (n, s) in enumerate(L): put(a.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h)), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
for k, n, s in ((2, 0, 'Close, front'), (3, 1, 'Close, back')): put(z.crop((n * 640 + 90, 0, n * 640 + 510, 640)), dw + 8 + k * w, 2 * (h + 8), s)
o.save(W + r'\progress\clothing\stone-19-wip.jpg', quality=88); print(o.size)
