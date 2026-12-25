---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Admin tools, security and global performance review (read-only, partial)

> System page: [[systems/admin-and-security]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1. Overview
- Counts: 1982 Script, 682 LocalScript, 1385 ModuleScript; ~344,983 BaseParts under Workspace; StreamingEnabled = true.
- 1047 RemoteEvent/RemoteFunction instances: ServerStorage 553, ReplicatedStorage 339, ServerScriptService 93, StarterGui 27, StarterPlayer 18, StarterPack 13, Workspace 3. Many are per-tool/per-jutsu copies, so a full per-handler audit was NOT done. Only the admin remotes were read line by line.
- Admin: ServerScriptService.DevStuff has ErrorLogger (disabled), ErrorLogger.GiveCoolGui (disabled), RankDummies, AntiESP, DeveloperProducts, ModGuiHandler. Workspace.Adonis_Loader is present and enabled (Loader + Dropper).

## 2. Remote audit
| Remote | Handler | Validated? | Risk |
|---|---|---|---|
| ModGui.SetStat / AddStat / RemoveStat / Wipe / Teleport / LoadCharacter / Rejuvenate / SpawnDummy / SetWeapon / GetStat / GetStats / GetWeapons / GetUptime / GetHeartbeat | ServerScriptService.DevStuff.ModGuiHandler.giveGui (per-player clone) | Yes: each handler checks firingPlayer == owner, else Kick. SetWeapon also checks the name against a whitelist, that the tool exists, and give is a bool. SetStat checks Instance and string types and caps Rank at 24. | Medium-High: powerful (stat set, wipe), but only reachable by whitelisted players. |
| AddStat | same | Partial: addName is not type-checked or length-limited. selectedStat is an arbitrary child name. | Low (admin only) |
| SetStat on StringValue | same | Only blocks values that look like "[...]"; otherwise arbitrary strings go in. | Low (admin only) |
| Input.Dash/Sprint/WallJump/Crouch/Fall/TreeJump/Walk/Toggle | StarterCharacterScripts.Input | Not audited. Dash.Script has an anti-Synapse check that sends a webhook. | Unknown |
| Combat V2 Light/Heavy/Block/Sub/Push | StarterPack.Combat V2 | Not audited | Unknown (damage) |
| Grip.Grip / Carry / Loot | StarterPack.Grip | Not audited. Loot is high-risk if it trusts the client's target. | Unknown, flag |
| StarterGui MainHandler.Drop / ToEco | StarterGui.Main...Money | Not audited (money) | Flag HIGH to check |
| NpcDialogue.DialogueHandler.* (NewLife, ClanReroll, ~20 *Training events) | server NPC handlers | Not audited (unlock styles, reroll clans) | Flag HIGH to check |
| ReplicatedStorage.Remotes.SelfDamage, Erase, Freeze, Misogi, FinishJob, StatChanged, GetStat, RespawnEvent, PermadeathEvent, TrainingRock/Target, BingoMission | various | Not audited | Flag HIGH to check (names suggest damage, stat, job-reward and respawn) |
| PartySystem.Remotes.* (CreateParty, SendRequest, KickRequest, QueueMission) | PartySystem | Not audited | Medium |
| StarterGui.Main.ServerInfo.LocalScript.Kick and TopBar.LeaveGame.log | client-side remotes | Not audited | Check that the server handler cannot be used to kick other players |
| Cosmetic and FX remotes (ServerFX, JutsuFX, ClientTween, PlayLocalSound, Notify, Distort, CreateLightning ...) | mostly server to client | N/A | Low, but any remote with a server OnServerEvent should be rate-limited |

Pattern to look for: handlers that take (player, target, amount) from the client and apply it. Run `script_grep "OnServerEvent"` and `"OnServerInvoke"` per top-level folder for the next pass.

## 3. Backdoor and suspicious findings
- **require(14791768057) in ServerScriptService.globvariables ~line 1321-1323** (`StunMod`, called immediately as `StunModule()`). This runs a third-party module with full server authority. It cannot be inspected from here. HIGH risk. Verify the asset owner (it should be you or a trusted group) or replace it with a local copy.
- **Workspace.Adonis_Loader** is enabled. Adonis is legitimate, but check it is the official version and that its Settings admin list is not unexpected. The Loader/Dropper scripts are normal Adonis names.
- Not found: loadstring (no hits), other `require(<number>)` patterns (no hits for "require(1"). Name searches for "eclipse", "spoof" and "backdoor" found nothing. Run `script_grep "getfenv"` and `"HttpService:GetAsync"` for the next pass.
- **Webhook URLs hard-coded** (full secrets, rotate them if the place is ever shared or copied). Locations: DevStuff.ModGuiHandler (line 3), ServerScriptService.CleanUp (169), Collector (1), FarsAutopd (6), StarterPack.Grip.Grip.Script (479, 561), StarterPlayer.StarterCharacterScripts.MiscHandler (9-11, 183), MiscHandler.Script (6), MiscHandlerBROKEN and its Script, Input.Dash.Script (3), plus more past the 50-hit cap. The MiscHandler URLs are in LocalScripts that replicate to clients, so exploiters can read them and spam your Discord. The same `require(game.ServerScriptService...)` in a client script would also fail at runtime.
- Dead or duplicate code: MiscHandlerBROKEN (about 2700 lines) is still in StarterCharacterScripts and is cloned into every character.
- Several dev tools are active by design (SpawnDummy, Wipe).

## 4. Whitelists and bans
- ModGuiHandler.whitelist is **name-based** (8 names: Comet_Arts, TychoRequiem, Clutch_Unbound, Vlurtss, evilslack, hezhapo, SonChrisBTW, 11100life). Roblox names can be changed, and a released name can be claimed by someone else. Switch to UserId.
- CMWhitelist, wl2 and TestServer are empty. The TestServer branch is keyed by UserId but is gated by PlaceId == 7696257661 or Studio.
- `RunService:IsStudio()` grants the panel to everyone in Studio. That is fine in Studio and inert in live servers.
- Admin actions are webhook-logged ("I-Spy") for SetStat/AddStat/RemoveStat/SetWeapon but not for Wipe, Teleport, LoadCharacter or SpawnDummy. Wipe has no confirmation or log.
- Ban system: I did not locate a dedicated ban script (not checked in depth). Adonis may handle bans.

## 5. Performance hot spots
- **345k parts with StreamingEnabled** is the main cost. Check for unanchored and CanCollide/CanTouch/CastShadow parts on decor. Use MeshParts or unions to merge small decor.
- `while true do` appears in 50+ scripts (search capped at 50). Notable: 13+ copies of `...Light.AirComboVel.Script` under CombatFunctions (each weapon has one, line 1 `while true do`), ReplicatedStorage.KabutoArm/Head/Torso scripts, StarterCharacterScripts.Client (about 8 loops), MiscHandler and AppearanceHandler loops, ServerScriptService.DataStore.PlayerData:618, PlayerInteraction.Position:150, ServerEvents:43. I did not check whether each loop has a wait. Check these first.
- Per-character duplication: AppearanceHandler (about 1700+ lines), MiscHandler (about 2900), MiscHandlerBROKEN (about 2800), Client (2000+) and Input all re-run on every respawn.
- 1982 server Scripts is high. Many are probably per-tool/per-jutsu scripts, each with its own thread. Convert to ModuleScripts driven by a single dispatcher.
- I did not count Heartbeat/RenderStepped connections.

## 6. Recommendations (priority order)
1. Audit or remove `require(14791768057)` in globvariables.
2. Move webhook URLs to a server-only module (ServerStorage/ServerScriptService) and delete them from client-replicated scripts (MiscHandler and others). Rotate the leaked ones.
3. Finish the remote audit for HIGH items: money Drop/ToEco, NewLife/ClanReroll, SelfDamage, FinishJob, Loot, Kick, Training events. Add per-remote type checks, distance and cooldown checks, and rate limiting.
4. Switch the admin whitelist to UserIds. Add webhook logs for Wipe/Teleport, and a confirmation step for Wipe.
5. Delete MiscHandlerBROKEN and duplicate scripts. Check every `while true do` for a wait.
6. Reduce part count and the per-weapon AirComboVel scripts.
7. Confirm Adonis is the official version, or remove it if unused.
