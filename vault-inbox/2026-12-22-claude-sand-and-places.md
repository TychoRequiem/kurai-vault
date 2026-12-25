# Sand village and separate places (Claude, 2026-12-22)
![[world-art/places-leaf-sand-2026-12-22.jpg]]

| Place | Id | `KuraiFlags.PlaceRole` | Saved |
|---|---|---|---|
| Kurai: The Return (start place, menu) | 18519811112 | Menu | v823 (v821 = still with full map) |
| 12222026_1 = Leaf | 108793610032865 | Leaf | v5 (v3 = full copy) |
| 12222026_2 = Sand | 98054327347819 | Sand | v5 (v3 = full copy) |
| 12222026_3 = spare | 118521070278340 | All | untouched |

Saved, **not published**. Publish Leaf and Sand first, the start place last. Back to one place: restore start place v821 (role All).

**Each place holds its own copy of the code.** A script change must go into all three places (or through the packages, `notes/framework-packages.md`).

**Travel:** package `ServerScriptService.KuraiTravel`, the loading screen package `ReplicatedFirst.KuraiLoading` (70835092931913; replaces the old `KuraiTravelClient`, copy in `KuraiCombatOld.KuraiTravelClient_loading_2026-12-22`). Places are found by `Id` in `Travel.Places`, so their names are free to change. Menu sends players to the village their saved position is in, new players to Leaf (`Travel.HomeByVillage`). Ways out: `workspace.KuraiTravelGates`, arrival points: `workspace.KuraiArrivals`. Old scripts in `KuraiCombatOld.*_travel_2026-12-22` and `*_places_2026-12-22`. Setup scripts: `places/common_edit.luau`, `places/setup_village.luau`.

**Leaf:** lighting unchanged. East pass: `KuraiRegions.East.Pass`.

**Sand:** `KuraiRegions.Sand`, centre (2600,300,24000); own desert lighting and terrain sand colour, old values and effects in `ServerStorage.KuraiLightingBackup_2026-12-22_sand`. Dunes and cliffs past the exit in `BeyondExit`. Spawns moved to the Sand markers. Sources in `world-art/sand/`, kit in `ServerStorage.KuraiSandKit`. No plants (owner). Keep improving until it matches Leaf: plain ground, repeated building shapes, cliff caps.

**Not tested in play:** travel, menu flow, arrival, saving across places, packages at runtime. The save system locks a player's data and waits for the previous server (read in code only).
