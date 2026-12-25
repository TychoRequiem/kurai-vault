# Main file cleaned up (Claude, 2026-12-22, owner's request)
About 1.2 million objects down to 157,000. **Saved version 819 still holds everything removed.**

**Removed from ServerStorage:** old map backup, framework backup, KuraiCombatOld, all `*Replaced*` / `*Backup*` folders and terrain backups (KuraiLightingBackup stays), MoonAnimatorPresets, MoonAnimatorExport, both Kagunes, KuraiMapFixRemoved, TestMap, contents of BIN. **BIN itself must stay:** `DataStore.Handler` parents player data there.
**Removed from the world:** DevBase, AccessoryStore, ForElek, KuraiPreviewTemp.
**Removed inside live folders:** 82,338 objects of animation-editor data (`AnimSaves`, `xSIXxAnimationSaves`), unused by scripts. 66,288 of them were in ReplicatedStorage.Assets, so every player loaded them. The Assets, Jutsus and other affected package copies now differ from their published version.

**Kept:** `ServerStorage.KuraiLicensed` (27,041 objects): licensed Naruto pieces (buildings, kage offices, tailed beasts, Susanoo, kage hats, Samehada and more). Not used live.

Undo steps in older notes that point at these backups now need version 819. Checked in Edit only, not play-tested, not published.