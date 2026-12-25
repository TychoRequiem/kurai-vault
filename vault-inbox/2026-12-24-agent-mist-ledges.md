# Mist: all ledges and junctions rebuilt (2026-12-24)

![[mist-ledges-2026-12-24.jpg]]

- Your spot = south way meeting the hall. Cause: decks lay 2 studs over the hall edge as loose sheets, post boxes with missing faces, doubled stones. The horizontal white lines on the hall wall were a paving strip sticking out (fixed); the thick diagonal ones match the wind streaks (WindService, not touched).
- 117 junctions listed and rebuilt: `world-art/mist/ledges-2026-12-24.csv`. One generator: `world-art/mist/ledges.py` (model asset 107665743432291). About 25 looked at in Studio, the repeats (water stairs, ladders) by sample.
- Checks (Edit, no play test): ray scan of all ways, 11,049 steps, largest 0.29 studs, no hole. 42 water stairs walkable by scan. Texture packs 62/62. All new parts anchored. 5,504 parts.
- Triangles: 3.10M visible, over the 1.9M budget. It was already about 3.06M before; this round added about 38k.
- Also changed: 3 props moved off the ramp feet (`life.sacks`, `tableout`, `pots`, old place in attribute `ledge_old_pivot`); 37 terrain cells grass to ground under the gate and shore bridges.
- Undo: `ServerStorage.KuraiMistReplaced_ledges_2026-12-24` (37 originals, attributes `was` and `was_piv`; 4 `terrain_*` copies, corner in `corner_cells`), or place version 145. Saved v155, not published.
