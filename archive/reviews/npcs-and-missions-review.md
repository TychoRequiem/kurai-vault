---
tags: [review]
status: snapshot
updated: 2026-12-19
---
# NPCs / Dialogue / Missions / Bounties / Events review (read-only, scripts read: BountyHandler, MissionQueueSystem, DialogMain, BingoDataHandler, EventSpawnHandler; others only listed)

> System page: [[systems/npcs-and-missions]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1. How it works
- Dialog NPCs: ServerScriptService.DialogMain (l.8-49) scans workspace.NPCS.Dialog (waits 15 s, else disables), adds a ClickDetector (8 studs) per Model whose name matches a ModuleScript in ServerStorage.Dialogs, clones ServerStorage.Dialog UI + module into PlayerGui. Client: StarterGui.DialogueSetup / DialogueService / NpcDialogue.DialogueHandler. Tag "InteractingDialog" on the character; StopDialog remote clears it (l.52).
- Actual content: workspace.NPCS currently has ONLY SurgeryTrainer (no `Dialog` folder), and ServerStorage.Dialogs has only "Bounty Hunter" and "Hagoromo". So DialogMain currently exits ("Skipped") and NO dialog NPC is usable.
- Missions: ServerScriptService.PlayerInteraction.MissionQueueSystem. Boards in workspace.MissionBoard (ClickDetector on parts named "Click", l.322) -> `a(player, rank)` (l.191). F rank = solo/party mission started immediately; E-C ranks = party queues, `queueChanged` (l.58) pairs two parties of same rank/different village for squad PvP missions, polled every 1 s (l.449).
- 19 mission ModuleScripts in ServerStorage.Missions (Water, Supplies, Subdue, Scroll, Rats, Pizza, Pixel, Pig, Litter, Letter, Headband, Forest, Escort, Dojo, Cart, Bomb, Assassinate, Antenna, Trash) + folders D/F/E/Enemy/Exclusives.
- Reward tables l.33-36: only F{Trash,Water,Litter}, E{Antenna,Forest}, D{Dojo}, C{Subdue}. Roster `missions` (l.38) = Antenna, Forest, Dojo, Scroll, Subdue, Bomb. Hence the "5 of 19 runnable" finding is confirmed: only Antenna, Forest, Dojo, Subdue are reachable in the queue; Litter via F path (Trash is explicitly overwritten to {"Litter"}, l.278-289). Scroll/Bomb are in the roster but have no reward-table entry.
- Bounty (player target): ServerScriptService.BountyHandler. Remote ReplicatedStorage.FetchBountyTarget: GET / GETLEGEND / ACCEPT.
- Bingo Book (notoriety): PlayerInteraction.BingoBook.BingoDataHandler: top-5 list persisted via Aero Data ("Bounties3"), synced across servers via MessagingService; BingoBoard click opens GUI; `Remotes.BingoMission` (l.380) starts an assassinate mission against a listed online player.
- Events: GlobalEvents.EventSpawnHandler picks a random module from PlayerInteraction.ServerEvents.Events every 1200-1600 s (`require(Event).spawn()`).
- Conquest: ServerScriptService.Conquest_Manager/ConquestModule (modules), ConquestScript + StarterPack.Conquest + the `RunService` timer script are all DISABLED. Akatsuki: PlayerInteraction.Akatsuki / AkatsukiOpener (not reviewed in depth).

## 2. Bugs
- DialogMain l.8: required folder workspace.NPCS.Dialog does not exist; Bounty Hunter / Hagoromo dialogs are dead. Probably NPCs were deleted or moved. Fix: restore/rebuild NPC models named exactly like the dialog modules.
- MissionQueueSystem l.84: `tab` is nil for rank B/other -> `tab[mission]` errors ("attempt to index nil") inside queueChanged, which runs every second in an unprotected while-loop (l.449) -> a single error KILLS the whole queue loop forever (script thread dies). Same for any missing `Missions[mission]` child (l.84, Scroll/Bomb have modules but `Active` value may be missing).
- l.50-56 `removeNil` is a global function defined AFTER its use in the Event handler (l.13-26): works at runtime but the handler returns from an event (return value ignored) and "UnQueued" never reaches anyone; it also dequeues the FIRST queued party, not the leader's (loop returns on first iteration).
- l.114: `Character.Effects` indexed without guard; a queued player who is dead/respawning/left (game.Players[v.Name] errors) crashes queueChanged -> loop dies. Also squadLeader1/2 may be nil (l.128) -> error.
- l.128: only party `Rank` equality is checked; the check `squad1.Rank.Value ~= squad2.Rank.Value` is OK, but mission chosen by squad1's rank only; squad2 members need not satisfy the same rank.
- l.153 `delay(v, queueChanged)`: v is the cooldown number from missionchooser but `v` is shadowed inside later loops (l.157, 164 use `v` as loop var only inside loops, OK) - fragile, mission "Active" flag is never set here (relies on mission module).
- l.225-247 qualification logic is inverted/convoluted: sets `canrun = true` when someone is mismatched and then shows "under/overqualified" - works by accident; l.236 `~= "Academy Student" or ~= "Genin"` is always true (should be `and`). Rank B (var 5) has no mission table at all (queues forever, then crashes l.84).
- l.199, 213, 312, 317: TweenService:Create(...) without :Play() - text never fades, only Debris removal.
- l.278-289: dead code - Litter-only for all sizes; "Trash" (4+ players) mission can never be chosen; l.294 per-village lock on Missions[...] via Debris 250 s: a village can start only one F mission per 250 s even if the mission failed instantly.
- l.328: board village check uses `v.Parent.Parent.Name` vs Village; for "Rogue" players boards don't match. Training board l.346: `Village == board name and ~= Rogue -> return` (inverted? players can't train at their OWN village board).
- l.347-349: MissionExperience 100 is deducted BEFORE the training Begin() can fail; no refund.
- l.366-447: Kill_Brick handler iterates `workspace.Map:GetChildren()` once -> bricks added later/nested are missed; `wipeModule.Wipe(game.Players:GetPlayerFromCharacter(v), true)` at l.430 uses `v` (a leftover loop variable = last Inventory item, an Instance) not the character -> GetPlayerFromCharacter(item) returns nil -> Wipe(nil) errors or wipes nobody; the intended 20% permadeath on kill-brick-in-war-combat is broken. Also l.427 `_G.AddWarXP` may be nil.
- l.421: JSONDecode of `Warred.Value` assumed valid and `Villages[stat.Village.Value]` may not exist (Rogue) -> errors mid-death after items already destroyed.
- BountyHandler l.9: `#List == 1 then return` -> `FetchBountyTarget:FireClient` still fires with nil target; l.28-29 `PlayerData:FindFirstChild(v.Name)` unguarded (stats nil -> error for players still loading) -> GETLEGEND crashes for everyone if one player has no stats yet; `Rank.Value > 1` compares... Rank is numeric elsewhere but MissionQueueSystem uses Rank.Value as letter string "F/E/D" for PARTY rank (different object, ok).
- BountyHandler l.54-73: ACCEPT: if target left, `Target.Character` nil path fine, but if target Player object is stale (nil) `Player["BountyTarget"].Value = nil`; Died handler only clears when target dies; no reward is paid anywhere here (rewards "switched off"); `BountyTarget` ObjectValue created in PlayerAdded but players already present at script start have none (`Player["BountyTarget"]` errors in Studio/late script start). `PlayerRemoving` l.96 `Target[Name]` indexes a Player with a name string - meaningless (errors if Target is Player, returns nil child; harmless but wrong), and `PLR["BountyTarget"]` unguarded.
- BingoDataHandler l.284-305 `updateBountyPosition`: leaves 4 `print("n1..n3")` debug prints; logic overwrites list[pos] in the ordered list then shifts using a stale cache; a player entering rank 1 replaces entry and shifts down, but the last element is then overwritten (OK) - but for equal values duplicates can occur (a player may appear twice because the "already in list" check at l.314 runs only on property change). `getOrderedBountiesTbl` (l.267) is O(n^2) and `list[highestIndex]=nil` leaves holes while iterating with pairs (works only because of fixed `for i=1,#list`).
- l.253: `Name .. (Clan or "???")`: concatenates name and clan with no separator ("Naruto???").
- l.423, 430: `targetStats.Rank.Value/24` - if Rank is a string (letter) -> arithmetic error; target may be dead/left between l.385 and l.423 (nil stats).
- l.385: `GetPlayerByUserId(plrId)` where plrId is a string name (Name is a string) -> must be a number: GetPlayerByUserId("123") returns nil in many cases (strict number) -> bingo assassinate mission may never start. (Strongly suspect; convert with tonumber.)
- l.58-72 / 162-182: MessagingService:SubscribeAsync is called per addValue/addTableValue (fine), but `BINGO_TABLE_UPDATE` echoes back to the publishing server too; `dontSave` plus `wait(4)` makes concurrent edits lossy. Echo -> ClearAllChildren -> rebuild loop is possible between two servers (ping-pong for ~4 s windows).

