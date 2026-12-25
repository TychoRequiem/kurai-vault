---
tags: [system]
status: current
updated: 2026-12-20
---
# Data and Saving

> Status: Rebuilt 2026-12 and working. Hotbar exploit fixed 2026-12-20; several economy and bounty save bugs open. Last updated 2026-12-20. Source: [[reviews/data-and-saving-review]].
>
> **Newer than this page:** [[build-introductions]] · [[build-stats]] · [[HANDOFF]]

## What it does
Every player's progress is saved as one record. Saving is automatic every few minutes, on leaving, and on server shutdown. A lock stops two servers from using the same player at once. Everyone started fresh with the rebuild, and the old stores are never read.

## How it works
| Piece | Where | Role |
|---|---|---|
| Player data | `ServerScriptService.DataStore.PlayerData` (667 lines) | Store "KuraiPlayerData", key `User_<UserId>`, session lock, request limiter |
| Join | `PlayerData:403,193,209-232` | One read-and-lock; waits up to 17 x 4 s for another server's lock; takes it over after that, or at once if older than 30 min |
| Save | `PlayerData:322` | Aborts and kicks if another server took the lock (`:355-358`) |
| Leave | `PlayerData:585` | Retries for up to 55 s |
| Autosave | `PlayerData:617-635` | Every 300 s if changed; lock refreshed every 600 s |
| Shutdown | `PlayerData:637` | Saves everyone, waits up to 25 s |
| Studio | `PlayerData:59-61` | No writes unless `ServerStorage.SaveInStudio` is true |
| Value folders | `ServerScriptService.DataStore.Handler` (~2400 lines) | Builds `ServerStorage.PlayerData/<name>`; every change marks data for saving |
| Hotbar | `ServerScriptService.PlayerInteraction.HotbarSaving` | Saves the slot binds |
| Village data | `PlayerInteraction.Economy.EconomyManager` via Aero `Data` | Bank, taxes, stock; calls limited by `GatedCall` |
| Bingo | `PlayerInteraction.BingoBook.BingoDataHandler` | Bounty table "Bounties3" |
| Server count | `PlayerInteraction.Servers` | 3-server limit and region lookup, both removed 2026-12-20 |

Change note: the review describes the new setup, so this page matches it. Old DataStore2 data, per-stat saving and `ServerStorage.BIN.Datastore` are dead legacy and not used.

## Data it uses
- Record = `{Data, Meta{Lock, SaveCount...}}` per player.
- Old backups are gone; recovery is only through Roblox version history (30 days).
- Hotbar slots `EightSlot`, `NineSlot`, `ZeroSlot`.
- Receipt dedupe store "ProcessedReceipts" (see [[economy]]).

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | `UpdateBind` let a client overwrite any saved string stat (village, title, clan). Now only EightSlot/NineSlot/ZeroSlot, key <= 3 chars, StringValue only (`HotbarSaving:58-92`) | P0 | Fixed 2026-12-20 (playtest verified) |
| 2 | Drop / ToEco negative amounts minted money | P0 | Fixed 2026-12-20 (see [[economy]]) |
| 3 | `HotbarSaving:15-23` `toolName` not checked (any string, any length, could bloat the record toward 4 MB and make saves fail) | P0 | Fixed 2026-12-20 (string, max 60 chars) |
| 4 | Handsign training `won` flag comes from the client, no rate limit; max hand-sign XP in seconds (`Training:51-54`) | P0 | Fixed 2026-12-20 (server rate limit 0.6 s, 60 wins/session) |
| 5 | `UpdateBind` used `FindFirstChild` before the nil check (`HotbarSaving:58-62`) | P1 | Open, probably covered by the rewrite; not re-checked |
| 6 | `Wipe` and `Enemies` share a save key (`EconomyManager:279-286`) | P1 | Open |
| 7 | Publish before Set, unprotected: an error skips the save (`EconomyManager:189-199`) | P1 | Open |
| 8 | Bingo `saveData` can hang forever after one failed publish (`BingoDataHandler:124-141`) | P1 | Open |
| 9 | Bingo server hears its own update, causing flicker and lost edits (`:162-182,59-72`) | P1 | Open |
| 10 | Bingo ignores a failed read and the script dies (`:120`) | P1 | Open |
| 11 | 3-server kick counter went wrong after crashes; ip-api call unprotected and sent the IP over plain HTTP (`Servers:7,21-34,63-117`) | P1 | Fixed 2026-12-20 (both removed) |
| 12 | Shutdown wait of 25 s may not save everyone on a full server; unsaved players lose up to 5 min | P1 | Open |
| 13 | Failed or released profile silently drops changes (`PlayerData:456`) | P2 | Open, only matters if a load fails |
| 14 | Some scripts in StarterCharacterScripts reach into ServerScriptService (`Handler:2279`, `MiscHandler`), which fails on the client | P2 | Open |
| 15 | Many saves and broadcasts per economy change, no batching (see [[economy]]) | P2 | Open |
| 16 | Webhooks hard-coded (`Handler:10-11`) | P0 | Fixed 2026-12-20; rotate in Discord |
| 17 | `ClanInfo` makes an unused data store (`:5`); `FarsAutopd` disabled | P2 | Open, cleanup |

## Overhaul: questions for the owner
- Should there be a backup copy of each player record for rollback?
- How much lost progress is acceptable on a crash (now up to 5 min)?
- Should the shutdown wait be raised to 28 s, skipping players who are already saved?
- Should the village economy move to one record per village?
- Is it fine that everyone started fresh, or should anything be restored?
- Which values should be allowed to change from the client at all?

## Not reviewed yet
The ~50+ other `OnServerEvent` handlers that write saved data (the search stopped at 50), and the internals of `ServerStorage.Aero.Modules.Data`. Items on the test list: rejoin on the same server, lock takeover after killing a server, and publishing with "Shut Down All Servers".

## Related
[[economy]] · [[progression]] · [[death-and-lives]] · [[npcs-and-missions]] · [[admin-and-security]] · [[jutsu]]

See also: review [[reviews/data-and-saving-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
