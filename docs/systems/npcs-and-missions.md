---
tags: [system]
status: current
updated: 2026-12-20
---
# NPCs and Missions

> Status: Mostly broken. No dialog NPC is usable, only about 4-5 of 19 missions can run, and one error can stop the whole mission queue. Last updated 2026-12-20. Source: [[reviews/npcs-and-missions-review]].
>
> **Newer than this page:** [[bounty-combat-log]] · [[hunts-training-cleanup]] · [[owner-decisions-hunts]]

## What it does
Players take missions from boards in each village, alone (F rank) or in parties that queue against another party. There is a bounty system and a Bingo Book of the most notorious players, plus timed world events and a village conquest mode. Dialog NPCs (Bounty Hunter, Hagoromo) are meant to give choices and rewards.

## How it works
| Piece | Where | Role |
|---|---|---|
| Dialog | `ServerScriptService.DialogMain` (l.8-49) | Adds click detectors to NPC models named like modules in `ServerStorage.Dialogs` |
| Mission queue | `ServerScriptService.PlayerInteraction.MissionQueueSystem` | Boards in `Workspace.MissionBoard` (`:322`); F rank starts at once; E-C queue and pair two parties of equal rank from different villages (`queueChanged` `:58`, polled every 1 s `:449`) |
| Missions | `ServerStorage.Missions` (19 modules + folders D/F/E/Enemy/Exclusives) | The mission content |
| Reward tables | `MissionQueueSystem:33-36` | F: Trash, Water, Litter. E: Antenna, Forest. D: Dojo. C: Subdue |
| Bounty | `ServerScriptService.BountyHandler`, remote `ReplicatedStorage.FetchBountyTarget` (GET, GETLEGEND, ACCEPT) | Player-target bounties |
| Bingo Book | `PlayerInteraction.BingoBook.BingoDataHandler`, remote `Remotes.BingoMission` (`:380`) | Top 5 notorious players, shared across servers; starts an assassinate mission |
| Events | `GlobalEvents.EventSpawnHandler` | Picks an event every 1200-1600 s; see [[economy]] (Merchant is the only one and it is broken) |
| Conquest | `Conquest_Manager`, `ConquestModule` | `ConquestScript`, `StarterPack.Conquest` and the timer script are all disabled |
| Kill bricks | `MissionQueueSystem:366-447` | War-combat death and permadeath chance |

Workspace currently has only `NPCS.SurgeryTrainer` and no `NPCS.Dialog` folder; `ServerStorage.Dialogs` holds only "Bounty Hunter" and "Hagoromo". So `DialogMain` exits at start.

## Data it uses
- Party `Rank`, `Village`, `Title`, `Anbu`, `MissionExperience` (training costs 100).
- Notoriety, saved in the `Bounties3` store.
- `BountyTarget` value on each player.

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Kill-brick permadeath wipe uses the wrong variable, so it wipes nobody (`MissionQueueSystem:430`) | P1 | Open |
| 2 | Bingo mission looks up the player with a name instead of a number, so it may never start (`BingoDataHandler:385`) | P1 | Open, strongly suspected |
| 3 | `queueChanged` has no error guard; a nil party, dead player, rank B or missing mission kills the queue loop until restart (`:84,114,128,449`) | P1 | Open |
| 4 | `NPCS.Dialog` missing, so Bounty Hunter and Hagoromo are unreachable (`DialogMain:8`) | P1 | Open |
| 5 | Only Antenna, Forest, Dojo, Subdue (and Litter via F) are reachable; Scroll and Bomb have no reward entry | P1 | Open |
| 6 | Squad PvP queue needs two parties from different villages, so it rarely matches on a small playerbase | P1 | Open |
| 7 | Rank B has no mission table | P1 | Open |
| 8 | Qualification check is inverted (`:225-247`, `:236` always true) | P1 | Open |
| 9 | Dequeue removes the first party, not the leader's (`:50-56`) | P1 | Open |
| 10 | Training deducts 100 XP before it can fail, no refund (`:347-349`) | P1 | Open |
| 11 | Training board blocks players at their OWN village (`:346`), maybe inverted | P1 | Open |
| 12 | Bounty accept pays nothing (rewards switched off); `FetchBountyTarget` fires with a nil target; stats not nil-checked (`BountyHandler:9,28-29,54-73`) | P1 | Open |
| 13 | Event spawn loop dies on the first error | P1 | Open (see [[economy]]) |
| 14 | A hunter who leaves in combat gives the target XP (farming risk, `BingoDataHandler`) | P0 | Open |
| 15 | No rate limits on `FetchBountyTarget`, `BingoMission` (index not checked) | P2 | Open |
| 16 | Mission board has only a 3 s debounce, no range or alive check | P2 | Open |
| 17 | Tweens created without `:Play()` (`:199,213,312,317`); debug prints and name/clan text with no separator in Bingo (`:253,284-305`) | P2 | Open |
| 18 | Echo loop and unprotected publish in Bingo (see [[data-and-saving]]) | P1 | Open |
| 19 | Webhook URLs in mission/bingo code | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`) |

## Overhaul: questions for the owner
- Which of the 19 missions do you want to ship, and which should be deleted?
- Should a PvE fallback start after N seconds when no opposing party is found?
- Where should the Dialog NPCs (Bounty Hunter, Hagoromo) stand, or should they be removed?
- Should bounties pay out, and from where?
- Should kill-brick permadeath (20%) exist in war combat?
- Should Conquest be turned on or deleted?
- What should happen for Rogue players at boards (they currently do not match)?
- The Chunin and Jounin exam places do not exist now and would need remaking. Concept only, not for now.

## Not reviewed yet
Akatsuki Hunt and `AkatsukiOpener`, the `ServerEvents/Events` modules, `Conquest_Manager` inside, boss and raid events, the Bounty Hunter and Hagoromo dialog modules, NPC AI (`SurgeryTrainer`), `TagHumanoidNpc`.

## Related
[[economy]] · [[clans-and-villages]] · [[squads-and-social]] · [[progression]] · [[death-and-lives]] · [[combat]] · [[data-and-saving]]

See also: review [[reviews/npcs-and-missions-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
