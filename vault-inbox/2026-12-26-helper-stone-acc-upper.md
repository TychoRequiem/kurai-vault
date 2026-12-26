# Head, neck, chest, shoulder, arm and hand accessories of Stone 19 to 24 and 60 to 65 (helper, stone-acc-upper), 2026-12-26
**Thirteen items modelled offline, the rest reused, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/stone-acc-upper-wip.jpg`.

## Per outfit
| Outfit | Drawn | What it becomes |
|---|---|---|
| 19 | headband | reused: Tied Band of Mist 16, #303136 |
| 19 | gloves with plates | Work Gloves of 47 #463c38 + **new** iron plates |
| 20 | headband with long ties | reused: Tied Band (its ties stay above the neck cloth) |
| 20 | yellow neck cloth with ring | **new** |
| 21 | headband | reused: Tied Band |
| 21 | bone hair pin; stone bracelet | **new**, both |
| 22 | headband | reused: Tied Band |
| 22 | plated shoulder guard | **new**, left. Iron Layers of Mist 55 is for the right arm; here pegs and sleeve are on the right |
| 22 | laced forearm guard | Laced Guard of Sand 8, **mirrored to the left**, same sheet |
| 23 | maroon head cloth with plate | reused: Head Cloth of Leaf 6, #5f3944 |
| 23 | bead necklace; gloves | **new**; Work Gloves #303136 |
| 24, 61 | neck plate | reused: the present headband at the neck, #303136 |
| 24 | bronze arm ring | **new**, left |
| 60 | headband; whistle | Tied Band; whistle **new**: the cord of the Wood Whistle of 42 goes through the stand collar |
| 61 | forearm plates | **new** |
| 62 | white head cloth; straw hat | Linen Headscarf of 44, #b5ad98; hat **new** (the Woven Hat is a pointed cone) |
| 63 | headband; bronze ring on a loop | Tied Band; the ring is already painted on the cloak of 63 |
| 64 | neck plate; stone beads | present neck headband; beads **new** |
| 65 | mustard head cloth; gloves; dust cloth | Linen Headscarf #9a7a48; Work Gloves #463c38; dust cloth **new** |

Waist, back and hip things of the drawings are for the other helper.

## New
| Item | Id (proposal) | Slot | Kit part (limb) | Triangles | y in the limb | Dye in the picture |
|---|---|---|---|---|---|---|
| Plated Gloves (19) | `acc_hands_plategloves` | Hands | HandPlateR/L (Arms) + present WorkGloveR/L | 40 + 40 | -.92 to -.68 | gloves #463c38 |
| Ring Neckcloth (20) | `acc_neck_ringcloth` | Neck | RingCloth (Torso) | 388 | .07 to 1.31 | #9a7a48 |
| Bone Pin (21) | `acc_hair_bonepin` | Hair | BonePin (Head) | 128 | -.13 to .72 | none |
| Stone Bangle (21) | `acc_hands_stonebangle` | Hands | StoneBangleL (Left Arm) | 120 | -.39 to -.14 | none |
| Riveted Shoulder (22) | `acc_arms_rivetshoulder` | Shoulders | RivetShoulderL (Left Arm) | 562 | -.02 to 1.17 | #463c38 |
| Laced Guard, left (22) | `acc_hands_laceguardl` | Hands | LaceGuardL (Left Arm), **own glb** | 352 | -.91 to -.04 | #463c38 |
| Stone Necklace (23) | `acc_neck_stonebeads` | Neck | StoneNecklace (Torso) | 474 | .52 to 1.15 | none |
| Bronze Arm Ring (24) | `acc_arms_bronzering` | Hands or Shoulders, whichever is free | BronzeRingL (Left Arm) | 84 | .40 to .67 | none |
| Corded Whistle (60) | `acc_neck_cordwhistle` | Neck | CordWhistle (Torso) | 264 | .07 to 1.10 | none |
| Iron Forearm Guards (61) | `acc_hands_ironforearm` | Hands | IronForearmR/L (Arms) | 392 + 392 | -.73 to .13 | #463c38 |
| Field Hat (62) | `acc_head_fieldhat` | Head | FieldHat (Head) | 544 | -.91 to 1.01 | #5f3944 (strap) |
| Stone Wrist Beads (64) | `acc_hands_stonebeads` | Hands | StoneBeadsL (Left Arm) | 612 | -.91 to -.69 | none |
| Dust Cloth (65) | `acc_face_dustcloth` | Face | DustCloth (Head) | 368 | -.90 to .07 | #b5ad98 |

- **The dye** colours cloth, leather and the strap of the hat. Always the same: iron #4b586a (painted a little blue, because plain grey iron came out beige in the game with Mist 55), stone #4f5a67, bone #cfc7b4, bronze #7a5f35, straw #978562, cord #6b573f, whistle #9c7b50. "None" = `Fixed` white.
- **Sheet:** one new one, `hq_stone_acc_upper_*` (2048 source, 1024 in the game), used to y 1724 of 2048. LaceGuardL uses `hq_sand_acc_upper` as it is.
- **Files:** `world-art/clothing/src/stone_acc_upper.py`, `stone_laceguard.py`, `build_stau.ps1 [-Paint] [-NoBuild] [-Looks '19','62h',..]` (names in quotes), `look_stau.py`, `look_stau_make.py`, `pic_stau.py`, `gen_stau.py` (part list with both glbs); `models/hq_stone_acc_upper.glb`, `hq_stone_laceguard.glb`, `stone_acc_upper_parts.json`, `stone_laceguard_parts.json`. Prefix `stau`, not `sau`: that one belongs to the Sand accessories.
- **Two hand things at once:** 21 (bangle with the half gloves) works, the gloves are clothing. 22 wears guard + shoulder: two slots.

## Hide rules (proposal, not tested)
- RingCloth: as Neckerchief. Off with shawls, scarves, cowls. It may stay with StoneCape (made for it). Off under HoodUp.
- StoneNecklace, CordWhistle: as WoodWhistle. Necklace off under every stand collar (it lies inside .65); the whistle is made for stand collars (19, 22, 60, 64).
- DustCloth: as NoseCloth, and **off with stand collars** (tried on 19: the collar comes through it).
- FieldHat: as WovenHat (`HidesHair`). BonePin: NO HidesHair; off with hats, hoods, head cloths and scarves.
- RivetShoulderL: as LamedPauldronL. LaceGuardL: as LaceGuardR, for the left. IronForearm: as PlateGuard, both arms; wide sleeves hide it.
- BronzeRingL: off under every sleeve that covers y .40 to .67. StoneBangleL: off under wide sleeves and with everything on the left forearm except LongGlove and HalfGlove. StoneBeadsL: off with gloves.
- HandPlate always together with WorkGlove.

## Left for Studio
1. Upload both glbs and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_stau.py`.
2. Catalog lines and rules above. Dyes that may be missing on reused parts: Tied Band #303136; Head Cloth #5f3944; Linen Headscarf #b5ad98 and #9a7a48; Work Gloves #463c38 and #303136.
3. KuraiClothFar: all SMALL, except RingCloth, FieldHat, RivetShoulderL and DustCloth.
4. Look at iron, stone and bronze in the game light first: these colours are an estimate.

