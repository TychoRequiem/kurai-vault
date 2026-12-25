---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Clans / villages / titles / governance review (read-only, partial: key paths sampled)

> System page: [[systems/clans-and-villages]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1) How it works
- Roll: ServerScriptService.DataStore.Handler:337 calls ClanInfo.chooseClan(player) (ClanInfo:32-45). Village = uniform random of hard-coded {Sand,Mist,Leaf,Cloud,Stone,Whirlpool} (ClanInfo:7/26); clan = uniform random among that village's module children. So odds are per-village equal, NOT per-clan: a clan in a village with few clans is far more likely than one in a village with many. `villageWhitelist` (ClanInfo:28) is empty (hook for forced village by player name).
- ClanInfo builds clanInfo from every child ModuleScript (ClanInfo:11-19), tagging ClanName/Village. getClanInfo errors on unknown clan (:23).
- Reroll product: ServerScriptService.DevStuff.DeveloperProducts:85-160 (id 1268453801) picks random child of ClanInfo (village), then random clan, sets Village/Clan, fixes eyes, wipes skills/skillpoints.
- Titles: EconomyGui.ChangeTitle (ServerScriptService.PlayerInteraction.Economy.EconomyGui:245-277). Kage pays from village Bank. Chain: Academy Student ->(Rank>=3) Genin ->(Rank>=8) Chunin ->(Rank>=14) Special Jounin ->(Rank>=20) Jounin. Chunin cost 1000 if ParticipatedInPrelims. Auto Genin at rank 3 costs 500 (client script MiscHandler:355-359). Exams: ServerScriptService.JouninExams (Special Jounin check :453).
- Kage chair: Workspace.KageChair.Seat.Script:7-17 – title contains "kage" -> fires GiveGui(village); "Advisor"/"Council" gets limited gui; anyone else is ejected via a polling loop.
- Kage powers: RogueVillager (EconomyGui:203-237): a==false exiles to Rogue (Village+Title="Rogue", Anbu=false); a==true recalls a rogue for 10000+500*rank bank, with YesNo prompt. MigrateReq (:366-396) recruits another player to the kage's village, same cost, resets title to Academy Student.
- Rogue: MiscHandler:365 forces Title="Rogue" if village contains Rogue; rogue spawns ClanSpawn.Rogue2..9 (MiscHandler:49-69). Spawns/colours in MiscHandler/AppearanceHandler/KuraiHud (colour table KuraiHud.Handler:131).
- Name/gender picker: no script named "ChooseName" exists in Edit (grep empty) – likely renamed/removed; I could not review it.

## 2) Bugs
- EconomyGui:219 `if not fStats.Village.Value == pStats.HeadbandVillage.Value` – precedence bug (`(not x) == y`, always false) so the village check never blocks; any kage can recall rogues of any headband village. Should be `~=`.
- EconomyGui:209-211,250: playerToRogue/playerToChange not validated (nil/non-Player -> script error; pStats nil -> index error). Same at :371-376 (Character/HumanoidRootPart may be nil, errors, and the WFA folder at :381 leaks if the YesNo invoke errors/player leaves -> "WFA" never removed so target can never be targeted again; :222-223 same).
- EconomyGui:255-256 custom title: price = customPrice but the later whitelist requires a fixed title; custom string never applies yet FilterStringAsync is called per click (yield, no pcall).
- Exile (a==false) checks `pStats.Village.Value == village` but not that the target isn't the kage themself or a fellow kage; a kage can exile another kage of the same village.
- Reroll DeveloperProducts:98-109: village taken from ALL ClanInfo children (may include extra modules beyond the 6 villages list, e.g. Sound) while initial roll uses fixed list -> inconsistent; HeadbandVillage and Title not reset (a Leaf headband with a Sand village). `math.random(1,0)` errors if a village module is empty. `player` nil if user left (:86-88 index error) -> receipt not granted, retries.
- DeveloperProducts:133,146 `a or b or c and d` precedence: Uchiha check only applies to the last term; 1Tomoe on a non-Uchiha only cleared sometimes. Left eye checks compare rightEyeType (:133).
- ClanInfo:26 redefines `villages` (global assignment, harmless but leaky). `getClanInfo` hard-errors; callers on a client (AppearanceHandler:161 requires ServerScriptService from a character script) would fail if it is a LocalScript.
- AppearanceHandler:1155 hard-coded UserId 59316795 for Hoshigaki; :1161 Hyuga needs ClanType>=990. Special-casing in appearance code (should be data).
- Duplicate scripts: MiscHandlerBROKEN, 6+ duplicated KageChair Seat scripts (Workspace.KageChair x6, Map.KageChair) – each fires its own GiveGui on every Seat property change.
- Kage chair loop `repeat wait() do ... until` (Seat.Script:13-16) runs on every `Changed` for non-kage; spam.

