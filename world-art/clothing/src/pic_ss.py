"""pic_ss.py: progress/clothing/sand-shared-wip.jpg from checks/ss2.jpg (20 views, 4 across), with the legs of the drawings beside them"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; F = ImageFont.truetype('arialbd.ttf', 19); w = 440
a = Image.open(W + r'\world-art\clothing\checks\ss2.jpg').convert('RGB'); o = Image.new('RGB', (5 * w + 32, 5 * w + 32), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, c, r, s): x, y = c * (w + 8), r * (w + 8); o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 28), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def drawn(n, top): d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\%s-hd.png' % n).convert('RGB'); k = int(d.height * (1 - top)); x = max(0, d.width // 4 - k // 2); return d.crop((x, d.height - k, x + k, d.height)).resize((w, w), Image.LANCZOS)
D = [(48, .48, 'Drawing 48'), (11, .48, 'Drawing 11'), (7, .48, 'Drawing 7'), (53, .48, 'Drawing 53'), (8, .48, 'Drawing 8')]
N = [['Open sandal, loose', 'Crossed sandal, loose', 'Shin wrap, loose', 'Gathered trousers, loose'], ['Front', 'Side', 'Back', 'Sprint, behind'], ['Ankle length (leg of 43)', 'Side', 'Back', 'Sprint, behind'], ['Crossed sandal, linen', 'Side', 'Back', 'Sprint, behind'], ['Wraps in bark, arms of 7', 'Sprint', 'Sprint, side', 'Slide']]
for r in range(5):
    put(drawn(*D[r][:2]), 0, r, D[r][2])
    for c in range(4): put(a.crop((c * w, r * w, c * w + w, r * w + w)), c + 1, r, N[r][c])
o.save(W + r'\progress\clothing\sand-shared-wip.jpg', quality=90); print(o.size)
