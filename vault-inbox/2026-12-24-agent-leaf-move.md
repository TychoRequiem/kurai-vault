# Tonight's work to Leaf: waits for the owner (2026-12-24)
Nothing uploaded, nothing changed in Leaf (v224). Why it waits: auto mode blocked the package upload; only the owner can approve it, or publish by hand (right-click, "Publish to Package").
**Six packages in main with real changes:** ReplicatedStorage.Kurai 80606459272071, ServerScriptService.Kurai 75105009047106, KuraiClassUI 112755082925262, KuraiClient 99723969215587, Services 73840412574762, PlayerInteraction 113682680489328 (holds KuraiCreator).
Seven others differ only by automatic TouchInterest objects, as far as listed: leave them.
**Webhooks:** Services holds two webhook modules, same as in its published version; no webhook address in it or in PlayerInteraction. Owner/coordinator confirms these two may go.
**Steps for Leaf after the yes:**
1. Main: publish the six, `tools/package_check.luau`. Leaf: write down flags, PlaceRole, NPCSystem, SaveInStudio, TravelServer, CharacterCreator.
2. Leaf: `tools/village_update.luau` (new TAG), keep what only Leaf has.
3. Main: run `tools/village_move_24.luau` (makes KuraiMove), copy to Leaf, run there: list first, then WRITE = true (village half never run yet). Delete KuraiMove in both.
4. Leaf: package_check, one play test with saving off, settings back as written down, save. Not compared yet: KuraiItemLooks, KuraiClothFar.

**DONE 2026-12-24:** six packages uploaded on the owner's yes, Leaf v229 (undo v224), play-tested. Backups in Leaf `KuraiCombatOld` with `_village4_2026-12-24` and `_move_2026-12-24`. Only KuraiInk, KuraiNPC (server), KuraiWardrobe, KuraiClothing, KuraiWardrobeNet differed outside packages; KuraiItemLooks and KuraiClothFar are the same. Sand and Mist still to do.
