# Accessories of Mist 54, 55 and 56 (helper, mist-acc11), 2026-12-26
**Seven items modelled offline, five present ones reused, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/mist-acc11-wip.jpg`. The repaint of the clothes of 54 is in [[2026-12-25-helper-mist54]].

| Draft | Item | Id (proposal) | Slot | Kit part (limb) | Triangles | Dye in the picture |
|---|---|---|---|---|---|---|
| 55 | Iron Layers (plates + strap, one item) | `acc_arms_ironlayers` | Shoulders | IronLayers (Right Arm), RingStrap (Torso) | 424 + 304 | #463c38 |
| 55 | Iron Shin Guards | `acc_legs_ironshin` | Leg gear | IronShinR/L (Legs) | 364 + 364 | #463c38 |
| 54 | Plain Wooden Mask | `acc_face_plainmask` | Face | PlainMask (Head) | 424 | none (`Fixed` white) |
| 54 | Capsule Belt | `acc_hip_capsulebelt` | Hips | CapsuleBelt (Torso) | 728 | #2b3444 |
| 54 | Splint Bracers | `acc_hands_splints` | Hands | SplintGuardR/L (Arms) | 310 + 310 | #2c4a5a |
| 56 | Fish Tray | `acc_back_fishtray` | Back | FishTray (Torso) | 472 | none (`Fixed` white) |
| 56 | Striped Towel | `acc_legs_stripetowel` | Leg gear | StripeTowel (Torso) | 208 | #c6c9cf |

- **The dye** colours the leather of the plates, strap and shin guards, the cloth of the bracers and towel, and the cord of the belt. Always the same: iron #59626f (a quarter metal, so it stays dark grey), ring #8d9298, wood, bamboo, dark cord (as #2b3444), stripe of the towel (as #4b5d76). Further dyes: leather #2d313c, #574b46; bracers #2b3444, #4b5d76, #5c687c; towel #b5ad98.
- **Sheet:** one new one, `hq_mist_acc11_*` (1024 in the game), used to y 1509 of 2048.
- **Files:** `world-art/clothing/src/mist_acc11.py`, `build_ma11.ps1 [-Paint] [-NoBuild] [-Looks '54','55','56','55x']`, `look_ma11_make.py` (uses `look_mau.py`), `pic_ma11.py`, `gen_ma11.py` (part list); `models/hq_mist_acc11.glb`, `mist_acc11_parts.json`. For the whistle in picture 54, first copy `hq_a42_leaf42.glb` to `hq_acc42.glb` in `models/`.

## Reused
- **54, whistle:** Wood Whistle of 42 (`acc_neck_whistle`). Comes out of the hood on both sides; brown cord instead of blue. It hangs about .2 in front of the jacket, it was made for a vest: bring it in with ThinScale.
- **55, belt pouch:** Toggle Pouch, #463c38. **55, headband:** the present Forehead Band, #2b3444.
- **56, head scarf:** Linen Headscarf of 44, #c6c9cf. **56, purse:** Drawstring Bag of 14, #4b5d76; hangs over the linen band beside the bow.
- Looked at but not used: Bamboo Belt of 45 (five tubes on leather, hangs at y -.60, in the moving cloth), Layered Plates of Sand 52 (leather, four plates, both shoulders).

## Sizes (own limb)
| Part | y from / to | Off the body |
|---|---|---|
| IronLayers | .16 / 1.17 | stays outside arm x -.53: turns away from the head |
| RingStrap | .02 / 1.11 | .10 to .12; outside a collar of .67 |
| IronShin | -.54 / .15 | plate .14 to .21 in front, upper cord .17 to .19 (over gathers of .155) |
| PlainMask | -.55 / .50 | .64 to .70 from the middle; cord .62 to .65 |
| CapsuleBelt | -.50 / -.14 | cord .17 to .19, capsules to z -.76, wearer's left |
| SplintGuard | -.76 / -.23 | .10 to .14, over a bandage of .063 |
| FishTray | -.20 / 1.16 | z .67 to .80; cord in front to -.74 |
| StripeTowel | -.50 / .06 | z to -.72, wearer's right, x .58 to .99 |

## Hide rules (proposal, not tested)
- **IronLayers + RingStrap:** as the plates of Sand 52. Off with capes, shawls, puffed sleeves and wide collars. RingStrap only over close tops: off under vests, coats, jackets (as CrossStraps) and with things that have a strap of their own (CaneTube, PaperUmbrella, FishTray).
- **IronShin:** off with high boots, knee pads and long coats. Goes with half skirts and gathered trousers.
- **PlainMask:** as the full masks (hides nose cloth, half mask, forehead band, glasses), **but TieHood of 54 and NightHood must stay**. No HidesHair.
- **CapsuleBelt:** over PanelWrap and MistWaistWrap; off with other belts, sashes, ToggleCoil, WrapRoll, MediCase and StripeTowel.
- **SplintGuard:** over LongWrap; off with LongGlove, Work Gloves, other bracers and wide long sleeves.
- **FishTray:** off with capes, packs, BandScroll, PaperUmbrella, CaneTube. DrawBag, LongBib and LongBibBow may stay.
- **StripeTowel:** made for LongBib of 56, where it goes in over the edge of the apron. Off with belts and front pouches.
- **Clash in 55:** shin guards and Toggle Pouch are both Leg gear, so not together. In the look I would take the pouch and leave the shin guards loose; the worn drawing has neither. The Toggle Pouch hangs to y -.59, partly over the moving half skirt behind.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_ma11.py` (does not touch `slots.json`). No ThinScale or ThinShift.
2. Catalog: seven items with the rules above; turn by 180 for the tray. KuraiClothFar: all SMALL, except IronLayers and PlainMask.
3. Looks: 54 mask, whistle, capsule belt, bracers; 55 plates, headband, pouch; 56 scarf, tray, purse, towel.
4. Look once in the game light: the grey of the iron, the mask and the bamboo. The Blender preview shows them warmer and lighter.

## Other than drawn
- 55: ring of iron instead of brass (standard: no gold); leather edge narrow; laces only where two plates meet. Shin guards shorter and wider, because the shin of the R6 body is short.
- 54: capsules small, so everything stays above y -.50; all three on one side, clear of the bow. Bracers with seven splints round the arm, so some show from every side; two small knots per bracer instead of four.
- 56: tray on a cord over the shoulder instead of in the hands; towel without the blue tie, tucked in behind the edge of the apron.

## Small faults
- 54, head far down: the chin of the mask goes into the neckline, and the mask touches the whistle cord.
- 55, slide: the half skirt covers the shin guard of the raised leg. Between the plates and the strap a strip of bare shoulder shows.
- 56: without an apron the towel starts loose on the shirt. The cords of the purse end on the back of the shirt, there is no belt at that height.
- Shin guard on bare legs stands .1 to .2 off. Capsule Belt 728 is just over 700, towel 208 is under 350.

**Seen (Blender, own poses, not the game's animations):** each on its own finished outfit (54, 55 and 56 as they were on 26 December): front, side, back, sprint, close by; 54 also head turned and down; 55 also raised arms and slide; mask also without hood. Three rounds; 54 and the mask cord checked again after the last correction.
**Not checked:** Studio, hide rules, high kick, the back in a slide, other dyes, hair with the mask, small body, far version, mixes with other outfits. The strap on the wearer's left side is hidden by the arm in every picture.
