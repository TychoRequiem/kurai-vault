"""pic_s51.py: progress/clothing/sand-51-wip.jpg from the drawing, checks/s51.jpg (8 views, 4 across) and checks/s51z.jpg (close, 2 across)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22)
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\51-hd.png').convert('RGB'); a, z = (Image.open(K + f).convert('RGB') for f in ('s51.jpg', 's51z.jpg')); cell = lambda i, n, c, w, h: i.crop((n % c * w, n // c * h, n % c * w + w, n // c * h + h))
H = 640 * 2 + 700 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * 420, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Slide')): put(cell(a, k, 4, 420, 640), dw + 8 + k % 4 * 420, k // 4 * 648, s)
for k, s in enumerate(('Close, jacket', 'Close, shorts')): put(cell(z, k, 2, 840, 700), dw + 8 + k * 840, 1296, s)
o.save(W + r'\progress\clothing\sand-51-wip.jpg', quality=90); print(o.size)
