---
tags: [map]
date: 2026-12-20
---
# Map fixes, 2026-12-20

Source: `archive/reviews/map-inspection.md`. All work in Edit mode (no playtest, Lighting untouched, no scripts edited, nothing published). Every new object carries the attribute `KuraiMapFix = "2026-12-20"`.

## 1. Stairways: no change needed
Re-checked all four with CFrame end points and downward raycasts. They are already connected, so the review's "unconnected" finding no longer holds (the `BaseApproach` model under North's PassTrail was probably added since).

| Stairway | Bottom end vs ground | Top end vs ground | Leg/landing joins |
|---|---|---|---|
| North (9906,765,7005) | leg end y221.0, ground y221.4 | landing top y763.1, `Ground.PassCaps` y763.3 starts at z7039 | all within 0.8 |
| South A (12207,530,-5517) | leg end y181.2, ground at the same height | landing8 top y528, ground +1 starts z-5540 | within 0.3 |
| South B (10981,527,-5425) | leg end y197.6, ground at the same height | `LandingTop` y528 meets ground (within 0.5) | within 0.2 |
| PassTrail (14218,450,-205) | leg end y1.4, ground at the same height | landing6 top y447.9, `Workspace.Map.Part` top y447.9 starts at x14250, exactly at the landing edge | within 0.3 |

Horizontal box casts (2x4x2) from the ground onto each top landing and onto South's two bottoms are clear. For North and PassTrail the bottom cast only touches the leg's own slope, which is a ramp and fine. Walk-test later.

## 2. Water
- **Beds:** every `MapExpansion` water part of 400+ studs² (377, excluding the ShaleQuarry falls and the `ShaleQuarry` glass strips) has a collidable bed within 60 studs. That includes the lake (15950,-655), East's sea, and South's 11 rivers. The original review was wrong or stale. No bed was added.
- **Real problem found:** several water bodies end in a void on a side (nothing below, no wall). Water parts are `CanCollide=true`, so a player can walk off the water edge into the void. Added bank walls only where a box cast and a ground ray showed an open edge and no neighbouring water.
- **Added:** `Workspace.MapExpansion.KuraiMapFix_WaterBanks`, 21 Parts, 8 studs thick, 50 tall (water top −40 to +10), Anchored, CanCollide, using the material and colour of the bed under each body (Grass for the lakes, Sand for the sea).

| Body | Side | Wall(s) |
|---|---|---|
| Original lake (15950,376,-655) | east, x16204 | 1 x 883 long |
| East pond (16550,292,-750) | west, x16496 | 1 x 106 |
| East sea (18750,160,-375) | east x19014 | 1 x 1776 |
| East sea | west x18486 | 12 segments, gaps left where rivers flow in or ground exists |
| East sea | north z-1259, south z509 | 1 x 519 and 3 segments |
| North lake (8925,713,7900) | west, x8696 | 1 x 516 |
| South river (11967,398,-7596) | north end, z-7408 | 1 x 34 |

- Re-ran the open-edge test after building: 0 open void edges on the 33 bodies checked.
- **Not changed:** river-to-river and river-to-falls drops (water steps down, not a void). BambooHollow and Steamvale onsen strips (1 stud thick, on ground). ShaleQuarry glass strips at y-215 (see "Left").

## 3. Area zones
How it works: `StarterGui.AreaGui.LocationMain` casts a ray **up** from the player (10000 studs, whitelist `workspace.Areas`). The first zone Part hit gives `Loc.Name`, looked up in `ReplicatedStorage.Location` (a ModuleScript). The lowest zone above the player wins. Existing zones are invisible 2048x1x2048 Parts in `Areas > Model`.

- **Added:** `Workspace.Areas.KuraiMapFix_Zones` (a Model, 25 Parts). Each Part is a clone of the existing `Mist` zone (Transparency 1, CanCollide true) with `Anchored = true` (see "Left"), size and position set to the sub-area box.
- Sub-areas sit at y1400 to 2200 (smaller box = lower = wins). Region catch-alls sit at y2900 to 2960 so sub-areas take priority.
- Sub-area names (x/z box): Camp, Shrine, Outpost (South); TemplePlaza, LakeCrossing (North); TerraceHamlet, RiceFields, Harbor, StonepineQuarry (East); HillTier1, HillTier2, NorthShelf, SouthShore, LakeBed, PassMeadow, OutpostBasin, ShrineHeights (original ground); SteamvaleOnsen, Mistwatch, BambooHollow, ShaleQuarry (Northeast). Catch-alls: RegionNorth, RegionEast, RegionSouth, RegionNortheast.
- Checked with the same legacy ray at 12 points: each returned the expected zone name (e.g. (12800,460,-6950) gives Camp, (14700,200,0) gives PassMeadow).
- **Names do not show yet:** `ReplicatedStorage.Location` has only Wilderness, Purgatory, Konohagakure, Kirigakure, Kumogakure, Iwagakure and Sunagakure. A name missing from it is ignored (the on-screen label stays as it was), as with the existing `Mist` zone. A script agent must add an entry per zone name above (`["Name"] = {"- tagline -"}`), plus music in `LocationMain.Areas.SoundGroup` if wanted.

## How to find or undo
- Water walls: delete the folder `Workspace.MapExpansion.KuraiMapFix_WaterBanks`.
- Zones: delete `Workspace.Areas.KuraiMapFix_Zones`.
- Search for any other leftover: all new instances have attribute `KuraiMapFix`.
- Nothing existing was modified.

## Left
- **Location module entries** (scripts agent): 25 zone names above.
- Existing zones: the `Mist` Parts in `Workspace.Areas.Model` are **Anchored = false** (at runtime they may fall). Not touched. The `Mist` name is also not in `Location`.
- `Outpost` zone box is huge (x10492 to 13110, z-8200 to -5635) because the South Outpost props are spread across the region. Tighten it, or rename, if the label is wrong.
- ShaleQuarry glass strips at y-215 (about 80 parts, e.g. (16090,-215,3610)): several have nothing below them. They sit deep under the quarry floor, probably unreachable. Check by walk-test.
- Not done (outside this task): clip/dup/float cleanup, Northeast connectivity pockets, `Boundary` wall height, sparse valleys.

## Playtest (later)
- [ ] North cliff stairway: walk from the bottom (10112,223,7005) to the top (9906,765,7030) without jumping; step off onto PassCaps.
- [ ] South stairway A (12207,530,-5517) bottom to top, then into the pass.
- [ ] South stairway B (10981,527,-5425) bottom to top. Check South is reachable from the pass area both ways.
- [ ] PassTrail (14218,450,-205) bottom to top, then east onto the ground.
- [ ] Lake (15950,-655): walk and swim to the east edge, no fall into the void. Check the wall colour looks natural.
- [ ] East sea (18750,-375): walk to all four edges and the pond (16550,-750) west end; river inlets on the sea's west side stay passable.
- [ ] North lake west edge (8700,7900) and South river (11967,-7408).
- [ ] Zone names: after Location is updated, walk through each of the 25 names and check the banner and music.
- [ ] Verify the Mist zones do not fall at runtime.
