"""python young_sheet.py <out.jpg> [face ...]  - renders layers to faces/png-young and a check sheet."""
import os, sys
from young import *
from mock import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG = os.path.join(ROOT, "png-young"); os.makedirs(PNG, exist_ok=True)
OLD = os.path.join(ROOT, "png")
SK = [(236, 200, 168), (176, 118, 80), (74, 48, 36)]
HAIR3 = [(46, 34, 30), (30, 28, 34), (30, 28, 34)]
IR = {"YM1": (120, 82, 46), "YM2": (92, 112, 140), "YF1": (84, 118, 96), "YF2": (150, 104, 44)}


def shade(im):
    a = np.asarray(im, np.float32) * np.array([.50, .50, .60])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def main(out, names):
    c = 420
    W = Image.new("RGB", (c * 5, c * len(names)), (74, 70, 66)); d = ImageDraw.Draw(W)
    iris_l = Image.open(OLD + "/Iris_Left.png"); iris_r = Image.open(OLD + "/Iris_Right.png")
    for r, n in enumerate(names):
        L = layers(n)
        for k, im in L.items():
            im.save(f"{PNG}/{k}.png", optimize=True)
        nose = YOUNG[n]["mouth"][1]
        T = ytalk(4, nose)
        ic = IR.get(n, (110, 90, 70))
        for q in range(3):
            face = stack([tint(iris_l, ic), tint(iris_r, ic), L[n + "_Eye_Left"], L[n + "_Eye_Right"], tint(L[n + "_Brows"], HAIR3[q]), L[n + "_Mouth"]], SK[q])
            h = head(face, c)
            W.paste(h, (q * c, r * c))
            if q == 2:
                s = shade(h).resize((c // 2, c // 2), Image.LANCZOS); W.paste(s, (3 * c, r * c))
                W.paste(far(face, 36, 5), (3 * c + 15, r * c + c // 2 + 15))
            if q == 0:
                W.paste(far(face, 36, 5), (3 * c + c // 2 + 15, r * c + 15))
        b = stack([L[n + "_Blink_Left"], L[n + "_Blink_Right"], tint(L[n + "_Brows"], (150, 96, 56)), T], SK[1])
        W.paste(head(b, c), (4 * c, r * c))
        d.text((8, r * c + 4), n, fill=(230, 220, 205))
    W.save(out, quality=92)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or list(YOUNG))
    for nose in ("dot", "short", "straight"):
        for i in (2, 3, 4):
            ytalk(i, nose).save(f"{PNG}/Talk{i}_{nose}.png", optimize=True)
