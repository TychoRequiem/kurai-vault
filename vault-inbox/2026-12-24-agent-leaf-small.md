# Leaf small repairs (2026-12-24)
Place 108793610032865, saved **v224**, not published. Undo: v221. Picture: `progress/villages/leaf-small-2026-12-24.jpg`.
- **Texture packs:** 12,117 SurfaceAppearances in Workspace and ReplicatedStorage, 70 map sets. **110 had no pack** (4 sets), now 0 of 12,119.
  Paper/lantern color map 95873849136395 on 106 parts, new pack 102704475134008; ore stand 77562679019988; workbench 88230883621391; 2 signal masts 92977145106135.
- **Cause:** the upload got a 429 and Studio does not try again. The limit resets within a second, so a retry with one clone worked.
- **MaterialVariants:** 6 of 7 have a pack, KR_Plaster too (74967991190914). KR_Crag has none; no part uses it.
- **101417710450266:** bamboo set, 159 parts. Pack is approved and active. A fresh SurfaceAppearance with the same maps gets the same id, so it cannot be replaced that way. Why it failed live is not known.
- **84471629802516, 101359724369876, 129816268883390:** our group's texture packs, not used in Workspace, ReplicatedStorage, ServerStorage or MaterialService here.
- `ContentProvider:PreloadAsync` fails for every texture pack, good ones too: no use as a test.
- **Gate:** 2 kerb stones added (`LeafSmallNew`). **Well at Plot_4:** moved 1.3 studs with its box (`OrigPivot`, `OrigCFrame`), still inside the closed cells of the townspeople's map.
- **No change needed:** (-19.7, 24134.8), a post stands there; rails (22,456 raised spots) and boxes at carts, benches and posts.
- Old SurfaceAppearances: `ServerStorage["KuraiLeafSmall_2026-12-24"]`.

## Sand, texture packs only (98054327347819, saved v169, undo v168, not published)
- 1 of 2,947 had no pack (59 map sets): `ReplicatedStorage.KuraiItemLooks.Dango`, now 93991091235480; recount 0. MaterialVariants all have one.
- 84471629802516 is used here on 48 rugs (`rugm`), 129816268883390 on 2 train rocks (`Workspace.Train.Rock.Sand.Start`); 101359724369876 is not used.
- 9 of 1,711 in ServerStorage have no pack, left alone. Old one: `ServerStorage["KuraiSandPacks_2026-12-24"]`.

## Stone, texture packs only (73611000959865, saved v45, undo v43, not published)
- 18 of 2,727 had no pack (43 map sets), all in `ReplicatedStorage.KuraiWardrobeNet.Kit`: coat 3 (129631110349534), head tie 9 (96351796317886), sandals 6 (136223615506372). Recount 0; MaterialVariants fine; none of the four live ids is used here.
- `Workspace.KuraiOldFunctional` untouched (0 missing there). Old ones: `ServerStorage["KuraiStonePacks_2026-12-24"]`.

## Cloud, texture packs only (120341141106984, v48, nothing changed or saved)
- 0 of 2,955 without a pack (48 map sets); all 6 MaterialVariants have one; none of the four live ids is used here.