"""python build.py export [names]          write export/*.rbxmx + QC numbers
python build.py strip NAME [cams] [fps] [cols] [px] [t0-t1]  frame-by-frame strip of one clip -> check/NAME.png
python build.py sheet [names]            contact sheet of everything -> check/sheet.png
python build.py videos [reel names]      the mp4s listed in reels.py"""
import sys, os, importlib, glob, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, 'anims')]
import r6, rig, render


def load():
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'anims', '*.py'))):
        for a in getattr(importlib.import_module(os.path.basename(f)[:-3]), 'ANIMS', []): out[a.name] = a
    return out


def export(a):
    fr = a.bake(); r6.write_rbxmx(os.path.join(render.EXPORT, a.name + '.rbxmx'), a.name, fr, a.loop, a.prio); render._clips.pop(a.name, None); return len(fr)


def sole(w, part):
    R, p = w[part]; c = np.array([[x, -1, z] for x in (-.5, .5) for z in (-.5, .5)]) @ R.T + p; return c


def inside(w, a, b, shrink):
    """deepest point of the far half of part a inside part b"""
    h = np.array(r6.SIZE[a]) / 2; g = np.array([[x, y, z] for x in (-.9, 0, .9) for y in (-1, -.6, -.2) for z in (-.9, 0, .9)]) * h
    q = (g @ w[a][0].T + w[a][1] - w[b][1]) @ w[b][0]; d = (np.array(r6.SIZE[b]) / 2 - shrink - np.abs(q)).min(1); return max(0, d.max())


def qc(a):
    """measured on the exported file at 60 fps"""
    c = render.clip(a.name); n = round(c.length * 60); W = [r6.fk(c.pose(min(i / 60, c.length - 1e-6) if i == n else i / 60)) for i in range(n + 1)]; r = []
    slide = 0; dig = 0; st = ''
    if 'Right Hip' in c.tracks:
        for part in ('Right Leg', 'Left Leg'):
            run = 0; S = [sole(w, part) for w in W]
            for i in range(1, n + 1):
                k = S[i][:, 1].argmin(); y0, y1 = S[i - 1][:, 1].min(), S[i][:, 1].min(); dig = max(dig, -y1)
                if y0 < .05 and y1 < .05:                    # sole centre, so rolling heel-to-toe does not count
                    d = S[i].mean(0) - S[i - 1].mean(0); run += np.hypot(d[0], d[2] - a.speed / 60); slide, st = max((slide, st), (run, f'{part[0]}@{i / 60:.2f}'))
                else: run = 0
    if 'Right Hip' in c.tracks and a.lift: clip_ = {'THIGH': max(rig.thigh(c.pose(i / 60)) for i in range(n))}
    else: clip_ = {}
    if a.sword and 'Right Hip' in c.tracks:
        wp = 'katana' if a.sword is True else a.sword; tip = [(w[p][1] + w[p][0] @ np.array([0, -1, -z]))[1] for w in W for p in (('Right Arm', 'Left Arm') if wp == 'dual' else ('Right Arm',)) for z in ((render.TIP[wp], -2.5) if wp == 'staff' else (render.TIP[wp],))]
        clip_['BLADE UNDER FLOOR'] = max(0, -min(tip)) * 5
    for p in ('Right Arm', 'Left Arm'):
        for b in ('Torso', 'Head', 'Right Leg', 'Left Leg') + (('Right Arm',) if p == 'Left Arm' else ()):
            clip_[p[0] + 'A>' + b] = max(inside(w, p, b, .05) for w in W)
    clip_['legs'] = max(inside(w, 'Right Leg', 'Left Leg', .05) for w in W)
    jump = [(max(r6.angle(W[i][p][0], W[i - 1][p][0]) for p in r6.PARTS), i) for i in range(1, n + 1)]; top = max(jump)
    bad = ' '.join(f'{k}:{v:.2f}' for k, v in clip_.items() if v > .12)
    d = lambda A, B: max(r6.angle(A[p][0], B[p][0]) for p in r6.PARTS)
    print(f'{a.name:16s} {c.length:.2f}s keys {c.nkeys:3d} slide {slide:.2f} {st} dig {dig:.2f} fastest {top[0]:.0f}deg/f@{top[1] / 60:.2f}' + (f' loopgap {d(W[0], W[-1]):.1f}' if a.loop else '') + (f' CLIP {bad}' if bad else ''))


def main():
    cmd, args = sys.argv[1], sys.argv[2:]; al = load(); os.makedirs(os.path.join(HERE, 'check'), exist_ok=True); t0 = time.time()
    if cmd == 'export':
        for n, a in al.items():
            if not args or a.name in args or any(n.startswith(x) for x in args): export(a); qc(a)
    elif cmd == 'strip':
        a = al[args[0]]; export(a); qc(a); cams = args[1].split(',') if len(args) > 1 else ['q', 'side']; fps = float(args[2]) if len(args) > 2 else 30
        n = int(round(a.length * fps)) + 1; lo, hi = map(float, args[5].split('-')) if len(args) > 5 else (0, 99); cells = [([(0, a.name, 0, 0)], i / fps, f'{i / fps:.3f}', a.sword, a.speed * i / fps) for i in range(n) if lo - .001 <= i / fps <= hi + .001]
        if a.joints: cells = [([(0, 'CombatIdle', 0, 0), (0, a.name, 0, 0)], *c[1:]) for c in cells]
        with render.pool() as pl: render.sheet(cells, os.path.join(HERE, 'check', a.name + '.png'), pl, cols=int(args[3]) if len(args) > 3 else 5, tile=(int(float(args[4]) if len(args) > 4 else 200) * len(cams), int(float(args[4]) if len(args) > 4 else 200)+30), cams=cams)
    elif cmd == 'sheet':
        import reels
        with render.pool() as pl: reels.sheet(al, args, pl, os.path.join(HERE, 'check'))
    elif cmd == 'videos':
        import reels
        with render.pool() as pl: reels.videos(al, args, pl, HERE)
    print(f'{time.time() - t0:.1f}s')


if __name__ == '__main__': main()
