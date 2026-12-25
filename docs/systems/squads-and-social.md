---
tags: [system]
status: current
updated: 2026-12-20
---
# Squads and Social

> Status: Works, with several party-corruption and invite-griefing bugs. Last updated 2026-12-20. Source: [[reviews/squads-and-social-review]]. Read-only review.
>
> **Newer than this page:** [[build-introductions]] · [[squad-ui]] · [[squad-spam]] · [[y-marker-investigation]] · [[local-chat]]

## What it does
Players form squads of up to 8 (3 during Chunin Exams), only inviting same-village players or mutual allies. Squads show member health/chakra bars, head markers and pings, and are used by missions and exams. A leaderboard lists village, clan, name, title and duty status. There is no trade/give-item system in the scripts reviewed.

## How it works
| Piece | Where | Role |
|---|---|---|
| Server | `ServerScriptService.PlayerInteraction.PartySystem` (410 lines) | CreateParty L20, LeaveParty L57, SendRequest L95, RequestResponse L188, KickRequest L283, PingTeam L359 |
| Party data | `ReplicatedStorage.PartySystem.Parties` | Folders from PartyTemplate/MemberTemplate (IsLeader, Position, Color) |
| Client | `StarterGui.Squads.Squads.Manager` (decompiled) | Buttons, invite box, bars, markers, kick |
| Friendly fire | `AttackService` L31-52 | Skips squadmates only if the jutsu has `Info.NoSquad` |
| Leaderboard | `ServerScriptService.PlayerInteraction.Leaderboard` (47 lines); UI `StarterGui.Leaderboard` | Add/Update/Delete entries |
| Other users | MissionQueueSystem, ChuninExams/JouninExams, BingoDataHandler, `Shared.getNear` | Read parties |
| Carry / chat | `StarterPack.Grip.Carry`, TextChatService phrases | Located only, not audited |

Invites ask the target's client through `InvokeClient` (L163, L248, L318).

## Data it uses
- Party folders in ReplicatedStorage (readable by clients; only server should write — not verified).
- Stats: Title, Village, Clan, OnDuty, Effects.DisplayName.

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Friendly fire is opt-in per jutsu (`NoSquad`); squads can also be abused to avoid hits | P0 | Open |
| 2 | `PingTeam` L359-380: no cooldown, unvalidated position, nil member error | P0 | Open |
| 3 | Invite spam: no cooldown, notifications stack, one pending invite per target by name (L140) blocks others | P0 | Open |
| 4 | `LeaveParty` renumbers before the Mission check (L63-79), corrupting positions/leader | P1 | Open |
| 5 | `KickRequest` L317: no renumber/recolor, no mission/exam guard, `InvokeClient` L318 can hang | P1 | Open |
| 6 | `InvokeClient` on invites (L163) can stall the inviter; failed call leaves the invite locked | P1 | Open |
| 7 | Invites never expire; respawn cancels silently (L277-281) | P1 | Open |
| 8 | `RequestResponse` L208/L253 uses 8, ignoring the Chunin limit of 3 | P1 | Open |
| 9 | `RequestResponse` L197-205 dead code, can return nil with the request stuck; L248 race leaves client UI blank | P1 | Open |
| 10 | Manager nil errors: L106/L107, L169, L173; no initial sync for rejoin | P1 | Open |
| 11 | Manager leaks tween/marker connections on respawn (L136/154, L77, L203-206); error text lands in invite box (L19); debug print L31 | P1 | Open |
| 12 | Leaderboard ghost entry if player leaves in the 5 s wait (L5-6); serial `WaitForChild`; rank missing in Update | P1 | Open |
| 13 | Party code triplicated (L61-80, L214-235, L386-407); AttackService scans all parties per target | P2 | Open |
| 14 | Dead copies: `ServerStorage.BIN.SquadsOld`, `HandlerOld`, `MiscHandlerBROKEN`, `JouninExams` | P2 | Open |

## Overhaul: questions for the owner
- Should squadmates be unhittable by default, with jutsu opting out?
- Should squads give real benefits beyond markers, pings and missions?
- Should invites expire (e.g. 30 s) and be limited per player?
- Should squad changes be blocked mid-mission or mid-exam?
- Do you want trading/giving items between players?

## Not reviewed yet
Grip/Carry server script, chat phrase scripts, and whether anything under PartySystem is client-writable.

## Related
[[combat]] · [[npcs-and-missions]] · [[clans-and-villages]] · [[admin-and-security]]

See also: review [[reviews/squads-and-social-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
