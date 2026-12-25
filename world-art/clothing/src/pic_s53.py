"""pic_s53.py: progress/clothing/sand-53-wip.jpg from the two drawings, checks/s53.jpg (12 views, 4 across), s53t.jpg (shirt alone), s53o.jpg (apron over Sand 48) and s53g.jpg (greyer ochre)"""
from PIL import Image, ImageDraw, ImageFont
W = r'C:\Users\matvo\Documents\Claude Game'; K = W + r'\world-art\clothing\checks' + '\\'; F = ImageFont.truetype('arialbd.ttf', 22); w, h = 420, 640
S = {k: Image.open(K + k + '.jpg').convert('RGB') for k in ('s53', 's53t', 's53o', 's53g')}; cell = lambda k, n, c=4: S[k].crop((n % c * w, n // c * h, n % c * w + w, n // c * h + h))
L = [('s53', 0, 'Standing, front'), ('s53', 1, 'Side'), ('s53', 2, 'Back'), ('s53', 3, 'Standing'), ('s53', 4, 'Walk'), ('s53', 5, 'Sprint'), ('s53', 6, 'Sprint, side'), ('s53', 7, 'Sprint, low behind'), ('s53', 8, 'Sprint, behind'), ('s53', 9, 'Slide'), ('s53', 10, 'Slide, side'), ('s53', 11, 'High kick'), ('s53t', 0, 'Shirt alone'), ('s53t', 2, 'Shirt alone, sprint'), ('s53o', 0, 'Apron over Sand 48 tunic'), ('s53g', 0, 'Ochre a step greyer (choice)')]
d, g = (Image.open(W + r'\clothing-drafts\2026-12-24-hd\53-hd' + e + '.png').convert('RGB') for e in ('', '-garments')); H = 4 * (h + 8) - 8
dw = round((H - 8) / (d.height / d.width + g.height / g.width)); a, b = (i.resize((dw, round(dw * i.height / i.width)), Image.LANCZOS) for i in (d, g)); o = Image.new('RGB', (dw + 8 + 4 * w, H), (28, 28, 30)); dr = ImageDraw.Draw(o)
def put(i, x, y, s): o.paste(i, (x, y)); q = dr.textlength(s, font=F); dr.rectangle((x, y, x + q + 14, y + 32), fill=(28, 28, 30)); dr.text((x + 7, y + 4), s, font=F, fill='white')
put(a, 0, 0, 'Drawing'); put(b, 0, a.height + 8, 'Drawing, garments')
for k, (i, n, s) in enumerate(L): put(cell(i, n, 2 if i == 's53g' else 4), dw + 8 + k % 4 * w, k // 4 * (h + 8), s)
o.save(W + r'\progress\clothing\sand-53-wip.jpg', quality=88); print(o.size)
