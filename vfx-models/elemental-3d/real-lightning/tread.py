# Thunder Tread (SmexyWaffles, 26 December 2026): the fern that a strike leaves in the ground, seen from above, the foot in the middle. Needs only numpy:
#   "C:/Program Files/Blender Foundation/Blender 4.4/4.4/python/bin/python.exe" tread.py
# fern/tread-hot.png and tread-ember.png, 1024 x 1024, the same paths: while it strikes, and while it cools down in beads. The arms end on the rim of the picture = as far as the jutsu hits
import numpy as np
import fern as F

W, S = 512, 2


def beads(seed):
    n = np.random.default_rng(seed).normal(size=(W * S, W * S))
    n = F.blur(n, 7.0)
    return n.argsort(axis=None).argsort().reshape(n.shape) / n.size


if __name__ == "__main__":
    ways = np.radians([4, 47, 95, 131, 178, 226, 268, 317])
    roots = [(W / 2 + 6 * np.cos(a), W / 2 + 6 * np.sin(a), a) for a in ways]
    tries = [F.grow(seed, W, W, roots, step=11.0, fork=(0.5, 0.2), rim=W / 2 - 14) for seed in range(12)]
    # the one that reaches the rim on most sides, and then the fullest
    far = lambda g: len({int(np.degrees(np.arctan2(y - W / 2, x - W / 2)) // 20) for x, y in g[0] if np.hypot(x - W / 2, y - W / 2) > W / 2 - 40})
    P, par, dist, order = max(tries, key=lambda g: (far(g), len(g[0])))
    near, along = F.paint(P, par, dist, W, W, 7.5)
    y, x = np.mgrid[0:W * S, 0:W * S] / (W * S) - 0.5
    out = np.hypot(x, y) * 2  # 0 under the foot, 1 at the rim
    fat = 1.15 - 0.45 * out
    d = near / fat
    al = np.clip((1.06 - d) / 0.12, 0, 1)
    rgb = np.broadcast_to(F.RIM, d.shape + (3,)).copy()
    for tone, edge in ((F.BODY, 0.82), (F.LIGHT, 0.6), (F.CORE, 0.42)):
        rgb[d < edge] = tone
    halo = np.clip(F.blur(al, 9.0) * 1.1, 0, 0.55)
    a = al + halo * (1 - al)
    hot = np.dstack([(rgb * al[..., None] + F.RIM * (halo * (1 - al))[..., None]) / np.maximum(a, 1e-4)[..., None], a])
    d = near / (fat * 0.62)
    al = np.clip((1.06 - d) / 0.16, 0, 1) * np.clip((beads(5) - 0.42) * 14, 0, 1)
    rgb = np.where((d < 0.5)[..., None], F.LIGHT, F.BODY)
    halo = np.clip(F.blur(al, 6.0) * 1.1, 0, 0.4)
    a = al + halo * (1 - al)
    cold = np.dstack([(rgb * al[..., None] + F.RIM * (halo * (1 - al))[..., None]) / np.maximum(a, 1e-4)[..., None], a])
    for img, name in ((hot, "tread-hot"), (cold, "tread-ember")):
        assert max(img[:3, :, 3].max(), img[-3:, :, 3].max(), img[:, :3, 3].max(), img[:, -3:, 3].max()) < 0.12, name + " runs out of its picture"
        F.store(np.where((img[..., 3:] > 1e-3), img, np.append(F.RIM, 0)), name)
    small = lambda i: (i[..., :3] * i[..., 3:] + np.array([0.24, 0.17, 0.13]) * (1 - i[..., 3:])).reshape(512, 2, 512, 2, 3).mean((1, 3))
    both = np.hstack([small(hot), small(cold)])
    F.store(np.dstack([both, np.ones(both.shape[:2])]), "tread-preview")
    print("pieces", len(P), "sides that reach the rim", far((P,)), "of 18")
