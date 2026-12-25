# Game pictures of the realistic lightning (see bolt.py): python game.py bolts|ground|crown|sheet <tag>
# RGBA: colour divided by its own brightness, brightness in alpha, so it can be laid over daylight as well as added at night.
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
import bolt as B

OUT = os.path.join(B.HERE, "game")
os.makedirs(OUT, exist_ok=True)
SHAPES = {"A": 4, "B": 1}
THICK = 4.6


def save(rgb, name, edge=0):
    a = rgb.max(-1)
    if edge:  # nothing may be cut off at the side of the picture
        h, w = a.shape
        x = np.minimum(np.arange(w), np.arange(w)[::-1]) / edge
        a = a * np.clip(x, 0, 1)[None]
    a = np.clip((a - 0.012) / 0.988, 0, 1)
    c = np.clip(rgb / np.maximum(rgb.max(-1, keepdims=True), 1e-4), 0, 1)
    im = np.dstack([c, a])
    Image.fromarray((im * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name + ".png"))


def bolts():
    size = (512, 1024)
    for tag, seed in SHAPES.items():
        xy, parent = B.sky(seed)
        tip = int(np.argmax(xy[:, 1]))
        runs = B.chains(parent, tip)
        mx = xy[runs[0][0]][:, 0]
        scale = size[1] / xy[:, 1].max()
        # the foot of the bolt stands in the middle of the picture, so it always strikes the spot
        off = np.array([size[0] / 2 - xy[tip, 0] * scale, 0.0])
        flash = B.lines(runs, xy, size, scale, off, seed, main=1.5, branch=0.62, least=0.012, thick=THICK)
        core = B.lines(runs, xy, size, scale, off, seed, main=1.0, branch=0.10, least=0.10, thick=THICK * 0.62)
        save(B.develop(B.shine(flash, 1.25, 0.8), 1.15), f"flash{tag}", 120)
        save(B.develop(B.shine(core, 0.9, 0.5), 0.9), f"core{tag}", 40)
        # dying out: the channel cools in beads, brightest where it bends
        rng = np.random.default_rng(seed)
        bare = B.lines(runs[:1], xy, size, scale, off, seed, main=1.0, thick=THICK * 0.5)
        n = gaussian_filter(rng.normal(size=(1024, 1)), (9, 0))[:, 0]
        n = (n - n.min()) / np.ptp(n)
        bead = np.clip((n - 0.42) * 3.2, 0.03, 1)[:, None]
        save(B.develop(B.shine(bare * bead * 0.6, 0.8, 0.3), 0.8), f"ember{tag}", 40)


def ring(seed, R, eta, bias, up=False, roots=1):
    f = os.path.join(B.CACHE, f"ring{seed}_{R}_{eta}_{bias}_{up}.npz")
    if os.path.exists(f):
        d = np.load(f)
        return d["xy"], d["parent"]
    ok = (lambda q: q[1] <= 0) if up else None
    xy, parent = B.grow([(0, 0)], lambda q: np.hypot(*q) >= R, eta, seed, lambda c: bias * np.hypot(c[:, 0], c[:, 1]), most=5200, spread=ok)
    np.savez(f, xy=xy, parent=parent)
    return xy, parent


def arm(seed, R=70, eta=3.0):
    """One discharge that runs away from a point, turned so that it runs to the right, 1 long."""
    xy, parent = ring(seed, R, eta, 0.012)
    tip = xy[int(np.argmax(np.hypot(*xy.T)))]
    a = -np.arctan2(tip[1], tip[0])
    m = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return (xy @ m.T) / np.hypot(*tip), parent