## Other than drawn
- 19: plate wider than high, only on the hand part; no cord round the wrist, the Work Gloves have their own lacing. 20: shorter end under the ring.
- 22: plates start at the arm, not at the neck; short strap with ring hangs in front. 24, 61: a neck band, as in the worn drawing, not the pointed cloth of the accessory drawing.
- 60: whistle round the neck instead of on a short loop. 61: two cords round the arm, short ends. 64: 17 beads instead of 12, R6 arms are thick.

## Small faults
- Raised arms: the hand goes through the rim of the hat.
- 62, hat: the strap goes into the collar at both sides of the neck.
- 65, from behind: small ends of the dust cloth show below the head scarf on both sides.
- 22: the top of the shoulder guard is bare leather, the iron starts at the edge. Stone Wrist Beads, Riveted Shoulder and Field Hat are 44 to 112 triangles above the 500 asked.
- 20, from the side: the neck cloth stands about .2 off the chest under the ring, because the cape opening is there.
- Bone Pin without hair would stick through the bare head; made for hair that lies against the back of the head.

**Seen (Blender, white light, poses are estimates):** every piece on its own outfit from the front, back, in a sprint and with raised arms, most also from the side and close by; ring cloth, bronze ring, beads and pin also on 61, hat, whistle, shoulder, forearm guard and dust cloth also on 19, bangle on 63. Three rounds. The last picture was opened.
**Not checked:** Studio, game light, real animations, slide and kick, hide rules, real head and face, other dyes, small body, far version, hair other than low and high ponytail, plated gloves over the long glove of 19 (measured, not seen: glove .05, Work Glove from .10 off the arm). The neck headband in the picture is the old model, scaled by me to 1.0 to 1.07.