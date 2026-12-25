"""pic.py <out.jpg> <drawing crop x0,y0,x1,y1 in the sheet> <sheet.png> <studio capture> [x0,x1 of the capture]: drawing left, Studio right"""
import sys
from PIL import Image
out, box, sheet, cap = sys.argv[1:5]; H = 900
d = Image.open(sheet).convert('RGB').crop([int(v) for v in box.split(',')]); d = d.resize((d.width * H // d.height, H), Image.LANCZOS)
c = Image.open(cap).convert('RGB')
if len(sys.argv) > 5: a, b = map(int, sys.argv[5].split(',')); c = c.crop((a, 0, b, c.height))
c = c.resize((c.width * H // c.height, H), Image.LANCZOS); o = Image.new('RGB', (d.width + 8 + c.width, H), (40, 36, 34)); o.paste(d, (0, 0)); o.paste(c, (d.width + 8, 0)); o.save(out, quality=90); print(o.size)
