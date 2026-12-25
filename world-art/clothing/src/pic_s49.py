"""pic_s49.py: progress/clothing/sand-49-wip.jpg from the drawing, checks/s49.jpg (12 views) and checks/s49b.jpg (the same movements with stiff trouser legs, to compare)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
D = W + r'\clothing-drafts\2026-12-24-hd\49-hd'; op = lambda p: Image.open(p).convert('RGB'); d, g, a, b = op(D + '.png'), op(D + '-garments.png'), op(K + 's49.jpg'), op(K + 's49b.jpg'); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 4 + 24; dw = 1180; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
dh = d.height * dw // d.width; put(d.resize((dw, dh), Image.LANCZOS), 0, 0, 'Drawing'); put(g.resize((dw, g.height * dw // g.width), Image.LANCZOS), 0, dh + 8, 'Drawing, garments')
for k, (i, s) in enumerate([(a, s) for s in ('Standing, front', 'Side', 'Back', 'Standing', 'Walk', 'Walk, side', 'Sprint', 'Sprint, side', 'Sprint, behind', 'Sprint, low behind', 'Slide', 'Slide, side')] + [(b, 'Stiff legs: walk'), (b, 'Stiff legs: sprint'), (b, 'Stiff legs: sprint, behind'), (b, 'Stiff legs: slide')]): put(cell(i, k % 12), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-49-wip.jpg', quality=90); print(o.size)
