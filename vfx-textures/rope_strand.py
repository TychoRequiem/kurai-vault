# Twisted rope for a Beam, greyscale with alpha, tiles along its height. Asset 128293991801542. blender.exe -b --python rope_strand.py
import bpy, numpy as np, os
W, H, N, TURNS = 512, 256, 3, 2  # along, across, strands around, strands per tile
u, v = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H * 2 - 1)
def bulge(p):
    s = p - np.floor(p)
    return np.sqrt(np.clip(1 - (2 * s - 1) ** 2, 0, 1)), s
edge, _ = bulge(TURNS * u + np.sign(v) * N / 4)
radius = .80 + .17 * edge
x = v / radius
theta = np.arcsin(np.clip(x, -1, 1))
h, s = bulge(TURNS * u + N * theta / (2 * np.pi))
rng = np.random.default_rng(4)
fibre = np.interp(s * 40, np.arange(41), rng.uniform(-1, 1, 41))            # threads that run with the strand
light = .30 + .62 * h ** .8                                                    # dark groove between strands
light *= .42 + .58 * np.sqrt(np.clip(1 - x ** 2, 0, 1))                        # round
light *= 1 + .10 * fibre
alpha = np.clip((1 - np.abs(x)) * H / 6, 0, 1)
g = np.clip(light, 0, 1)
px = np.dstack([g, g, g, alpha]).astype(np.float32)
for name, a in (("rope_strand", np.transpose(px, (1, 0, 2))),):  # a Beam runs the height of the picture along its length
    img = bpy.data.images.new(name, a.shape[1], a.shape[0], alpha=True)
    img.colorspace_settings.name = "sRGB"
    img.pixels.foreach_set(a.ravel())
    img.filepath_raw = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + ".png")
    img.file_format = "PNG"
    img.save()
