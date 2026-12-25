"""Contact sheet of the dry test: side view, one row per movement. python picture.py out.json picture.jpg"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
D = json.load(open(sys.argv[1])); FILM, RES = D['film'], D['results']
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', s)
W, H, S, TOP, LEFT = 236, 224, 66, 78, 150
ROWS = [('stand 60', 'Standing', [0, .5, 1, 1.5, 2, 2.5, 3]), ('walk 60', 'Walk', [1.6 + .13 * i for i in range(7)]), ('sprint 60', 'Sprint', [1.55 + .09 * i for i in range(7)]), ('stop 60', 'Stop', [1.95, 2.05, 2.15, 2.3, 2.45, 2.6, 2.8]),
        ('slide 60', 'Slide', [.38, .47, .55, .8, 1.4, 1.65, 2.1]), ('highkick 60', 'High kick', [.4, .45, .5, .6, .78, .95, 1.4]), ('sweep 60', 'Sweep kick', [.3, .4, .5, .7, .9, 1.1, 1.6]), ('jump 60', 'Jump', [.3, .4, .55, .75, .95, 1.1, 1.4]), ('thrown 60', 'Thrown back', [.3, .45, .6, .8, 1.3, 1.75, 2.3])]
im = Image.new('RGB', (LEFT + W * 7, TOP + H * len(ROWS)), '#f4f2ee'); g = ImageDraw.Draw(im)
g.text((16, 12), 'Moving cloth, dry test outside Studio: seen from the right side, the body looks to the left', font=F(24), fill='#24262b')
g.text((16, 44), 'Dark: right leg and torso. Grey: left leg. Blue: front panel, orange: back panel, each at the right, middle and left column (light to dark = far to near). Shown in the space of the torso.', font=F(15), fill='#555')
def P(cx, cy, z, y): return cx + z * S, cy - (y + 1.45) * S          # forward (-Z) is to the left
def box(cx, cy, cf, half, col):
    p, x, u, z = cf; pts = []
    for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1)): pts.append(P(cx, cy, p[2] + a * half[1] * u[2] + b * half[2] * z[2], p[1] + a * half[1] * u[1] + b * half[2] * z[1]))
    g.polygon(pts, fill=col, outline='#33353b')
for r, (key, name, times) in enumerate(ROWS):
    y0 = TOP + r * H; g.line((0, y0, im.width, y0), fill='#d8d4cc'); g.text((14, y0 + 16), name, font=F(20), fill='#24262b'); q = RES[key]
    g.text((14, y0 + 48), f"deepest in a leg\n{q['leg']:.3f} studs", font=F(14), fill='#555')
    if q.get('rest'): g.text((14, y0 + 92), f"at rest after\n{q['rest']:.2f} s", font=F(14), fill='#555')
    for c, t in enumerate(times):
        f = min(FILM[key], key=lambda f: abs(f['t'] - t)); cx, cy = LEFT + W * c + W / 2, y0 + H / 2 - 4
        I = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); box(cx, cy, f['legs'][1], (.5, 1, .5), '#b9bac0'); box(cx, cy, ((0, -.45, 0), *I), (1, .55, .5), '#8b8d95'); box(cx, cy, f['legs'][0], (.5, 1, .5), '#6d7079')
        for k, cols in ((0, ('#9dbbe6', '#5f8fd6', '#1f55a8')), (1, ('#f0c39a', '#e0924a', '#b0560f'))):
            for col, shade in zip((-2, 0, 2), cols): g.line([P(cx, cy, *f['pts'][k][row * 9 + 4 + col][:0:-1]) for row in range(13)], fill=shade, width=4, joint='curve')
        g.text((cx - W / 2 + 8, y0 + H - 24), f"{f['t']:.2f} s", font=F(13), fill='#888')
im.save(sys.argv[2], quality=90)
