"""pic_cl.py: progress/clothing/cloud-shared-wip.jpg from checks/cl1, cl2, cl3.jpg (4 views across), with the drawings beside them"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; F = ImageFont.truetype('arialbd.ttf', 17); w = 440; z = 330; g = 6
A = {k: Image.open(W + r'\world-art\clothing\checks\%s.jpg' % k).convert('RGB') for k in ('cl1', 'cl2', 'cl3')}
v = lambda k, i: A[k].crop((i % 4 * w, i // 4 * w, i % 4 * w + w, i // 4 * w + w)).resize((z, z), Image.LANCZOS)
def drawn(n): d = Image.open(W + r'\clothing-drafts\2026-12-24-hd\%s-hd.png' % n).convert('RGB').crop((0, 180, 512, 1510)); k = max(d.size); q = Image.new('RGB', (k, k), d.getpixel((2, 2))); q.paste(d, ((k - d.width) // 2, 0)); return q.resize((z, z), Image.LANCZOS)
R = [[(26, ''), ('cl2', 0, 'NEW trousers, striped arm'), ('cl2', 2, 'Back'), ('cl2', 6, 'Sprint'), (30, ''), ('cl2', 8, 'NEW trousers, light'), ('cl2', 9, 'Side'), ('cl2', 11, 'Sprint, behind')],
     [(25, ''), ('cl1', 0, 'NEW shin guard'), ('cl1', 2, 'Close'), ('cl1', 3, 'Behind'), (28, ''), ('cl3', 0, 'NEW arm guard, cord shin'), ('cl1', 5, 'Close'), ('cl3', 5, 'Sprint')],
     [(66, ''), ('cl1', 8, 'NEW sleeve, shin guard'), ('cl1', 10, 'Back'), ('cl2', 31, 'Slide'), (67, ''), ('cl1', 12, 'Arm guard, dark'), ('cl1', 13, 'Back'), ('cl1', 15, 'Close, behind')],
     [(69, ''), ('cl2', 16, 'Arm guard'), ('cl2', 18, 'Back'), ('cl2', 19, 'Sprint'), (70, ''), ('cl2', 12, 'NEW striped arm, shin'), ('cl2', 14, 'Back'), ('cl2', 15, 'Close')]]
o = Image.new('RGB', (8 * (z + g) - g, 4 * (z + g) - g), (28, 28, 30)); dr = ImageDraw.Draw(o)
for r, L in enumerate(R):
    for c, q in enumerate(L):
        x, y = c * (z + g), r * (z + g); s = 'Drawing %d' % q[0] if len(q) == 2 else q[2]; o.paste(drawn(q[0]) if len(q) == 2 else v(*q[:2]), (x, y)); k = dr.textlength(s, font=F); dr.rectangle((x, y, x + k + 12, y + 25), fill=(28, 28, 30)); dr.text((x + 6, y + 3), s, font=F, fill='white')
o.save(W + r'\progress\clothing\cloud-shared-wip.jpg', quality=90); print(o.size)
