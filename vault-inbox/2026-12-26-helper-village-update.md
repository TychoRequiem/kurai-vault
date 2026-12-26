# Villages up to date with main v1408 (2026-12-26, helper village-update)
| | Leaf | Sand | Mist |
|---|---|---|---|
| Saved | v258 (not published by me) | to do | to do |
| Undo | v256 | | |

- **Packages uploaded from main (5):** ServerScriptService.KuraiPlayers v7, KuraiWorld v3, Kurai v5, PlayerInteraction v8, ReplicatedStorage.Kurai v7. The other 7 on the DIFF list (both Assets, KageCloaks, Jutsus, Missions, Morphs, Tools) differ only by TouchInterest, which the engine makes itself: not uploaded. `tools/package_check.luau` still counts those; with them ignored main is DIFF 0.
- **Outside the packages:** private group asset 132817583846125 (KuraiVillageBundle6: 12 boxes + fingerprint of main), loaded with game:GetObjects.
- **Leaf replaced:** the 5 packages, KuraiNPC (server), KuraiWardrobe, KuraiClothing, KuraiWardrobeNet, KuraiClothFar; new: KuraiClothMotion. Already equal: KuraiInk, KuraiNPC (shared), KuraiNPCClient, PlayerScriptsLoader, KuraiItemLooks, KuraiSymbols.
- **Leaf had no changes of its own in those.** Left as they were: KuraiFlags (no TestClans, NPCSystem true), Location, Trainings, KuraiNPCPeople, KuraiVillageLife, the map. Trainings differs from main (115 objects, main 125): not looked into which.
- **Backups:** Leaf KuraiCombatOld, tags `_village6_2026-12-26` and `_move6_2026-12-26`.
- **Leaf test (saving off):** stands on Main Street; 91 looks on (Leaf 30, Sand 31, Mist 30), 0 errors, 0 loose; Fireball and Thunderbolt cast, 16 damage each on a dummy; no new script errors against a run before the swap. 0 compile errors.