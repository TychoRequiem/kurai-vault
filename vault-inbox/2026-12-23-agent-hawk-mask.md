---
tags: [clothing, mask, agent]
---
# Hawk mask remade (main, 2026-12-23)
![[hawk-mask-2026-12-23.jpg]]

- **What:** no loose feathers any more. The bird is the hooked beak, the brow line and two rows of feathers painted in low relief on the sides. 1.34 wide (was 1.94), 1,852 triangles (was 2,466; the other masks 1,664 to 2,336). Same base, glaze and stroke tint as the others.
- **Where:** `ServerStorage.KuraiClothing.Masks.MaskHawk` and `ReplicatedStorage.KuraiWardrobeNet.Kit.MaskHawk`. Same names, attributes and tags; only the value of `Offset`, `HatAttachment` and `Symbol_Mask` moved with the new shape.
- **Not in a package:** neither folder has a PackageLink (`ServerStorage.KuraiWardrobe` is something else and did not change). Leaf, Sand and Mist need these two copied by hand (part 3 of [[2026-12-23-publish-list]]).
- **Ids (group):** mesh 122484022800954 (model 111361795907144), colour 118485671677356, normal 80968657614542, rough 140548825743188. Unused tries: 129808368645913, 86036770456101, 88841573122966, 128917910162521, 134873139305481, 75370024859685.
- **Undo:** `ServerStorage.KuraiCombatOld.MaskHawk_hawk_2026-12-23` (Masks) and `KitMaskHawk_hawk_2026-12-23` (Kit; put the tag `KuraiCloth` back on it).
- **Source:** `world-art\clothing\src\masks.py` (`python masks.py export hawk`, through `tools\heavy.ps1`); old script `src\v1\masks_2026-12-22.py`, old files `models\hawk_v1\`. Upload: `open_cloud_invoke`, glb as Model, png as Image, group 10611047.
- **Checked in Edit:** long loose, long fringe, two braids, locs, curls and undercut, from the front, both sides and behind: nothing through the hair, no gap, eyes free. Next to Fox and Cat. Wardrobe picture made with the real `Dress.Picture`: shows the new mask.
- **Not proven:** worn by a real player (no playtest), the other 14 hairstyles, a village symbol on the forehead (all empty today).