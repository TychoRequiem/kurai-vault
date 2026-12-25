# Set 8 in main: Sand 51, 52, 53, and the weld repair in Wear.Dress, 2026-12-25 (helper, tag KuraiSandSet8)
**In main's Edit. Not saved by me, not published, no play test.** Pictures: `progress/clothing/set-8.jpg`, `progress/clothing/sand-village.jpg` (all twelve).

| Look (Sand) | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `cordjacket` "Cord Jacket" (51) | elbow, stripeshorts, cordjacket, tiebelt, boundsandal, acc_hip_pegpouches, head band night | 8,974 | 4 |
| `highrobe` "High-Collar Robe" (52) | longsleeve, gathered, highrobe, robesash, opensandal, acc_arms_layerplates, neck band night | 8,846 | 5 |
| `craftsfolk` "Leather Apron" (53), townsperson | splitshirt, gathered in flax, bibapron, crosssandal, acc_head_linencap | 8,248 | 4 |

- **New ids, for everyone:** `cordjacket`, `elbow`, `stripeshorts`, `tiebelt`, `highrobe`, `robesash`, `splitshirt` (all .sand); without village `bibapron`, `acc_hip_pegpouches`, `acc_arms_layerplates`, `acc_head_linencap`. New dye `flax` #bfbdb7 on `gathered.sand`, `chalk` #d0cfcb for the cap.
- Old and new catalogue compared: 450 to 461 ids; nothing gone or changed, no part hides its own piece, no existing look loses a part.
- **Townsperson:** as Sand 50, a look only; Citizens does not read it.
- **Side effect:** three more plain looks, so Sand student and genin NPCs may get other clothes than before (as with set 7).

## Colours, seen at clock 8.3
- Shorts **#656463** (was #6c635f, read as brown). Tie belt **#706c69** (was #6f6664).
- Stripe: was brick red in the sun. Colour map repainted to what a dye #5f3944 shows (`src/stripe_v51.py`, run it after every `build_s51.ps1 -Paint`). Matches the tunic of 48 by eye.
- Shirt of 53 #8c7c62, as the vest of 50. Sandals #463c38. The rest as in the notes of 51 to 53.

## The repair: Wear.Dress
- **Change:** new local function `hang(acc, limb)`: makes the same AccessoryWeld as the engine (same name, parts, C0, C1), before the piece goes on the character; also after `seat` in `flak()`. No matching attachment on the limb: the engine does it, as before.
- **Count, same test, 5,760 pieces, ten figures a frame:** before **9 wrong** (7 on their own Handle, 2 out of place with the right limb), after **0**. Never two welds.
- **Old against new, 9 outfits, size 1 and .75, 920 comparisons** (dressed, bought flak on, off, changed clothes): the same place, size, tint and limb, except where the pieces differed: 33 accessories after the flak, one shin wrap that hung on its Handle in the old one. A second test of 27 accessories showed which side was wrong: the old one.
- **Also cured:** with a bought flak on and off, the old code left some accessories 1 stud off (6 of 27 kinds in that test; C1 was 0). Now 0 of 27.
- Taking clothes off leaves nothing behind. Also right: body not anchored (does not move), dressed outside the world, clone, out of the world and back. Moving cloth finds its panels (14, 14, 11 bones, attached).

## Neck headband
`HeadbandNeck.Under` is now `"DuneCowl DuskTop HighRobe:In"` (was `"DuneCowl"`): a list, and `:In` names another version. Wardrobe.Build and KuraiWardrobe.Dress read it. 8 and 49 take HeadbandNeckLow. 52 takes the new Kit part **HeadbandNeckIn** (the same, .11 shallower): with Low the ties came through the back of the robe.
Clothing screen code run in the editor for all Sand and Leaf looks: as many parts as the server; the same as before, except the three looks with these neck bands.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v51 | 102383564555296 | 80060172842744, 91693119493143, 89091205050486, 73459694010727 |
| v52 | 100148409510034, HighRobeFront 123019254204783, HighRobeBack 95369764885219 | 100513468142322, 110346262795875, 112166054714526, 80123012703080 |
| v53 | 99097956533808, WorkBibSkirt 122183618517931 | 76195334148207, 115988019268191, 111651254186936, 86444989429350 |

Shirt of 53: 138685273917144. Not used any more: 133913606521206 (old colour), 120283675649535 (normal map that did not load; the second upload of the same file did).
From the shared models: PegPouches (aw), LayerPlatesR/L, LinenCap (au). By hand: `Bare` CordJacket .1, HighRobe .3, WorkBib .25 (estimates), `HidesHair` on LinenCap. HighSleeve in slot UpperArm, as the other sleeves. No bone was missing.

## Hide rules
- Apron: off under every piece in the slot over (except the loose collar) and with the dress of 50.
- Cord Jacket: takes off neck band, neck cloths, cowl, shoulder pieces and wide sleeves; close sleeves stay under it.
- High-Collar Robe: as the Split Dress, but the neck band stays; its sleeves take off wraps, bracers and long gloves.
- Peg Pouches: take the place of the apron bow; off with vest 10, drape 11, robe 12, coat 48, vest 50.

## Undo
Backups `KuraiCombatOld.<Name>_sandset8_2026-12-25`: KuraiClothingCatalog, KuraiClothingWear, KuraiClothingWardrobe, KuraiWardrobeDress (= StarterGui.KuraiWardrobe.Dress), KuraiClothFar (switched off: switch on), KuraiClothMotionModule (not changed).
**Only the repair:** put KuraiClothingWear back. **All:** put them back, `HeadbandNeck.Under` to `"DuneCowl"`, remove HeadbandNeckIn, the Kit parts of sets v51, v52, v53, and PegPouches, LayerPlatesR/L, LinenCap. No old Kit part was replaced. If the scripts were edited later, take out only what is marked KuraiSandSet8.
On disk: v51 before the repaint in `world-art/clothing/models/old_v51_set8/`.

## Checked
Each look front, side, back; sprint at two moments and from behind, slide. Motion check, 312 moments each: **skin 0 for all three** (51: 2 and 52: 4 points of drawn shirt in the neck opening; 53: none).

## Small faults
- 49: a tie of the neck band comes through the back as a tiny dark spot, black on black.
- 51: faint line across the hip, as 7 and 8. Spiky hair sticks a little through the collar at the back.
- 52: long front hair comes through the chest in a sprint. Slide: front panel stands up before the belly.
- 53: slide: the apron flies up, trousers show. Small gap round the head under the cap.

**Not checked:** play test and real players, clothing screen by eye, hide rules by eye, mixes, other dyes, small body by eye, far version, high kick, sweep, next to Leaf 2 and 43.
