"""pic_s48.py: progress/clothing/sand-48-wip.jpg from the drawing, checks/s48.jpg (12 views with the coat) and checks/s48t.jpg (tunic alone, 4 of its 8 views)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
D = W + r'\clothing-drafts\2026-12-24-hd\48-hd'; op = lambda p: Image.open(p).convert('RGB'); d, g, a, t = op(D + '.png'), op(D + '-garments.png'), op(K + 's48.jpg'), op(K + 's48t.jpg'); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 4 + 24; dw = 1180; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
dh = d.height * dw // d.width; put(d.resize((dw, dh), Image.LANCZOS), 0, 0, 'Drawing'); put(g.resize((dw, g.height * dw // g.width), Image.LANCZOS), 0, dh + 8, 'Drawing, garments')
for k, (i, n, s) in enumerate([(a, k, s) for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Standing', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Sprint, behind', 'Sprint, other side', 'Slide', 'Slide, side'))] + [(t, 0, 'Tunic alone'), (t, 2, 'Tunic alone, back'), (t, 5, 'Tunic alone, sprint'), (t, 7, 'Tunic alone, slide')]): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-48-wip.jpg', quality=90); print(o.size)
