"""Unreal recording (niagara-to-roblox `bake`) -> light Roblox parts: per layer ONE mesh and ONE 4x4 animated picture.

    python tools/vfx_parts.py <work name> <out folder> [--scale 1.0] [--glow Crown,Sweep,...]

The converter's own kit stores a mesh for every frame. Our parts keep their shape and only their paint moves, so one mesh is enough and a
Decal slides over a 4x4 sheet (Decal.UVOffset / UVScale). Writes <layer>.mesh, <layer>.png (paint with cover), <layer>_glow.png (how much
it shines) and parts.json, and a contact sheet to look at first.
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

SKILL = Path.home() / ".codex/skills/niagara-to-roblox/scripts"
sys.path.insert(0, str(SKILL))
import rbxmesh                                              # noqa: E402
from take import Take                                       # noqa: E402

SHEET, SIDE = 1024, 4
CELL, GUT = SHEET // SIDE, 3


def srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-9), 1 / 2.4) - 0.055)


def inside(flat, w, h):
    m = np.zeros((h, w), np.uint8)
    for t in flat:
        cv2.fillConvexPoly(m, np.round(t).astype(np.int32), 1)
    return m > 0


def main():
    a = argparse.ArgumentParser()
    a.add_argument("name")
    a.add_argument("out")
    a.add_argument("--scale", type=float, default=1.0, help="studs for one metre of Unreal")
    a.add_argument("--glow", default="")
    a = a.parse_args()
    work, out = Path.home() / ".n2r/work" / a.name, Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    take, about, glow, contact = Take(work / "bake"), {}, set(filter(None, a.glow.split(","))), []
    for L in take.layers:
        w, h = L.tile
        flat = L.flat * [w, h]
        alive = [f for f in range(take.frames) if L.alive(f)]
        pick = [alive[min(len(alive) - 1, round((k + 0.5) / 16 * len(alive)))] for k in range(16)]
        here = inside(flat, w, h)
        far, near = ndimage.distance_transform_edt(~here, return_indices=True)
        near, rim = tuple(near), (far <= 6)[..., None]
        sheet, shine = np.zeros((SHEET, SHEET, 4), np.float32), np.zeros((SHEET, SHEET), np.float32)
        room = CELL - 2 * GUT
        # the shape itself, from the last moment (the paint may hide it, the points are always there)
        place = L.places(pick[8])[0]
        shows = np.zeros(len(L.index), bool)
        for k, f in enumerate(pick):
            p = np.where(rim, np.nan_to_num(L.paint(f)[0])[near], 0)
            light, cover = p[..., :3], np.clip(p[..., 3:], 0, 1)
            light = np.where(cover > 1e-3, light / np.maximum(cover, 1e-3), 0)
            big = cv2.resize(np.concatenate([light * cover, cover], -1), (room, room), interpolation=cv2.INTER_AREA)
            c = big[..., 3:]
            col = np.where(c > 1e-3, big[..., :3] / np.maximum(c, 1e-3), 0)
            # colour runs on under the clear parts, or edges get a dark hem
            full = c[..., 0] > 0.02
            if full.any():
                idx = ndimage.distance_transform_edt(~full, return_distances=False, return_indices=True)
                col = col[tuple(idx)]
            y, x = divmod(k, SIDE)
            y, x = y * CELL + GUT, x * CELL + GUT
            peak = col.max(-1)
            sheet[y:y + room, x:x + room, :3] = srgb(col / np.maximum(peak, 1)[..., None])
            sheet[y:y + room, x:x + room, 3] = c[..., 0]
            shine[y:y + room, x:x + room] = np.clip(peak / 2.5, 0, 1) * c[..., 0]
            S = cv2.integral((cover[..., 0] > 0.02).astype(np.uint8))
            lo = np.clip(np.floor(flat.min(1)).astype(int) - 1, 0, [w, h])
            hi = np.clip(np.ceil(flat.max(1)).astype(int) + 1, 0, [w, h])
            shows |= (S[hi[:, 1], hi[:, 0]] - S[lo[:, 1], hi[:, 0]] - S[hi[:, 1], lo[:, 0]] + S[lo[:, 1], lo[:, 0]]) > 0
        key = np.concatenate([L.index.reshape(-1, 1), np.round(flat.reshape(-1, 2) * 256).astype(np.int64)], 1)
        _, first, faces = np.unique(key, axis=0, return_index=True, return_inverse=True)
        faces = faces.reshape(-1, 3)
        point, uv = L.index.reshape(-1)[first], L.flat.reshape(-1, 2)[first]
        e0, e1, e2 = (L.rest[L.index[:, k]] for k in range(3))
        way = np.einsum("ij,ij->i", np.cross(e1 - e0, e2 - e0), L.rest_normal[L.index].sum(1))
        if np.median(np.sign(way[way != 0])) > 0:
            faces = faces[:, [0, 2, 1]]
        pts = place[point].astype(np.float64)
        pts -= [0, np.round(np.nanmean(pts[:, 1]) / 500) * 500, 0]     # (the layers stand five metres apart in the recording)
        pts = np.stack([pts[:, 1], pts[:, 2], -pts[:, 0]], -1) * a.scale / 100
        faces = faces[shows]
        ids, faces = np.unique(faces, return_inverse=True)
        faces, pts, uv = faces.reshape(-1, 3), pts[ids], uv[ids]
        lo, hi = pts.min(0), pts.max(0)
        mid, size = (lo + hi) / 2, np.maximum(hi - lo, 0.02)
        n = np.zeros_like(pts)
        fn = np.cross(pts[faces[:, 1]] - pts[faces[:, 0]], pts[faces[:, 2]] - pts[faces[:, 0]])
        for k in range(3):
            np.add.at(n, faces[:, k], fn)
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        # seen from both sides: the back is a second set of triangles
        both, bn, buv = np.concatenate([pts - mid] * 2), np.concatenate([n, -n]), np.concatenate([uv, uv])
        bf = np.concatenate([faces, faces[:, ::-1] + len(pts)])
        uv_cell = (buv * room + GUT) / CELL                             # a whole cell is 0..1; the sheet is reached with UVScale 4
        rbxmesh.write(out / (L.name + ".mesh"), both, bn, uv_cell, bf)
        rgba = np.round(sheet * 255).astype(np.uint8)
        cv2.imwrite(str(out / (L.name + ".png")), rgba[..., [2, 1, 0, 3]])
        if L.name in glow:
            cv2.imwrite(str(out / (L.name + "_glow.png")), np.round(shine * 255).astype(np.uint8))
        about[L.name] = {"mid": mid.round(4).tolist(), "size": size.round(4).tolist(), "tris": int(len(bf)), "glow": L.name in glow}
        show = (sheet[..., :3] * sheet[..., 3:] + (1 - sheet[..., 3:]) * 0.32)
        contact.append(cv2.resize(np.round(show * 255).astype(np.uint8)[..., ::-1], (512, 512), interpolation=cv2.INTER_AREA))
        print("%-8s tile %dx%d frames %d, %d triangles, size %s" % (L.name, w, h, len(alive), len(bf), size.round(2)))
    while len(contact) % 4:
        contact.append(np.zeros((512, 512, 3), np.uint8))
    cv2.imwrite(str(out / "contact.jpg"), np.vstack([np.hstack(contact[i:i + 4]) for i in range(0, len(contact), 4)]))
    (out / "parts.json").write_text(json.dumps(about, indent=1), encoding="utf-8")


main()
