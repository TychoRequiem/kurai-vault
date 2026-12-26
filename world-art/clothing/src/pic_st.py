"""pic_st.py: progress/clothing/stone-shared-wip.jpg from checks/st3.jpg (16 views, 4 across), with the drawings beside them"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; F = ImageFont.truetype('arialbd.ttf', 19); w = 440
a = Image.open(W + r'\world-art\clothing\checks\st3.jpg').convert('RGB'); o = Image.new('RGB', (5 * w + 32, 5 * w + 32), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, c, r, s): x, y = c * (w + 8), r * (w + 8); o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 12, y + 28), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
def drawn(n): d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\%s-hd.png' % n).convert('RGB').crop((0, 180, 512, 1510)); k = max(d.size); q = Image.new('RGB', (k, k), d.getpixel((2, 2))); q.paste(d, ((k - d.width) // 2, 0)); return q.resize((w, w), Image.LANCZOS)
v = lambda i: a.crop((i % 4 * w, i // 4 * w, i % 4 * w + w, i // 4 * w + w))
R = [(61, [(4, '61: NEW balloon leg'), (5, 'Side'), (6, 'Back'), (7, 'Sprint')]), (64, [(2, '64: NEW, long'), (3, 'Sprint, behind'), (0, 'New, loose'), (1, 'New long, loose')]), (60, [(8, '60: NEW balloon leg'), (9, 'Walk')]), (20, [(12, '20: all reused'), (13, 'Back')])]
for r, (n, L) in enumerate(R):
    put(drawn(n), 0, r, 'Drawing %d' % n)
    for c, (i, s) in enumerate(L): put(v(i), c + 1, r, s)
put(drawn(24), 3, 2, 'Drawing 24'); put(v(10), 4, 2, '24: NEW, long'); put(drawn(22), 3, 3, 'Drawing 22'); put(v(14), 4, 3, '22: all reused')
o = o.crop((0, 0, 5 * w + 32, 4 * w + 24)); o.save(W + r'\progress\clothing\stone-shared-wip.jpg', quality=90); print(o.size)