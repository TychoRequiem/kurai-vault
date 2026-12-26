---
tags: [classes, progression, leaf]
date: 2026-12-26
status: built in Leaf, not live, not in main
---
# Progression: how it works now (Leaf)

Rules: [[progression-design]]. Missions and levels: [[build-missions]]. Stats themselves: [[build-stats]].

| What | How |
|---|---|
| Strength / Dexterity | ordinary fists and weapons use them now (+60% at 100). Per weapon and style: table in `_Growth`; the subclass goes first |
| Growing by use | per hit 0.05, jutsu hit 0.08, being hit 0.06 (Health), signs 0.02 each, chakra spent / 600. Only against somebody who hit you in the last 30 s; at most 5 raw points per stat per hour |
| Training | eight spots on the training fields: 0.5 point per exercise of 6 to 8 s, six per stat per hour, then tired. Ninjutsu: every try of a new jutsu 0.25 |
| Curve and caps | gain / (1 + stat / 40); stops at the cap of the rank (20/40/60/80/100, off class 60%), also while TestGrantOpen is on |
| Knock-out | 60 XP x level of the loser / own level (0.25 to 2); same person again after 20 minutes; squad mates never |
| Leaving a fight | the other one gets the same as for a knock-out (last hit within 15 s) |
| Jutsu points | one per level; E 0, D 2, C 4, B 6, A 8, paid when a teacher shows the signs. One element costs 18 up to rank C, so a genin (one element, level 30 = 29 points) can still buy all of it: the choice is only the order. Really short only for the Ninjutsu class: two elements up to A cost 108, level 90 has 89 |
| Chakra paper | the teacher gives the first one, only in the classroom (morning and evening); the shop only sells the second, from chunin (owner: naturally in the academy). Look: drawn sheets of 16 frames per element (`vfx-textures/chakra-paper/paper.py`, ids in `missions/build_paper.luau`), tool script `missions/ChakraPaper.server.luau`; old tools in `KuraiCombatOld.ChakraPaper*_look_2026-12-26` |
| Which jutsu | the first of an element is fixed, then a choice of three; with two elements two of each (owner: "i like the multiple choice") |
| Old system | number rank, Experience and its damage bonus stand still (values stay, nothing reads them for power). Rank comes from the title, without one from the level |
| Execution | always a wipe (`KuraiFlags.ExecutionWipes`); the killer gets a quarter of the ryo |
| Leaving while hunted, or in a fight in PD | wipe before you can play again (mark `Hunted`). A trip to another village and a server that stops do not count any more; a trip did before: that was a fault |

## Where
Source in `missions/`: `_Growth.luau` (`Kurai.Abilities._Growth`, called by CombatCore as a seventh hook module), `patch_growth.luau`, `patch_execution.luau`: the edits in scripts that existed. **For another place:** pack with `tools/pack_code.ps1`, put in the modules, run the patches with `"check"`, then `"run"`; order: growth, execution, `patch_paper`, `patch_choice`, `build_paper` (new look, after patch_paper). They write nothing if one anchor does not fit.
New saved value: `StatProgress` (key `KC_StatProgress`). Training spots: `Training` in `missions/Leaf.luau`.
**Undo:** `KuraiCombatOld.*_growth_2026-12-26` and `*_execution_2026-12-26`, `*_paper_2026-12-26`, `JutsuService_choice_2026-12-26`; before all of it: Leaf v262.

## Tested in Leaf (saving off)
Punch 4 -> 5.2 damage at Strength 50; no gain from somebody who does nothing; gain from a partner who hits back; knock-out 60 XP, again at once 0; old XP does not raise the rank; training with the real E key, tired after six, too far and nonsense refused; HP 180 -> 185 and chakra 250 -> 259 at once; parts of a point read back; jutsu free, refused without a point, bought with one.
**NOT tested, needs two real players:** an execution with its wipe, leaving in a fight, leaving while hunted or in PD. Test this on throwaway characters before it goes live.

Later the same evening: paper given once, used in the classroom (water), teacher answers; NOT tested: his refusal on the training field, the shop refusing the first paper, the doubled prices; choices with one and two elements, "Not earned yet" without points.

## Open
1. Consequences for the executor (rogue, bounty, 24 hours for the high ranks): proposed, waits for the owner. Until then an execution costs the killer nothing.
2. `CMD.pd` sets the mark `InPD` only when it is already set; the server switch `PermaDeath` works.
3. Not in main, Sand, Mist. Sand and Mist need their own training spots and missions.
4. Record screen does not show the level (UI).
5. Graduation exam, class choice, Chunin exam in the host village.
