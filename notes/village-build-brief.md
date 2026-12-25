---
tags: [village, brief, kurai]
date: 2026-12-23
---
# Building a village: Stone and Cloud (same process as Mist)

Owner, 2026-12-23 (literal): "start on stone and cloud village same process as the other villages".
Read this, then `AGENTS.md`, then `WORKBOARD.md` lines 10 to 62 (loop, bar, playtests). Nothing else in full.

| | Stone | Cloud |
|---|---|---|
| Place id | 73611000959865 | 120341141106984 |
| Region box (min, max) | (7600,280,23100) to (9900,5000,24900) | (10400,280,23100) to (12700,5000,24900) |
| Centre | (8750,300,24000) | (11550,300,24000) |
| Folder in the place | `workspace.KuraiRegions.Stone` | `workspace.KuraiRegions.Cloud` |
| Kit | `ServerStorage.KuraiStoneKit` | `ServerStorage.KuraiCloudKit` |
| Files | `world-art/stone/` | `world-art/cloud/` |
| References | `world-art/references/stone*` | `world-art/references/cloud*` |

The boxes never overlap those of Leaf, Sand and Mist: a saved position tells the game which village it belongs to. Stay inside, scenery included.

## Look
Layout, silhouettes and landmarks follow the old map (owner: "i like the structure of the old maps sand village use that", "doesnt have to be exact structure but inspired"). Quality, textures and detail follow Leaf and Mist: open `world-art/mist/mist-round4-2026-12-23.jpg` and `world-art/sand/sand-round4-2026-12-23.jpg` once. Own designs, colours close to the source; no copied emblems, no names from the anime in shown text. Village mark: tag `VillageSymbol`, attribute `Village` = "Stone" / "Cloud" (see `vault-inbox/2026-12-23-agent-symbols.md`).

- **Stone:** a dry canyon village between tall, stepped rock walls. Round clay and stone towers with tapered walls, stepped cone and dome roofs in rust, plum, ochre and a little faded blue. Natural rock arches and plateaus as streets on several levels, plank bridges, poles with ropes, narrow waterfalls and green-blue pools between the blocks. Leader's tower: broad round tower with a tall cone roof and a smaller tower beside it, reached by a hanging bridge. Few, wind-bent pines. Light: warm, dusty late afternoon, long shadows, thin haze.
- **Cloud:** a village high in the mountains. Tall separate rock pillars, round white and grey towers built round and into the pillars, ring windows with dark lattice, bands in blue; red-lacquered bridges between them; cedars and flat pines on the ledges, waterfalls, a lake in the valley. Leader's tower: the great blue round tower with yellow-gold rings, hugging the highest pillar. A sea of clouds below the edge and between the far peaks. Light: clear, cool high-mountain morning with sun, not grey like Mist.

**Not a copy of Mist:** other outlines, other materials, other light. Side by side at thumbnail size all five villages must be told apart at once.

## What must be in it
- Gate with a road out, arrival plaza, main street, market, 30 to 45 houses in at least 6 shapes, no copies side by side.
- With interior: leader's hall/tower (office room with desk and seat), academy (desks that fit the students), clinic, tea or noodle house, general shop, smithy, training hall. Everything else is solid.
- Function spots at logical places, the same set Mist has: shops, mission board, training board and training ground, campfire, barber, kitchen, ore field with furnace, craft bench, ore buyer. Move the existing working objects (`KuraiOldFunctional`, `Shops`, `MissionBoard`, `TrainingBoard`, `MineStuff`, `NPCS`, `Sell Ore`...) instead of making new ones; look in Mist's sources how it was done (`world-art/mist/round2.py`, `infra.py`).
- Water: terrain water (water walking only works on that), steps or ladders out of it everywhere.
- Way out: one gate to Leaf with `KuraiTravelGates` + `KuraiArrivals`, as in Mist. The travel script itself is changed by Claude in main.
- Outside buildings: few, each with a reason, joined to a path.

## Faults the owner found before: check every one, everywhere
Floating parts · cloths and ropes not tied at both ends or through a walkway · tree crowns loose from the trunk · hollow mountains, open backs · falling or walking through houses · signs turned 90 degrees · clipping market stands · too much bare grass or bare ground · unfinished path ends, broken curbs, sand beds · walls that don't meet the gate · places where you float inside a room or can't get up the stairs · doorways and stairs at least 5 wide, 8 high · boxes, balls and cylinders as props · yellow shop plates · boards that are empty or turned the wrong way · villages that are one straight line · a spot between branches or rocks where a player gets stuck · edges you can climb (`NoClimb` parts, higher than any roof) · everything one colour.

Real models only: no props from plain blocks. What can't be made now goes into `MODEL-BACKLOG.md`.

## Order (first version)
1. Undo point: note the place version. Look at what is in the place. Write `plan.py` + a top-down plan picture: levels, streets as loops, landmarks, sight lines.
2. Kit in Blender, headless: **one** house, one tower, one rock, one tree first; look at each large, from below and from behind; then the rest. Reuse Mist's libraries by import or copy (`mkit.py`, `mlib.py`, `texlib.py`, `nature.py`, `rocks2.py`), never edit those files. Upload path as Mist did it.
3. Terrain and cliffs, then streets and levels, then buildings, then nature, then props and interiors, then light.
4. Per area: camera there, 4 sides at eye height, above, further away, inside. A ledger row counts only once the picture has been looked at. Ledger: `world-art/<village>/ledger-2026-12-23.csv`.
5. Measure: floating 0, holes 0, stuck spots 0, every goal reachable from the arrival, edge closed, parts at most about 6,500 and triangles at most about 1.9 million, few lights, shadows off on small things.
6. Save (`save_place`, never publishes). Sheet `<village>-round1-2026-12-23.jpg` with 8 to 10 large pictures. Short note in `vault-inbox/` + line in the index. Hand back.

**No playtest in the first round.** Claude judges the round first and arranges the test.

## Rules
- Touch only your own place. Every script starts with `assert(game.PlaceId == ...)`. Shared scripts, UI and animations are changed **only in main, by Claude**: found a script fault = write it down.
- Never publish. Never open Play. Never touch live data. Don't open, close, move or minimise Studio windows.
- Lighting: first copy its children and values to `ServerStorage.KuraiLightingBackup_2026-12-23_<village>`; never clear it, jutsu effects live there. Line in `CREATIVE-QUEUE.md`.
- Delete only what this brief or Claude names; list the rest in your note.
- Camera back to `Fixed` after captures.
- Blender, textures and renders only through `tools\heavy.ps1`: one at a time over all agents, in the background, short jobs. Never wait for a render: do other work meanwhile. Never write a script that stays busy much longer than a minute; split it.
- Long Studio loops: `task.wait()` per ~1,000 items.
- Token use: narrow reads, small outputs, contact sheets instead of loose pictures. Save the place and update the ledger after every area, so a stop loses nothing.