def arms(list_, cell, foot, cut=1.0, thick=2.4, power=1.0, keep=0.004, squash=1.0):
    """list_: (seed, angle, length in pixels, strength)"""
    total = np.zeros((cell, cell), np.float32)
    for seed, ang, long, strong in list_:
        xy, parent = arm(seed)
        n = np.array([[np.cos(ang), np.sin(ang)], [-np.sin(ang), np.cos(ang)]])
        far = np.hypot(*xy.T)
        k = far <= cut
        k[0] = True
        # a node stays only if all before it stay
        for i in range(1, len(k)):
            k[i] = k[i] and k[parent[i]]
        new = np.cumsum(k) - 1
        p, par = xy[k] @ n, np.where(parent[k] >= 0, new[parent[k]], -1)
        if len(p) < 6:
            continue
        runs = B.chains(par, int(np.argmax(np.hypot(*p.T))))
        q = p * [long, long * squash]
        a = B.lines(runs, q, (cell, cell), 1.0, np.array(foot, float), seed, main=power * strong, branch=power * strong * 0.5, least=keep, reach=9e9, thick=thick, taper=True)
        total = np.maximum(total, a)
    return total


def ground():
    # four moments of one discharge that creeps over the ground, as seen from straight above
    cell = 512
    sheet = np.zeros((1024, 1024, 3))
    rng = np.random.default_rng(5)
    n = 9
    many = [(100 + k, 2 * np.pi * (k + rng.uniform(-.28, .28)) / n, cell * 0.46 * rng.uniform(0.66, 1.0), rng.uniform(0.6, 1.0)) for k in range(n)]
    yy, xx = np.mgrid[:cell, :cell] - cell / 2 + 0.5
    r = np.hypot(xx, yy) / (cell / 2)
    for k, (cut, power, near, wide) in enumerate([(0.38, 1.5, 1.2, 1.3), (0.72, 1.3, 1.1, 1.1), (1.0, 1.1, 1.0, 0.8), (1.0, 0.4, 0.6, 0.25)]):
        a = arms(many, cell, (cell / 2, cell / 2), cut, 2.7, power)
        a = a + (0.9, 0.55, 0.25, 0.0)[k] * np.exp(-(r / 0.07) ** 2)  # where the bolt stands
        c = B.develop(B.shine(a, near, wide), 1.1) * np.clip((1 - r) / 0.08, 0, 1)[..., None]
        sheet[(k // 2) * cell:(k // 2 + 1) * cell, (k % 2) * cell:(k % 2 + 1) * cell] = c
    save(sheet, "ground")


def crown():
    # sixteen different knots of arcs that leap up and out from the foot
    cell = 256
    sheet = np.zeros((1024, 1024, 3))
    yy, xx = np.mgrid[:cell, :cell]
    side = np.clip(np.minimum(np.minimum(xx, cell - 1 - xx), np.minimum(yy, cell - 1 - yy)) / 12, 0, 1)
    rng = np.random.default_rng(11)
    for k in range(16):
        many = []
        for m in range(int(rng.integers(3, 6))):
            up = rng.uniform(-1, 1)
            ang = -np.pi / 2 + np.sign(up) * abs(up) ** 0.7 * np.radians(82)
            many.append((200 + (k * 5 + m) % 24, ang, cell * rng.uniform(0.24, 0.5) * (1 if abs(up) > .5 else 0.85), rng.uniform(0.7, 1.0)))
        a = arms(many, cell, (cell / 2, cell * 0.80), 1.0, 1.3, 0.95, 0.05)
        c = B.develop(B.shine(a, 0.55, 0.12), 1.0) * side[..., None]
        sheet[(k // 4) * cell:(k // 4 + 1) * cell, (k % 4) * cell:(k % 4 + 1) * cell] = c
    save(sheet, "crown")

def sheet():
    names = ["flashA", "coreA", "emberA", "flashB", "coreB", "emberB", "ground", "crown"]
    out = Image.new("RGB", (1760, 1000), (0, 0, 0))
    for row, bg in enumerate([(128, 168, 214), (16, 20, 34)]):
        x = 0
        for n in names:
            im = Image.open(os.path.join(OUT, n + ".png"))
            w = 180 if im.width == 512 else 340
            h = 360 if im.width == 512 else 340
            im = im.resize((w, h), 3)
            b = Image.new("RGB", (w, 500), bg)
            b.paste(im, (0, 70), im)
            out.paste(b, (x, row * 500))
            x += w
    out.save(os.path.join(B.HERE, "game.jpg"), quality=92)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        globals()[a]()
        print(a, "done", flush=True)
