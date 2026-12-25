# Paint filter + export. python sky_finish.py <dir with .npy> [radius]
# Reads the padded faces, smooths them into brush patches (Kuwahara), cuts the padding, measures the seams.
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter
D = sys.argv[1]; RAD = int(sys.argv[2]) if len(sys.argv) > 2 else 3

def kuwahara(im, r):
    s = r + 1; lum = im @ np.array([.3, .59, .11], np.float32)
    num = np.zeros_like(im); den = np.zeros(im.shape[:2] + (1,), np.float32)
    m = np.stack([uniform_filter(im[..., c], s) for c in range(3)], -1)
    v = np.maximum(uniform_filter(lum * lum, s) - uniform_filter(lum, s) ** 2, 0)
    o = (r + 1) // 2
    for dy, dx in ((-o, -o), (-o, o), (o, -o), (o, o), (0, -o), (0, o), (-o, 0), (o, 0)):
        w = (1 / (1e-5 + np.roll(v, (dy, dx), (0, 1))) ** 2)[..., None]
        num += w * np.roll(m, (dy, dx), (0, 1)); den += w
    return num / den

def save(im, name):
    rng = np.random.default_rng(1)
    im = np.clip(im, 0, 1) * 255 + rng.uniform(-.5, .5, im.shape)   # dither: no bands in the blue
    Image.fromarray(np.clip(np.round(im), 0, 255).astype(np.uint8)).save(os.path.join(D, name))

if os.path.exists(os.path.join(D, "view.npy")):
    v = np.load(os.path.join(D, "view.npy")); save(kuwahara(v, RAD), "view.png"); os.remove(os.path.join(D, "view.npy"))
F = {}
for k in ("nz", "pz", "px", "nx", "py", "ny"):
    p = os.path.join(D, k + ".npy")
    if os.path.exists(p):
        im = kuwahara(np.load(p), RAD); w = im.shape[0]; pad = round(w / 18)
        F[k] = im[pad:-pad, pad:-pad]; save(F[k], k + ".png")
if len(F) == 6:
    # Roblox (measured in Studio 2026-12-24): Ft -Z, Bk +Z, Lf +X, Rt -X, Up: top = +X, right = -Z
    for r, k in {"Ft": "nz", "Bk": "pz", "Lf": "px", "Rt": "nx", "Dn": "ny"}.items(): save(F[k], "Sky%s.png" % r)
    save(np.rot90(F["py"], 1), "SkyUp.png")
    n = F["nz"].shape[0]
    ring = ["nz", "px", "pz", "nx"]
    for i, k in enumerate(ring):
        b = F[ring[(i + 1) % 4]]; e = np.abs(F[k][:, -1] - b[:, 0]).mean(); inn = np.abs(F[k][:, -1] - F[k][:, -2]).mean()
        print("seam %s-%s %.4f inside %.4f" % (k, ring[(i + 1) % 4], e, inn))
    e = np.abs(F["py"][-1] - F["nz"][0]).mean(); e2 = np.abs(F["py"][0] - F["nz"][0]).mean()
    print("seam up-nz bottom %.4f top %.4f" % (e, e2))
    x = np.zeros((3 * n, 4 * n, 3), np.float32)
    for i, k in enumerate(ring): x[n:2 * n, i * n:(i + 1) * n] = F[k]
    x[:n, :n] = F["py"]; x[2 * n:, :n] = F["ny"]
    save(x[::4, ::4], "cross.png")
