"""python stack.py out.png img1 img2 ...  -> stacked vertically (paths relative to the clothing folder)"""
import sys, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); a = [Image.open(os.path.join(R, p)).convert('RGB') for p in sys.argv[2:]]
b = Image.new('RGB', (max(i.width for i in a), sum(i.height + 4 for i in a))); y = 0
for i in a: b.paste(i, (0, y)); y += i.height + 4
b.save(os.path.join(R, sys.argv[1]))
