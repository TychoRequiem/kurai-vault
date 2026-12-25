---
tags: [mist, map, qc]
date: 2026-12-23
---
# Mist, round four

![[world-art/mist/mist-round4-2026-12-23.jpg]]

Place 118521070278340, saved as version 79, not published by me. Per point: `world-art/mist/inspection2-2026-12-23.csv` (12 rows: 10 fixed, training rocks and hall braziers partly).

- **Also done:** roofs slightly deeper green and brighter window paper, so the village shows across the lake. Lighting and haze not changed. No script changed.
- **Undo:** `ServerStorage["KuraiMistReplaced_2026-12-23"].round4`. Old colours sit as attributes: `r4col` (roofs, fish), `r4e` (window glow), `r4neon` (paper).
- **Measured in Edit:** 5,186 map parts (+67). Flicker: overlapping surfaces fixed on 30 meshes, 0 left in the re-measured shop, tea house, clinic and training hall; the houses were re-measured once (one 5 stud2 spot left on house_a); stone on stone, `ware`, `hut`, `way_smith` not re-measured. Floating 0 of 510 models. Loose crowns 0 of 322. All 44 goals reachable on foot. Nobody gets over the edge with a 7 stud jump. All quay steps connect; ladders are climbable parts, not climbed.
- **Under 4 studs:** 2.8 between the market stalls (6200,307,23986), left as it is; no goal depends on it.

## Playtest (from 08:02, about 11 minutes, cut short for the publish)
Saving and gates off, both back on; saved player record identical before and after (SaveCount 231). Session only: village Mist, walking speed 34-40.
- **On foot, by script:** arrival to shrine, great hall, clinic, tea house, terrace, ore field. Lighthouse: a path exists, not walked.
- **Not tested:** barber, training board click, dash, wall jump. Running into the new props: the test character did not move, so their collision is only checked in Edit.
- Getting out of the water at 5980,300,24127 (under jetty_17) and at the quay steps 5925,24163 failed for the test script. Not clear if that is the script or the map: try by hand.

## Open
- `MODEL-BACKLOG.md`: training rocks, braziers, boards, fish, benches, ore plate; my terrace posts and staff rack are added there.
- `KuraiFlags.PlaceRole` is still "All": the character again started outside the Mist map.