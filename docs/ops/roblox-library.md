---
tags: [ops]
status: current
updated: 2026-12-22
---
# Roblox library

1,300+ Roblox how-to notes, kept in `.lihfolk/` so they don't fill Obsidian's search or graph. Agents search them through the `roblox-library` skill. To browse them yourself: Obsidian → Open folder as vault → `.lihfolk/LihFolk Vault V2`.

Kurai's own rules and decisions always win over the library.

## Best notes per topic
| Working on | Library notes |
|---|---|
| Posture combat | Combat Systems Architecture · Teardown - Deepwoken · Client Prediction and Reconciliation for Combat |
| Classes and casting | Ability Kits Architecture · Stance and Charge Moves |
| Jutsu effects | Particle Emitters In Depth · VFX Design Playbook · VFX Performance Budgets and Culling |
| Projectiles | Projectiles and Ballistics |
| Animations | Animation Asset Permissions and Groups · VFX Timing with Animation |
| Bosses and NPCs | NPC AI and Behaviour · Enemy and NPC Animation |
| Regions and towns | Level Design Principles - Flow Sightlines and Landmarks · House Construction Method - Modular Kit Workflow · Zone and Biome Art Direction |
| Streaming | Instance Streaming · StreamingEnabled QA - Forcing Stream-Out to Catch Nil Bugs |
| Academy prologue | Onboarding and FTUE - Tutorials That Keep Players |
| Element odds | Drop Tables Rarity and Pity Systems · RNG Drops and Luck Systems |
| Permadeath and saving | Teardown - Deepwoken · Data Schema Design and Migrations |
| Hidden names | Nametags and Overhead Bars - Cost and Visibility Rules · How Exploits Work - The Client Boundary |
| Remotes | Rate Limiting and Abuse Prevention · Server Authority and Validation |
| Purchases | Developer Products and ProcessReceipt |

## Lead on an open bug (from the library, not tested in Kurai)
**Many `DefaultAnims` fail to load in Studio:** a missing permission also fails in a live server, but silently. So don't count on a live check to clear it. In a playtest, list the ids whose `track.Length` stays 0, then grant or re-upload those under the group.

**New flipbook sheets:** make them exactly 1024 x 1024, because Studio may refuse smaller ones. The current sheets already are.

## Source
[lihfolk-cy/v2-vault](https://github.com/lihfolk-cy/v2-vault), commit 43ba05d, copied 2026-12-22. Notes and code by LihFolk, CC BY 4.0 (`.lihfolk/LICENSE.md`).
Undo: delete `.lihfolk/`, `.ignore`, this page and both `roblox-library` skill folders (`.claude/skills`, `.agents/skills`), then restore the `.bak` files in `archive/vault-backup-2026-12-22/`.

Back to [[Home]] · [[working-in-studio]]
