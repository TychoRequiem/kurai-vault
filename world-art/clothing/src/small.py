"""small.py <set> [...]: the four game maps at half size (colour, normal, rough, metal) -> *_1k.png"""
import sys, os, subprocess, json
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); 
for s in sys.argv[1:]:
    q = f'{os.path.dirname(H)}/models/hq_{s}_'
    if os.path.exists(q + 'neutral.json'):
        x, y, w, h = json.load(open(q + 'neutral.json')); i = Image.open(q + 'color_game.png'); a = np.array(i); r = a[y:y + h, x:x + w].astype(float); g = r[..., :3].mean(-1, keepdims=True); r[..., :3] = np.clip(g / 238 * 244, 0, 255); a[y:y + h, x:x + w] = r.astype('u1'); Image.fromarray(a, i.mode).save(q + 'color_game.png')
subprocess.run([sys.executable, H + '/half.py', *sys.argv[1:]], check=True)
for s in sys.argv[1:]:
    for k in ('rough', 'metal'):
        p = f'{os.path.dirname(H)}/models/hq_{s}_{k}'; i = Image.open(p + '.png').convert('L'); i.resize((i.width // 2, i.height // 2), Image.LANCZOS).save(p + '_1k.png')
