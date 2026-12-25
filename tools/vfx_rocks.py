"""Solid painted pieces (rocks) from the Blender lists (*.tri) -> Roblox meshes, plus the glow picture as white with cover.
    python tools/vfx_rocks.py <folder with .tri> <out folder> <picture prefix> Name Name ..."""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path.home() / ".codex/skills/niagara-to-roblox/scripts"))
import rbxmesh                                              # noqa: E402

src, out, pic, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4:]
out.mkdir(parents=True, exist_ok=True)
about = {}
for name in names:
    a = np.loadtxt(src / (name + ".tri")).reshape(-1, 8)
    pts = np.stack([a[:, 0], a[:, 2], -a[:, 1]], -1)        # Blender's z up -> Roblox's y up
    nor = np.stack([a[:, 3], a[:, 5], -a[:, 4]], -1)
    uv = np.stack([a[:, 6], 1 - a[:, 7]], -1)
    lo, hi = pts.min(0), pts.max(0)
    mid = (lo + hi) / 2
    key = np.round(np.concatenate([pts, nor, uv], 1), 4)
    _, first, face = np.unique(key, axis=0, return_index=True, return_inverse=True)
    rbxmesh.write(out / (name + ".mesh"), (pts - mid)[first], nor[first], uv[first], face.reshape(-1, 3))
    about[name] = {"mid": mid.round(4).tolist(), "size": (hi - lo).round(4).tolist(), "tris": len(a) // 3}
    print(name, about[name])
glow = cv2.imread(str(src / (pic + "_glow.png")))[..., 0]
cv2.imwrite(str(out / (pic + "_mask.png")), np.dstack([glow] * 3))    # Roblox reads the colours of a glow mask, not its cover
cv2.imwrite(str(out / (pic + "_paint.png")), cv2.imread(str(src / (pic + "_paint.png"))))
(out / "rocks.json").write_text(json.dumps(about, indent=1), encoding="utf-8")
