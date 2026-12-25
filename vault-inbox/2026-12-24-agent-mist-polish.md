# Mist polish (2026-12-24)
Place 118521070278340, saved **v145**, not published. Undo: v136. Sheet: `progress/villages/mist-polish-2026-12-24.jpg`. Ledger: `world-art/mist/ledger-2026-12-24.csv`.
Backup: `ServerStorage["KuraiMistReplaced_2026-12-23"].polish` (attributes `was`, `was_piv`; moved props carry `polish_old_pivot`).

- Smithy, market, stalls, baskets, crates, jetties: block and ball shapes replaced by Blender models. Forge has no bellows (no room).
- 5 fishing boats and 20 rowboats: deck boards no longer go through the hull.
- Laundry, 2 fish racks and 3 nets moved away from windows, a door and the tower balcony. Gorge seam closed, lantern on the ground.
- Checks: water, piers, bridges, stairs, interiors no faults. Floating 0 of 1,241. 5,399 parts, 125 lights. Triangles not counted.

## Texture packs (flat surfaces live)
Mist: 3,463 SurfaceAppearances in workspace and ReplicatedStorage, 69 map sets, **0 without a pack**; 12 MaterialVariants (KR_*, KM_*), 0 without. So Mist's saved place does not explain the failures. ServerStorage was not counted.
1. Count: `SerializationService:SerializeInstancesAsync({sa})`, find `TexturePackContent` in `buffer.tostring`, an `rbxassetid://<number>` must follow within 90 characters. `task.wait()` every 15; takes about 6.5 minutes.
2. Missing pack = the upload got a 429 and Studio does not try again. Wait until the time in the message, clone the SurfaceAppearance, destroy the old one, wait 1 s, parent the clone; the id came after about 5 s.
3. Clone that one to the other parts of the set (clones keep the id; `Color` may differ). About 8 s between sets, and not right after asset uploads.

## Check traps
- Floating check: lift a copy of a prop first; if the check misses it, the check is wrong (my first two were).
- `screen_capture` with a camera position far from the real camera shows false darkness and holes. Move the real camera and wait 4 s.