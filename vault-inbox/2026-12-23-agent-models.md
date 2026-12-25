---
tags: [mist, models, agent]
date: 2026-12-23
---
# Mist smelter really modelled, model backlog started
![[world-art/mist/smelter-2026-12-23.jpg]]

Mist (118521070278340), saved as version 74, not published. No script, no Lighting changed.

- **New:** `KuraiMist.yard.smelter`: furnace 9,037 triangles, bellows 2,714, tool rack 1,935, embers 240. Own design. All meshes are out of collision and clicks; 7 simple invisible `Col` parts carry it.
- **Function (`MineStuff.Mist.Furnaces.Model`):** names kept: Input, Display, FireParticle.Burn, NeonPart, SmokeParticle. NeonPart is now the coal bed in the hearth (the script colours it). Display is on the lintel (same number, smaller). Input is in front of the mouth, 5.6 x 4.4 x 4. It works by touch: there is no click or prompt.
- **The large invisible shape** was the old brick furnace: Furnace and two MeshParts (solid, 8 high), and Display as a solid 5.6-wide plate. The three are gone, Display is no longer solid.
- **Undo:** `ServerStorage["KuraiMistReplaced_2026-12-23"].models` (`kiln`, `Furnaces_Model`).
- **Ids (group):** model 129348194955751; furnace colour 102779667718022 (2048), normal 103692606177431, roughness 131280436901485 (1024); bellows and rack 124216891430791, 102108166606956, 71793889636490.
- **Source:** `world-art/mist/smelter.py` (build, bake, renders), `smelter_join.py` (one upload file). No hand-made far version: every mesh in Mist uses Automatic.
- **Elsewhere:** the old brick furnace stands in main, and as a leftover in Leaf and Sand, at 10983,227,4890. Nothing placed there.
- **Checked in Edit:** 5, 6, 15 and 40 studs and the back; a body fits at 15 spots in front of the mouth and the 10 nearest touch Input; nothing solid overlaps.
- **Not proven:** coal and ore in play, flames and smoke at their new place, the number while counting, night light. Embers made a little redder after the last picture.
- **List:** [[MODEL-BACKLOG]], 24 open rows. Rows 15, 16 and 24 were only counted by script, not looked at.
