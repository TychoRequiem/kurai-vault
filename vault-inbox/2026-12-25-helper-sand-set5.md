# Set 5 in main: Sand 7, 8, 9 with accessories, 2026-12-25 (helper, tag KuraiSandSet5)
**In main's Edit. Not saved by me, not published, no play test.** Picture: `progress/clothing/set-5.jpg`.

| Look (Sand) | Worn | Triangles with accessories and headband | Sheets |
|---|---|---|---|
| `sunshawl` Split Dress (7) | bare, gathered, tie, **ringbelt, acc_hip_slantbelt, acc_back_flatscroll**, opensandal, longwrap, head band night | 8,726 | 5 |
| `dune` Dune Wrap (8), was Dune Coat | bare in bark, **wideshorts, dune, hipcloth, wrapsandal, acc_hands_laceguard**, neck band night | 9,430 | 4 |
| `flak_fit` Quilted Vest (9), was Fitted Flak | **nightsleeve**, gathered in earth, **fit, longsplit**, opensandal, **acc_arms_roundcaps, acc_hair_napecloth**, head band night | 8,662 | 5 |

- **Changed, id and colour ids kept:** `dune.sand` "One-Sleeve Wrap" (wrap top + cowl), `dunewrap.sand` "Dune Cowl" (cowl alone), `fit.sand` "Quilted Vest" (still from chunin, now for everyone). `gathered.sand`: SandGatherHip instead of SandHip, extra dye earth #463c38. `opensandal.sand`: SandOpenSandal + SandFoot, so Sand 7 has them too.
- **New:** `onewrap.sand` "Bare Neck Wrap", `hipcloth.sand`, `wideshorts.sand`, `wrapsandal.sand` "Bound Sandals" (sandal + shin wrap, one dye), `nightsleeve.sand`, `longsplit.sand` "Long Slit Skirt", `ringbelt` and the five accessories above.
- Old and new catalogue compared: no id and no colour id gone, all looks of all villages point to existing pieces and dyes.
- **Trousers of 9:** BaggyLeg (ends y -.39), closest to the ankle; SandGatherLeg not used.

## Colours, seen at clock 8.3
- Cowl **#5f3944** (was #664548: brick red in full sun). Only for `dune` and `dunewrap`; the Wrap Dress of Leaf 44 keeps #664548.
- Wrap top own **#4d4442** (was #574b46, orange-brown in the sun); #574b46 is now its dye bark.
- All leather, sandals, shin wraps, trousers of 9 start in #463c38: brown, not orange. Headbands of the three looks in night, as drawn: the own colour of the Sand band turns ochre.
- Vest and caps #aaa598, hip cloth #989286, nape cloth #bfbdb7: right as they were.

## Assets
| Set | Model | Maps c, n, r, m |
|---|---|---|
| v08 | 75799120291159, DuneEnd 111005643799320 | 134601347540132, 120964267581549, 76962593316420, 114264134364152 |
| v09 | 102139755860073, front 90184260126638, back 120431687290513 | 114742567758698, 114230871694736, 136189576813401, 95695211355766 |
| ss (sand shared, all 13 parts) | 94974323171708 | 120186961168563, 83077358620272, 96006123407142, 75804377884537 |
| au (acc upper, all 11 parts) | 137463953646417 | 133603068794556, 103580740567342, 81501706556713, 128924884078731 |
| aw (acc waist, all 6 parts) | 139976172184217 | 130827302306494, 91055241005763, 81241825863398, 97455591201007 |

29 new Kit parts, no old one replaced (SandHip, DuneCoat, DuneTailR/L stay in the Kit, unused). By hand: `Skin` on SandFootR/L (accessory and Handle) and not double sided; `Bare` .3 on DuneTop, .1 on QuiltVest. ClothMotion = the file on disk of 21:15 (34,492 characters).

## Undo
Backups `KuraiCombatOld.<Name>_sandset5_2026-12-25`: KuraiClothingCatalog, KuraiClothFar (switched off: switch on), KuraiClothMotionModule (= KuraiWardrobeNet.ClothMotion). Put the three back and remove the 29 Kit parts (sets v08, v09, ss, au, aw). If the scripts were edited later, take out only what is marked KuraiSandSet5.

## Checked
- Next to Leaf 43 in the same light; front, side, back; walk, sprint at five moments (also from behind and below), slide, high kick with the cloth moving. Bones: 14 per panel, all attached.
- Motion check, 312 moments: **8 and 9: 0**; 7: 2 points in every clip, the V of the neck, as before.
- Nape Cloth on six hairstyles: fits, also on nearly bald.

## Small faults
- 9, slide and high kick: the front skirt halves bunch up at the belly; in a sprint the trousers show through the slit.
- 8: the neck plate sits in front of the chin (place of every neck band); tails of the band hang over the cowl.
- 8, sprint: end of the lacing sticks out a little below the guard.
- 7: Ring Belt and scroll case nearly one colour from far away. High kick as in the moving-cloth note.
- Not tested: Hip Cloth over the Split Dress or Wrap Dress (same thickness, may flicker).
- One test figure of about 40 had its back panel and head left behind in the editor; the same figure made again was right. Seen as a fault of the crowded test spot, cause not found.

**Not checked:** play test, clothing screen, hide rules by eye, other dyes, small body, far version, other combinations.

## Next import (10, 11, 12)
1. **Already uploaded, do not upload again:** ss, au, aw. Take SandGatherLeg(Short), SandCrossSandal, DesertCloth + DesertPlate, DoubleRoll and so on from these models with KuraiClothTool_Add (centres: `gen_saw.py`, `gen_sau.py`, `sandshared_parts.json`).
2. Upload with `open_cloud_invoke` and look at each operation: one of nine answered "Unknown Error"; the second try worked.
3. In `Catalog.Hides`, a loop that adds a new skirt wherever an older one is hidden also adds it to its own list, and it hides itself (happened with 9). Skip its own part, then test: no part hides another part of its own piece.
4. `KuraiCombatOld.KuraiClothTool_StageS5`: own spot and folder, clock 8.3, `Village = "Sand"`. For moving figures: S.Make, E.Start, E.Show, then S.Row.
5. Wait 6 to 8 s after S.Load, or the pictures are blurred.
6. Leather in #463c38, headband in night, browns darker and greyer than in Blender.
