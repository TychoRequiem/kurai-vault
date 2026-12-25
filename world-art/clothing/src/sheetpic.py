"""sheetpic.py out.jpg <drawing.png|-> <capture> [<capture> ...] : drawing left (if any), captures right, below each other; captures are blob ids or paths"""
import sys, glob
from PIL import Image
out, dr, *caps = sys.argv[1:]; T = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\50da2ee7-b396-432e-9398-1158d03ae720\tool-results'
def get(c):
    c, *b = c.split('@'); f = c if ':' in c or '/' in c else glob.glob(f'{T}/*{c}*.jpg')[0]; i = Image.open(f).convert('RGB'); return i.crop([int(v) for v in b[0].split(',')]) if b else i
I = [get(c) for c in caps]; w = max(i.width for i in I); I = [i.resize((w, i.height * w // i.width), Image.LANCZOS) for i in I]; h = sum(i.height for i in I) + 8 * (len(I) - 1); x = 0
if dr != '-': d = Image.open(dr).convert('RGB'); d = d.resize((d.width * h // d.height, h), Image.LANCZOS); x = d.width + 8
o = Image.new('RGB', (x + w, h), (40, 36, 34)); o.paste(d, (0, 0)) if x else None; y = 0
for i in I: o.paste(i, (x, y)); y += i.height + 8
o.save(out, quality=90); print(o.size)
