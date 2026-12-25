---
tags: [mist, map, qc]
date: 2026-12-23
---
# Mist, round three

![[world-art/mist/mist-round3-2026-12-23.jpg]]

Place 118521070278340, saved as version 65, not published. Per point: `world-art/mist/inspection-2026-12-23.csv` (22 rows).

- **Fixed:** nearly black timber, boards and gorge rock; brick furnace is now a stone kiln; yellow sell plate on a bench; overlit yellow rooms; cut waterfall tops; mist rectangles on the water; terrain domes behind the cliffs; ores recognisable; KageChair seat in the hall; barber plate free of the kettle; "Chunin" on two boards.
- **Undo:** `ServerStorage["KuraiMistReplaced_2026-12-23"].Round3` (plus `.AfterPlaytest`), `ServerStorage["KuraiLightingBackup_2026-12-23_mist3"]`. Dusk panes were colour .498,.557,.6. No script changed.
- **Checks in Edit:** 5,119 parts; no floating object (1,228 checked); 75 closed buildings solid; no holes in the 6 rooms; edge closed in 720 directions x 6 heights; 104 goals reachable from the arrival, all shops, boards and mission spots included. Invisible parts stay: they are the collision. After these checks only small plates were moved.

## Playtest (05:36-06:06, one, cut short for the queue)
Saving and gates off, both back on, lock removed. Session only: village Mist, 5,000 ryo, sold-out goods restocked, faster walking.
- **OK:** west lane, smithy lane to the ores and back. Bought in all 6 shops (scrolls, fishing, general, tea, smithy; right money, right refusals). Litter from board F with a squad of 1: 142 s, +54 ryo. Mining iron and coal, kiln (coal in, raw iron to iron, fire and smoke), selling ore. Campfire west: 50 health in 8 s against 28 standing.
- **Not tested:** barber after the fix, cooking a dish, training board click, lighthouse and shrine on foot in play, dash, wall jump, White Scarf (dead), Empty Iron Armor Seal, crafting plates.

## Script faults (nothing changed)
- **Yellow and red plates on every counter:** `EconomyManager.ShopTemplate.Head`, `MineHandler.ShopTemplate.Head`, `EconomyManager` line 374. `world-art/mist/patch_shop_plates.luau` fixes it, not run in Mist.
- **Kitchen dead:** `Apartments.ApartmentHandler` 57-61 puts the ClickDetector on the Model; no hover, no click. Moved to `primpart` in the session: menu opens. No tool "Fish" in ServerStorage, so grilled fish cannot be tested. Menu still has the old grey look.
- **Wrong spawn:** `KuraiFlags.PlaceRole` is "All" in Mist, so `SpawnResolver` used the saved spot from another place and the character fell into the void. Needs "Mist" (already planned after the new package).
- `Pickaxe.Script`: when `CanMine` refuses, `db` stays true and the pickaxe is dead.
- White Scarf (`TobiramaScarf` missing) and Fishing Rod (`BarMain` missing): same as in Sand.

## Not proven
More than one player, frame rate, night light in the ore field (dark in play), live data after the test (not read back).
