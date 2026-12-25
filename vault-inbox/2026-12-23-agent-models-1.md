---
tags: [models, mist, leaf, sand, agent]
date: 2026-12-23
---
# Campfires, boards, rocks, ore counter, coils and training gear really modelled
![[world-art/models-1-2026-12-23.jpg]]

Backlog rows 1, 2, 3, 4, 10, 27, villages only. Main not touched, nothing published, no script and no Lighting changed.

| Object | Triangles | Where |
|---|---|---|
| Campfire | ~5,000 | Mist 2, Leaf 1 (scale 0.62); Flame part and Fire kept, only smaller |
| Notice board + scrolls | 5,296 + 580 each | Mist 3, Leaf 2; `Click` parts same place and size, now invisible |
| Training rock, 3 shapes | 6,088 each | 4 per village; still `Start`, same place; also `ServerStorage.Trainings.Rock.Rock`, the rock you drag |
| Ore counter | 6,489 | `KuraiMist.yard.sell_counter`; `Sell Ore.Head` is the cloth on it, turned to the counter |
| Rope coil | 4,486 | 8x `KuraiMist.life.coil` |
| Training post, staff rack | 4,998 / ~5,200 | `KuraiMist.terrace.trainpost` x3, `trainrack` |

- **Undo:** `ServerStorage["KuraiModelsReplaced_2026-12-23"]` in each village; every folder has a `Path` attribute.
- **Source:** `world-art/models1/*.py` (shared parts in `kit_base.py`, `kit.py`), renders and textures per object in the same folder.
- **Learned:** wait at least 5 minutes after uploading images before using them in a SurfaceAppearance: Studio remembers the failed load and the model stays grey. The import turns meshes 180 degrees about Y.
- **Checked without a playtest:** a ray from eye height hits every `Click` on the boards I replaced and the ore plate first. Clicking, selling, resting and rock training were not played.
- **Saved (not published):** Mist 91, Sand 121, Leaf 147 or later (the last label width went along with another agent's save).
- **Open:** Leaf's own Wilderness Board (849,309,24106) already had another agent's model and was left alone, with the old scrolls. Leaf's mission board says "Chunnin" (existing text, not changed). The campfires that went out with the publish of 2026-12-23 use the first image set and may look grey until the next publish. Main campfires (backlog row 1) are still the old ones.
- **Ids (group):** campfire 136933081925146, board 90128438383022, counter 88636044567040, coil 86541975175405, rocks 123359171546909, post 133154016834572, rack 110017096756197.
