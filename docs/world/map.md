---
tags: [world]
status: current
updated: 2026-12-20
---
# Map

## Original map
The villages, their `ClanSpawn` points and the old outskirts. Lighting was restored from Version 581 on 2026-12-20. **Never clear Lighting**; the cause of the earlier wipe is unknown.

## Expansion (`Workspace.MapExpansion`)
| Region | Highlights |
|---|---|
| RegionNorth | Gate meadow, mirror lake and fishing village, pine shelf, summit shrine, pass stairway, mist overlook |
| RegionEast (+ Highlands) | Valley, riverfall, terrace paddies and hamlet, harbor, water wheel, quarry |
| RegionSouth | Leaf stairway, rimgate, ruined fort, river basin, marsh lake and boardwalk, prayer mesa, Uchiha pass |
| RegionNortheast | Mistwatch, BambooHollow, SteamvaleOnsen, ShaleQuarry, Underland valleys, 23 stairways and 6 ramps (~67.5k parts) |

Screenshots of every area are in `progress/` (`map-*`, `north-*`, `south-*`, `ne-*`, `walls-*`).

## Borders
All regions have massive NoClimb walls (attribute `WallPass`), and the void between areas is filled. Deliberate openings:
- North border gap at X 11240–11520, Z ≈8005 (backup: `ServerStorage.MapBackup_NorthBorderGap`).
- East slot (backup: `ServerStorage.MapBackup_EastBorderGap`).

## Known problems
| Issue | Status |
|---|---|
| Void slivers where North/East meet the Northeast Underland | Open |
| 44-stud drop at PassMeadow's west edge (X 14420, Z 260–380) | Open |
| Northeast valley floors are sparse | Open |
| No full valley-connectivity check since the last changes | Open |
| No `Workspace.Areas` zones for new regions ("Wilderness") | Open, waiting on owner |
| `StreamingTargetRadius` is 3000; lowering to 2000 would help performance | Waiting on owner |
| Spawn points without ground (see [[overview]]) | Waiting on owner |

## Rules
- Each map agent works only in its own region.
- Lighting may be changed (owner, 2026-12-22): back it up first, never clear it (steps in `AGENTS.md`).
