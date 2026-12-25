# World art: how it goes into the game
Kit: 17 materials (+4 rotated twins), 2 prop atlases, 20 prop meshes. Proof: `street-day.jpg`, `street-dusk.jpg`, `before-after.jpg`. These are Blender renders: Roblox will look flatter, with simpler puddle reflections. The new pictures also swap the dirt street for cobble (dry by day, wet at dusk), and the new dusk has 16 extra lantern lights.
Nothing here moves, resizes or removes a part. Old block lanterns, crates and window frames that a prop covers stay as the invisible collision (Transparency 1, old value saved for undo). Collisions, paths, spawns and heights stay.
## 1. Materials and what they replace
**Rule: never change `Part.Material`.** Friction, weight and any script that reads the material stay as they are. A variant only shows on parts whose Material equals its BaseMaterial, so each new look gets one MaterialVariant per base material it is used on (e.g. `KR_OldTimber_Wood`, `KR_OldTimber_WoodPlanks`), sharing the same uploaded maps.

| New material | StudsPerTile | Goes on (Roblox material + colour) |
|---|---|---|
| old_timber / `_h` | 8 | Wood, WoodPlanks: any brown |
| charred_timber / `_h` | 8 | same, only in tagged ruins and burnt houses |
| plaster_clean | 14 | SmoothPlastic, Plastic, Concrete, Sand walls: cream or white, tended houses |
| plaster_stained | 14 | same colours, poor or old houses (choose per house, not per wall) |
| clay_tiles / `_h` | 9 | sloped roof parts: brown, red, dark blue |
| thatch / `_h` | 10 | farm and hamlet roofs, hay |
| cobble_dry / cobble_wet | 10 | Cobblestone, Brick, Pebble floors; wet for rainy villages |
| packed_dirt | 16 | Ground, Sand and Fabric paths: orange or brown |
| mud | 16 | Mud, dark Ground: banks, paddies, marsh |
| grass | 12 | Grass, LeafyGrass, including blocky tree crowns |
| moss_rock | 16 | Slate, Rock near water, wall footings |
| cliff_rock | 40 | Slate, Rock, Basalt, Granite: border walls and cliffs |
| sand / snow | 16 / 18 | Sand: tan ground / Snow, Glacier |
| dark_iron | 6 | Metal, DiamondPlate, CorrodedMetal: grey |
| paper_screen | 6 | sliding doors and screens: cream, thin parts |

- `_h` = grain turned 90°. The script picks it from the part's longest side, or the roof's slope direction.
- Pattern: Organic for grass, dirt, mud, sand, snow and rock (hides repeats); Regular for the rest.
- Upload no metalness map except dark_iron and atlas_a (the others are plain black). That saves 21 textures.
- **Colour:** test first whether Part.Color multiplies the picture. If it does, today's brown on a brown texture goes too dark, so the script also sets the pale tint from section 5 and stores the old colour.
## 2. Studio script (edit mode, run by Claude, one village at a time)
1. Count first, change nothing: list Material + colour + number of parts for the village. Add odd ones to a skip list.
2. Skip: Neon, Glass, ForceField, water, invisible parts, characters, tools, VFX, anything with a Texture, Decal or SurfaceAppearance, and parts whose colour a script changes.
3. In batches of 2,000 parts with `task.wait()`: save attributes `KR_OldVariant` and `KR_OldColor`, then set `MaterialVariant` and `Color`. One ChangeHistoryService waypoint per village.
4. Undo: loop over parts that have `KR_OldColor`, restore both, clear the attributes. Props sit in `Workspace.KuraiDressing.<Village>`; delete that folder to remove them. No runtime script, and no global material override (it would hit every village at once).
## 3. Props
- Upload each .glb once, then clone (same MeshId = drawn together). SurfaceAppearance: atlas_a on `_hard`, atlas_b on the others. Cloth parts take the village tint. The .glb files carry no pictures, so nothing uploads twice.
- `_glow` parts: warm, dim (dusk look only). Reuse the existing PointLights; new ones have Shadows off and Range 12 or less.
- All props: Anchored, CanCollide, CanTouch and CanQuery off, CastShadow off for weeds, rope, signs and curtains. RenderFidelity Automatic.
- Because players walk through props, keep them against walls and out of paths and dodge space. Big ones (barrel, crate, awning) only where a solid part already stands, or within 2 studs of a wall.
- Eave trim, ridge and beam ends go on roofs with a slope of 20-45°. Trim stays out of doorways and jump routes.
## 4. Budgets (weak phone first)
| | Village | Outpost or hamlet | Wild region |
|---|---|---|---|
| Added props | 450 | 150 | 100 |
| Added triangles in view | 150k | 80k | 40k |
| Added lights (no shadows) | 16 | 4 | 0 |
| Materials on screen | 8 | 6 | 5 |

- The proof street is a full close-up: 321 prop meshes, 153k triangles. Treat it as the ceiling, not the average.
- Pictures: the full set is 71 maps. Estimated 60-90 MB if all load, so each village keeps to its own 8. Measure on a phone before the second village.
- Go/no-go per village: no more than 10% FPS loss on the owner's weakest device, else drop weeds and rope first, then eave trim.
- The Northeast (67.5k parts) gets materials only at first.
## 5. Village palettes (tints; adjust to each village's colours today)
| Place | Roof | Walls | Cloth | Ground |
|---|---|---|---|---|
| Leaf-type forest village | DCA890 | F6EAD6 | A85C4C | cobble_dry, grass |
| Mist / water | 8FA3AD | D8DEDC | 6F7F9C | cobble_wet, moss_rock |
| Sand | thatch or D9B48A | EED9B4 | B89058 | sand, packed_dirt |
| Cloud / mountain | A9AFC0 | E8E6E2 | C9B26A | cliff_rock, snow |
| Stone | B7A291 | D9CCBA | 7D6A55 | cliff_rock, packed_dirt |
| Hamlets, outposts | thatch E6DCCB | EAD9BF | 7C7F6A | packed_dirt, mud |
## 6. Terrain (only if a region uses it)
Apply variants through MaterialService for Grass, Ground, Mud, Sand, Snow, Rock and Slate. Grass colour about RGB 106, 112, 62, decoration on at short length. Don't regrade or repaint heights.
## 7. SUGGESTED lighting (plus light bloom, 0.25 day, 0.35 dusk): Lighting changes allowed by the owner 2026-12-22, nothing depends on it
| | Day | Dusk |
|---|---|---|
| ClockTime / Brightness | 14.5 / 2.6 | 18.1 / 1.2 |
| OutdoorAmbient | 118, 124, 134 | 74, 78, 104 |
| Atmosphere density / haze | 0.28 / 1.2 | 0.36 / 2 |
| ColorCorrection contrast / saturation | 0.08 / 0.04 | 0.10 / 0 |
**Order:** test 3 materials on one house, check colour tinting and grain direction, then one hamlet with props, phone test, owner look, then village by village.