## 3) Exploits / trust
- Title advancement logic partly lives in client-side MiscHandler (StarterCharacterScripts): bank deduction & Title set at :355-366. If that is a LocalScript, changes to server-storage values will not replicate/are not authoritative; if it is run server-side via RunContext it is fine, but clones tools from ServerStorage (:1018), which a client cannot do. Verify RunContext; otherwise this is dead/broken code (likely related to the earlier "movement" regressions).
- Kick on mismatch "firingPlayer ~= player" is good (EconomyGui) but ChangeTitle/RogueVillager do NOT verify the firing player actually still is Kage of that village (only that the gui exists for them). If the GUI object persists after leaving the chair or losing title, they keep powers. Re-check title server-side on every action.
- ChangeTitle lets a kage set any player's title and spend village bank repeatedly (cost only checked against Bank, price could go negative if a TitlePrices child is negative). Rank-gates exist (Rank>=N) which helps; no cooldown.
- No rate limit / cooldown on exile -> kage can mass-exile players (griefing, no appeal).
- Client sends `playerToChange` instance; distance is checked only for recall/migrate (100 studs), not for exile/title.
- FilterStringAsync results from a custom title aren't pcall'd -> an HTTP failure errors the handler.
- Webhook url in EconomyGui (:391) is a secret in a server script – fine only if the script isn't exposed (Adonis loader present in Workspace.Adonis_Loader; confirm admin list).

## 4) Performance
- Seat.Script `.Changed` on the whole seat (fires for every property change) and per-seat copies; use GetPropertyChangedSignal("Occupant") and one shared script.
- chooseClan requires village modules on every join (cached by require, fine) but rebuilds tables per call; minor.
- Per-player `while ... wait()` loop in DataStore.Handler:320 for duplicate data cleanup; fine but old `wait()`.
- AppearanceHandler/MiscHandler are huge (~3000 lines) character scripts that rerun on every respawn; duplicated MiscHandlerBROKEN adds clutter (is it Disabled? confirm).

## 5) Design weaknesses & recommendations (priority order)
1. Fix EconomyGui:219 (`~=`) and add nil/validity checks for all RogueVillager/MigrateReq/ChangeTitle args; wrap InvokeClient in pcall and always destroy WFA (use Debris or finally pattern).
2. Re-verify server-side on every kage action that firingPlayer's title contains "kage" and village == gui village; block exiling other kages; add cooldown/limit and log to webhook.
3. Make roll odds explicit: weighted table per clan (rarity) in ClanInfo, shared by initial roll and reroll; make the reroll use the same village list, reset HeadbandVillage, and guard empty modules.
4. Move title/Genin promotion logic out of client MiscHandler to the server (single TitleService); one source of truth for rank thresholds (currently duplicated in EconomyGui:261-265, MissionQueueSystem:46, MiscHandler:229/882/2954, Handler:2239).
5. Replace string.find(title,"kage") with a Kage set lookup (also matches any custom title containing "kage", e.g. a custom title string "kage" — currently custom titles can't be applied but an Advisor-style title could spoof). Titles like "Advisor"/"Council" are substring matched too.
6. Remove duplicated Seat scripts and *BROKEN scripts; remove hard-coded UserId special cases.
7. Locate/restore the name & gender picker (ChooseName not found) and validate names server-side with TextService filtering.
Note: review limited by grep caps; JouninExams, village leaderboard, spawns, chair panel UI were only sampled.
