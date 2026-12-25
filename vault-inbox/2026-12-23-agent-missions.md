---
tags: [missions, leaf, sand, mist, names]
---
# Missions in the new villages (2026-12-23)

![[missions-2026-12-23.jpg]]

**How it works now.** `ServerStorage.Missions.KuraiMissionSpots` reads `Workspace.KuraiMissionSpots.<Mission>.<Set>.<Point>`. No complete set on solid ground = not on the board. It also cleans up if a mission breaks. List per mission: `world-art/missions-2026-12-23.csv`. Rebuild tools: `world-art/missions/`, Leaf table `world-art/leaf/mission-spots-leaf.luau` (already built).

**Saved, not published:** main v944, Sand v96, Mist v56, Leaf v122. Undo: scripts `KuraiCombatOld.<Name>_missions_2026-12-23`; old spots and modern bins `KuraiCombatOld.MissionParts_missions_2026-12-23` (villages).
**Packages that need a new version:** Missions, PlayerInteraction, AreaGui, Main, Leaderboard. `ReplicatedStorage.Location` is not a package. The villages still have the older MissionQueueSystem and Combat.test; both versions are patched.

**Tested:** all 15 missions with stand-in players in Sand (finish, time out; leaving and dying on part of them), all passed. Mist and Leaf run the same mission code (checksums compared) on spots checked for ground, space and a path from the board. No playtest, so no real pay, animations or screens seen.

**Old bugs fixed:** Subdue winner not paid; Dojo and Subdue ended at the first one down; Antenna, Forest, Escort and Bomb ran once per server; one error stopped the queue for good; errors in Trash, Letter, Pig, Pizza and Bomb.

## Playtest
| Step | Expected |
|---|---|
| Village board, F, squad of 1 | Litter starts; 4 heaps marked; pays 60 |
| Same, wait it out | Lost; can take it again |
| Two squads of different villages, both E (one may use the board outside the gate) | Signal mast or old tree; one side works, the other stops them |
| Stand at the mast or tree, use the tool | Mast repaired or tree falls; right side is paid 130 |
| Both D | Dojo; ends when a whole squad is down, not after one |
| Both C | Fight outside the gate; winner is paid 200, then all respawn |
| Die, or leave the game, during a mission | The other squad can still finish; nobody stays stuck |
| Same mission again after 40 s | Is offered again |
| Walk over a zone border | Banner shows Leaf, Sand, Mist, Cloud or Stone Village |

## Open
- Two squads of the **same** village are never matched (old rule in `queueChanged`): owner's choice.
- Not on the board, as before: Trash, Water, Letter, Pizza, Pig, Cart, Escort, Scroll, Headband, Bomb. Letter, Pizza, Pig and Cart have no pay (commented out in EconomyManager).
- Supplies needs two villages in one place. Rats and Pixel have no spots anywhere.
- No give-up button exists; you wait out the time.
- Names left: tools "Akatsuki Hat/Robe" (saved keys), clan names, Kage titles, the old "Kazekage Office" sign in main's old world.
- Sand's outside board still has the painted "Academy" slip; it does nothing there.
