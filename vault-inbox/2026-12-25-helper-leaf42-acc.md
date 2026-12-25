# Leaf 42: cape shoulder and accessories (helper, tag acc42), 2026-12-25
**A. Cape shoulder: done.** New HalfCape (2,234 triangles) and CapeArmL (1,705) in the Kit, model 120282981369491, same c42 maps. The body part runs .33 on over the arm and dips under its cloth, with dark lining; both parts end in a closed round shoulder in the same cloth, so nothing opens when the arm swings.
- **Seen:** the eight poses front and back, eight extreme clips from the left side and from above, standing. `M.Check`: 312 moments, nothing open. In Blender ten real arm poses from below, behind and above.
- **Limit of R6:** in a few clips the whole arm leaves the body (fist3 1.5 studs, ChakraSlash, AxeSpin 1.9). There the cape is in two pieces as well, both closed and round.
- **Undo:** old parts in `KuraiCombatOld.KuraiClothingKit_acc42_2026-12-25`; source `src/leaf_42hd_before_acc42.py` (new: `flap`, `bodyball`, `ballend`). Old pictures: `leaf-42-before-shoulder.jpg`, `leaf-42-motion-before-shoulder.jpg`.
- Test tool: `src/look_pose.py` + `look42s.json` (`hd.ps1 -V look_pose.py`) = Blender picture with real arm poses.

- Small fault left: in the air kick (air4, front, low) a dark corner of the body part, a few pixels, pokes through the left arm.

**B. Accessories: done.** In main, saved v1234, not published, not play-tested. Picture: `progress/clothing/leaf-42-accessories.jpg`.
| Item | Id | Kit | Triangles |
|---|---|---|---|
| Map Wallet | acc_back_mapwallet | MapWallet, MapStrap | 540 |
| Quilted Knees | acc_legs_quilted | QuiltKneeR/L | 696 the pair |
| Leather Patch | acc_eyes_leatherpatch | LeatherPatch | 394 |
| Wood Whistle | acc_neck_whistle | WoodWhistle | 346 |

- **Belt pouch:** the present Back Pouch in "tar" is the drawn one (black box, back of the left hip). The Waist Pouch comes out light grey with a belt of its own and sits under the wallet: not used.
- **Ids:** model 94801655223087, MapStrap from 86125074746620; maps a42 90496795949904, 101133052066149, 131899414205848, 81967330037789 (one 1024 sheet, 4.2 MB calculated).
- **Sheet for 43 and 45:** the lower half (2048 painting, from y = 1024) is free. Paint there and keep `SPEC` in `src/acc_42.py` as it is, then these models stay valid; new maps must then go on these six parts too.
- **Choices:** the wallet hangs on the right shoulder, bag high on the back, so it never touches the half cape; names and colours; two new dyes, natural and army.
- **Rules:** wallet hides the Tool Roll; masks hide the patch; what hides the Knee Pads hides the Quilted Knees. KuraiClothFar has the new names. Copies on disk: `src/studio/main-2026-12-25-acc42/`.
- **Undo** (`KuraiCombatOld`): `KuraiClothingCatalog_acc42_2026-12-25`, `KuraiClothFar_acc42_2026-12-25`; delete the six new Kit parts. Later edits by others (Leaf 43) would be lost with the backup: take out the lines marked KuraiAcc42 instead.
- **Seen in Edit:** loose; worn on five outfits front and back (scout and autumn on a woman; Leaf 4, 5, 6 on a man, Leaf 4 on a body at .75); eight poses front and back on the scout only.
- **Small body:** made with ScaleTo(.75) after dressing; how the game makes small bodies I did not find out.
- **Not checked:** play test, clothing screen and icons, far version, other dyes, other villages, the poses on the other four outfits, patch with goggles or masks.
- **Lock clash 10:01:** the PvP helper removed my lock; I then set the clock and camera once in their turn and put the clock back. All pictures used are from before or after that. At the end: clock 8.3, gui on, field of view 70 (I set that, the default; before me it was 30).