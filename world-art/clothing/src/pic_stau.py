"""pic_stau.py: progress/clothing/stone-acc-upper-wip.jpg from the drawings and checks/stau_*.jpg"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks\stau_'; F = ImageFont.truetype('arialbd.ttf', 17); D = W + r'\clothing-drafts\2026-12-24-hd' + '\\'
cw, ch, dw, aw = 240, 276, 300, 460; R = [('19', 'Stone 19: iron plates on the Work Gloves'), ('20', 'Stone 20: neck cloth with ring'), ('21', 'Stone 21: bone pin, stone bangle'), ('22', 'Stone 22: shoulder guard, laced guard (left one new)'), ('23', 'Stone 23: stone necklace; head cloth reused'), ('24', 'Stone 24: bronze ring; neck band reused'),
    ('60', 'Stone 60: whistle outside the collar'), ('61', 'Stone 61: iron forearm guards'), ('62', 'Stone 62: head scarf reused'), ('62h', 'Stone 62: straw hat'), ('63', 'Stone 63: tied band reused (bangle as a try)'), ('64', 'Stone 64: stone beads; neck band reused'), ('65', 'Stone 65: dust cloth; scarf, gloves reused')]
o = Image.new('RGB', (aw + dw + 8 * cw, 14 * (ch + 6)), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s=''):
    o.paste(i, (x, y))
    if s: q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def cell(n, k):
    i = Image.open(f'{K}{n}.jpg').convert('RGB'); b = (k % 4 * 400, k // 4 * 460, k % 4 * 400 + 400, k // 4 * 460 + 460); return i.crop(b).resize((cw, ch), Image.LANCZOS) if b[3] <= i.height else None
for r, (n, s) in enumerate(R):
    y = r * (ch + 6); nr = n[:2]; a = Image.open(f'{D}{nr}-hd-accessories.png').convert('RGB'); a.thumbnail((aw, ch - 26), Image.LANCZOS); put(a, 0, y + 26 + (ch - 26 - a.height) // 2); d = Image.open(f'{D}{nr}-hd.png').convert('RGB'); h = int(d.width * ch / dw); put(d.crop((0, 0, d.width, h)).resize((dw, ch), Image.LANCZOS), aw, y); dr.text((6, y + 4), s, font=F, fill='white')
    for k in range(8):
        c = cell(n, k)
        if c: put(c, aw + dw + k * cw, y)
y = 13 * (ch + 6)
for i, (n, s) in enumerate((('x1', 'Mix on 19'), ('x2', 'Mix on 61'))):
    for k in range(4): put(cell(n, k), aw + dw + (i * 4 + k) * cw, y, s if k == 0 else '')
o.save(W + r'\progress\clothing\stone-acc-upper-wip.jpg', quality=88); print(o.size)