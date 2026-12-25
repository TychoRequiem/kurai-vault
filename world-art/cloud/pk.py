"""python pk.py <file> [file...] -> exp/<name>.png : any text file as pixels, so Studio can read it"""
import sys, struct, os, numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    t = open(D + '/' + f, 'rb').read(); b = struct.pack('<I', len(t)) + t; n = next(s for s in (64, 128, 256, 512, 1024) if s * s * 3 >= len(b)); b += bytes(n * n * 3 - len(b)); o = D + '/exp/' + os.path.basename(f).replace('.', '_') + '.png'; Image.fromarray(np.dstack([np.frombuffer(b, np.uint8).reshape(n, n, 3), np.full((n, n), 255, np.uint8)]), 'RGBA').save(o); print(os.path.basename(o), n, len(t), 'sum', sum(t))
