# Wipe goes to the main menu (2026-12-23, KuraiWipeMenu)
Main only (villages via packages). Saved in main v1023; not published.
- New: ServerScriptService.Services.WipeToMenu. Takes the body away (no respawn), black fade (KuraiTravelling = "Menu"), writes the new record, closes it, teleports to main. Kick only when the trip finally fails (4 refused calls = 10 s, or 90 s).
- Services.WIPE, WIPE2.DataReset: call it instead of kicking. `stats` never existed in DataReset, so its walk to the clan spawn never worked: removed.
- KuraiTravel.Travel: MenuId, ToMenu, Call (Studio never travels to the menu); a wipe takes over a village trip that has begun.
- DataStore.PlayerData: Freeze(player): later writes are ignored, every save writes the closed record. Main waits for the session lock.
- PlayerInteraction.ChooseName: no creation while wiping; no name + arrived by travel in a village -> on to main.
- KuraiProgress.Purchases: a purchase during a wipe is offered again at the next join. Jutsus.Jin TBB: no kick when it wiped.
- Backups: ServerStorage.KuraiCombatOld.<Name>_wipemenu_2026-12-23 (main; Leaf holds unused copies of the same old sources).
- Tested outside play mode (real sources, made-up player, in-memory store): wipe, two at once, wipe during a village trip, old values written during and after, refused trip, DataReset. NOT tested: play mode, real Handler, fade, creation screen, real teleport. The playtest setup was blocked by the permission check.
- WITHDRAWN: "the last removed item stays in the record". Wrong: a second save runs right after an entry leaves (its Changed signal). Measured with the real Handler code: last, middle, all, add+remove in one frame, leaving or shutdown directly after it are all saved correctly. My first test had left that signal out.
- Found instead (real, rare): when an autosave takes longer than 2 s while the player leaves, the Handler has already destroyed the record folder and items, skills and hotbar are saved EMPTY. Repaired in main v1023 with one guard line in saveData (KuraiListGuard), before/after tested outside play mode; backup KuraiCombatOld.Handler_listguard_2026-12-23.
- Product 1219431882 ("Wipe") is offered nowhere in the game, only listed in Purchases, and could not be granted (ServerStorage.Bindables is missing). The product beside it that does wipe, 1752233704, is called "Clan Reroll" on Roblox.
