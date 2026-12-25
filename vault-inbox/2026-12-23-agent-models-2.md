# Models 2: ore rocks, signal masts, shop goods (2026-12-23)
Sheet: `world-art/models-2-2026-12-23.jpg`. Sources: `world-art/models2/`. Saved: **Mist v120, Leaf v181, Sand v138, main v1002**. Leaf v178 has a fault (tagged kunai sunk in the cloth), Mist v116 and v117 were saved during a test with SaveInStudio and TravelServer off: do not use those.

- **Ore rocks (Mist, 6):** `MineStuff.Mist.Ores.*`, new mesh on the same parts; names, size and Glint kept. About 3,100 triangles. `Pickaxes.Part` (leftover) stored.
- **Signal masts:** `KuraiMissionSpots.Antenna.*.Mast` = `SignalMast` (no collision) + invisible `PoleCollider`. `Antenna` part in place, now transparent. Mist 7,423, Leaf 6,229, Sand 6,553 triangles.
- **Goods:** Leaf `workspace.KuraiShopGoods` (new); Sand `KuraiRegions.Sand.ShopGoods` counters 4 and 8; Mist `KuraiMist.goods`: pouches 3 and 4 swapped. White Scarf plates show the fur collar that is sold (`ServerStorage.Assets.TobiramaScarf`) in all three.
- **Vegetable beds (Leaf, 27):** `plants` in each garden model replaces `veg, vegl, bamboo, fruit_a, cloth2`; no collision, no shadow. Old plants: `garden_plants_old` in the backup folder. Seen: bed 1, bed 4, the field, SchoolGarden; the rest by script only.
- **Backup:** `ServerStorage["KuraiModelsReplaced_2026-12-23"]` in each place, attribute `Path`.

Assets (model / colour / normal / roughness):
- Coal 75734102335622 / 111143955316660 / 123867369928382 / 83436812897484
- Iron 113245576003627 / 132940157931157 / 118408908842107 / 90122603266562
- Mast Mist 118509258297614 / 119849192068973 / 100792928027428 / 119863844671007
- Mast Leaf 86479692091876 / 100769009349405 / 94267175004606 / 112399314023395
- Mast Sand 137015540422343 / 74831264441436 / 124936475998704 / 137789626600899
- Leaf cloth 118423667619879 / 87364556178849 / 102325276440451 / 119846197975561
- Price board 114206450583502 / 108181874907660 (see-through, so Head.Color tints it: SurfaceAppearance AlphaMode Overlay) / 118951772221191 / 139449421186783; meshes: shop 70562030668382 (286 triangles), craft 132451815493336 (116)
- Vegetable bed 97033578923356 / 103468466989016 / 126904710264360 / 98243224198622 (6,948 triangles)

Not looked at: Sand counters 2 and 5, the tagged kunai craft plate in Mist (script list only); coal rock 1 not again after its last tint, iron rock 2 not after its recolour.

Open:
- Not played: mining, Antenna mission, clicking plates with goods behind them.
- Mist: White Scarf plate now straight and on the table (3.2 x 1.6, old values in attributes `OldCFrame`, `OldSize`).
- Craft board: `MineHandler` replaces the craft plates with its own `ShopTemplate.Head`, so the board is in that part in main and reaches the villages with the PlayerInteraction package. Old part: `Head_MineHandler_old` in the backup folder in main. In Mist the 22 cloths and goods on the craft plates are raised by 0.05 (attribute `Raised05`). Clicking and crafting not played.
- Price board: clicking and buying not played; no script line changed.
- Leaf and Sand: `MineStuff.Mist.Ores` leftovers near 10862,226,4820, out of reach, left alone.
## Dango (2026-12-23)
Sheet `world-art/dango-2026-12-23.jpg`, source `world-art/props/items_dango.py`. `ReplicatedStorage.KuraiItemLooks.Dango` in main (mesh 101389224296303, 812 triangles, Items = Dango; textures 115299429199126, 139600626061432, 108354529801625). Tool and save by ac54e661c15502c76. Spare dish: mesh 75267586068775. The plates already in Leaf and Mist come from `world-art/mist/photoround.py` and stay. Not eaten or played.

## Harvest items (2026-12-23)
Carrot, Tomato, Pepper, Soup: sheet `world-art/harvest-2026-12-23.jpg`, source `world-art/props/items_harvest.py`, uploaded. Not in main yet: run `world-art/props/items_harvest_looks.luau` there (all ids and grip values are in it). Seen in Blender only, not in the game. The old farm plants could not be viewed (no permission for their textures, villages frozen); tomato colours come from our own beds in Leaf. `Recipes.Soup` asks for Carrot, Soy Sauce and Fish; the bowl shows no fish.

## Craft bench and ore buyer in Sand and Leaf (2026-12-23)
Sheet `world-art/stands-2026-12-23.jpg`, source `world-art/models2/stands.py`. Sand v153, Leaf v198 (saved, not published). Parts: `KuraiRegions.<village>.CraftStands` {Bench, OreStand, Goods}; attributes `BenchAt`, `OreAt`.
- Sand: bench 2854,300,23975 (3,193 triangles, mesh 127329163771284), ore buyer 2882.5,300.6,23968.5 (3,490, mesh 110709430872857); both face -X.
- Leaf: bench 13,300,24195.3 facing -X (3,409, mesh 92181122502452), ore buyer -13.2,300,24183.6 facing +X (3,460, mesh 123603996670638). Stone lantern moved from 12.2,24190 to 12.2,24186.8 to keep the door path free (attribute `OldPosition` on its 3 parts).
- Five craft plates and Sell Ore moved from `MineStuff.Mist.Craft` to `MineStuff.<village>.Craft`, script untouched; only position changed, plus colour/material of Sell Ore.Head (was 1,1,0 Plastic). Leftovers and a full copy of the old folder: `ServerStorage["KuraiStandsOld_2026-12-23"]`.
- Checked in edit mode: feet on the ground, straight line of sight to all 6 plates, 0 of 187 (Sand) and 0 of 83 (Leaf) people's walks through a stand.
- Ground map not changed, these cells are still open under the stands. Sand bench x 2852, 2855 / z 23970-23982; Sand ore 2882,23964-23970 and 2885,23964. Leaf bench 12,24189; 15,24192; x 12, 15 / z 24195-24201; Leaf ore x -15, -12 / z 24180-24186; moved lantern 12,24186.
- Open: craft and sale not played. No furnace in Sand or Leaf (raw iron to iron only in the Mist). `hasdaore` in the Sell Ore script returns nothing, so it says "All Ores Sold" even without ore (existing).
