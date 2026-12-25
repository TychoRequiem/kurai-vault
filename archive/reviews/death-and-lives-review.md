---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Review: Hunger / Regen / Death / Lives / Permadeath

> System page: [[systems/death-and-lives]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]
(Read-only review via script_grep/script_read; partial coverage - grep results capped at 50, TagHumanoid death path, KitchenGui, old-age death, combat logging not read in depth.)

## 1) How it works
- Hunger: Effects.Hunger (NumberValue w/ MaxValue) synced to Stats.Hunger. StarterPlayer.StarterCharacterScripts.MiscHandler:98-117 (init; set to math.huge in some states, 1670/1700/1713), :1834 (saves back to Stats). HUD: StarterGui.Main.HealthBar.Main.HungerBar.Handler, TOGHud.Extras:23-24 (Starving icon at <=10%).
- Hunger does NOT drain on a timer in what I found; it is only spent when healing: MiscHandler:1901-1924 (-0.4 per regen tick while hurt). Skill "Sustained" refills it (:1893).
- Regen loop MiscHandler:~1885-1930: Hunger>0.4 => HP +Max/65 (Senju/Uzumaki /60), chakra +Max/90; starving => HP Max/400, chakra Max/420. "Natural Regeneration" skill +Max/75. NoRegen / NoChakraRegen effects gate it.
- Spawn: MiscHandler:1244-1323: ForceField 30s (:1271), removed once player moves >=10 studs; restores Health/Chakra from Stats; respawn CFrame rule in ServerScriptService.SpawnResolver:7-11 (Chunin Exams: players with lives keep position).
- Manual respawn (reset button): Input:16-29 client checks Combat/LastTimeRespawned(1800s)/Ragdolled/Carrying/Executable/FreezeInput, fires RespawnEvent("RespawnPassword"). Server: ServerScriptService.Misc.Respawn:3-73 - 20s countdown, cancels on Combat/Carrying/Executable/Ragdolled/sprint, then LoadCharacter and stamps LastTimeRespawned.
- Lives/Lives2: DataStore.Handler:146-147,797-807,2217. Lives2 reset to 4 at MiscHandler:2939, ThingsForBean:18, Dialouge Server Thing:28. Wipe: Services.WIPE2:6-91 (Lives2=0, LoadCharacter), DataReset (:93), DataResetWithReroll (:156). Hearts display: StarterPack.Grip.Grip.Script:409-491 (Lives2 decrements on grip kill).
- Permadeath: ServerStorage.PermaDeath BoolValue toggled by CMD.pd:12/30 (admin cmd), TychoSD:14 (reset). Hourly auto-PD: ServerScriptService.FarsAutopd:1-100 - every 3600s shows LogButotn for 15s (click = kick), then teleports everyone to a reserved server; there ReplicatedStorage.Remotes.Permadeath=true for 900s, then teleports back. _G.Permadeath: GlobalFunctionHandler:63 (effect + dojutsu awakening for nearby players).
- Lives regen: ServerScriptService.5hourlives (see bugs).

