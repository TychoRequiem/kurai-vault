---
tags: [overhaul]
status: current
updated: 2026-12-21
---
# Overhaul roadmap

How the overhaul runs: finish one phase before the next. Within a phase, the owner picks the order. Every fix gets a playtest before it's marked done, and every design change is agreed in [[decisions]] first.

Status key: ✅ done · 🔧 in progress · ⬜ to do · ❓ waiting on the owner · 💤 parked

## Phase 0: cheats and money (before any publish)
| | Item | Page |
|---|---|---|
| ✅ | Drop / Send To Eco can't mint Ryo | [[systems/economy]] |
| ✅ | Hotbar bind remote can't write other saved values | [[systems/data-and-saving]] |
| ✅ | Players can't wipe their own data | [[systems/death-and-lives]] |
| ✅ | Handsign training rate-limited on the server | [[systems/progression]] |
| ✅ | Respawn cooldown enforced on the server | [[systems/death-and-lives]] |
| ✅ | One purchase handler, fixed product list, no double grants | [[systems/economy]] |
| ✅ | Outside module `require(14791768057)` removed | [[systems/admin-and-security]] |
| ✅ | Webhooks in one module (`ServerStorage.Webhooks`) | [[systems/admin-and-security]] |
| ✅ | 3-server kick and ip-api call removed; hidden console backdoor removed | [[systems/admin-and-security]] |
| ✅ | Wallet Swipe trusts the client's amount (fixed 2026-12-20, not playtested: needs 2 players) | [[systems/economy]] |
| ✅ | Hotbar `UpdateHotbar` saves any tool name of any length | [[systems/data-and-saving]] |
| ✅ | Admin list by username → UserIds; `GiveCoolGui` grants any skill ([[admin-userids]]) | [[systems/admin-and-security]] |
| ✅ | Kage actions re-checked on the server ([[kage-checks]]) | [[systems/clans-and-villages]] |
| ✅ | Combat remotes: server cooldown/range/equipped checks ([[combat-guard]]) | [[systems/combat]] |
| ✅ | Jutsu mouse position checked on the server ([[jutsu-mouse-range]]) | [[systems/jutsu]] |
| ✅ | Squad pings and invites rate-limited ([[squad-spam]]) | [[systems/squads-and-social]] |
| ✅ | Bounty: leaving in combat no longer pays the target ([[bounty-combat-log]]) | [[systems/npcs-and-missions]] |
| 🔧 | Audit of the other remotes: dangerous ones fixed, the rest ranked ([[remote-audit-changes]]) | [[systems/admin-and-security]] |
| ❓ | Rotate every webhook in Discord | [[ops/working-in-studio]] |
| 💤 | (Parked by the owner 2026-12-20) HardCode product (tool doesn't exist) and the broken Cosmetic Scroll pickup | [[systems/economy]] |

## Phase 1: broken features players notice
| | Area | Main problems | Page |
|---|---|---|---|
| ⬜ | Progression | Ranks break above 14 / 2,000 XP; Chunin bonus never applies; Special Jounin unreachable | [[systems/progression]] |
| ⬜ | Missions | One error stops all missions; only 5 of 19 reachable; dialog NPCs missing | [[systems/npcs-and-missions]] |
| ⬜ | Jutsu | 31 tree nodes without tools; stuck cooldowns; chakra can go negative | [[systems/jutsu]] |
| ⬜ | Economy | Gourds charge twice; ore selling wrong; event merchant broken | [[systems/economy]] |
| ⬜ | Death & hunger | Hunger never drains; post-wipe teleport never runs; no combat-log penalty | [[systems/death-and-lives]] |
| ⬜ | Squads | Leaving mid-mission corrupts the party; exam size cap ignored | [[systems/squads-and-social]] |
| ⬜ | Clans | Small-village clans far too common; reroll keeps headband/title | [[systems/clans-and-villages]] |

## Phase 2: design projects
- 🔧 Combat: replace ~68 weapon copies with one configurable module. 4 weapons done ([[combat-phase1]]), ~60 to go.
- ⬜ Economy: batch bank/stock writes instead of one data store write per change.
- ⬜ Cleanup: dead duplicate scripts, 235 tool copies, 50+ endless loops.

## Phase 3: world and content
- ✅ Area zones for the new regions ([[zone-names]]).
- ❓ Spawn points with no ground ([[overview]]).
- 🔧 Player menu: built on M, stats display bug open ([[build-player-menu]]).
- ⬜ Boss and VFX work using the reference skills (`.claude/skills/`).
- 💤 Remake the Chunin/Jounin exam places ([[concepts]]).

## Before publishing
Phase 0 done, webhooks rotated, leave-and-rejoin data test, playtest walk of the new regions. Publish with **Shut Down All Servers**.
