---
tags: [system]
status: current
updated: 2026-12-20
---
# Clans and Villages

> Status: Works, but kage powers and the clan roll have open P0/P1 bugs. Review was partial. Last updated 2026-12-20. Source: [[reviews/clans-and-villages-review]].
>
> **Newer than this page:** [[kage-checks]] · [[hagoromo-chinoike-removed]] · [[clothing-overhaul]]

## What it does
A new player is randomly given a village and a clan. Villages have a Kage who can change titles, exile players to Rogue, recall rogues and recruit players, paying from the village Bank. Titles climb Academy Student, Genin, Chunin, Special Jounin, Jounin by Rank. A clan reroll can be bought with Robux.

## How it works
| Piece | Where | Role |
|---|---|---|
| Clan roll | `ServerScriptService.DataStore.Handler:337` calling `ClanInfo.chooseClan` (`ClanInfo:32-45`) | Picks village from {Sand, Mist, Leaf, Cloud, Stone, Whirlpool} (`ClanInfo:7/26`), then a clan in it |
| Clan data | `ClanInfo` child ModuleScripts (`:11-19`) | One module per clan |
| Reroll product | now in `ServerScriptService.Purchases` | Uses `clanModule.chooseClan` (was `DeveloperProducts:85-160`) |
| Titles | `ServerScriptService.PlayerInteraction.Economy.EconomyGui:245-277` (`ChangeTitle`) | Kage pays from Bank. Rank gates: Genin 3, Chunin 8, Special Jounin 14, Jounin 20 |
| Auto Genin | `StarterPlayer.StarterCharacterScripts.MiscHandler:355-359` | Costs 500 at Rank 3 |
| Exams | `ServerScriptService.JouninExams` (check `:453`), `ChuninExams` | Chunin costs 1000 if `ParticipatedInPrelims` |
| Kage chair | `Workspace.KageChair.Seat.Script:7-17` | Title with "kage" gets the Kage gui; Advisor/Council get a limited one; others are ejected |
| Exile / recall | `EconomyGui:203-237` (`RogueVillager`) | Exile to Rogue; recall costs 10000 + 500 x rank from the Bank |
| Recruit | `EconomyGui:366-396` (`MigrateReq`) | Same cost; resets title to Academy Student |
| Rogue | `MiscHandler:365`, spawns `:49-69` | Rogues get title Rogue and spawn at ClanSpawn.Rogue2..9 |

Odds are equal per village, then equal per clan inside it. A clan in a village with few clans is therefore far more likely than one in a village with many. `villageWhitelist` (`ClanInfo:28`) is empty (a hook to force a village by player name).

## Data it uses
- `Village`, `HeadbandVillage`, `Clan`, `Title`, `Rank`, `Anbu`, `ParticipatedInPrelims`.
- Village `Bank` (see [[economy]]) and the title price list (`TitlePrices`).

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Kage actions do not re-check that the sender is still Kage of that village; the gui may persist after leaving the chair | P0 | Open |
| 2 | Title chain: `ChangeTitle` has no cooldown; a negative `TitlePrices` value could add Bank money | P0 | Open |
| 3 | Exile has no cooldown, can target the Kage themself or another Kage; distance checked only for recall and recruit | P1 | Open |
| 4 | `EconomyGui:219` uses `not a == b`, so the village check never blocks (any Kage can recall rogues of any headband village) | P1 | Open |
| 5 | Target arguments not validated in `RogueVillager`, `MigrateReq`, `ChangeTitle` (`EconomyGui:209-211,250,371-376`) | P1 | Open |
| 6 | "WFA" marker is left behind if the prompt errors or the player leaves (`EconomyGui:222-223,381`), so that target can never be targeted again | P1 | Open |
| 7 | Custom title never applies, and the text filter call has no error protection (`EconomyGui:255-256`) | P2 | Open |
| 8 | Reroll used a different village list from the first roll and did not reset HeadbandVillage or Title | P1 | Likely fixed by the new `chooseClan`-based reroll (2026-12-20); not re-checked |
| 9 | Eye checks used `a or b or c and d` precedence (old reroll `DeveloperProducts:133,146`) | P1 | Old code is now a stub; not re-checked |
| 10 | Title and Genin promotion logic partly sits in a client script (`MiscHandler:355-366`); may be dead if not server-run | P1 | Open, needs checking |
| 11 | Rank thresholds are copied in several places (`EconomyGui:261-265`, `MissionQueueSystem:46`, `MiscHandler:229/882/2954`, `Handler:2239`) | P2 | Open |
| 12 | "kage"/"Advisor"/"Council" matched as text, could be spoofed by a title containing it | P2 | Open |
| 13 | 6+ duplicate `KageChair` Seat scripts, `MiscHandlerBROKEN` | P2 | Open |
| 14 | Hard-coded UserIds in appearance code (`AppearanceHandler:1155,1161`) | P2 | Open |
| 15 | Name and gender picker (`ChooseName`) not found | P1 | Open, unclear if removed |
| 16 | Webhook URL in `EconomyGui:391` | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`); rotate in Discord |

## Overhaul: questions for the owner
- Should clan odds be weighted by rarity instead of equal per village?
- Should a Kage be able to exile another Kage, and with what cooldown or limit?
- Should the clan reroll also change the village, or only the clan?
- Should the Chunin and Jounin exam places be remade? (You said you do not have them now; this is a concept for later, not part of the current work.)
- Should titles and promotions move to one server-side title system?
- Is the name and gender picker meant to exist?
- Should special-case clan rules (Hoshigaki, Hyuga) live in data instead of code?

## Not reviewed yet
`JouninExams` and `ChuninExams` in depth, village leaderboard, spawns, the chair panel UI. The review was limited by search caps.

## Related
[[economy]] · [[progression]] · [[npcs-and-missions]] · [[squads-and-social]] · [[data-and-saving]] · [[admin-and-security]]

See also: review [[reviews/clans-and-villages-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
