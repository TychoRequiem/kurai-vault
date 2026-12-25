"""pic_s08.py: progress/clothing/sand-08-wip.jpg from the drawing, checks/s08.jpg (12 views, 4 across) and checks/s08z.jpg (close)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 500, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\8-hd.png').convert('RGB'); a, z = (Image.open(K + f).convert('RGB') for f in ('s08.jpg', 's08z.jpg')); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 4 + 24; dw = d.width * (h * 2 + 8) // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, h * 3 + 16), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, h * 2 + 8), Image.LANCZOS), 0, 0, 'Drawing'); c = z.crop((0, 0, 640, 640)).resize((h, h)); put(c.crop((0, 0, min(dw, h), h)), 0, 2 * (h + 8), 'Close')
for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Sprint, other leg, low behind', 'Slide', 'Slide, side', 'Sprint, other leg', 'Sprint, other leg, side')): put(cell(a, k), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-08-wip.jpg', quality=90); print(o.size)
