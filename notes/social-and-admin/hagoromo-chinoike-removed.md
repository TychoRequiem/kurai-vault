---
tags: [social-and-admin]
date: 2026-12-20
---
# Hagoromo, rerolls and the old Chinoike jutsu removed

**Owner decision 2026-12-20:** remove all of it. Both will be reworked later; Hagoromo probably won't come back. Done in Studio, not playtested. Version History has the old state.

## Deleted
- Old Chinoike spec `ServerStorage.Jutsus.Specs.OldKageSpecs.Chinoike` (Blood Dragon Attack, Body Control, Kunai Genjutsu, Blood Awakening, Blood Fusion, Kneel) and those 6 tools in `ServerStorage.JutsuTools` (+ the `BIN` copy of Blood Dragon Attack).
- `ServerScriptService.SelfDamage`, `ReplicatedStorage.Remotes.SelfDamage` and `ServerStorage.Remotes.SelfDamage` (only the old Blood Dragon Attack genjutsu used them).
- Both Hagoromo dialogs: `ReplicatedStorage.NPC Dialogs.Hagoromo Otsutsuki` and `ServerStorage.Dialogs.Hagoromo`. No Hagoromo NPC model was placed in the map.
- The stale, disabled duplicate `ServerScriptService.Dialouge Server Thing`.

## Changed (comment `KuraiOwner 2026-12-20`)
- `AppearanceHandler`: the Ketsuryugan (Ross) eyes no longer grant the 5 old Chinoike jutsu. The eyes themselves and the Chinoike **clan** (skill tree, Ketsuryugan Genjutsu, ClanSpawn) are untouched.
- `Dialouge Server Thing`: REROLL branch removed.
- `Purchases`: products 1268453801 (clan reroll) and 1738752937 (data reset with reroll) no longer grant anything.
- `Services.WIPE2`: `DataResetWithReroll` removed. The wipe kick message no longer mentions Hagoromo, here and in `NpcDialogue.DialogueHandler.NewLife.Controller`.

## Owner to do
- Take products **1268453801** and **1738752937** off sale in Creator Hub, so nobody can pay for something that no longer grants anything.

## Apply to
- `systems/jutsu`, `systems/clans-and-villages`, `systems/economy` (product list), `systems/npcs-and-missions` (Hagoromo gone).
- Decisions: add the removal (replaces the "Dead code" line in `owner-decisions-hunts.md`).
- Playtest queue: "Ketsuryugan player at rank 20 spawns with no errors; the NewLife wipe still works and kicks with the new message".
