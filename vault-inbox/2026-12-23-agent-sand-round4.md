# Sand round 4 (2026-12-23)

Place 98054327347819, saved as version 111, not published. Sheet: `world-art/sand/sand-round4-2026-12-23.jpg`. List with "fixed" filled in: `world-art/sand/inspection3-2026-12-23.csv`.

**Built** (`Workspace.KuraiRegions.Sand`): `Yard` (training yard), `Way` (outside the gate), new `Cliffs.span_b.strata`, colliders in `DetailCollision`; everything new has attribute `r4`. Models from `world-art/sand/sand9.py`, uploaded as 82479533174705.
**Road from the Mist:** `KuraiArrivals.Mist` (3355,303.6,24046), `KuraiTravelGates.SandMist` (3358,307.3,24088; To Mist, From Sand), rock passage with a wave sign and waystone. Does nothing until `world-art/mist/patch_travel_main.luau` runs and the travel package is updated here.
**Colour:** 407 cloths, awnings, bands and wood parts tinted (dark red, rust, clay, grey). Old colour is in attribute `r4col` on each SurfaceAppearance.
**Backup:** `ServerStorage.KuraiSandReplaced_2026-12-23.round4` (removed paving, arch, banner, dojo light, 4 training rocks, terrain of the ring and the passage). Not in there: collision settings of 44 scree rocks, 10 low walls and 13 clotheslines (attribute `r4solid` on the clothesline posts), 6 fill boxes in the houses.
No scripts, no Lighting changed.

**Measured:** workspace parts 7,304 (was 7,174). Walk grid: 172 of 176 goals reached; of the other 4, one noodle shop centre is 11 from the nearest reached spot, two are solid houses, one is an arrival point outside this village. With a body almost 5 wide: 240 of 241, the miss is a rock half in the sand. Edge: 3,600 rays, 0 open (other points than round 3). 594 props have collision. Hall: one room; the storeys above are a closed shell without a way in.
**Playtest (07:18-07:25, saving and gates off, both back on, lock removed):** walked to noodle shop 1 and 2, dojo, gate, well, resting place, old wall and passage; yard and hall walked after being placed near them. Ran against banner, 2 cliff rocks, new rock, well, resting place, old wall, waystone, house. Rock training started on the server (board click did nothing: the test character was Stone, not Sand), character tied to the rock with ropes; dragging and finishing not done. Only error: sound 6670282148 not approved.
**After the playtest, not played:** solid tops on the training rocks (the character sank in), dummies and one target back to straw colour, greys softened.

**Not proven:** shrine by foot; shop 2418,23938 by foot (no path found, the walk grid does reach the room); the board click; Chakra and Kunai training; travel to the Mist; frame rate. The walking script got stuck once against the ring wall at 2607,23898 (open on five sides, no trap).

**Model list (makeshift, needs a real model):**
- Training rock x4: `Workspace.Train.Rock.Sand.Start` at 2414,303,23964 / 23978 / 23992 and 2350,303,23986 (old union with a modelled shell and flat ropes), and the old brown rock shown while dragging: `ServerStorage.Trainings.Rock` (child `Rock` of its script).
- Signal mast at 2660,312,24222: `Workspace.KuraiMissionSpots` (`Mast`, `A.Antenna`), plain blocks, used by a mission; not touched.
- Well, weapon racks, resting place, pillars and passage are Blender models from this round, not blocks; judge them on the sheet.
