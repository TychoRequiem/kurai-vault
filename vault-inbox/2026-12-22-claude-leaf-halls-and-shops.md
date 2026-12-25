---
tags: [inbox, leaf, world]
---
# Leaf: academy, main hall, shops (Claude, 2026-12-22)

Own designs. Plan for the rest of the game: [[visual-revamp]]. Review: [[CREATIVE-QUEUE]] L1-L5.

- **In the map** (`Workspace.KuraiRegions.Leaf`): `Buildings.academy`, `Landmarks.tower` (main hall), 5 × `Buildings.shop` (one is the Night Kettle), `Props.swing`.
- **Colliders:** `Collision.Halls` (213), `Collision.Shops` (91). Lights: `Lights.HallLights`.
- **Source:** `world-art/leaf/halls.py` (run with `gentle_blender.ps1`). Clean copies: `ServerStorage.KuraiLeafKit.Masters`.
- **Assets:** halls 73370641754907, shops 75465061631588, rooms and wings 135502371231038.
- **Undo:** `ServerStorage.KuraiLeafReplaced_2026-12-22`; attribute `WasIn` says where each piece was. Village gate and wall colours are the original ones again.
- **Tested in play:** academy door to classroom, main hall door, stairs, office, all five shops. A pillar behind the hall door was removed after the walk (hall rooms now asset 129711750438471).
- **Not tested:** phone, 60 fps, real frame rate.
- **Test tip:** Studio mouse clicks land 58 px too low in play; aim that much higher. The title menu needing three clicks was this, not a game bug.
