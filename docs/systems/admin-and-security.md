---
tags: [system]
status: current
updated: 2026-12-20
---
# Admin and Security

> Status: Two backdoor-like findings removed 2026-12-20; the remote audit is unfinished and Wallet Swipe is fixed (not playtested). Last updated 2026-12-20. Source: [[reviews/admin-and-security-review]] and [[reviews/sweep]].
>
> **Newer than this page:** [[admin-userids]] · [[remote-audit-changes]] · [[combat-guard]] · [[kage-checks]] · [[safe-shutdown]]

## What it does
Covers the admin panel for moderators, the Adonis admin loader, secrets such as Discord webhook links, and how safe the game's remotes (client-to-server messages) are. It also notes the biggest performance costs. Remote safety matters most: a client that can send a bad number can often mint money or change stats.

## How it works
| Piece | Where | Role |
|---|---|---|
| Admin panel | `ServerScriptService.DevStuff.ModGuiHandler.giveGui` | Per-player panel: set/add/remove stat, wipe, teleport, spawn dummy, set weapon. Each action checks the sender is the owner, else kicks |
| Admin list | `ModGuiHandler.whitelist` | 8 usernames, name-based (not UserId) |
| Adonis | `Workspace.Adonis_Loader` | Enabled; official version and admin list not confirmed |
| Webhooks | `ServerStorage.Webhooks` | All 29 URLs now in one module (2026-12-20) |
| Console logger | `ServerScriptService.CleanUp` | Kept on purpose by the owner |
| Servers | `PlayerInteraction.Servers`, `.ServerRegion` | Server-count kick and ip-api call removed; region now returns "Unknown" |
| Stun module | `ServerScriptService.globvariables` (~`:1321-1323`) | Used to `require(14791768057)`, a third-party module |
| Receipts | `ServerScriptService.Purchases` | See [[economy]] |

Remote counts: 1047 remotes (ServerStorage 553, ReplicatedStorage 339, ServerScriptService 93, StarterGui 27, StarterPlayer 18, StarterPack 13, Workspace 3). Many are per-tool copies, so only the admin remotes were read line by line. Webhooks go through proxies (webhook.lewisakura.moe etc.). Admin actions are logged to a webhook for SetStat/AddStat/RemoveStat/SetWeapon but not for Wipe, Teleport, LoadCharacter or SpawnDummy.

## Data it uses
- The admin name list (`ModGuiHandler.whitelist`); `CMWhitelist`, `wl2`, `TestServer` are empty (TestServer is gated by PlaceId 7696257661 or Studio).
- In Studio the panel is given to everyone; inert on live servers.
- No dedicated ban script was found; Adonis may handle bans.

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | `require(14791768057)` third-party code with full server power | P0 | Fixed 2026-12-20 (removed). Not verified in combat; check that stun still works |
| 2 | Hidden backdoor in `PlayerInteraction.ServerRegion`: encoded code after spaces that sent developer-console commands to an unknown webhook (found after the sweep) | P0 | Fixed 2026-12-20 (removed, region = "Unknown") |
| 3 | Wallet Swipe trusts a client amount and stacks handlers (`ServerStorage.Tools["Wallet Swipe"].Script:60-64`) | P0 | Fixed 2026-12-20 (one handler per tool, only the swiper can confirm, amount capped at the target's Ryo; not playtested) |
| 4 | Hard-coded webhook URLs, some in client scripts (`MiscHandler` 9-11, 183) that exploiters can read and spam | P0 | Fixed 2026-12-20 (all 29 in `ServerStorage.Webhooks`). Owner must rotate them in Discord |
| 5 | Drop / Send To Eco unchecked amounts | P0 | Fixed 2026-12-20 |
| 6 | Hotbar bind could overwrite saved stats | P0 | Fixed 2026-12-20 |
| 7 | Purchases: competing handlers, no dedupe | P0 | Fixed 2026-12-20 |
| 8 | Remote audit unfinished (HIGH to check: NewLife, ClanReroll, SelfDamage, FinishJob, Loot, Kick, Training events, Combat V2, Grip) | P0 | Open |
| 9 | Admin list is by username, which can change or be claimed by someone else | P0 | Open |
| 10 | No log or confirmation for Wipe, Teleport, LoadCharacter, SpawnDummy | P1 | Open |
| 11 | `AddStat` name and `SetStat` string values are barely checked (admin only) | P2 | Open |
| 12 | `MiscHandlerBROKEN` (~2700 lines) is still cloned into every character | P2 | Open |
| 13 | Adonis not confirmed official | P1 | Open |
| 14 | `ThingsForBean` and `DevStuff.DeveloperProducts` are now stubs, can be deleted | P2 | Open (cleanup) |
| 15 | 345k parts under streaming; 50+ `while true do` loops (13+ AirComboVel copies, KabutoArm/Head/Torso, `Client`, `MiscHandler`, `AppearanceHandler`, `PlayerData:618`, `Position:150`, `ServerEvents:43`) not checked for waits | P2 | Open |
| 16 | 1982 server scripts, many per tool/jutsu; per-character scripts (~2000-2900 lines) rerun every respawn | P2 | Open |

Sweep result: no other backdoor found (no loadstring, getfenv, GetObjects, base64, or other numeric `require`). Informational: exam places `ChuninExams:483` (11990496473) and `JouninExams:483` (6498421918) teleport to other places, so confirm you own them. `LoadAsset` calls in appearance and haircut scripts load ids from data (low risk unless a client controls the id; not checked). Hard-coded UserIds in `AppearanceHandler:904/1590` and `MiscHandler:130` are cosmetic. A few small scripts (Cape "Test"/capeIdle, KageChair Seat) were not read line by line.

## Overhaul: questions for the owner
- Have you rotated the Discord webhooks yet?
- Who should be admin, and can the list use UserIds?
- Should Wipe need a confirmation and a log entry?
- Do you want Adonis kept, replaced, or removed?
- Should the exam places (Chunin/Jounin) be rebuilt or dropped?
- Do you want a proper ban system?
- Do you want a big cleanup of duplicate and per-weapon scripts?

## Not reviewed yet
Most of the 1047 remotes (Input, Combat V2, Grip, PartySystem, NpcDialogue events, SelfDamage, Erase, Freeze, Misogi, FinishJob, RespawnEvent, PermadeathEvent), the `StarterGui` kick remotes, ban handling, Heartbeat/RenderStepped connection counts. Next-pass searches suggested: `OnServerEvent`, `OnServerInvoke`, `getfenv`, `HttpService:GetAsync`.

## Related
[[economy]] · [[data-and-saving]] · [[combat]] · [[jutsu]] · [[squads-and-social]] · [[clans-and-villages]] · [[npcs-and-missions]]

See also: review [[reviews/admin-and-security-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
