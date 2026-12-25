"""python fam_sheet.py cells [M|F names...]      - render the parts those families need to faces/png-families (skips nothing)
python fam_sheet.py check <out.jpg> M1 F1 ...   - each family: 3 ages on 3 skins, then old in shade, blink and talk
python fam_sheet.py contact <out.jpg>           - every family as a block of Young, Adult, Old"""
import os, sys
from multiprocessing import Pool
from families import *
from mock import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CELL = os.path.join(ROOT, "png-families"); os.makedirs(CELL, exist_ok=True)
OLD = os.path.join(ROOT, "png")
SK = [(236, 200, 168), (176, 118, 80), (74, 48, 36), (212, 164, 124), (112, 72, 50)]


def job(j):
    k = j[0]
    if k == "eye":
        _, g, n, a = j; e = eage((EM if g == "M" else EF)[n], a); s = 500 + n * 7 + (90 if g == "F" else 0)
        for side in ("Left", "Right"):
            eye(e, side, s, a, n).save(f"{CELL}/Eye_{g}{n}{a}_Open{side}.png", optimize=True)
            blink(e, side, s, a, n).save(f"{CELL}/Eye_{g}{n}{a}_Blink{side}.png", optimize=True)
    elif k == "mouth":
        _, g, n, a = j; mk, nk = (MM if g == "M" else MF)[n]
        mouth(mk, nk, a, g == "F", 700 + n).save(f"{CELL}/Mouth_{g}{n}{a}.png", optimize=True)
    elif k == "talk":
        _, nk, a, i = j; talk(i, nk, a, False).save(f"{CELL}/Talk{i}_{nk}_{a}.png", optimize=True)
    else:
        _, g, n, a = j; d = (FM if g == "M" else FF)[n][2]
        brows(d, a, 900 + n * 10 + (400 if g == "F" else 0), g == "F").save(f"{CELL}/Brow_{g}{n}{a}.png", optimize=True)


def cells(names, kinds="eye mouth talk brow"):
    J = set()
    for nm in names:
        g, n = nm[0], int(nm[1:]); e, m, *_ = (FM if g == "M" else FF)[n]
        for a in AGES:
            J |= {("eye", g, e, a), ("mouth", g, m, a), ("brow", g, n, a)} | {("talk", (MM if g == "M" else MF)[m][1], a, i) for i in (2, 3, 4)}
    J = [j for j in sorted(J, key=str) if j[0] in kinds]
    with Pool(5) as p:
        p.map(job, J, chunksize=2)
    print(len(J), "jobs")


_c = {}
def im(n):
    if n not in _c:
        _c[n] = Image.open(f"{CELL}/{n}.png").convert("RGBA")
    return _c[n]


IL, IRR = Image.open(OLD + "/Iris_Left.png").convert("RGBA"), Image.open(OLD + "/Iris_Right.png").convert("RGBA")


def grey(c, a):
    """What a script could do for Old: blend the brow colour towards grey (not wired)."""
    return tuple(int(v * .42 + 168 * .58) for v in c) if a == "O" else c


def face(nm, a, skin, mode="open", t=None, hair=None, over=(), under=()):
    g, n = nm[0], int(nm[1:]); e, m, _, hc, ic = (FM if g == "M" else FF)[n]
    hc = grey(hair or hc, a)
    E_ = f"Eye_{g}{e}{a}_"
    L = [tint(IL, ic), tint(IRR, ic), im(E_ + "OpenLeft"), im(E_ + "OpenRight")] if mode == "open" else [im(E_ + "BlinkLeft"), im(E_ + "BlinkRight")]
    L = list(under) + L                                         # paint lies under the inked features (Patterns ZIndex 1, clear of the iris)
    L += [im(f"Mouth_{g}{m}{a}") if t is None else im(f"Talk{t}_{(MM if g == 'M' else MF)[m][1]}_{a}")]
    L += list(over) + [tint(im(f"Brow_{g}{n}{a}"), hc)]
    return stack(L, skin)


def shade(h):
    return Image.fromarray((np.asarray(h, np.float32) * np.array([.50, .50, .60])).clip(0, 255).astype(np.uint8))


def check(out, names, c=330):
    W = Image.new("RGB", (c * 6, c * 3 * len(names)), (74, 70, 66)); d = ImageDraw.Draw(W)
    for r, nm in enumerate(names):
        for q, a in enumerate(AGES):
            y = (r * 3) * c
            for s in range(3):
                W.paste(head(face(nm, a, SK[s]), c), (q * c, y + s * c))
            W.paste(head(face(nm, a, SK[1], "blink"), c), ((3 + q) * c, y))
            W.paste(head(face(nm, a, SK[2], t=4 if a != "A" else 2), c), ((3 + q) * c, y + c))
            W.paste(shade(head(face(nm, a, SK[2]), c)).resize((c // 2, c // 2)), ((3 + q) * c, y + 2 * c))
            W.paste(far(face(nm, a, SK[1]), 36, 4), ((3 + q) * c + c // 2 + 8, y + 2 * c + 8))
        d.text((6, r * 3 * c + 4), nm, fill=(235, 225, 210))
    W.save(out, quality=90)


def contact(out, names=None, c=190, cols=4, skins=(0, 3, 1, 4, 2)):
    names = names or [f"M{i}" for i in FM] + [f"F{i}" for i in FF]
    rows = -(-len(names) // cols); gap = 14
    W = Image.new("RGB", (cols * (3 * c + gap) + gap, rows * (c + 18) + 8), (58, 55, 52)); d = ImageDraw.Draw(W)
    for i, nm in enumerate(names):
        x, y = gap + (i % cols) * (3 * c + gap), 4 + (i // cols) * (c + 18)
        d.text((x + 2, y + 2), f"{'Male' if nm[0] == 'M' else 'Female'} {nm[1:]}   Young / Adult / Old", fill=(225, 214, 198))
        for q, a in enumerate(AGES):
            W.paste(head(face(nm, a, SK[skins[(i + i // cols) % 5]]), c, bg=(58, 55, 52)), (x + q * c, y + 14))
    W.save(out, quality=91)


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "leak":
        for g, D in (("M", EM), ("F", EF)):
            for n in D:
                for a_ in AGES:
                    v = leak(eage(D[n], a_), im(f"Eye_{g}{n}{a_}_OpenLeft"))
                    if v > .004:
                        print("LEAK", g, n, a_, round(v, 4))
        print("leak test done")
    elif cmd == "cells":
        cells(a or [f"M{i}" for i in FM] + [f"F{i}" for i in FF])
    elif cmd == "check":
        check(a[0], a[1:])
    else:
        contact(a[0], a[1:] or None)
