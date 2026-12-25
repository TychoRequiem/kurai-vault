# sheet.py out.jpg "title" y0 y1 now1,new1[,now2,new2...] "labels|..." : NOW rows on top, NEW below
import sys
from PIL import Image, ImageDraw, ImageFont
out, title, y0, y1, files, labels = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(","), sys.argv[6].split("|")
now, new = files[0::2], files[1::2]
W, H, B = 950, 0, 24
f, g = ImageFont.truetype("arialbd.ttf", 20), ImageFont.truetype("arial.ttf", 14)
def strip(p):
    im = Image.open(p).convert("RGB")
    k = W / im.width
    return im.crop((0, y0, im.width, y1)).resize((W, round((y1 - y0) * k)), Image.LANCZOS)
rows = [[strip(p) for p in now], [strip(p) for p in new]]
H = rows[0][0].height
sheet = Image.new("RGB", (W * len(now) + 4 * (len(now) - 1), 2 * (H + B) + B), (24, 26, 30))
d = ImageDraw.Draw(sheet)
d.text((8, 1), title, font=f, fill="white")
for r, (name, col) in enumerate((("NOW", (255, 190, 150)), ("NEW", (160, 235, 170)))):
    y = B + r * (H + B)
    d.text((8, y + 1), name, font=f, fill=col)
    n = len(labels)
    for i, t in enumerate(labels):
        d.text((sheet.width * (i + 0.5) / n, y + 5), t, font=g, fill=(200, 200, 200), anchor="ma")
    for i, im in enumerate(rows[r]):
        sheet.paste(im, (i * (W + 4), y + B))
sheet.save(out, quality=88)
print(out, sheet.size)
