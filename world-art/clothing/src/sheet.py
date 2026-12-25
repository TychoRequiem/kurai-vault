import glob
from PIL import Image, ImageDraw, ImageFont
B = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-'
g = lambda k: Image.open(glob.glob(B + '*-' + k + '.jpg')[0]).convert('RGB')
F = lambda s: ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', s)
shots = [('s8cq1d', 'Leaf', 'Sand'), ('0eqph5', 'Mist', 'Cloud'), ('3egpqa', 'Stone', 'Whirlpool'), ('cqqjdl', 'Snow', 'Waterfall'), ('syb88b', 'Academy student', 'Elite guard + blank mask'), ('otgjhl', 'Desert fighter', 'Wanderer'), ('4ohicf', 'Medic', 'Training wear')]
W, H, P, T = 555, 327, 10, 34; cells = []
for k, a, b in shots:
    im = g(k); cells += [(a, im.crop((722, 5, 722 + W, 332))), (b, im.crop((146, 5, 146 + W, 332)))]
C = 4; tw = C * W + (C + 1) * P; rows = 4; pose, mark, l1, l2 = g('llxp6d'), g('ein09r'), g('eu60kr'), g('69pnng')
hh = int(336 * (tw - 3 * P) / 2 / 1425); hy = 70 + rows * (H + T + P); S = Image.new('RGB', (tw, hy + hh + T + 2 * P + 190), '#1b1d21'); D = ImageDraw.Draw(S)
D.text((P + 4, 14), 'Clothing set 2026-12-22, real characters in Studio, in the game light, front and back', font=F(28), fill='#e8e4da')
def put(i, r, c, t): x, y = P + c * (W + P), 70 + r * (H + T + P); D.text((x + 4, y), t, font=F(21), fill='#d8c9a0'); S.paste(i, (x, y + T))
for i, (t, im) in enumerate(cells): put(im, i // C, i % C, t)
x, y = P + 2 * (W + P), 70 + 3 * (H + T + P); D.text((x + 4, y), 'Loose pieces', font=F(21), fill='#d8c9a0')
w2 = 2 * W + P; a = l1.crop((195, 60, 660, 280)); b = l1.crop((900, 60, 1350, 280)); c = l2.crop((290, 100, 1400, 220))
q = Image.new('RGB', (w2, H), '#8fc0e4'); q.paste(l1.crop((680, 0, 681, 336)).resize((w2, H)), (0, 0)); q.paste(a.resize((380, 180)), (110, 5)); q.paste(b.resize((368, 180)), (600, 5)); q.paste(c.resize((w2, 122)), (0, 198)); S.paste(q, (x, y + T))
hw = (tw - 3 * P) // 2
for i, (im, t) in enumerate(((pose, 'Guard stance, seated, dash, run'), (mark, 'Red = blank spots for your symbols: plate, chest, back, left shoulder'))):
    xx = P + i * (hw + P); D.text((xx + 4, hy), t, font=F(21), fill='#d8c9a0'); S.paste(im.resize((hw, hh), Image.LANCZOS), (xx, hy + T))
S = S.crop((0, 0, tw, hy + T + hh + P)); S.save(r'C:\Users\matvo\Documents\Claude Game\world-art\clothing\clothing-set-2026-12-22.jpg', quality=90); print(S.size)