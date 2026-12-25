# Leaf surroundings: 3x3 grid of squares (2026-12-22)
Picture: `world-art/leaf/leaf-surroundings-2026-12-22.jpg`. Coordinates are x, z minus 24000.

| Square | Landmark |
|---|---|
| NW Drowned marsh | broken watchtower (-664,-664) |
| N Giant stump | stump arena (0,-760), mountain tunnel x 120, z -372..-560 |
| NE Old battlefield | giant sword (655,-664), stars, broken gate, ruin |
| W Great falls | lake (-625,-30), waterfall, cave up to the plateau |
| E Tea house | tea house (637,99), bamboo, stream bridge (565,-32) |
| SW Shrine hill | red-gate stairs from (-470,517), shrine (-650,691) |
| S Old fort valley | existing fort, lookout and bridge |
| SE Gorge | rope bridge x 600, giant log x 760, z 537..707 |

- **Routes:** three paved roads fan out from the gate: S (0,309 to 0,540), SE through a timber gate and over a red bridge (51,384) to (420,462), SW through five red gates to (-412,470). The older side trails east and west along z 322 stay; every neighbour pair has at least one path. Borders sit at x +-395 and z -398 / 428.
- **Sand pass:** trigger `LeafEastPass` (898,308,24100), arrival `Sand` (869,303,24100). Names unchanged.
- **Save bounds needed:** x -950..950, z 23050..24950, above y 282. Unseen walls stand at +-953 (`KuraiRegions.MapEdge.Bounds`).
- **Removed:** old East valley (3,200 objects), 21 cliffs, about 130 outskirts pieces and trees in the way, 21 leftover colliders.
- **Changed outside the squares:** sign "East Road" now "Tea House"; NorthTunnel mesh collision off (its side parts carry it); name zones Leafwood and Eastern Lowlands resized in `workspace.Areas.KuraiMapFix_Zones`.
- **Gate rework:** the cliff mass at x -372..372, z 366..500 is now low forest ground; moss on rock faces outside the walls; greenery in `KuraiRegions.WildFaces`; 250 far-off plants removed to pay for it.
- **Undo:** place version 5 has the old East; version 23 is before the gate rework, version 26 is the newest. Going back also undoes village work saved after 5. Tunnel end pieces are in `ServerStorage["KuraiLeafOld_2026-12-22"]`.
- **Open:** not play-tested; zone name "Eastern Lowlands" and `ReplicatedStorage.Location` texts are old; frame rate not measured; all map regions together hold 16,550 parts. `world-art/leaf/grid_terrain.lua` is an older copy of the terrain script.