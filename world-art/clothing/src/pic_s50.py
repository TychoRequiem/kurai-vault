"""pic_s50.py: progress/clothing/sand-50-wip.jpg from the two drawings, checks/s50.jpg (12 views, 4 across) and checks/s50d.jpg (dress without vest, 4 views)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
D = [Image.open(W + r'\clothing-drafts\2026-12-24-hd\50-hd' + q + '.png').convert('RGB') for q in ('', '-garments')]; a, b = [Image.open(K + q + '.jpg').convert('RGB') for q in ('s50', 's50d')]; cell = lambda i, n: i.crop((n % 4 * w, n // 4 * h, n % 4 * w + w, n // 4 * h + h))
dw = 1070; h1, h2 = [d.height * dw // d.width for d in D]; H = max(h * 4 + 24, h1 + h2 + 8); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(D[0].resize((dw, h1), Image.LANCZOS), 0, 0, 'Drawing'); put(D[1].resize((dw, h2), Image.LANCZOS), 0, h1 + 8, 'Drawing, garments')
for k, s in enumerate(('Standing, front', 'Side', 'Back', 'Standing', 'Walk', 'Walk, side', 'Sprint', 'Sprint, side', 'Sprint, behind', 'Sprint, other side', 'Slide', 'Slide, side', 'Dress and sash, no vest', 'Same, back', 'Same, sprint', 'Same, sprint side')): put(cell(a, k) if k < 12 else cell(b, k - 12), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-50-wip.jpg', quality=88); print(o.size)
