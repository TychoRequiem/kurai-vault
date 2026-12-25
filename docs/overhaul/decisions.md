---
tags: [overhaul]
status: current
updated: 2026-12-21
---
# Decisions

The owner's calls on how the game should work. Add a line when a decision is made; never delete old ones, mark them replaced.

## Made
| Date | Decision |
|---|---|
| 2026-12 | Player data fully replaced: everyone starts fresh, old stores are never read. |
| 2026-12 | Use the game's own systems (WIPE etc.) instead of raw data store edits. |
| 2026-12 | UI follows the TOG look; TOG images and visual values allowed, TOG scripts/webhooks/Adonis/anti-DDoS code not. |
| 2026-12 | Lighting stays as restored from Version 581; never cleared without asking. *(Replaced 2026-12-22)* |
| 2026-12-20 | Keep the `CleanUp` console logger (staff log to the game's own webhook). |
| 2026-12-20 | The Chunin/Jounin exam places will be remade later, not now ([[concepts]]). |
| 2026-12-20 | Handsign training: server rate limit instead of a full server-run minigame (for now). |
| 2026-12-20 | Conquest mode stays off for now. |
| 2026-12-20 | Delete the never-run legacy `StarterCharacterScripts.Client`. |
| 2026-12-20 | `StreamingTargetRadius` 3000 → 2000. |
| 2026-12-20 | Name picker: make it testable in Studio and fix the "name but no gender" lock. |
| 2026-12-22 | Lighting may be changed. Back it up first and never clear it. |

## Owner's vision: the player journey (2026-12-21, in chat)
1. **Academy student.** The prologue: lessons, training and exams. It's the tutorial, the class decision and the character's backstory in one. Safe, unless something like a village attack happens. There is an explicit class pick.
2. **Genin.** Missions in nearby areas and slightly outside the village borders.
3. **Chunin exam.** The first real milestone. One in-game year is 4 real days (aging and seasons exist); each year one village hosts the exam. A scroll stage and a duel stage, with a total score deciding who passes.
4. **After Chunin** (picked 2026-12-21): **specialise** (a role taught in the world: medic corps, black ops, sensor, sealing), **lead a squad** (chunin lead genin; becoming jonin means training students who pass their own exam) and **village power** (villages compete, seasonal wars, a Kage seat that can be lost). Details still to plan.
5. **Exam entry:** earned with enough completed missions and a squad. Failing means waiting for next year's exam (4 days).
6. **Death:** full permadeath. Limited lives, then a new character starts with nothing.
7. **Still open:** how long the academy takes.

8. **World:** the whole map gets a new art style, split into areas. No world map: players walk to nearby areas (owner, 2026-12-21). Villages keep short plain names (Leaf, Cloud, Sand...), with Kurai's own designs. Plan: [[regions]].

## Waiting on the owner
- 💤 Parked by the owner (2026-12-20): HardCode product (1226991600) and the Cosmetic Scroll pickup error.
- Spawn points with no ground (Waterfall, Otsutsuki, Hatake, Akatsuki): intended sky islands, or move them?

## Per-system design questions
Each system page ends with "Overhaul: questions for the owner". Go through them when that system's phase comes up:
[[systems/combat]] · [[systems/jutsu]] · [[systems/progression]] · [[systems/death-and-lives]] · [[systems/squads-and-social]] · [[systems/economy]] · [[systems/clans-and-villages]] · [[systems/npcs-and-missions]] · [[systems/data-and-saving]] · [[systems/admin-and-security]]
