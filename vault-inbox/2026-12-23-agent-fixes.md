# Fixes after the village test (2026-12-23)

Saved: main v994, Leaf v180, Sand v139, Mist v118. Nothing published. Leaf and Sand are frozen until they are published.
Scripts, in this order, once per place: `tools/fixes_2026-12-23.luau`, `tools/headband_fit_2026-12-23.luau`, `tools/stands_2026-12-23.luau` (this one takes `_G.StandsPlace` and `_G.StandsWrite`).
Backups: `ServerStorage.KuraiCombatOld.<Name>_fixes_ / _band_ / _stands_2026-12-23`. Old headband numbers: height 0 (Durag 0.1), size 0.3, factor 1.75.

| Fault | Cause | Fix | Played |
|---|---|---|---|
| Mission text invisible | The `Fit` script also ran in the template; an open menu hid the template, copies were born hidden | `KuraiInk.fit` skips templates, `Ink.waitForMenu`; `LocalF` keeps one line | Leaf, Sand, Mist |
| Second rock training | clamp with min 2, max 1 | `Trainings.Rock`: min never above max | Leaf, Sand |
| Pull rope | Wide flat band, then flat slats | Round strand picture (asset 128293991801542, `vfx-textures/rope_strand.py`), 0.3 wide, turned to the camera | Mist, `mist-fix-rope.jpg`; Leaf and Sand light in Edit |
| Grip warning | `StateSetter` ran as a template in every backpack | Stops outside a character | Leaf |
| Plates/boards with drawn sword | Roblox gives no click while a tool is held | `KuraiCounters.Hear/Held`, `KuraiInk.Counter` | Leaf, Sand |
| Stands with drawn sword | Same | `Hear` in farm, bounty board, apartments and kitchen, barber, white scarf, headbands | Mist: headband, barber, white scarf, plant, kitchen |
| Plates overlap | Template 4 wide, Leaf markers 1.2 | `Head.Size = v.Size` in `EconomyManager` | Leaf |
| Headband symbol over the rim | Plate sits 0.071 above the middle of the mesh; newer bands drew it too large | New height and size per band, factor 1.3 | Leaf: player front and three-quarter, NPC with hair. Mist: neck. Other bands in Edit only |

- Mist also played: ore rock (5 hits, Raw Iron), Antenna mission at the new mast (payout and win/loss calls were stubbed).
- **Health 60 to 150: test feature, not changed.** `KuraiFlags.TestGrantOpen` gives everybody who joins `KuraiInfinite` (`ClassService` 490-509). The flag is true in all four places and works in the live game too.
- Packages from main: PlayerInteraction 113682680489328, StarterPlayerScripts 131876505929744, StarterPack.Grip 92342929197894, Assets 85821201342315, Missions 80992637144057. `Trainings.Rock`, `KuraiInk`, `KuraiSymbols`, `KuraiClothing` and the stands in the world go with each place.
- No place has a bounty board or apartments, so that code is not tested. The farm soil lies outside the villages; a picked carrot gave no item in Mist, because there is no Carrot tool.
- Craft plates (`MineHandler`) and Sell Ore also react with a drawn sword, **main only**, played there. Leaf, Sand and Mist still need it: run `tools/stands_2026-12-23.luau` again (it skips what is done).
- With hair: the one style tried on a player hangs over the plate and hides the symbol. From steeply above, the neck symbol touches the lower rim.
- As it was: a finished training also removes a running mission's text; a repeated Chakra Control gives 0.
- Not played: main; the headband, rope and stands round in Sand; stands and rope in Leaf.

