# Cloud Village, first version (2026-12-23)
Place 120341141106984, version 21 (undo: version 2). Not published, not playtested. Sheet `world-art/cloud/cloud-round1-2026-12-23.jpg`, ledger `world-art/cloud/ledger-2026-12-23.csv`.

- **In Studio:** `workspace.KuraiRegions.Cloud`, kit `ServerStorage.KuraiCloudKit` (modules Lib, Build, Place, Moves, Paint, Walk). Origin = world 11550,360,24000.
- **Measured:** 4,454 parts, about 1.62M triangles, 39 lights without shadows, 115 of 115 goals reached on foot, 0 stuck places, edge closed. Floating 0, measured before the last tower and pillar swap.
- **Moved:** 175 objects, old positions in `ServerStorage["KuraiCloudReplaced_2026-12-23"].OldPlaces`.
- **Rebuild:** after rebuilding trees, plants or props run `B.leaves`; if the terrain is rewritten, take the water out of 11060,280,23980 to 11136,352,24140 again, then run Paint.

## Open
- `ReplicatedStorage.KuraiSymbols` is missing here; the village marks carry the tag and a texture meanwhile.
- `PublicKitchens` ApartmentHandler puts the ClickDetector on the Model: by the code the kitchen does not react.
- Look of the shop plates comes from `EconomyManager.ShopTemplate.Head` and `MineHandler.ShopTemplate.Head`.
- Training starts have a 30 s limit, so they stand near the board.
- Scroll, supplies and letter missions still at old map positions; `KuraiTravelGates.LeafEastPass` and one `Shops.Cloud.Head` plate are leftovers.
- The tower's ground door is closed on purpose (way in over the bridges).

## Round 2 (v47, undo: v21 round 1, v39 before the last polish)
Sheet `progress/villages/cloud-round2-2026-12-23.jpg` (left round 1, right round 2). Not published, not playtested.
- **Done:** rocks, ledges, slopes, pass end, clouds, lanterns, lawns, six timber houses, hall roofs, training ground; details in the ledger.
- **Undo copies:** training ground terrain `ServerStorage["KuraiCloudReplaced_2026-12-23"].TrainGround_v42`; model files `world-art/cloud/chk/*_v39.*, *_v41.*, *_v46.*`.
- **Changed, not mine:** shop and craft plates and the sell table are plain wood; four seal plates moved to the rim of the leader's table; travel trigger moved to the pass gate.
- **Kit:** new module `Wisps` (mist emitters); run it after rebuilding Clouds, then switch their shadows off.
- **Check in play:** lamp light (does not show in this Edit view, even at brightness 30), travel at the pass gate, frame rate.
