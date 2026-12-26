# Chest, head, neck and leg accessories of Mist 13 to 17 (helper, mist-acc-upper), 2026-12-26
**Six items modelled offline, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/mist-acc-upper-wip.jpg`.

| Draft | Item | Id (proposal) | Slot | Kit part (limb) | Triangles | Dye in the picture |
|---|---|---|---|---|---|---|
| 17 | Crossed Straps | `acc_arms_crossstraps` | Shoulders | CrossStraps (Torso) | 672 | #463c38 |
| 16 | Nose Cloth (tied behind) | `acc_face_nosecloth` | Face | NoseCloth (Head), **own glb, see below** | 288 | #2d313c |
| 16 | Tied Band | `band_ties.<village>` | Headband | TiedBand (Head) | 316 | #2d313c |
| 14 | Waist Cord with plate | `band_cord.<village>` | Headband | WaistCord (Torso) | 252 | #c6c9cf |
| 14 | Stick Cloth | `acc_hair_stickcloth` | Hair | StickCloth (Head) | 370 | #c6c9cf |
| 15 | Thigh Case (right) | `acc_legs_thighcase` | Leg gear | ThighCase (Right Leg) | 364 | #c6c9cf |

- **NoseCloth, final version (26 December, approved by the coordinator): `models/hq_mist_nosecloth.glb` counts, NOT the NoseCloth inside `hq_mist_acc_upper.glb`** (that one covers too little; leave it out of the Kit). Centre and size: `models/mist_nosecloth_parts.json` (Head, 0, -.2425, .0216). It uses the maps of `hq_mist_acc_upper`; that sheet, its UV places and the other five parts are unchanged. Source `src/mist_nosecloth.py`, picture `progress/clothing/mist-16-nosecloth.jpg` (`look_mau_16n.json`, `pic_nose.py`).
  - Upper edge: head y .105 on the nose, about .02 to .03 under the eyes. The eyes of the game end at about y .06, the mouth is at about -.24 (from `faces/png` and the picture of the heads in the game). This is higher than the present masks (BreathMask -.05 on the nose, -.125 under the eyes). Lower edge in front -.59 (torso .91), against the chin; beside and behind -.52 to -.27.
- **Sheet:** one new one, `hq_mist_acc_upper_*`, half height: 2048 x 1024 source, **1024 x 512 in the game**.
- **Files:** `world-art/clothing/src/mist_acc_upper.py`, `build_mau.ps1 [-Paint] [-NoBuild] [-Looks '17','16',..]` (names in quotes), `look_mau.py` (can also load the old accessories of `world-art/accessories`: "gear"), `look_mau_make.py`, `pic_mau.py`, `gen_mau.py` (part list), `surf_mau.py` (measures how far finished cloth stands off the body); `models/hq_mist_acc_upper.glb`, `mist_acc_upper_parts.json`.
- **Dyes:** straps, cloth, cord and linen take the dye. Always the same: ring and plates #8d9298, wood #7d6a55, case #463c38.
- **Straps:** inside .09 to .11 off the body, over the shoulder at y 1.07, lower ends round the side at y .01 to .05, above a waist wrap. Outside a collar of .67.
- **Waist Cord:** y -.225, plate .46 x .21, about .68 to .72 in front. On 14 it lies over the cord that belongs to the waist band; the knot with the two ends there is of outfit 14. Whole item between y -.13 and -.33.
- **Thigh Case:** leg y .53 to -.06, so under the tunic of 15 (ends at .52). Fits over MistMottleLeg; on narrow trousers it stands off about .05.

## Reused
- **13, neck scarf:** Neckerchief of 47 in #4b5d76: fits over the collar of 13.
- **15, black gloves:** Work Gloves of 47 in #2d313c: fit over the striped sleeves. Without fingertips. The night gloves of 45 do not (they reach y .20 and have a plate).
- **Headbands of 13, 15, 17:** the present Forehead Band in #2d313c. **On 13 with the scarf, take the Tied Band:** the long ties of the present one go through the scarf.
- **Why two new ones for 16:** the ties of the present headband come out through the high collar; the present Face Cloth fits in front, but its lower edge shows as a dark line through the back of the vest.
- 18 has nothing of its own in this list.

## Hide rules (proposal, not tested)
- CrossStraps: only over close tops (17, shirts). Off under every vest, coat, jacket and tunic: tried on 15, its front disappears in the tunic. Off with NightCape, HalfCape and shawls. Shoulders slot, so never with shoulder plates.
- NoseCloth: as HalfMask (add to the same lists; full masks and Cowl hide it).
- TiedBand: as HeadbandHead. HoodUp and full masks hide it.
- WaistCord: as HeadbandWaist (WideSash hides it). Off under PegJacket, DiagTunic, HighVest, TideCoat and long coats.
- StickCloth: NO HidesHair. Off with every hood, hat, head cloth and forehead band, as CordCirclet.
- ThighCase: as ThighKit (skirts and coat tails of the right leg, CargoPocketR), but it must stay with DiagTunic of 15.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_mau.py`, but take NoseCloth from `hq_mist_nosecloth.glb` with its own centre.
2. TiedBand and WaistCord: attachment Symbol_Plate on the front of the plate (head y .403, z about -.69; torso y -.225, z about -.72), as on the present headbands. Plates have four rivets.
3. Catalog lines and rules; dyes #2d313c, #c6c9cf, #4b5d76 on Neckerchief, Work Gloves and Forehead Band.
4. KuraiClothFar: everything here SMALL, except CrossStraps, TiedBand and NoseCloth.
5. Looks: 13 neckerchief + tied band; 14 waist cord (stick cloth loose, not worn in the drawing); 15 thigh case + work gloves + headband; 16 nose cloth + tied band; 17 straps + headband.

## Other than drawn
- 17: lower straps flatter, because the R6 body is wide. 16: ties of the headband end inside the collar, shorter than in the accessory drawing. 14: small plate, cord thicker. 15: case reaches only a little above the band (the tunic is there), no buckles.

## Small faults
- **16, sprint:** the ends of both ties come out at the foot of the collar behind when the head tips back.
- **16, sprint:** a very small bit of chin shows in the V of the collar under the Nose Cloth when the head tips back.
- The new Nose Cloth was not tried on 17 (turtleneck); the row "on 17" and row 16 in the big picture show the first version.
- Waist Cord over a linen wrap: sinks in at the corners of the body; same colour, hardly visible.
- Stick Cloth: with a fringe over it the knot and part of the stick are in the hair.
- Nose Cloth, Tied Band and Waist Cord are under the 350 triangles asked for: they are that simple.
- **For mist-17, not mine:** `look_m17.json` does not hide the new shared part MistMottleLegShort; both legs show at once (cream over grey). Hidden in my pictures.

**Seen (Blender, light and poses are estimates):** each on its own outfit: front, side, back, sprint, raised arms (not 16), two from close by; Nose Cloth, Tied Band, Waist Cord and Thigh Case also on 17, straps and Stick Cloth on 15. Three rounds and one small correction of mask and cord. Rows 15 and 13 of the picture are from before that correction (their parts did not change).
**Not checked:** Studio, real animations, slide and kick, real head shape and face, hide rules, other dyes, small body, far version, other hair than a low ponytail (only on 14).
