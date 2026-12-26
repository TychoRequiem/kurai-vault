# Villages up to date with main v1408 (2026-12-26, helper village-update)
| | Leaf | Sand | Mist |
|---|---|---|---|
| Saved | v258 (published by the coordinator) | v193 (published by the coordinator) | v161 (not published by me) |
| Undo | v256 | v190 | v159 |

- **Packages uploaded from main (5):** ServerScriptService.KuraiPlayers v7, KuraiWorld v3, Kurai v5, PlayerInteraction v8, ReplicatedStorage.Kurai v7. The other 7 on the DIFF list (both Assets, KageCloaks, Jutsus, Missions, Morphs, Tools) differ only by TouchInterest, which the engine makes itself: not uploaded. `tools/package_check.luau` still counts those; with them ignored main is DIFF 0.
- **Outside the packages:** private group asset 132817583846125 (KuraiVillageBundle6: 12 boxes + fingerprint of main), loaded with game:GetObjects.
- **Leaf replaced:** the 5 packages, KuraiNPC (server), KuraiWardrobe, KuraiClothing, KuraiWardrobeNet, KuraiClothFar; new: KuraiClothMotion. Already equal: KuraiInk, KuraiNPC (shared), KuraiNPCClient, PlayerScriptsLoader, KuraiItemLooks, KuraiSymbols.
- **Leaf had no changes of its own in those.** Left as they were: KuraiFlags (no TestClans, NPCSystem true), Location, Trainings, KuraiNPCPeople, KuraiVillageLife, the map. Trainings differs from main (115 objects, main 125): not looked into which.
- **Backups:** Leaf KuraiCombatOld, tags `_village6_2026-12-26` and `_move6_2026-12-26`.
- **Leaf test (saving off):** stands on Main Street; `Wardrobe.Put` ran for 91 looks with 0 errors, but **the check of the pieces was not valid** (the game puts the saved outfit back after 2 or 3 frames, so it may have measured that one); the valid check was done in Sand with the same clothing folders; Fireball and Thunderbolt cast, 16 damage each on a dummy; no new script errors against a run before the swap. 0 compile errors.
## Sand (v193, undo v190)
- **Packages swapped (11):** KuraiLoading v5, KuraiClient v7, Sliding v2, Input v5, Animate v4, KuraiClassUI v4, ReplicatedStorage.Kurai v7, ServerScriptService.Kurai v5, KuraiPlayers v7, PlayerInteraction v8, Services v4.
- **Outside, replaced:** KuraiInk, KuraiNPC (server), KuraiWardrobe, KuraiClothing, KuraiWardrobeNet, KuraiClothFar; new KuraiClothMotion.
- **Kept because Sand changed it itself:** `KuraiNPC.SandPlan` (keepers on the new platforms, tea house, customers; main holds an OLDER copy, so bring Sand's into main or the next move overwrites it) and package Missions (its Stolen Headband shows the Sand sign, main's the Leaf sign; the only difference). So package check in Sand = DIFF 1 on purpose.
- **Items:** Tools, JutsuTools, Jutsus, Cosmetics, Throwables, Assets, Jobs, Missions, Morphs, KuraiWardrobe: nothing missing, nothing extra against main.
- **Backups:** Sand KuraiCombatOld, 17 copies, tags `_village6_2026-12-26` and `_move6_2026-12-26`.
- **Test (saving off):** stands in the village; 91 looks on a rig the game does not re-dress: every piece of every look there, 0 errors, 0 loose; Fireball and Thunderbolt cast, two hits of 16; same errors as the run before the swap; 0 compile errors.
- **Next time:** test looks on a clone of StarterCharacter without scripts, never on the player's own character.

## Mist (v161, undo v159)
- **Packages swapped (12):** KuraiLoading v5 (was there, on v1), KuraiClient v7, Sliding v2, Input v5, Animate v4, KuraiClassUI v4, ReplicatedStorage.Kurai v7, ServerScriptService.Kurai v5, KuraiPlayers v7, KuraiWorld v3, PlayerInteraction v8, Services v4.
- **Outside, replaced:** the same six as Sand; new KuraiClothMotion.
- **Kept:** `KuraiNPC.MistPlan` (eight keepers on their platforms; main holds an OLDER copy, same as SandPlan) and package Missions (Mist sign on the Stolen Headband), so package check = DIFF 1 on purpose. Map, Ground, stands, gates, KuraiFlags, Trainings untouched.
- **Items:** nothing missing, nothing extra against main, same ten folders.
- **Backups:** Mist KuraiCombatOld, 18 copies, same tags.
- **Test (saving off):** stands on the quay plaza; 91 looks on a separate rig, every piece there, 0 errors, 0 loose; Fireball and Thunderbolt cast, two hits of 16; no new errors; 0 compile errors. "Infinite yield ... HumanoidRootPart" on joining was there before the swap too.
