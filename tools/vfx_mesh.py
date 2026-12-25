"""Corner lists (*.tri, Blender z up) -> Roblox meshes. python tools/vfx_mesh.py <folder> <out folder>   writes <name>.mesh and about.json (middle, size, triangles)"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path.home() / ".codex/skills/niagara-to-roblox/scripts"))
import rbxmesh
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); about = {}
for f in sorted(src.glob("*.tri")):
    a = np.fromstring(f.read_text(), sep=" ").reshape(-1, 8)
    pts = np.stack([a[:, 0], a[:, 2], -a[:, 1]], -1); nor = np.stack([a[:, 3], a[:, 5], -a[:, 4]], -1); uv = np.stack([a[:, 6], 1 - a[:, 7]], -1)
    if f.stem.startswith('shell_'):      # one Decal covers a whole ring only if every face counts as the same side; seen from both sides; a hair inside its row
        nor = np.tile([0., 1., 0.], (len(pts), 1)); uv[:, 1] = .025 + .95 * uv[:, 1]; k = np.arange(len(pts)).reshape(-1, 3)[:, ::-1].ravel()
        pts, nor, uv = np.concatenate([pts, pts[k]]), np.concatenate([nor, nor]), np.concatenate([uv, uv[k]])
    lo, hi = pts.min(0), pts.max(0); mid = (lo + hi) / 2
    _, first, face = np.unique(np.round(np.concatenate([pts, nor, uv], 1), 4), axis=0, return_index=True, return_inverse=True)
    rbxmesh.write(out / (f.stem + ".mesh"), (pts - mid)[first], nor[first], uv[first], face.reshape(-1, 3))
    about[f.stem] = {"mid": mid.round(4).tolist(), "size": (hi - lo).round(4).tolist(), "tris": len(a) // 3}
(out / "about.json").write_text(json.dumps(about), encoding="utf-8")
print(len(about), "meshes,", sum(v["tris"] for v in about.values()), "triangles")
