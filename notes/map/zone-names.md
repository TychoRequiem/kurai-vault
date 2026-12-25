---
tags: [map]
date: 2026-12-20
---
# Zone display names

**Done in Studio 2026-12-20, not playtested.** Follows `map-fixes.md`.

## What changed
- The 25 Parts in `Workspace.Areas.KuraiMapFix_Zones` were renamed to display names (e.g. HillTier2 → "Upper Terraces", RegionSouth → "Southern Reaches"). The old id is kept in the attribute `KuraiZoneId`.
- `ReplicatedStorage.Location` got 25 matching entries with one-line descriptions (comment `KuraiMapFix 2026-12-20`). It now has 32 entries.
- The names and descriptions are placeholders written by Claude. **The owner can rename any they want** (edit the Part name and the matching key in `Location`).

## Apply to
- `docs/world/map.md`: add the zone list. Areas issue fixed except the old `Mist` zones (not in `Location`, unanchored).
- Playtest queue: "Walk into each new region; the location banner shows the new name and description".
