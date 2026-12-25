# Mist photo round: 13 faults (2026-12-23)
Picture: `world-art/mist/mist-photoround-2026-12-23.jpg`. Status per fault: `world-art/inspect-2026-12-23/mist-faults.md`.
- **Slivers (1, 7, 12):** no map fault. The photo camera stood inside closed cliffs and quays; their back faces are not drawn, so only inner ledges show. `RenderFidelity` Precise changed nothing, so all stays Automatic. `tools/shoot.luau` needs a test with `GetPartsInPart` at the camera point.
- **Black walls (2):** bare cores of 13 bridges stuck out of the stone: `KuraiMist.ground.way_*` `Body` now Transparency 1, collision kept.
- **Shops (4):** `KuraiMist.goods`: cloth and real items on all 27 shop and craft plates, 5 headbands and the scarf. Plates untouched; goods have no collision and no query, so clicks pass through.
- **New models:** `world-art/mist/photoround.py`: counter (6), bench (17), sign (3), sail (5), fish rack (12), brazier (4), forge coals, water steps (21). `hall_nobrazier.py` cut the old braziers out of the hall meshes.
- **Out of the water:** all 21 quay steps have a ramp to 3.6 studs under water. Jetties could only be jumped: each now has wooden steps with a smooth slope (`KuraiMist.docksteps`). Measured in Edit, not swum in a playtest.
- **Rock (3):** `pil_a` at 6354,24236 moved 7 studs back. **Laundry (10):** moved to 5762,23856.
- **Waterfalls (11):** `fall_tex.py`, 5 curved beams each instead of 6-14 flat ones; no new particles.
- **No fault (6, 8):** camera was in the cliff; jetties join the quay by stone steps.
- **Undo:** old parts in `ServerStorage["KuraiMistReplaced_2026-12-23"].photoround`; bridge `Body` back to Transparency 0; laundry and rock keep attributes `pr_old_pivot`, `pr_shift`.
- **Saved:** Mist version 95, not published. Parts in `KuraiMist` 5,188 before, 5,348 after (goods 121, water steps 42).
