---
tags: [agent, menu, main]
---
# Menu fixes and creator test, main place (2026-12-23)

Saved as Main v955, not published. Picture: `ui-v3/menufix-2026-12-23.jpg`. Code tag `KuraiMenuFix`. Backups: `ServerStorage.KuraiCombatOld.<Name>_menufix_2026-12-23` (23).

**Changed**
- a: `StarterGui.Main.Inventory.Gritty`. b: `Leaderboard...LocalScript`. e: `KuraiInk` (`Ink.back`), `InventoryHandler`, `Squads.View`, `TopBar.View`: ~ goes back, Esc still works.
- c, d: `KuraiWardrobe.View/.Dress`, `KuraiClothing.Wardrobe`: "Old shirt / trousers / headband" stay on offer; headband "Nothing" = `["none","none"]` in the wardrobe record.
- `TopBar.View`: Settings word stands right of Roblox's buttons (it was under them). `QoL.LowGfx`: Simple graphics works again.
- 9 modules in `ServerStorage.Throwables`: `hit.Material.Name`.
- Old name picker fills the screen: `ChooseName.NamePicker.ScreenInsets` None (was CoreUISafeInsets).
- Creator (`KuraiCreator.Creator`, `.Options`, `.NamePicker.Figure`, `.NamePicker.Screen`): the flat shirts are gone. The figure wears Student; the clothing step offers Student and Training, each in village cloth or dark. The choice goes into the wardrobe through `Wardrobe.Begin`, new characters only, never over existing clothes. No headband (earned).

**Packages to update:** StarterGui.Main, Leaderboard, Squads, TopBar; ServerStorage.Throwables; ReplicatedStorage.QoL; ServerScriptService.PlayerInteraction. **No package, copy to the villages:** KuraiInk, KuraiWardrobe, KuraiClothing.

**Open**
- Sound 6670282148 is only in `Lighting["Strong Blizzard Snowstorm Wind Loop"]` (and its Lighting backup); left alone, Lighting was off limits.
- Same Material fault, not changed: jutsus Flying Raijin V2 (294), Blade Storm (236), Kunai Scroll (265).
- Picking a clan look replaces the hair colour chosen a step earlier (as built).
- Not proven: music by ear, Reset countdown to the end, the other 8 throwables, a real save and rejoin, village cloth other than Stone, the old picker giving the new set (it does not).