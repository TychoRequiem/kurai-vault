# Stone 61, garments (maroon short-sleeved shirt, laced leather chest guard, narrow belt), 2026-12-26, stone-60s-a
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-61-wip.jpg` (drawings, front, side, back, walk, sprint five times, slide, close). White light, no colours tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneShortTee | Torso | 1,440 | #5f3944 |
| StoneShortTeeSleeveR/L | arms | 612 each | #5f3944 |
| StoneLaceGuard (two plates, straps, thongs) | Torso | 1,492 | #574b46 |
| StoneFlatBelt (belt slot) | Torso | 320 | #463c38 |
| shared: LongWrapR/L | arms | 600 each | #b5ad98 |
| shared: SandGatherHip, StoneBalloonLegR/L | | 440, 556 each | #9a7a48 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #303136, #303136, skin |

**Own parts 4,476; whole look 8,978; one new 1024 sheet v61; no panels, no bones.** Sizes and centres: `models/stone61_parts.json`.
**Painted, not dyed:** thongs (as a dye of #64503e), light stitching on the leather (#86735a), small dull eyelets.
Drawn: `leaf5_shirt.png` (short sleeves, end y .22; as it is) in #5f3944, `leaf43_pants` in #9a7a48.

**Files** (`world-art/clothing/src/`): `stone_61hd.py`, `gen61.py`, `looks61.py`, `look_t61*.json`, `pic_t61.py`, `build_t61.ps1 [-Paint] [-NoBuild] -Looks t61,t61z` (call with `&`; pictures with `look_t60.py`). In `models/` (this PC only): `hq_v61.glb`, `hq_v61_*_1k.png` (colour = `color_game_1k`).

## Measures and room for accessories (neck headband only in the drawing)
- Shirt: hem y -.45 under the belt (-.27 to -.475), sleeve ends at y .14, neck band top y 1.10 behind, 1.08 in front, out to .645.
- Guard: plates y .72 to -.17, x up to .90, outside .13 to .146 off the body; straps x .50 to .94, top y 1.10, .04 thick; thongs on the sides .08. The knots hang to y -.33 at x .80, in front of the belt.
- Neck headband: from radius .65, above y 1.10; it meets the straps from x .65 on.

## Ids (nothing changed; all new, numbers from 42 up)
| Id, proposal | What |
|---|---|
| `shorttee.stone` (top) | StoneShortTee + sleeves, own #5f3944 |
| `laceguard.stone` (over) | StoneLaceGuard alone, own #574b46; no rank |
| `flatbelt.stone` (belt) | StoneFlatBelt, own #463c38 |

The guard fits over a flat shirt (at most .09 off the body); hide rules as a vest, and never with coats, capes or thick jackets.

## Other than the drawing
- The plates end at x .90 in front and behind; the thongs cross over the side. Standing, the arms hide most of that; it shows in walk and sprint. Only the front has the tied ends.
- Straps sewn on top of the plate with a cross, from the garment drawing (worn drawing: behind the plate).
- The forearm wrap begins right under the sleeve: no bare elbow (`LongWrap` reaches y .20).
- No pockets on the trousers (standard).

## Small faults
- The leather is greyer than drawn and mustard #9a7a48 comes out more orange, in the white preview: judge both in the game light.
- The neck band dips a little in the middle, front and back.
- Shared: line across the trousers at the hip, yellowish linen on the wraps.

## Not checked
Studio, game light, kick, arms far up, guard over other shirts, shirt without guard, other dyes, hair, the neck headband.

## Left for Studio
Upload `hq_v61.glb` and the four `_1k` maps, `gen61.py slots`, Kit (5 parts), three ids, look, hide rules above.