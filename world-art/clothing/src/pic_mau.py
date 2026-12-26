"""pic_mau.py: progress/clothing/mist-acc-upper-wip.jpg from the drawings and checks/mau_*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\mau_'; F = ImageFont.truetype('arialbd.ttf', 17); D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'
cw, ch, dw = 288, 336, 420; o = Image.new('RGB', (dw + 8 * cw, 6 * (ch + 6)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=''):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def cell(n, k): i = Image.open(f'{K}{n}.jpg').convert('RGB'); return i.crop((k % 4 * 480, k // 4 * 560, k % 4 * 480 + 480, k // 4 * 560 + 560)).resize((cw, ch), Image.LANCZOS)
R = [(17, 'Mist 17: crossed straps', 0), (16, 'Mist 16: face mask, headband with ties', 0), (14, 'Mist 14: plate on a cord, head cloth with stick', 0), (15, 'Mist 15: thigh band with case', .30), (13, 'Mist 13: neckerchief (reused)', 0)]
for r, (nr, s, top) in enumerate(R):
    y = r * (ch + 6); d = Image.open(f'{D}{nr}-hd.png').convert('RGB'); h = int(d.width * ch / dw); t = int(d.height * top); put(d.crop((0, t, d.width, t + h)).resize((dw, ch), Image.LANCZOS), 0, y, s)
    for k in range(8): put(cell(str(nr), k), dw + k * cw, y)
for i, (n, s) in enumerate((('x1', 'Cord, case, mask, band on 17'), ('x2', 'Straps, head cloth on 15'))):
    for k in range(4): put(cell(n, k), 210 + (i * 4 + k) * cw, 5 * (ch + 6), s if k == 0 else '')
o.save(W + r'\progress\clothing\mist-acc-upper-wip.jpg', quality=90); print(o.size)
