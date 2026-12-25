# Clothing redesign, helper B (2026-12-24)
**State: STOPPED by the owner ("no further steps continue until i approve for this task"). Only reading was done. Go on only after the owner's yes.**

## Done
- Read: the clothing notes, the disk copies of `Catalog`, `Wardrobe`, `Citizens`, `Wear`, `KuraiClothFar`, the start of `hq6.py`, `leaf.py`, `women.py`, and `sheet-leaf.png` (looked at drawings 1 to 6).
- Main: nothing read or changed in the place itself, only the list of open Studios. Lock taken for a moment and removed. No backups needed.
- **Not made:** `REDESIGN-MAP.md`, any model, render, upload, picture or Studio folder. No triangle count for a new outfit.

## How it works (from the disk copies)
- A piece = one `add{}` line in `Catalog`: Id, Slot (top, legs, over, feet, belt, arms, band, mask), Village, Need (rank), Kit (names of parts), Colours. Saved per player as slot -> { id, colour id }, so ids AND colour ids must stay valid.
- A part = Accessory in `ReplicatedStorage.KuraiWardrobeNet.Kit`, attributes Limb, Offset, Part, Slot; `Wear.Dress` scales it to the limb. Colour = SurfaceAppearance.Color. `Catalog.Hides` = which part hides which.
- Under it lies a drawn Shirt/Pants template. Townspeople: `Citizens` puts Kit parts together by sex and age.
- Far version: `KuraiClothFar` hides by the attribute `Part` (70 and 200 studs). A new Part name must be added to its SMALL or LARGE list, else it is always drawn.

## Pitfalls found
- **The disk copies are older than main.** The accessories note (2026-12-23) says Catalog, Wear, Wardrobe, Kit and a new `Fit` were changed in main for women/men per village; the disk Catalog has no such pieces. Take the current sources from main first, do not install the disk ones. `install.luau` and `_install_full.luau` are out of date: do not run.
- **Kit parts are shared** by villages, townspeople and medics (Sleeve, Trouser, Boots, Belt, ArmWrap). Replacing a shared part for Leaf changes everyone: give new parts new names and point only the Leaf ids to them.
- Old textures: 2048 sheets sometimes stayed flat, 1024 loaded; TexturePack uploads are rate limited (429).

## Next step, after the owner's yes
1. Take the lock, read the present sources, Kit names and triangles from main, release the lock.
2. Write `world-art/clothing/REDESIGN-MAP.md`.
3. Model Leaf 1 (zip jacket, mesh sleeves, split wrap skirt over shorts, shin wraps, navy open-toe sandals, headband).
Last order before the stop: Leaf 1, 2 and 3, each start to finish, Leaf 1 first. Ask whether that still holds.
