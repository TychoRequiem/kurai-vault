---
tags: [system]
status: current
updated: 2026-12-20
---
# Death, Lives and Hunger

> Status: Partly broken: the 5-hour life regen never runs, the hourly permadeath event is shaky. Last updated 2026-12-20. Source: [[reviews/death-and-lives-review]]. Partial review.
>
> **Newer than this page:** [[sheath-rest-combattag-fixes]] · [[bounty-combat-log]]

## What it does
Players have a Lives2 count (reset to 4 in several places), lose lives when gripped, and can respawn manually (30 min cooldown). Health and chakra regenerate, spending Hunger. An hourly "Permadeath" event moves everyone to a reserved server for 15 minutes.

## How it works
| Piece | Where | Role |
|---|---|---|
| Hunger | `MiscHandler`:98-117, :1834; HUD `StarterGui.Main.HealthBar.Main.HungerBar.Handler`, `TOGHud.Extras`:23-24 | Hunger only drops when healing (:1901-1924, -0.4 per tick). Skill "Sustained" refills (:1893) |
| Regen | `MiscHandler`:~1885-1930 | Hunger>0.4: HP +Max/65 (Senju/Uzumaki /60), chakra +Max/90; starving: HP Max/400, chakra Max/420 |
| Spawn | `MiscHandler`:1244-1323; `ServerScriptService.SpawnResolver`:7-11 | 30 s ForceField, removed after moving 10 studs |
| Manual respawn | Client `Input`:16-29; server `ServerScriptService.Misc.Respawn`:3-73 | 20 s countdown, cancelled by Combat/Carrying/Executable/Ragdolled/sprint |
| Lives | `DataStore.Handler`:146-147, 797-807, 2217; Grip.Script:409-491 | Lives2 -1 on grip kill |
| Wipe | `Services.WIPE2`:6-91, `DataReset`:93, `DataResetWithReroll`:156 | Called by products and `Dialouge Server Thing` |
| Permadeath | `ServerScriptService.FarsAutopd`:1-100, `ServerStorage.PermaDeath`, `CMD.pd`:12/30 | Hourly event; Remotes.Permadeath true for 900 s |
| Life regen | `ServerScriptService.5hourlives` | +1 life every 5 h (broken) |

## Data it uses
- `Lives`, `Lives2` (reset to 4 at MiscHandler:2939, ThingsForBean:18, Dialouge Server Thing:28), Stats.Hunger, LastTimeRespawned (1800 s), InCombat, `ServerStorage.PermaDeath`.

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Respawn 30 min cooldown was client-only; free respawn to escape capture/duels | P0 | Fixed 2026-12-20 (server check in `Misc.Respawn`, one pending respawn per player) |
| 2 | Respawn "Walk" listener stacked per press (`Respawn`:18) | P1 | Fixed 2026-12-20 |
| 3 | Self-wipe via `DialougeEvent("DataReset")` | P0 | Fixed 2026-12-20 (verified in playtest) |
| 4 | Webhook URL with token in `FarsAutopd`:6 | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`; rotate in Discord) |
| 5 | If MiscHandler is a real LocalScript, lives/hunger/health are client-trusted (unconfirmed) | P0 | Not an issue: MiscHandler is a server Script (checked 2026-12-20) |
| 6 | `5hourlives`:1-2 uses `LocalPlayer` on the server, so +1 life never happens; the increment looks stripped (:9, :464, :468, :491) | P1 | Open |
| 7 | `FarsAutopd`:80 nil index if player left, so teleport back may fail; :87 no pcall; :90 kicks everyone; :55 failure unhandled | P1 | Open |
| 8 | `FarsAutopd`:21 log button is a server `MouseButton1Click` on a cloned GUI, likely never fires | P1 | Open |
| 9 | `Respawn`:4-5 nil character; :56-66 nil spawn errors before LoadCharacter; stamp after LoadCharacter | P1 | Open (only listener leak and cooldown fixed) |
| 10 | `WIPE2`:129,131 undefined `stats`; :8/:20 does nothing if Logs is nil | P1 | Open |
| 11 | `GlobalFunctionHandler`:90,100 `return` aborts the permadeath effect for later players; :78 no nil check | P1 | Open |
| 12 | `MiscHandler`:1288/1293 compares an Instance to "Rogue" (always true); `MiscHandlerBROKEN` duplicate | P1 | Open |
| 13 | Hunger bar divides by `math.huge` MaxValue (MiscHandler:106/117) | P1 | Open |
| 14 | No passive hunger drain, so "starving" is rare; no combat-log punishment | P2 | Open (design) |

## Overhaul: questions for the owner
- Should hunger drain over time, with penalties when starving?
- How should lives come back (every 5 h, offline gap on join, cap of 8)?
- Should the hourly Permadeath event stay, and should leaving in combat be punished?
- Should the spawn ForceField last until the first attack instead of 10 studs of movement?
- What should wipes do when the player is in combat?

## Not reviewed yet
Old-age death, combat logging, TagHumanoid death path, KitchenGui, whether `Dialouge`/`ThingsForBean` remotes validate callers, and the full grep results (capped at 50).

## Related
[[combat]] · [[progression]] · [[data-and-saving]] · [[admin-and-security]] · [[npcs-and-missions]]

See also: review [[reviews/death-and-lives-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
