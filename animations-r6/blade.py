"""python blade.py NAME...            export + QC + the blade per frame (along = stab share, edge = slice share)
python blade.py sheet OUT T0-T1 NAME...   strips: front, side and behind for each frame"""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import build, render


def shoot(cells, out, pl, cols=3, tile=(690, 230)):
    from PIL import Image
    jobs = [dict(seq=s, t=t, label=l, sword=sw, scroll=sc, cams=('front', 'side', 'back'), W=tile[0], H=tile[1], ss=2, fs=14, fov=46) for s, t, l, sw, sc in cells]
    ims = pl.map(render.frame, jobs); im = Image.new('RGB', (cols * tile[0], -(-len(ims) // cols) * tile[1]), 'white')
    for i, x in enumerate(ims): im.paste(Image.fromarray(x), (i % cols * tile[0], i // cols * tile[1]))
    im.save(out)


def where(n):
    """which part turns fastest, and when the arms are inside something"""
    import r6
    c = render.clip(n); N = round(c.length * 60); P = [c.pose(min(i / 60, c.length - 1e-6)) for i in range(N + 1)]; W = [r6.fk(p) for p in P]; o = []
    for j in P[0]:
        s = [(r6.angle(P[i][j][0], P[i - 1][j][0]), i / 60) for i in range(1, N + 1)]; m = max(s)
        if m[0] > 38: o.append(f'{j} {m[0]:.0f}deg@{m[1]:.2f}')
    for a in ('Left Arm', 'Right Arm'):
        for b in ('Torso', 'Head', 'Left Leg', 'Right Leg') + (('Right Arm',) if a == 'Left Arm' else ()):
            d = [(build.inside(w, a, b, .05), i / 60) for i, w in enumerate(W)]; m = max(d)
            if m[0] > .12: o.append(f'{a}>{b} {m[0]:.2f}@{m[1]:.2f} ({min(t for v, t in d if v > .12):.2f}-{max(t for v, t in d if v > .12):.2f})')
    print('   ', '; '.join(o))


def main():
    al = build.load(); import slices
    if sys.argv[1] == 'sheet':
        out, rng, names = sys.argv[2], sys.argv[3], sys.argv[4:]; lo, hi = map(float, rng.split('-')); cells = []
        for n in names:
            if n in al: build.export(al[n])
            cells += [([(0, n, 0, 0)], i / 60, f'{n} {i / 60:.3f}', True, 0) for i in range(round(lo * 60), round(hi * 60) + 1, 2)]
        with render.Pool(3) as pl: shoot(cells, out, pl)
        return
    for n in [x for x in sys.argv[1:] if x != '-a']: build.export(al[n]); build.qc(al[n]); where(n); slices.report(al[n], '-a' in sys.argv)


if __name__ == '__main__': main()
