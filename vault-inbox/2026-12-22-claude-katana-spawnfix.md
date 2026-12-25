# Katana remake + spawn fix (Claude, 2026-12-22)
**Spawning gray and limp, two causes, both reproduced and fixed:**
- `PlayerInteraction.ChooseName` loads a character behind the menu and Play loads another. Pressing Play early made them collide. Now: attributes `KuraiMenuSpawn` / `KuraiPreSpawn` on the player, never two loads at once. The black screen stays until `AppearanceHandler` sets `KuraiDressed` on the character (max 25 s).
- `StarterCharacterScripts.Input` ran `floorMatChanged()` inline. It waits for the ground, and a character that joins limp never touches it, so the loop that stands you up never started. Now `task.spawn(floorMatChanged)`.
- Tested in Studio: Play pressed at 2 s (screen black about 12 s on a cold start) and at 8 s (about 2 s). One character, standing, dressed; walk and jump work. Not tested: live server, second player, new player with the name picker, death respawn.
- Undo: `ServerStorage.KuraiCombatOld.{ChooseName,LoadMenuScript,LoadMenuLocal,AppearanceHandler,Input}_spawnfix_2026-12-22`

**Katana:** `world-art/props/katana.py` -> model 88576260207866, colour 105390662109354, metal 74064842787660, rough 133251232524912. Swapped in `JutsuTools.Katana`, `ServerStorage.Katana`, `Tools.StaticTools.Weapons.Katana` (joints, trail, scripts kept). Masters: `KuraiLeafKit.KuraiKatana`.
- Hotbar: `Inventory.Gritty` reads `IconFocus` / `IconReach` on the blade part. Backup `InventoryGritty_katana_2026-12-22`.
- Tool shop at (29.6, 24175.5): `shop3`, `shop3in`, `goods_c` from `KuraiLeafKit.KuraiShops3` (127855963875878). Its sign still shows a gourd.
