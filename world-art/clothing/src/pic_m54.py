"""pic_m54.py: progress/clothing/mist-54-wip.jpg from the drawing, checks/m54.jpg (12 views, 4 across) and the hood from checks/m54h.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\54-hd.png').convert('RGB'); a = Image.open(K + 'm54.jpg').convert('RGB'); b = Image.open(K + 'm54h.jpg').convert('RGB')
H = 3 * (h + 8) + w; dh = h * 3 + 16; dw = d.width * dh // d.height; o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(d.resize((dw, dh), Image.LANCZOS), 0, 0, 'Drawing')
for n, s in enumerate(('Standing, front', 'Side', 'Back', 'Standing', 'Walk', 'Sprint, side', 'Sprint', 'Sprint, behind', 'Sprint, low behind', 'Sprint, other side', 'Slide', 'Slide, side')): put(a.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h)), dw + 8 + n % 4 * w, n // 4 * (h + 8), s)
hs = [(10, 'Jacket and wrap'), (11, 'Back'), (2, 'Hood, side'), (4, 'Head turned 55'), (6, 'Head down'), (7, 'Head down, behind'), (9, 'Head up, behind')]; x = dw + 8 + 4 * w - len(hs) * w
for n, s in hs:
    if x >= 0: put(b.crop((n % 4 * 480, n // 4 * 480, n % 4 * 480 + 480, n // 4 * 480 + 480)).resize((w, w), Image.LANCZOS), x, H - w, s)
    x += w
o.save(W + r'\progress\clothing\mist-54-wip.jpg', quality=88); print(o.size)
