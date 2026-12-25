"""Mini Roblox-GUI layer: every call maps 1:1 to ImageLabel / Frame / TextLabel. Emits HTML + layout.json."""
import json, os, glob, html, subprocess, numpy as np
from PIL import Image, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); AS = os.path.join(ROOT, 'assets'); OUT = os.path.join(ROOT, 'html'); TD = os.path.join(OUT, 't')
os.makedirs(TD, exist_ok=True); W, H = 1920, 1080
RF = sorted(glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Roblox\Versions\*\content\fonts')))[-1].replace('\\', '/')   # fonts of the installed Roblox client
FONT = dict(head=('Bangers-Regular.ttf', 'Bangers'), num=('Oswald-Bold.ttf', 'Oswald Bold'), lab=('Oswald-Regular.ttf', 'Oswald Regular'), ink=('Kalam-Regular.ttf', 'Kalam Regular'), body=('Merriweather-Regular.ttf', 'Merriweather Regular'))
MET = {k: sum(ImageFont.truetype(f'{RF}/{v[0]}', 1000).getmetrics()) / 1000 for k, v in FONT.items()}
# palette
INK, INK2, PAPER, PAPER2, ORANGE, VERM, GOLD, BLUE, ASH = '#15100E', '#2B211C', '#F1E2C2', '#D9C39A', '#F26A1B', '#C9281C', '#F5B62B', '#2F8FE0', '#8A7B69'
EL = dict(fire='#F0501E', wind='#58C79A', bolt='#FFD21F', earth='#B5793C', water='#2F8FE0'); ELI = dict(fire=0, wind=1, bolt=2, earth=3, water=4, unk=5)
VIL = dict(Leaf='#C8322A', Sand='#D9A93A', Mist='#5C8FB8', Cloud='#8C93A8', Stone='#A87648', Whirlpool='#D65A3C', Snow='#A9CBE0', Rogue='#4A4550'); VI = {k: i for i, k in enumerate(['Sand', 'Mist', 'Leaf', 'Cloud', 'Stone', 'Whirlpool', 'Snow', 'Rogue'])}
CLS = dict(Taijutsu=6, Kenjutsu=7, Ninjutsu=8, Genjutsu=9, Medical=10, Fuinjutsu=11)
KJ = {k: i for i, k in enumerate('fire wind bolt earth water body sword nin gen med seal ryo dark death match duty'.split())}
IT = {k: i for i, k in enumerate('katana kunai scroll rice pill bandage cpaper tag gourd bomb herb shuriken vial map wood gloves'.split())}
UI = {k: i for i, k in enumerate('gear close arrow flag knock sealed combat starve mouse music diamond plus person bow posture gate heart chakra strength dex ninjutsu handsign'.split())}
CELL = dict(icons_main=(4, 256), icons_items=(4, 192), icons_ui=(4, 160), icons_villages=(4, 256), icons_signs=(4, 256), kanji=(4, 256))
NINE = dict(paper_sheet=(64, 64, 64, 64), steel_plate=(72, 60, 72, 60), seal_solid=(36, 36, 36, 36), seal_frame=(36, 36, 36, 36), scroll_rod=(0, 74, 0, 74))
_c = {}
def tint(name, c, cell=None):
    c = c.upper(); f = f'{name}{"" if cell is None else "-%d" % cell}_{c[1:]}.png'; p = os.path.join(TD, f)
    src = os.path.join(AS, name + '.png')
    if f not in _c and (not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src)):
        im = Image.open(src).convert('RGBA')
        if cell is not None: n, z = CELL[name]; im = im.crop(((cell % n) * z, (cell // n) * z, (cell % n + 1) * z, (cell // n + 1) * z))
        a = np.asarray(im, np.float32).copy(); a[..., :3] *= np.array([int(c[i:i+2], 16) / 255 for i in (1, 3, 5)]); Image.fromarray(a.round().astype(np.uint8)).save(p)
    _c[f] = 1; return 't/' + f

class Screen:
    def __init__(s, name, bg=None, dim=0):
        s.name, s.h, s.log, s.anim = name, [], [], ''; s.ox = s.oy = 0
        if bg: s.h.append(f'<img src="../src/bg_{bg}.jpg" style="left:0;top:0;width:{W}px;height:{H}px">')
        if dim: s.box(0, 0, W, H, '#0B0807', a=dim)
    def _st(s, x, y, w, h, a, rot, piv=None):
        r = f'transform:rotate({rot}deg);' if rot else ''
        if piv: r += f'transform-origin:{piv[0]*100}% {piv[1]*100}%;'
        return f'left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;' + (f'opacity:{a};' if a != 1 else '') + r
    def _log(s, kind, x, y, w, h, **k): s.log.append(dict(t=kind, r=[round(v, 1) for v in (x + s.ox, y + s.oy, w, h)], **{a: b for a, b in k.items() if b not in (None, 0, False, '')}))
    def _id(s, i): return f' id="{i}"' if i else ''
    def img(s, n, x, y, w, h, c='#FFFFFF', a=1, rot=0, cell=None, fx=0, fy=0, id=None):
        s.h.append(f'<div{s._id(id)} style="{s._st(x, y, w, h, a, rot)}"><img src="{tint(n, c, cell)}" style="position:static;width:100%;height:100%;display:block;{"transform:scale(%d,%d)" % (-1 if fx else 1, -1 if fy else 1) if fx or fy else ""}"></div>'); s._log('Image', x, y, w, h, img=n, cell=cell if cell is None else str(cell), c=c, a=a, rot=rot, flipX=fx, flipY=fy)
    def ic(s, n, cell, x, y, z, c=PAPER, a=1, rot=0, id=None): s.img(n, x, y, z, z, c, a, rot, cell, id=id)
    def nine(s, n, x, y, w, h, c='#FFFFFF', a=1, k=.5, rot=0, id=None):
        l, t, r, b = NINE[n]; s.h.append(f'<div{s._id(id)} style="{s._st(x, y, w, h, a, rot)}box-sizing:border-box;border-style:solid;border-width:{t*k}px {r*k}px {b*k}px {l*k}px;border-image:url({tint(n, c)}) {t} {r} {b} {l} fill stretch"></div>'); s._log('Slice', x, y, w, h, img=n, c=c, a=a, k=k, rot=rot)
    def tile(s, n, x, y, w, h, ts, c='#FFFFFF', a=1, rot=0): s.h.append(f'<div style="{s._st(x, y, w, h, a, rot)}background:url({tint(n, c)}) 0 0/{ts}px {ts}px"></div>'); s._log('Tile', x, y, w, h, img=n, tile=ts, c=c, a=a, rot=rot)
    def box(s, x, y, w, h, c=INK, a=1, r=0, sc=None, sw=0, sa=1, rot=0, g=None, id=None):
        """g=(angle, [(pos,color,alpha)...]) -> UIGradient"""
        rgba = lambda c, a: 'rgba(%d,%d,%d,%.3f)' % (*[int(c[i:i+2], 16) for i in (1, 3, 5)], a)
        bg = f'linear-gradient({g[0]+90}deg,' + ','.join(f'{rgba(q[1], q[2])} {q[0]*100:.0f}%' for q in g[1]) + ')' if g else rgba(c, a)
        s.h.append(f'<div{s._id(id)} style="{s._st(x, y, w, h, 1, rot)}background:{bg};border-radius:{r}px;' + (f'box-shadow:0 0 0 {sw}px {rgba(sc, sa)}' if sw else '') + '"></div>'); s._log('Frame', x, y, w, h, c=c, a=a, corner=r, stroke=sc, sw=sw, rot=rot, grad=g)
    def text(s, t, x, y, w, h, z, f='lab', c=PAPER, al='l', va='c', sc=None, sw=0, a=1, rot=0, wrap=False, id=None):
        ju = dict(l='flex-start', c='center', r='flex-end'); ta = dict(l='left', c='center', r='right'); fs = z / MET[f]
        st = f'-webkit-text-stroke:{sw*2}px {sc};paint-order:stroke fill;' if sw else ''
        s.h.append(f'<div class="t"{s._id(id)} style="{s._st(x, y, w, h, a, rot)}display:flex;justify-content:{ju[al]};align-items:{dict(t="flex-start", c="center", b="flex-end")[va]};"><span style="font:{fs:.2f}px/{z}px {f};color:{c};text-align:{ta[al]};white-space:{"pre-line" if wrap else "pre"};{st}">{html.escape(t)}</span></div>')
        s._log('Text', x, y, w, h, text=t, font=FONT[f][1], size=z, c=c, align=al, v=va, stroke=sc, sw=sw, a=a, rot=rot, wrap=wrap)
    def clip(s, x, y, w, h, id=None, rot=0): s.h.append(f'<div{s._id(id)} style="{s._st(x, y, w, h, 1, rot)}overflow:hidden">'); s._log('ClipBegin', x, y, w, h); s._push(x, y)
    def group(s, x=0, y=0, w=0, h=0, id=None, rot=0, a=1, piv=None): s.h.append(f'<div{s._id(id)} style="{s._st(x, y, w or W, h or H, a, rot, piv)}">'); s._log('GroupBegin', x, y, w or W, h or H, rot=rot); s._push(x, y)
    def _push(s, x, y): s._stk = getattr(s, '_stk', []) + [(s.ox, s.oy)]; s.ox += x; s.oy += y
    def end(s): s.h.append('</div>'); s.ox, s.oy = s._stk.pop(); s.log.append(dict(t='End'))
    def write(s):
        ff = ''.join(f'@font-face{{font-family:{k};src:url("file:///{RF}/{v[0]}")}}' for k, v in FONT.items())
        rep = '''window.REPORT=()=>[...document.querySelectorAll('.t')].filter(e=>{const s=e.firstChild;return s.offsetWidth>e.offsetWidth+1||s.offsetHeight>e.offsetHeight+2}).map(e=>'OVER "'+e.textContent.slice(0,40)+'" '+e.firstChild.offsetWidth+'x'+e.firstChild.offsetHeight+' in '+e.offsetWidth+'x'+e.offsetHeight).join('\\n')'''
        open(os.path.join(OUT, s.name + '.html'), 'w', encoding='utf8').write(f'<!doctype html><meta charset="utf8"><title>{s.name}</title><style>{ff}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#000;position:relative}}div,img{{position:absolute}}span{{flex:none;max-width:100%}}span[style*="pre;"]{{max-width:none}}</style>' + '\n'.join(s.h) + f'<script>{rep}</script>' + (f'<script>{s.anim}</script>' if s.anim else ''))
        return s

    # ---------- shared components ----------
    def bar(s, x, y, w, h, v, c, ghost=0, id='', track='#120D0B'):
        s.box(x, y, w, h, track, sc='#000000', sw=2, r=3)
        if ghost > v: s.box(x, y, w * ghost, h, '#FFE3A8', id=id and id + 'g', r=2)
        s.clip(x, y, w * v, h, id=id and id + 'f'); s.img('bar_fill', 0, 0, w, h, c); s.end()
        if 0 < v < 1: s.img('bar_edge', x + w * v - 1, y, h * .5, h, c, id=id and id + 'e')
    def btn(s, t, x, y, w, h=62, c=INK, tc=PAPER, z=38, f='head', rot=0, ic=None):
        s.img('brush_slab', x - w * .05, y - h * .26, w * 1.14, h * 1.52, c, rot=rot); s.text(t, x + (h * .3 if ic else 0), y, w - (h * .3 if ic else 0), h, z, f, tc, 'c', rot=rot)
        if ic: s.ic(*ic, x + w * .06, y + h * .16, h * .68, tc)
    def key(s, k, x, y, z=34, c=PAPER, tc=INK):
        w = max(z, 14 + 12 * len(k)); s.box(x, y, w, z, c, r=5, sc=INK, sw=2); s.text(k, x, y, w, z, int(z * .74), 'num', tc, 'c'); return w
    def seal(s, x, y, w, h, c=VERM, rot=0, k=.5, a=1, id=None): s.nine('seal_solid', x, y, w, h, c, a, k, rot, id)
    def head(s, t, x, y, w, sub=None, c=ORANGE, z=88, rot=-2.5):
        """title: orange under-stroke, black slab, big lettering breaking the scroll edge"""
        s.img('brush_slab', x - 26, y - 6, w, z * 1.62, c, rot=rot); s.img('brush_slab', x, y + 4, w * .97, z * 1.42, INK, rot=rot)
        s.text(t, x + 50, y + 10, w - 90, z * 1.3, z, 'head', PAPER, 'l', rot=rot)
        if sub: s.text(sub, x + 60, y + z * 1.42, w, 34, 28, 'ink', INK2)
    def scroll(s, x, y, w, h, silk, kj=None, kjx=None, tone=True):
        """open handscroll: silk mounting in village colour, paper leaf, lacquer rods"""
        s.box(x + 10, y + 16, w - 20, h, '#000000', .38, r=6)
        s.tile('silk_tile', x, y, w, h, 88, silk); s.box(x, y, w, h, g=(90, [(0, '#000000', .45), (.05, '#000000', 0), (.95, '#000000', 0), (1, '#000000', .5)]))
        s.box(x, y + 24, w, 3, GOLD, .75); s.box(x, y + h - 27, w, 3, GOLD, .75)
        px, py, pw, ph = x + 14, y + 36, w - 28, h - 72
        s.tile('paper_tile', px, py, pw, ph, 512, '#FCE8C0')
        if tone: s.clip(px, py, pw, ph); s.img('halftone', pw - 430, ph - 250, 560, 290, ORANGE, .20, fx=1); s.end()
        if kj is not None: z = ph * 1.02; s.clip(px, py, pw, ph); s.ic('kanji', kj, (kjx if kjx is not None else pw - z * .86), ph * .02, z, '#8E2A18', .11); s.end()
        for q in (0, 1): s.box(x + (w - 60) * q, y, 60, h, g=(0, [(0, '#000000', .42 * (1 - q)), (1, '#000000', .42 * q)]))
        for q in (x - 34, x + w - 34): s.nine('scroll_rod', q, y - 46, 68, h + 92, '#D2422C', k=.72)
    def line(s, x, y, w, c=INK, a=.55, h=14): s.img('brush_line', x, y, w, h, c, a)

def shoot(names, scale=1):
    jobs = [dict(url='file:///' + os.path.join(OUT, n + '.html').replace('\\', '/'), out=os.path.join(ROOT, 'screens', n + '.png'), w=W, h=H) for n in names]
    f = os.path.join(os.environ.get('S', HERE), 'jobs.json'); json.dump(jobs, open(f, 'w')); r = subprocess.run(['node', os.path.join(HERE, 'shot.mjs'), f], capture_output=True, text=True); print(r.stdout, r.stderr[-800:])
