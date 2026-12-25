---
tags: [cloud, models, agent]
date: 2026-12-24
---
# Cloud: old working objects really modelled (backlog 29-33)
![[progress/villages/cloud-models-2026-12-24.jpg]]

Place 120341141106984, saved **v55**, not published, no script, light or terrain changed. Undo: v48, or `ServerStorage["KuraiCloudOldModels_2026-12-24"]` (attribute `Path`).

- **New in Blender** (`world-art/cloud/cprops.py`): `kitchen` (food chest, clay hearth, work table, stone sink; 6,085 triangles), `wbin` (waste tub, 608).
- **Reused:** notice board, scrolls and training rocks (`models1`), ore rocks (`models2`), Mist smelter with bellows and rack; tinted warm grey, board in Cloud blue and wood (`cloud/tex/board_color_cloud3.png`).
- **Kept (script comparison):** all names, guis, values, emitters; `primpart`, every `Click`, `Input`, ore, can and bag spot at the same place and size. Gone: one `Weld` inside the old furnace. `Click` parts are now invisible. In the furnace `Display`, `FireParticle`, `SmokeParticle` and `NeonPart` moved to the new hearth, lintel and chimney.
- **Fault from round 2 repaired:** sheds and vegetable beds stood over four trash cans and a bag spot. Three sheds and two beds moved 6 to 8 studs (old place in attribute `KC24_old`); all six cans are now free on every side.
- **Triangle limit:** the new models add about 101,000, so the rock of 22 cliffs got lighter (`cloud/dec.py`, 55 %; looks the same from the training ground). Now about 1,895,000 by file count, 5,256 region parts. Old cliff masters: `Cliff_masters` in the backup folder.
- **Checked in Edit:** ray from eye height hits all 8 `Click` parts and `primpart`; a body fits in front of the furnace and touches `Input`; all 69 SurfaceAppearances have a texture pack.
- **Played:** see "Cloud play test" below.
- **Open:** tall terrain grass covers the foot of the furnace; the rock you drag and the bag you carry are still the old models (ServerStorage, not touched); there was no visible pickaxe to replace (`Pickaxes.Part` is an invisible leftover).

Ids: kitchen 125392837537073, tub 86421972037852, cliffs 117227927811865; board 79917652172092 / 116427361208645 / 121488496950987; rock a 79839433412315 / 113894620187351 / 74083673001737; rock b 87315349640725 / 85796721975880 / 119836834992765.

## Cloud v58: ore and coal lumps
Half balls on both `Props.oretools` tables replaced by the game's own Coal and RawIron item meshes (16 lumps). Room for them: rock of 9 far mountains at 50 % (`Cliff_masters`). Now about 1,891,000 triangles. Originals: `oretools` in the Cloud backup folder.

## Cloud play test (24 Dec), saved v60
Undo: v58. Studio saving and travel were off during the test, both put back and read back.

| Point | Result |
|---|---|
| Kitchen | Works: opens by click, 2 Fish became Grilled Fish |
| Mission board | Opens, Litter accepted. Tested with a temporary copy of the mission spots (see faults). Giving up is not possible |
| Training board | Rock, Kunai and Chakra Control start. Parkour is accepted; its start at the start point was not confirmed |
| Rock training | 4 steps moved the rock 8 studs, new rock comes back afterwards |
| Mining, furnace | Coal and iron 5 hits each; one bar smelted, counter 2, then 1 |
| Trash | Bag picked up and dropped at 1 of 6 tubs; started by script, not from the board |
| Walk round | Kitchen, training board, furnace free; mission board free from 8 studs |
| Console | No red errors from the swapped objects |

- **Repaired after the test, not played again:** training rock at (11254, 24222) turned 30 degrees, it was dragged into its neighbour (already so in the original; old place in `KC24_oldCFrame`). Kitchen meshes 8 % longer, invisible edge at the ends from about 1 to 0.2 stud (`Kitchen_v58` in the backup folder).
- **Faults, not from the swap, not repaired:** `Workspace.KuraiMissionSpots` is missing in Cloud, so the board offers no missions; `LeaveParty` does nothing during a mission; `Trainings.Rock:341` gave a `clamp` error once; 9 recipes have no tool in `ServerStorage.Tools`; sound 6670282148 is not approved.
- `Missions.Trash:295` stopped with a nil call when time ran out. Possibly only because the test tool started it: check once from the board.

## Stone: backlog 35-37
![[progress/villages/stone-models-2026-12-24.jpg]]

Place 73611000959865, saved **v47**, not published, no script, light or terrain changed. Undo: v45, or `ServerStorage["KuraiStoneOldModels_2026-12-24"]` (attribute `Path`).

- **Reused, no new models:** both boards with scrolls and name tags (grey-brown wood, slate roof, colour map 113901536473291), 6 ore rocks, 4 training rocks, coal bed and embers in the kiln mouth (`NeonPart`, same name).
- **Kept (script comparison):** names, guis, values, every `Click` and `Input` at the same place and size. Eye-height ray hits all 8 `Click` parts. 25 of 25 texture packs present.
- **Moved in the furnace:** `NeonPart` and `FireParticle` from inside the clay to the kiln mouth. The kit's round `kiln__ember` balls are in the backup folder.
- **Room:** rock of 28 cliff walls lighter (`cloud/dec_stone.py`, model 135607830072676), 156,140 to 91,880 triangles; two views before/after look the same. Originals: `Rock_walls`. Now about 1,891,000 triangles by file count, 6,325 region parts.
- **v48, ore carts:** golden balls in all 4 `Props.oretub` carts replaced by 18 RawIron and 2 Coal lumps (few coal: 848 triangles each); balls in `oretub_balls`. Now 6,341 parts, about 1,899,400 triangles: full.
- **v48, counter:** `Display` was hidden in the kiln wall, now on the lintel above the mouth; old place in attributes `KS24_oldCFrame` and `KS24_oldSize`. Digit size is set by the gui (`PixelsPerStud`, `TextSize`), not changed.
- **Not played:** missions, training, mining, smelting (play test skipped, usage).
- `Workspace.KuraiOldFunctional` not touched.
