"""python over_sheet.py <scars.jpg> <marks.jpg> - render overlays to faces/png-overlays, test that they stay clear of every eye, and show them on faces."""
import sys, os
from fam_sheet import *
from overlays import *
OV = os.path.join(ROOT, "png-overlays"); os.makedirs(OV, exist_ok=True)
STAGE = ("Fresh", "Stitched", "Healed")


def oj(j):
    (scar(*j) if len(j) == 2 else marking(j[0])).save(f"{OV}/{'Scar_' + '_'.join(j) if len(j) == 2 else 'Mark_' + j[0]}.png", optimize=True)


def ov(n):
    return Image.open(f"{OV}/{n}.png").convert("RGBA")


def grid(out, items, cols, c=250):
    W = Image.new("RGB", (cols * c, -(-len(items) // cols) * c), (58, 55, 52)); d = ImageDraw.Draw(W)
    for i, (n, nm, a, sk) in enumerate(items):
        W.paste(head(face(nm, a, SK[sk], **{'under' if n[0] == 'M' else 'over': [ov(n)]}), c, bg=(58, 55, 52)), (i % cols * c, i // cols * c)); d.text((i % cols * c + 6, i // cols * c + 2), n.split("_", 1)[1].replace("_", " "), fill=(230, 220, 205))
    W.save(out, quality=91)


if __name__ == "__main__":
    J = [(p, s) for p in PLACE for s in STAGE] + [(m,) for m in MARK]
    with Pool(5) as p:
        p.map(oj, J)
    # clear of the iris and of every open eye (all 60 shapes)
    f = Face(1); iris = np.zeros((OUT, OUT), bool); ball = iris.copy()
    for s in (0, 1):
        f.flip = bool(s); iris |= np.asarray(f.circle(282, 159.5, 26).resize((OUT, OUT))) > 60
        for D in (EM, EF):
            for e in D.values():
                for a in AGES:
                    q = eage(e, a); ball |= np.asarray(f.shape_mask(q["up"], q["low"]).resize((OUT, OUT))) > 60
    for j in J:
        n = "Scar_" + "_".join(j) if len(j) == 2 else "Mark_" + j[0]; a = np.asarray(ov(n))[..., 3] > 20
        if (a & iris).any() or (a & ball).sum() > 6:
            print("TOUCHES EYE", n, int((a & iris).sum()), int((a & ball).sum()))
    who = ["M1", "F4", "M7", "F2", "M8", "F9", "M14"]; sk = [0, 2, 1]
    grid(sys.argv[1], [(f"Scar_{p}_{s}", who[i], "YAO"[(i + k) % 3], sk[(i + k) % 3]) for i, p in enumerate(PLACE) for k, s in enumerate(STAGE)], 6)
    wm = ["M3", "F3", "M10", "F8", "M5", "F13", "M16", "F20", "M2", "F1", "M18", "F6", "M9", "F12", "M20", "F11"]
    grid(sys.argv[2], [(f"Mark_{m}", wm[i], "YAO"[i % 3], (0, 2, 1, 4, 3)[i % 5]) for i, m in enumerate(MARK)], 4, 360)