# Set 7 in main: Sand 48, 49, 50 with accessories, 2026-12-25 (helper, tag KuraiSandSet7)
**In main's Edit. Not saved by me, not published, no play test.** Picture: `progress/clothing/set-7.jpg`.

| Look (Sand) | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `travel` "Travel Coat" (48) | slittunic, shortgather, coat_travel, togglebelt, boundsandal, head band night | 9,942 | 4 |
| `duskwrap` "Dusk Wrap" (49) | dusktank, widelegs, duskwrap, dusksash, longwrap, opensandal, acc_arms_twinplates, neck band night | 7,546 | 5 |
| `townsfolk` "Long Vest" (50), townsperson | longdress, longvest, townsash, crosssandal, acc_head_headscarf in garnet | 8,686 | 3 |

- **New ids, all .sand, for everyone:** `coat_travel` (over), `slittunic` (top), `boundsandal` "Bandaged Sandals" (feet, linen fixed), `duskwrap` (over), `dusktank` (top), `dusksash` (belt), `widelegs` (legs), `longdress` (top, shirt and trousers drawn), `longvest` (over), `townsash` (belt), `crosssandal` (feet, also for 53). Without village: `togglebelt`, `acc_arms_twinplates`. New dyes: garnet #5f3944 (headscarf), dust #989286 (plates).
- Old and new catalogue compared: 13 new ids, no id, colour id or look gone, no part hides its own piece, no existing look loses a part, all looks point to existing pieces and dyes.
- **Townsperson:** registered as Leaf 44 and 47: a line in `CUTS.Sand` in the Catalog. `Citizens` does not read those looks (not for the Leaf either), so nobody without a rank changes clothes. To dress a citizen in it, Citizens needs a way to a catalogue look.
- **Side effect:** Wardrobe picks clothes for student and genin NPCs by number out of the plain looks. Three more looks: such NPCs of the Sand may get other clothes than before, also these three. Same as with earlier added looks. Not checked which Sand NPCs there are.

## Colours, seen at clock 8.3
- **Ochre of the vest, for 50 and 53: #8c7c62.** Seen next to it: #857661 more orange, #8a785b and #89795a yellower and stronger, #8f7a55 golden.
- Wine of tunic, sash, under-top and headscarf **#5f3944** (was #664548). Sandals **#463c38** (was #574b46). Coat, dress, black, town sash as in the notes.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v48 | 82763474565925, TravelFrontR 133011727127400, L 100531061873423, TravelBack 103900797289865 | 106863716576116, 70604103393179, 77864407355537, 94167702535937 |
| v49 | 79215041727950, DuskLegR 129216787154653, L 127549527261137 | 80697452180545, 103884153662841, 87177784928643, 91974943708495 |
| v50 | 117868347396441, DressFront 80178242139187, DressBack 138381570032104, VestFront 118581259482041, VestBack 83767079691800 | 92053781030147, 125042291609989, 79948337528802, 133170523282119 |

Drawn (from `templates/game/`, the version cloth.py says to upload): sand48_shirt 130615689286114, sand49_shirt 93310536694658, sand50_shirt 116014603890475, sand50_pants 85825834704847. From the shared models: ToggleBelt (aw), TwinPlatesR/L (au), SandCrossSandalR/L (ss).

## By hand in the Kit
- **TownVestFront came in with 13 bones instead of 14:** the import leaves out a last bone without weight (OF_c2_r4, in the open middle). Without it the script skips the whole panel. Added as a Bone.
- **DuskLegR/L:** attribute `Part` with the R and L kept, because ClothMotion looks for those names; the import tool takes the letter off.
- `Bare`: TravelCoat .1, TownVest .1, TownDress .5, DuskTop .3 (estimates).

## Moving cloth
48, 49, 50 seen in walk, sprint at two moments (front and behind) and slide. All panels attached. **No value changed**; main = disk (38,534 characters).

## Undo
Backups `KuraiCombatOld.<Name>_sandset7_2026-12-25`: KuraiClothingCatalog, KuraiClothFar (switched off: switch on), KuraiClothMotionModule (not changed). Put the first two back, remove the Kit parts of sets v48, v49, v50, and ToggleBelt, TwinPlatesR/L, SandCrossSandalR/L. No old Kit part was replaced. If the scripts were edited later, take out only what is marked KuraiSandSet7.

## Checked
Each look front, side, back; the moments above. Motion check, 312 moments each: **skin 0 for all three** (49: 2 points of drawn shirt in the neck opening; 50: many points of drawn linen, because this check sees the panels standing still).

## Pieces that do not hang on: what I saw
- **What goes wrong:** the engine makes the AccessoryWeld with the right places (C0, C1) but `Part1` = **the piece's own Handle** instead of the limb. It stays behind where it was made. Seen on HeadScarf and, in a count, on 7 pieces of 4 kinds. Taking it off and on again does not repair it: the wrong weld stays. Why the engine does this I do not know. Welded to the head instead of the limb: not seen this time.
- **Count, figures made ten per frame:** engine's own weld 7 of 5,400 wrong, all 7 in the first batch of 900; weld made by us before the piece goes on the character 0 of 5,400, never two welds. Points to a cure, does not prove it.
- **Proposal, not done:** in `Wear.Dress`, right before `acc.Parent = character`: find the attachment of the limb with the same name as the one in the Handle; if it is there, `Instance.new("Weld")`, name AccessoryWeld, Part0 = h, Part1 = limb, C0 = a.CFrame, C1 = that of the limb, parent h. `flak()` takes pieces off and on again: the weld must get the new C0 there (`seat`). The clothing screen places pieces itself. Test: small body, bought flak on and off, respawn.

## Small faults
- 48: the bandage is a narrow strip (shared leg, as in the note of 48). Sprint: the raised thigh pushes a fold of trousers up to the belt. Slide: front panel stands up, trousers show at the hinge.
- 49: the plate of the neck band sits in front of the chin, as every neck band. Sprint: a light edge where the leg comes out of the hip. The sash gives the only colour; collar and band are nearly one black.
- 50: slide: the dress flies open far, sandals and drawn linen show. Sprint: a small light corner beside the sash at the hinge.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, tunic without the coat, vest without the dress, other dyes, small body, far version, high kick, sweep, next to Leaf 2 and 43.

## Next import (51 to 53)
1. Uploaded already: PegPouches (aw), LayerPlatesR/L, LinenCap (au). `crosssandal.sand`, `shortgather.sand` are there. Vest of 53 in #8c7c62.
2. **Count the bones per panel and compare with the ClothMotion entry; add a missing last bone by hand. Check that `Part` is exactly the name in Garments.**
3. PegPouches, LayerPlates, LinenCap: add by hand to the hide lists, with TravelCoat, TownVest, ToggleVest, OpenRobe. New belts and back pieces are hidden by TravelCoat and TownVest by themselves.
4. After making a figure, check `AccessoryWeld.Part1` against the limb and make it again if wrong. A backdrop of 160 x 240 lets all figures stand in rows above each other.