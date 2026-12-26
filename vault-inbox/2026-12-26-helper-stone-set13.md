# Stone set 13 in main: village plans, cloth fix, Stone 19, 20, 21, 2026-12-26 (helper stone-set13)
**Busy.** Tag in the scripts: KuraiStoneSet13; backups in main `KuraiCombatOld`.

## 1. Village plans: done
- `KuraiNPC.MistPlan` (41,343 characters, from Mist) and `SandPlan` (39,539, from Sand) are in main, the same character for character, compile and run. Nothing in main loads them (looked through all scripts). Old copies: `MistPlan_plans_2026-12-26`, `SandPlan_plans_2026-12-26`.

## 2. Cloth fix: in main
- `KuraiWardrobeNet.ClothMotion` was the same as `ClothMotion_main_2026-12-26.luau`; now the version on disk. Backup `KuraiClothMotionModule_clothkick_2026-12-26`.
- **Sweep, .5, floor flat and 1.2 studs nearer (as a step):** Leaf 44 and Sand 7 hang down in front. With the old script and the near floor the front stood up over the belly: so the near floor was the cause.
- **Sweep, .35, seen from behind:** the BACK panel still stands out flat, and on a step up to the shoulders (Leaf 44; Sand 7 less). Same as before the fix.
- **High kick .3, .45, .55:** the cloth goes up with the leg, as the note said; no crumpling. **Slide, Mist 16:** the front lies on the belly and thigh, calm.
- **Walk and sprint:** every bone in the same place as before (0.0000), on flat ground. Sand 7 in a sprint with a floor 1.2 nearer: .12 different at most.
## 3. Stone 19, 20, 21: in main's Edit, colours done, poses and picture still to do (progress, 11:00)
Kit parts, Catalog (block KuraiStoneSet13), KuraiClothFar, ClothMotion entries, one line in Wardrobe are in. Working files of this session: scratchpad `560354463193/scratchpad/st13` (`patch.py` makes the new Catalog from the old one).