## 3. Exploits / trust
- BountyHandler FetchBountyTarget: no rate limit; GET/GETLEGEND/ACCEPT trusted from client; ACCEPT does not verify the player actually asked within a window or that the target is still valid; client can spam to enumerate legends (fires target Player objects). Low severity.
- BingoMission remote (l.380): client sends `num` (index). Not validated as number/integer (`pList[num]` with a table/NaN is harmless but spammable). Missing checks: not in combat, village/relationship, safe zones; a solo player gets `OnMission` folder (client-creatable? it's a Folder under Player, server-owned - fine). Leader cannot be exploited to gift XP: target XP is paid on target win only (l.556), but the mission-ending condition `PlayerRemoving` of a participant while InCombat => targetWin: an alt target + alt hunter can farm `xpGainTarget` by hunter leaving in combat. Also gripAdded events from any grip count.
- StopDialog remote: harmless, but the dialog UI/module is cloned and run client-side; dialog modules (ServerStorage.Dialogs) presumably FireServer reward remotes - not reviewed; verify each dialog reward is checked server-side.
- Mission board: 3 s per-player debounce (`CD`) only; `a()` yields with `wait(2.5)` which allows overlapping calls from the same player after the 3 s CD; no check that the player is alive/in range of the board (ClickDetector MaxActivationDistance default 32).
- Training board deducts MissionExperience on the server (good), but Begin() trusts board part names (`v.Parent.Name`) to require arbitrary modules from ServerStorage.Trainings - safe as long as parts are server-only.
- Rank qualification relies on unvalidated `Title`/`Anbu`; fine server-side.

## 4. Performance
- MissionQueueSystem l.449: global loop every second doing multi-level `parties:children()` scans and `game.Players[...]` lookups; fine at 5-10 queued parties, wasteful otherwise. `delay(0.1, queueChanged)` (l.144) plus `delay(v, queueChanged)` (l.153) create recursive re-entry (unbounded chain while 2+ queues exist and one fails the village check, since failed checks `return` without removal but the 1 s loop re-runs).
- BingoDataHandler: `getOrderedBountiesTbl` O(n^2) each call, called from every Notoriety change of every player (l.312); each change also fires `serverData:Set` + MessagingService publish (rate limits: MessagingService 150+60/min per server). Notoriety changes should be debounced.
- Thumbnail fetches (l.255-256) are yielding calls with no pcall; cached 1 h, fine.
- Events: single timer, negligible. DialogMain: one-shot, negligible.

## 5. Design weaknesses and recommendations (priority order)
1. [High] MissionQueueSystem is a single point of failure: wrap `queueChanged` body in pcall/guard the loop, nil-check `tab`, characters, Effects, leaders, rank B. One bad queue entry currently silences ALL missions until server restart.
2. [High] Mission content: only 4-5 of 19 missions are reachable. Decide which to ship; add Scroll/Bomb/Escort/Assassinate/etc. to rank tables, or delete unused modules. Re-enable more F/E missions (solo/PvE) since PvP squad pairing needs 2+ parties of equal rank from DIFFERENT villages - on a small playerbase queues will almost never match. Add a PvE fallback after N seconds.
3. [High] Restore NPCs/dialogs: no `NPCS.Dialog` folder means Bounty Hunter/Hagoromo and any quest givers are unreachable.
4. [High] Fix Kill_Brick wipe bug (l.430) and `GetPlayerByUserId` string/number bug in Bingo mission; decide whether kill-brick permadeath chance is intended (currently silently inert/erroring).
5. [Med] Bounty system: rewards are off, so accepting a bounty has no payoff; either wire payout (server-verified, from grip kill) or hide the Bounty Hunter. Add rate limits + validation on FetchBountyTarget/BingoMission.
6. [Med] Replace `wait/spawn/delay` and add `:Play()` to tweens; centralise the "TextLabel notice" helper.
7. [Med] Conquest: decide - either enable by pointing RunService timer script to `Conquest_Manager` (HANDOFF) with a server-authority review, or delete the dead scripts (ConquestScript, StarterPack.Conquest, ConquestModule) to cut confusion.
8. [Low] Bingo book: remove debug prints, fix name/clan concatenation, debounce notoriety writes, avoid MessagingService echo loops (tag publisher JobId).
9. Not covered (time-boxed, low-cost review): Akatsuki Hunt / AkatsukiOpener, ServerEvents/Events modules, Conquest_Manager internals, boss/raid events, Bounty Hunter / Hagoromo dialog modules, NPC AI (workspace.NPCS.SurgeryTrainer.NPC) and TagHumanoidNpc.