## 2) Bugs
1. ServerScriptService.5hourlives:1-2 uses game.Players.LocalPlayer in a server script => nil, errors on line 2 immediately; the +1 life every 5h NEVER runs. Also lines 9/464/468/491 etc. show `Lives2.Value = Lives2.Value` (increment appears missing/stripped - verify in source; as displayed it is a no-op). Also PlayerRemoving connected on Player (nil).
2. FarsAutopd:80 `ServerStorage.PlayerData:FindFirstChild(Player.Name).InCombat` - Player may have left after 900s => nil index, error, teleport back never happens (players stuck in reserved server). Also :87 TeleportAsync with no pcall; :90 kicks everyone right after.
3. FarsAutopd:26-33 PlayerAdded connection leaks per cycle if the 15s wait is skipped; ok normally but Connection:Disconnect fine. Button handler connected on server to a ScreenGui button (MouseButton1Click doesn't fire on server for a cloned GUI in PlayerGui - server never receives clicks). => the "log" button likely does nothing; players are just teleported.
4. FarsAutopd:55 TeleportToPrivateServer inside pcall with no failure handling; if it fails, players silently remain with no PD.
5. Misc.Respawn:4-5 `character` may be nil (not in Alive) => error on :5; also each RespawnEvent call connects a new `Input.Walk.OnServerEvent` (:18) that is never disconnected (leak, stacks per respawn press). Dead `local Effects` unused.
6. Misc.Respawn:56-66 if Clan/Village spawn both nil => `spawn.CFrame` errors after the countdown; LoadCharacter never called. Also LastTimeRespawned stamped AFTER LoadCharacter (player data may be reloaded).
7. WIPE2:129,131 use undefined `stats` in DataReset (local `stats` never defined there; only inside pcall so silently swallowed => spawn teleport after reset never works). :84 LoadCharacter without verifying character; :12 HumanoidRootPart may be nil.
8. WIPE2:20 + :8: wipe logic only runs `if player.Character and Logs` - calling Wipe(player) with Logs=nil does nothing (and doesn't zero lives).
9. GlobalFunctionHandler:90,100 `return` inside the loop aborts the whole permadeath effect for all later players if one already has Sharingan/Ketsuryugan. :78 uses player.Character.HumanoidRootPart without nil check.
10. MiscHandler:1288 `rogueval` and :1293 `ClanInfo:FindFirstChild(...) ~= "Rogue"` compares an Instance to a string (always true) - wrong spawn lookup; :1282 `while wait(1)` loop never ends for the character lifetime (leaks if not destroyed with the character; ok per-character).
11. MiscHandlerBROKEN duplicate (StarterCharacterScripts) - a second copy of the huge script sitting in StarterCharacterScripts. If it is enabled it double-runs regen/hunger/spawn (double regen, double Hunger drain, two ForceFields). Verify Disabled=true or delete.
12. Hunger bar: Handler divides by hunger.MaxValue - NaN/huge when Hunger=math.huge (MiscHandler:106/117) - bar can render wrongly.

## 3) Exploits / trust
- FarsAutopd:6 Discord webhook URL (with token) is hard-coded in a server script (also readable by anyone with edit access / leaked in the place file). Revoke and move to a Secret/HttpService secret.
- RespawnEvent trust: the 1800s cooldown (Input:19) and Combat/Carrying checks (Input:17-23) are CLIENT-only. Server Misc.Respawn does re-check combat DURING the 20s countdown but does NOT check LastTimeRespawned; an exploiter can FireServer("RespawnPassword") freely => instant-ish free respawn/teleport to spawn every 20s (escape capture/jail/duel). The "password" is a client constant, not security. Each fire also stacks listeners.
- Exploiter can avoid the countdown cancel: cancel triggers include `sprinting` set by Input.Walk - fine - but Combat check only on Effects.Combat which is server-set (ok). An exploiter can simply never trigger Walk.
- MiscHandler is a script in StarterCharacterScripts that touches ServerStorage (PermaDeath, PlayerData) - it only works if these are actually server-side (RunContext Server) - if it is a real LocalScript the code would fail. Confirm RunContext; if client-run, Stats/Lives writes (MiscHandler:2939 Lives2=4, Hunger/Health writes :1834, :1308) are client-trusted => infinite lives, infinite hunger.
- Permadeath remote: StarterGui.Main.PermaDeath.LocalScript:7 waits on Remotes.Permadeath (a BoolValue in ReplicatedStorage). Any BoolValue in ReplicatedStorage is only writable by server unless a client sets it locally (local-only, harmless).
- Log button (FarsAutopd:21) relies on server MouseButton1Click which doesn't replicate: if a client-side script fires a RemoteEvent instead, it must be validated; currently not.
- Wipe service modules (WIPE2.Wipe/DataReset) are ModuleScripts invoked from DeveloperProducts and Dialouge Server Thing; I did not find a client remote that wipes directly (no self-wipe remote seen), but ThingsForBean:18, Dialouge:28 reset Lives2=4 - check their remotes validate the caller (not reviewed in depth).

## 4) Performance
- MiscHandler regen loop does many FindFirstChild + Stats lookups per tick for each player (1 loop/player); fine at scale but heavy script (~2900 lines per character spawn, duplicated by MiscHandlerBROKEN).
- 5hourlives wait(60) polling loop per player (dead currently).
- FarsAutopd single loop; negligible. `while wait()` spin at MiscHandler:1275 waits a frame loop until moved 10 studs (cheap).
- Each reset press leaks an OnServerEvent connection (Respawn:18).

## 5) Design weaknesses + recommendations (priority)
1. HIGH: Revoke/rotate the Discord webhook in FarsAutopd:6.
2. HIGH: Add server-side LastTimeRespawned >=1800 check (and InCombat) in Misc.Respawn before starting the countdown; debounce per player; disconnect the Walk listener; guard nil character/spawn.
3. HIGH: Fix 5hourlives - move to a server script using Players.PlayerAdded/PlayerRemoving and os.time offline gap computed on join (or use DataStore LastLogoutTime); actually add +1 and cap at 8.
4. HIGH: Fix FarsAutopd: nil-guard player/PlayerData at :80, wrap TeleportAsync in pcall, handle the log button through a RemoteEvent (server cannot see MouseButton1Click on cloned PlayerGui buttons), consider using a reserved server TeleportOptions properly and have players with no PlayerData still return.
5. MED: Verify/delete MiscHandlerBROKEN; verify MiscHandler runs server-side; move Lives/Hunger/regen authority to a server script.
6. MED: Hunger has no passive drain, so "starving" only occurs after healing; if starvation is meant as a mechanic add a slow server-side drain (e.g. -1 per 10s) and a damage/penalty tier; clamp divisions where Hunger=math.huge.
7. MED: WIPE2.DataReset: define `stats`, make Logs param optional so Wipe actually zeroes lives, and prevent wiping when the player is combat-tagged to stop combat-log escapes (no combat-log punishment was found; combat logging = just leaving, with InCombat only cleared in FarsAutopd).
8. LOW: ForceField is 30s but removed on movement >=10 studs (MiscHandler:1275-1278) - fine; consider keeping it until first attack. Old-age death was not found in grep range (not reviewed).
