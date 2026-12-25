# Water moves in the style of Water Lash (25 December 2026, for SmexyWaffles). Water Ball INSTALLED in main: ball approved, new ending waits for a verdict; the other three to do
SmexyWaffles: "use water lash already in the game as inspiration for the style". So: solid 3D bodies of water with torn edges and Water Lash's own paint, instead of pictures that turn to the camera.
Look: `progress/jutsu/water-ball-solid.mp4` and `.jpg` (on SmexyWaffles' PC only).
- **Changed in main:** `ReplicatedStorage.Kurai.InkWater` (24,473 -> 24,411 characters, tag KuraiSolidWater: charge, ball, splash; River Jet's hit uses the same splash) and eight new pieces in `InkParts`: `wball0-3`, `wburst0-3` (3,740 to 5,366 triangles, one on screen at a time).
- **Undo:** text of `ServerStorage.KuraiCombatOld.InkWater_solidball_2026-12-25`; the pieces can stay.
- **Uploaded** (group 10611047, approved): shapes 70766185982792, paint 133077747395994. The upload turns shapes 180 degrees about Y (`TURN` in the code).
- **Source:** `vfx-models/elemental-3d/water-new/` (`ball.py` shapes, `look.py` preview, `glb.py` upload file), `jutsufx/ink/water-new/` (`ball.part.luau`, `build.py`).
- **Play test** (dummy on dummy): Water Ball 15 four times, River Jet 14; no script errors, nothing left behind. Settings are back: SaveInStudio true, TravelServer on, PlaceRole Menu.
- **New ending** (SmexyWaffles: "yeah keep it like that just the end of the move feels weird"): six moments of one splash (`splash.py`, pieces `wsplash0-5`, 3,584 to 7,812 triangles, shapes 83793634750552): lands on the body, opens, gets holes, strands, falling drops. No empty frame any more at the throw or the hit. Script now 25,233 characters. Clip `progress/jutsu/water-ball-end.mp4`, frames `.jpg`. Undo: script `KuraiCombatOld.InkWater_splashend_2026-12-25` together with the four pieces in `KuraiCombatOld.InkParts_wburst_2026-12-25` (back into InkParts). Tested: 15 every cast, no errors.
- **Open:** walls, slopes, night, other players and many casts at once not tested. The sound is unchanged. Place not saved by hand, not published.
- **Next, same style:** River Jet, Wellspring, Rising Tide.
