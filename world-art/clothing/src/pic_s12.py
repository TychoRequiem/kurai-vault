"""pic_s12.py: progress/clothing/sand-12-wip.jpg from the drawing and checks/s12.jpg (12 views, 4 across)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\12-hd.png').convert('RGB'); a = Image.open(K + 's12.jpg').convert('RGB'); cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
H = h * 3 + 16; dw = d.width * H // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, H), Image.LANCZOS), 0, 0, 'Drawing')
for k, (i, n, s) in enumerate([(a, k, s) for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Standing', 'Walk', 'Sprint', 'Sprint, side', 'Sprint, low behind', 'Sprint, behind', 'Sprint, other side', 'Slide', 'Slide, side'))]): put(cell(i, n), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-12-wip.jpg', quality=90); print(o.size)
