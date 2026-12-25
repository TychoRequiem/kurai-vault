# Shared Sand pieces (sandals, shin wraps, gathered trousers), 2026-12-25, sand-shared
**Modelled and painted, offline only. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/sand-shared-wip.jpg`.

**NAMES: every part starts with `Sand`.** `OpenSandal`, `BareToes` and `ShinWrap` are parts of Leaf 4 that are already in the Kit (`slots.json`, Catalog); the same names would have replaced them.

| Part (each R and L) | Triangles, pair | Size x, y, z | Centre in the limb (R; L has -x) | For |
|---|---|---|---|---|
| `SandOpenSandal` | 664 | 1.141, .520, 1.530 | .0268, -.7500, -.1675 | 7, 8, 9, 10, 12, 48, 49, 51, 52 |
| `SandCrossSandal` | 680 | 1.142, .456, 1.530 | .0266, -.7820, -.1675 | 50, 53 |
| `SandFoot` (toes and bare instep) | 542 | 1.000, .292, .364 | 0, -.7460, -.6841 | **always with either sandal, tint = skin** |
| `SandShinWrap` | 432 | 1.101, .595, 1.115 | .0067, -.2375, -.0002 | 11, 48, 51 linen; 8 bark |
| `SandGatherLeg` (ends below the knee, **lower end y -.312**) | 984 | 1.254, 1.354, 1.309 | .0267, .3650, -.0098 | 9 |
| `SandGatherLegShort` (**lower end y -.162**) | 984 | 1.264, 1.204, 1.313 | .0294, .4400, -.0095 | 11, 48 |
| `SandGatherHip` (one part, Torso) | 440 | 2.107, 1.003, 1.105 | .0007, -.9214, 0 | all gathered trousers |
| reused `BaggyLeg` (43, sheet l43; ends y -.39) | 1,104 | | | 7, 10, 12, 52, 53 |
| reused `LongWrap` (Sand 7, sheet v07) | 1,200 | | | 7, 11, 49 |

Exact numbers: `models/sandshared_parts.json`. Sandals with feet are 1,206 triangles; the present ones are 2,352.

- **Files** (`world-art/clothing/`): `models/hq_sandshared.glb`, `hq_sandshared_*_1k.png` (colour = `color_game_1k`), `src/sand_shared.py`, `build_sshared.ps1 [-Paint] [-NoBuild] -Looks ss2`, `look_sshared.py`, `look_ss*.json`, `pic_ss.py`. One new 1024 sheet; free now: a strip of about 7% along the bottom.
- **In your own picture:** add `sandshared` to `sets` and to `tag`, tint `SandFoot` with `"skin"`, and hide the parts you do not use (the glb holds all of them).
- **Colours tried:** open sandal #574b46 and night #303136; crossed sandal #6f5a4a (new value, between bark and #86705a); wraps #d0cfcb and #463c38; trousers #463c38, #303136, #bfbdb7. All other parts take any dye.

**Changed after the first version (19:39): SandGatherLeg is .15 longer**, lower end from y -.162 to -.312, asked for by Sand 9. Same names and triangles, but its size and centre changed, and most pieces moved on the sheet: load glb and maps together again.

**Added after that: `SandGatherLegShort` R and L** for 11 and 48, so .33 of the shin wrap shows instead of .18. Its painting is on the free part of the sheet; the older parts and their places on the sheet did not change. **Every look file that loads `sandshared` must now hide the leg it does not use**, or both show at once.
- Rendered with the outfits of 11 and 48 (`checks/ss11.jpg`, `ss48.jpg`; `src/look_ss11.json`, `look_ss48.json`): trousers and wrap meet without a gap, standing, sprint and slide.
- In the slide of 48 the trousers come through the coat in a small spot at the hip. The longer leg does it too; with the short one the spot is a little larger.

## Choices
- Sand 9: its hem is at leg y -.12, so .19 of the gathered end shows below it (worked out, not rendered with the skirt). Its drawing goes down to the ankle; BaggyLeg (y -.39) comes closer still.
- SandGatherHip has the shape of SandHip of 7 on the shared sheet, so other outfits do not load v07 for it. 7 can keep its own.
- 11 is drawn with a closed instep: the present OpenSandal + BareToes of Leaf 4 are closer to it than the new one.
- No buckle: the ankle strap ends in a plain leather loop. Smooth leather sole with a heel line and a stitched rim, no zigzag.
- Crossed sandal: the straps cross on the instep and run on as the heel strap. The drawn extra strap from the heel strap down to the sole is left out.

## Room
- Ankle strap y -.49 to -.58, .066 off the leg. Crossed sandal: highest point about y -.56.
- Shin wrap y +.06 to -.535, about .045 off the leg; its top must be covered by trousers or shorts that reach below y +.05.
- Forearm wraps y +.20 to -.82, about .05 off the arm: fine with a sleeveless top. A sleeve that comes below y +.20 meets them.
- **Drawn trousers under it must end above the hem:** y -.16 with SandGatherLegShort, -.31 with SandGatherLeg, -.39 with BaggyLeg. The test used `leaf4_pants`, which has a dark band to about -.4; with SandGatherLegShort that is only hidden by the shin wraps.

## Small faults
- A faint line across the hip where the leg comes out from under the hip piece, clearest in linen. 7 has the same shape there.
- From above, a flat bit of skin shows between toes and toe band.
- On the crossed sandal the straps of both feet meet in a small point between the legs.

## Checked and not checked
- Checked offline: every piece loose and worn, front, side, back, sprint from behind; sprint from the front and side and a slide once each. Preview light and poses are the estimates of Sand 7.
- LongWrap only on bare arms with the drawn sleeveless shirt, standing. **Not with the real tops of 11 and 49**, which were not there yet.
- Not checked: Studio (colour, skin next to the real leg, motion check), walk, kick, other skin colours.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit slots: sandals, SandFoot and SandShinWrap = Feet, SandGatherLeg, SandGatherLegShort and SandGatherHip = Legs. `slots.json` not changed.
2. SandFoot gets the skin colour the same way as BareToes; check it next to the leg first.
3. Hide rules: SandOpenSandal and SandCrossSandal as OpenSandal, SandFoot as BareToes, SandShinWrap as ShinWrap, SandGatherLeg and SandGatherLegShort as BaggyLeg, SandGatherHip as BaggyHip.
4. `opensandal.sand` and `gathered.sand` in the note of Sand 7 still name the old parts.
