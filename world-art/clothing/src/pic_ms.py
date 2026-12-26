"""pic_ms.py: progress/clothing/mist-shared-wip.jpg from checks/ms2.jpg (24 views, 4 across), with the drawings beside them"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; F = ImageFont.truetype('arialbd.ttf', 19); w = 440
a = Image.open(W + r'\world-art\clothing\checks\ms2.jpg').convert('RGB'); o = Image.new('RGB', (5 * w + 32, 6 * w + 40), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, c, r, s): x, y = c * (w + 8), r * (w + 8); o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 28), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def drawn(n, y0, y1):
    d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\%s-hd.png' % n).convert('RGB').crop((0, y0, 512, y1)); k = max(d.size); q = Image.new('RGB', (k, k), d.getpixel((2, 2))); q.paste(d, ((k - d.width) // 2, (k - d.height) // 2)); return q.resize((w, w), Image.LANCZOS)
D = [(16, 1080, 1510), (13, 180, 1510), (15, 180, 1510), (16, 180, 1510), (17, 180, 1510), (54, 1060, 1510)]
N = [['Sandal, loose', 'Shin wrap with cords, loose', 'Mottled trousers, loose', 'Waist wrap, loose'], ['13: pinstripes, waist wrap', 'Side', 'Back', 'Sprint'], ['15: long mottled leg, plain shin', 'Side', 'Back', 'Sprint, behind'], ['16: stripes', 'Side', 'Back', 'Slide'], ['17: short mottled leg, LongGlove', 'Back', 'Walk', 'NightGlove instead'], ['54: crossed cords', 'Side', 'Sprint, behind', 'From above']]
for r in range(6):
    put(drawn(*D[r]), 0, r, 'Drawing %d' % D[r][0])
    for c in range(4): put(a.crop((c * w, r * w, c * w + w, r * w + w)), c + 1, r, N[r][c])
o.save(W + r'\progress\clothing\mist-shared-wip.jpg', quality=90); print(o.size)
