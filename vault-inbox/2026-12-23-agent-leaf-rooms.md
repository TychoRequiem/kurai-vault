# Leaf rooms (2026-12-23)

Sheet: `world-art/leaf/leaf-rooms-2026-12-23.jpg`. Row 18 of `world-art/leaf/inspection3-2026-12-23.csv` updated.

**Which tea house:** the picture behind row 18 (`house_in.jpg`) is the bath house. The tea shop on the main street was already furnished. The building the "Tea House" signs point to is on the east road (`KuraiRegions.WildEast.Landmark.teahouse`), and its room was one solid block. That one got a real room.

**New**
- `Leaf.Scenes.MissionOffice` (62 parts): counter with three slip trays, ledger and stamp; bundles on the scroll shelves; two slip boards beside the door; two waiting benches; map table; barrel of map rolls; runner; four lamps. The old counter, shelves and tables stayed.
- `teahouse.Room` (29): plaster walls with openings, window panes, gables, two outer lanterns. `teahouse.Tearoom` (53): two low tables with cushions and tea, hearth with kettle, counter with sweets, shelf, painted scroll, folding screen, two lamps, back door with step. Rear windows are open to the garden.
- `Leaf.Scenes.BathSill` (6): towels and pots on the empty front sill of the bath house.
- Total +147 parts, 7 small lights without shadows. No scripts, no Lighting.

**Undo:** delete the models above. Tea house: replace `teahouse` with `ServerStorage.KuraiLeafReplaced_2026-12-23.round5.teahouse_full` (whole copy; `plaster`, `paper` and one invisible block were removed from the live one).

**Checked by script:** walking grid from one spawn (-18, 24086) reaches the office counter, map table, benches, the mission board and the tea room. Free: 5 studs from office door to counter, 4.8 along the tea room, hostess place behind the counter.

**Other rooms looked at:** cloth, bath, inn, noodle, herb, weapon, tea shop: furnished. Noodle and herb pictures were partly blocked by a shelf.

**Open**
- No playtest: walking in, bumping into props and clicking the board not tried in play. Board itself and the space in front unchanged.
- Under 5 studs: tea house back door about 4.7, hostess lane about 2.8, gap between the old veranda tables about 2 (the front way in goes through it).
- No straight-down picture (roofs); high corner views instead. Main hall and classrooms not looked at this round.
- Hostess place: (-13, 0, 5.5) in the tea room, behind the counter; guests on the four cushions.