## Shop items: Shurikens, Onigiri, Dango (13:00-13:20)
- Added `EconomyManager.Items.Shurikens` (25/25), `.Onigiri` (5/8), `.Dango` (4/6) in main, Leaf, Sand, Mist. Tool `ServerStorage.Tools.Food.Dango` (copy of Onigiri, Hunger 25, mesh 101389224296303) and `KuraiItemLooks.Dango` in all four. Undo: delete those.
- Leaf markers: Dango moved off the bowl and made 0.78 wide, Spoon plate 0.1 to the side, the three hidden markers visible again. Old positions in the attribute `Old_items_2026-12-23` (Dango, Spoon).
- Played, saving off: Leaf bought and threw Shurikens (5 -> 3), ate Onigiri (+35) and Dango (+25). Mist clicked all three, bought Shurikens and Dango, ate Dango (+25). Sand bought Shurikens and Onigiri (+35); E works from the front at shops 1, 4, 5, 8, 9 (8.1-9.2 studs).
- Saved: Leaf v195, Sand v150, Mist v129, main v1012 (main not played).
- Open: Sand has no Dango plate. Dango is white the first time the shop screen opens, until its texture has loaded. The Shurikens craft plate now exists in Mist (2 Iron), not played.
- Pictures: `world-art/village-update-2026-12-23/` leaf-food-plates, mist-dango-in-hand, sand-shop1-talk.
## Harvest and kitchen, prepared (not run anywhere)
- `tools/harvest_2026-12-23.luau`, MODE check | apply | undo. Check against Leaf: 0 faults. Not run in main, Sand or Mist.
- No script calls `FarmHandler.UpdatePlant`, so players cannot plant yet; the harvest itself needs no change once the tools exist.
- `MiscHandler` 2303: a saved item whose tool is missing in a place is deleted from the player's save there. Publish places with new items (Dango now, harvest later) together.
- Seen, not changed: Fish has no `CanSave`; a rotten plant has no ClickDetector; `MakeFood` does not check the distance to a kitchen; the fishing rod deletes all your fish when the bar is filled within 2 seconds.
## Keep saved items, Fish, drawn sword in the villages (14:00-14:22)
- Script `tools/keep_items_2026-12-23.luau`. All four places: `MiscHandler` 2303 skips a saved item without a tool here and no longer deletes it; `ServerStorage.Tools.Fish` has `CanSave`. Villages also: `MineHandler`, craft board and price plate from package 113682680489328, Sell Ore stands with `KuraiCounters.Hear`.
- Backups: `ServerStorage.KuraiCombatOld.*_keep_2026-12-23` (scripts and old plates).
- Played, saving off: made-up item `KuraiTestItem` kept with its amount after a respawn, 3 Fish kept, one used = one entry gone (all four places except the last in Sand and Leaf). Villages: craft, Sell Ore, shop with a drawn katana, talk.
- Saved, not published: Mist v131, Sand v152, Leaf v197, main v1014.
- **Never click Play in the start menu of main in a Studio test:** Studio really travels to the Leaf place and that session has saving ON. Use `player:LoadCharacter()` on the server instead. Happened once at 14:18 and it did write a save (see the correction at the end).
- Open: `ServerStorage.Tools` (package from main) now differs by Fish.CanSave: publish it again. Fish has no limit on the number carried.
## Craft bench + ore buyer, "No ore, no ryo." (14:25-14:55)
- Script `tools/stands_ground_ore_2026-12-23.luau`; picture `world-art/stands-in-game-2026-12-23.jpg`. Backups in KuraiCombatOld: `KuraiNPCGround_stands_2026-12-23`, `SellOre_ore_2026-12-23`.
- Ground cells closed: Sand 14, Leaf 15; all walks still found (Sand 203, Leaf 249).
- Played in Sand and Leaf, saving off: walked there with a drawn katana, crafted Shurikens, sold ore (Sand +23 ryo, Leaf 0), no-ore line. Mist not played: source equal to Leaf's, compiles.
- Sell Ore is a loose script in every place, no package. Main (MineStuff.Mist.Craft + 5 loose copies in Workspace) still has the old one: main was in play mode.
- Open: on the bench the names of the back row (Katana, Explosive Kunais) run into each other when you stand in front of the middle.
- `tools/winshot.ps1`: picture of a Studio window with floating names; MCP screen_capture leaves those names out.
## Wooden boards at craft plates, ore buyer and shops (main, 14:53-15:12)
- Package PlayerInteraction (113682680489328): `KuraiCounters.Plate` (signs a plate up, turns the loose name off), new client script `KuraiCounters.Boards` (copied to ReplicatedStorage.KuraiCounters by the server), `MineHandler`, `Economy.EconomyManager`. Loose, not in a package: 6 Sell Ore scripts in main ("No ore, no ryo.").
- One board per client: the plate you point at (up to 14 studs), else the nearest within 7; not through walls; one check every 0.15 s. Numbers at the top of `Boards`.
- Script `tools/craft_boards_2026-12-23.luau`, wood picture 122997494391132 (`vfx-textures/craft_board_2026-12-23.png`), sheet `world-art/craft-boards-2026-12-23.jpg`. Backups `*_boards_2026-12-23`, `SellOre_ore_2026-12-23`, `SellOreShort_ore_2026-12-23`.
- Played in main, saving off: bench middle/left/right, back row, wall in between, distance, craft with a kunai in hand, sell (+24), no ore, shop plate. Main has no village around the plates: floor and bench were stand-ins for the test. Afterwards the row with three pictures was made a little narrower; not looked at again.
- Correction: the 14:18 session (Play in main's menu) DID write to the live record (version 14:18:22, save 241). The store keeps one version per hour, so the owner's later save replaced it.
- Saved: main v1022 (with rain, wipe and the coordinator's work), not published.
