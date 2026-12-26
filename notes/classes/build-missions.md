---
tags: [missions, progression, leaf]
date: 2026-12-26
status: seven base missions in Leaf, saved v262, not published
---
# Base missions and levels, first version (Leaf)

![[base-missions-leaf.jpg]]

Rules behind it: [[progression-design]]. The old board, trainings and `ServerStorage.Missions` are not used and not touched.

**How it plays:** ask the clerk (Fusae, by day) or the night watch (Dosan) for work, walk, do it with E, talk to the person at the end, who pays. No board, no markers, no numbers. One at a time; the same job twice in a row pays half.

| Rank | Mission | XP / ryo | Village hours |
|---|---|---|---|
| Academy | letters: three people | 50 / 60 | 7-16:30 |
| Academy | goods: two crates from the canal | 55 / 70 | 8:30-17 |
| Academy | cat: one of eight corners | 45 / 50 | 8:30-16:30 |
| Academy | watch: five spots | 50 / 60 | 19-4 |
| Genin | herbs: five in the marsh | 85 / 130 | 7:30-15 |
| Genin | lamps: five on the east road | 90 / 140 | 12-24 |
| Genin | offering: barrel to the mountain shrine | 90 / 140 | 6:30-14:30 |

**Levels:** next level costs `60 + 12 x level` XP. A rank stops at 10 / 30 / 60 / 90 until the promotion. Every level gives one jutsu point (not spent anywhere yet). Stand-in: a full level 10 makes an Academy Student a Genin by itself, until the graduation exam exists (`graduate` in ProgressionService).

## Where
Source in the vault: `missions/`. Load into Studio with `tools/pack_code.ps1`.
| File | In Leaf |
|---|---|
| `Service`, `Leaf`, `Main.server` | `ServerScriptService.KuraiMissions` |
| `ProgressionService` | `ServerScriptService.Kurai` |
| `Client.client` | `StarterPlayerScripts.KuraiMissionsClient` |
| props crate, barrel, cat, herb (copies of village models), remotes `Points`, `Act` | `ReplicatedStorage.KuraiMissions` |

Changed (tag KuraiMissions): `KuraiNPC.Dialogue`, `KuraiNPC.Service`. **Undo:** `KuraiCombatOld.DialogueNPC_missions_2026-12-26` and `ServiceNPC_missions_2026-12-26`, delete the folders above; or version 258.
**Add a mission:** one entry in `Leaf.luau`; its header explains every field. Another village = a module with the name of its `PlaceRole` next to it.

## Tested (two test runs, saving off, live data unchanged)
All seven from start to pay; XP, ryo, level up, academy to genin; academy students only get academy work; giving up; too far, too fast and wrong input refused; real E key at the crate and the lamp. No errors from the new scripts.
**Not tested:** two players, dying or rejoining with a job (leaving loses it), a recipient who went home, walking the routes for real (path lengths were calculated, 70 to 1,340 studs).

## Open
1. **Thieves by the great stump** (knock out three): not built. Needs opponents that fight; `ServerStorage.TestDummyMan.AI` is the best start.
2. Not in main, Sand or Mist. KuraiNPC and Kurai are packages: copy to main first, then upload, or the next village update takes it out again.
3. The old boards still hang there and still work next to this.
4. Squads do a job each for themselves.
