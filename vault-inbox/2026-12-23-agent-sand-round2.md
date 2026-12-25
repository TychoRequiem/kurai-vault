---
tags: [sand, map, qc]
---
# Sand village round two: inspector's list fixed, weakest spots raised (2026-12-23)

![[world-art/sand/sand-round2-2026-12-23.jpg]]

Place 98054327347819. **Undo: version 76** (state before this round). Per point: `world-art/sand/inspection-2026-12-23.csv` (columns fixed + looked at again).

- **Function:** shop goods on the 9 new counters: 3x food, 2x weapons (one with explosive and poisoned kunai), 2x gourd and paper, 1x vest, scarf and weights, 1x pouches. Mission board, training board, training spots, campfires and area zone moved to the new village. No script changed.
- **Also fixed:** training board and a target stood in the foot of two staircases; a pottery rack stood in a doorway; 57 empty or left-over colliders gone; about 760 parts made solid; a banner stood in a wall.
- **Look:** own plaster and band in 9 shops, tea house, clinic, training hall and leader hall; 4 shop furnishings; new floors where the texture ran together; hall side towers no longer show outside windows inside; beehive houses painted; caravan camp on the gate square (`Sand.GateCamp`); 8 water stores with sails.
- **Measured** (`world-art/sand/check/`: load3, qa3, qa4, uvcheck): gaps under houses 0; 146 small overlapping faces moved apart; parts through walls only where they are built in; routes to all shops, halls, gate, stairs free.
- **Kits:** `world-art/sand/sand8.py` (sand_s8, s8b, s8d, s8e, g6). Group assets 137685431149190, 85801260150625, 130908323389955, 121446285073037, 134465743315455.

## Playtest
One test, started 03:24, saving off, travel gates off; both back on, saved as version 89.
- **Works:** spawn on the main street; walking in and out of all 9 shops; hall, clinic and tea house; stairs up to the wall walk; Q dash; jump and wall jump; shop click (refused as it should be, the test character belongs to Stone).
- **Found and fixed:** an invisible collider covered the papers on both boards, so clicks on 7 of the 8 were blocked. Now all 8 arrive, and the whole paper column can be clicked.
- **Player data:** only the position changed during the test; not saved.
- **Not tested:** a real purchase, starting a mission or training (needs a Sand character, money, a squad), campfire, item names above the counter (the capture tool shows no names at all).

## Open
- Area name still says Wilderness in Sand: patch ready, not applied (`world-art/sand/patch-location-2026-12-23.luau`, script comes from a package).
- Missions of rank D, E and C (antenna, forest, dojo, subdue) and the trash and water jobs still use places of the old world; they need script work.
- Rice balls and shurikens cannot be bought in any village: the shop script has no item for them.
- Row 18 (thin cliff ledges) left: only visible from behind the closed edge.
- The 404 old-map parts in ServerStorage are untouched.
