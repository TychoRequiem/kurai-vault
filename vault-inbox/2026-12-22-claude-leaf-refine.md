# Leaf refine, 2026-12-22

Picture: `world-art/leaf/leaf-refine-2026-12-22.jpg`. Only `Workspace.KuraiRegions.Leaf` changed; no game scripts, no Lighting.
**Not play-tested** (owner asked to stop playtests). Checked in Edit by looking, and with ray checks at character size.

## Changed
- **Leaves:** 826 tree crowns and bushes now use `ServerStorage.KuraiLeafKit.KuraiCrowns4`; 235 ferns, logs, ivy, window boxes and pots use `KuraiGreens5`.
- **Trees:** 69 fewer (crowns in each other, roofs or shops). 14 of the first 83 went back to keep tree-jump routes.
- **Office:** `Landmarks.tower.grand*`, `Landmarks.terrace`, `LeafCrest`, colliders in `Collision.Office`, paving `Ground.AvenueCourt` and `AcademyPath`; invisible lip closes a 0.6-stud slit at the top of the inner stairs.
- **Shops:** `shop3` + `shop3in` with `goods_a` fruit, `goods_b` pottery, `goods_c` tools, `goods_d` cloth. New marks: `world-art/leaf/marks/` blade 129172149558340, fruit 89752514253462, jar 73534736397195, cloth 77341806395628.
- **Street:** crates moved into the alleys, leftover trunk collider removed, blue-looking metal boxes and pipes on houses recoloured, 28 lamps dimmed.

## Checked in Edit
- Walkable: main street, avenue to office hall, inner stairs, upstairs, academy path and ground floor, all four shops.
- Scene cost, before all this -> now: street 1,621k tris / 867 draws -> 1,635k / 855; air 2,395k / 814 -> 2,442k / 834. Frame rate in play not measured.

## Not play-tested
Tree jumping after the thinning, respawn after death, lamp brightness, frame rate, real walking on stairs.

## Open
- Office balcony has no door: only reachable by jumping or climbing.
- Triangle count from the air is about 2% above the start.

## Undo (`ServerStorage["KuraiLeafReplaced_2026-12-22_owner"]`)
- Leaves: `require(KuraiLeafKit.CrownSwap4:Clone()).restore(model)` gives the faceted leaves, then `CrownSwap` the same way gives the first cards.
- Small plants: `require(KuraiLeafKit.GreenSwap5:Clone()).restore(model)`.
- Trees `thinned`, office `office` (`WasIn`), academy `academy_site`, shops `shops` (`WasIn`), signs `signs`.
- Moved or recoloured parts carry `WasPivot`, `WasScale`, `WasCF`, `WasTexture`, `WasColor`, `WasMaterial` or `WasBrightness`.