# Mist round two (2026-12-23)

Picture: `world-art/mist/mist-round2-2026-12-23.jpg`. Place 118521070278340, saved as v52. Choices: `CREATIVE-QUEUE.md` M2.

**Changed:** rooms furnished, slate cliffs, clearer light, docks/boats/lilies/rocks/low mist on the water, market streets, thicker forest with climbable cedars. Shops, boards, furnace, ores, barber, kitchen, campfires, training and Mist mission parts moved from the old map into the village.

**Bugs fixed:** cliff rock and the edge walls closed the gorge and both arrival points; one hole in the edge; blocked west lane.

**Undo:** `ServerStorage.KuraiMistReplaced_2026-12-23` (old masters, `OldPlaces` = old position of every moved function part), `KuraiLightingBackup_2026-12-22_mist`.

**Playtest (saving off, one run)**
- Passed: spawn; walking the tea room, clinic, shop, smithy, isle, old street, hut, high quarter, bridges, gorge gate, lighthouse (4 tries, snagged on the way); swimming and getting out; standing on cedar branches; edge held in 24 directions; buying a pickaxe (500 to 421); mission board, all 4 scrolls take clicks; Chakra Control training starts.
- Failed in play, changed afterwards, only checked by pathfinding: west lane (barrels and stall), barrels by the smithy (blocked the way to ores and shrine). Training board moved to the plaza edge (5959,24265) after the test, since some starts were far for the 30 s limit; not clicked at its new spot.
- Not tested: a mission from start to end (needs a squad), Rock/Kunai/Parkour training, barber, cooking, mining, selling ore, travel between places, more than one player, frame rate.
- Session values put back by script. Afterwards not compared with the live save.

**Open**
- Shared missions (Letter, Pizza, Cart, Pig, Dojo, Escort, Scroll, Antenna) still spawn at old-map coordinates without ground in this place.
- `Map.KageChair` still at the old place.
- Shop plates are bright yellow/red: `world-art/mist/patch_shop_plates.luau` (not applied, not run).
- Kunai/Chakra starts are 200-300 studs from the board; at walking speed 16 the far rock lane (304) takes about 19 s.
- Mission bins and the brick furnace look modern.
- 5,074 parts in total (1,669 invisible).
- Console reports missing content for 7 asset ids not used in the workspace: 95478904803223, 87484408808476, 109689086124802, 103795512660389, 121876626843159, 111494717280186, 76107343498923.
