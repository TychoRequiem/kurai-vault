# Accessories of Mist 57, 58 and 59 (helper, mist-acc12), 2026-12-26
**Seven items modelled offline, five present ones reused, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/mist-acc12-wip.jpg`.

| Draft | Item | Id (proposal) | Slot | Kit part (limb) | Triangles | Dye in the picture |
|---|---|---|---|---|---|---|
| 59 | Straw Rain Cape (one item, three parts) | `acc_arms_strawcape` | Shoulders | StrawCape (Torso), StrawCapR/L (Arms) | 544 + 168 + 168 = 880 | #4b5d76 (cord) |
| 59 | Linen Band | `acc_hair_linenband` | Hair | LinenBand (Head) | 396 | #c6c9cf |
| 59 | Bailing Scoop | `acc_hip_bailscoop` | Hips | BailScoop (Torso) | 312 | #4b5d76 (cord) |
| 58 | Lacquered Scroll Tube | `acc_back_lacquertube` | Back | LacquerTube (Torso) | 648 | #4b5d76 (cord) |
| 58 | Rolled Cloak | `acc_hip_cloakroll` | Hips | CloakRoll (Torso) | 720 | #30505f |
| 57 | Toggle Satchel (bag + strap) | `acc_back_togglesatchel` | Back | ToggleSatchel (Torso) | 370 | #424b5c |
| 57 | Lunch Box | `acc_hip_lunchbox` | Hips | LunchBox (Torso) | 464 | #c6c9cf |

- **The dye** colours the cloth of band, satchel, roll and lunch box, and the cord of cape, scoop and tube. Always the same: straw #94835f, box wood #6c563f, scoop #6f5a45, toggle #7d6a55, lacquer #12161f, end caps #33435a, grey cord of the roll #36455c (caps, lacquer and grey cord painted bluer, after what mist-set11 saw with the iron of 55 in the game). StrawCapR/L have no dye: `Fixed` white. Further dyes: band #b5ad98, #2b3444; satchel #2c4a5a, #463c38; roll #424b5c, #4b5d76; lunch box #6f8198, #30505f; cords #2b3444, #463c38.
- **Slots:** all things of one outfit fit together: 59 Shoulders + Hair + Hips + Head (hat); 58 Back + Hips + Leg gear (pouch) + Hands; 57 Back + Hips + Headband.
- **Sheet:** one new one, `hq_mist_acc12_*` (1024 in the game), used to y about 1755 of 2048.
- **Files:** `world-art/clothing/src/mist_acc12.py`, `build_ma12.ps1 [-Paint] [-NoBuild] [-Looks '57','58','59','59h','58g']`, `look_ma12_make.py`, `look_ma12_p.py` (59 with raised arms), `pic_ma12.py`, `gen_ma12.py` (part list); `models/hq_mist_acc12.glb`, `mist_acc12_parts.json`.

## Reused
- **57, headband:** Tied Band of 16, #2b3444; the ties hang inside the collar.
- **57, neckerchief:** Neckerchief of 47, #30505f, as a loose item. **Not on 57:** the collar comes through it behind. Knot instead of the metal ring.
- **58, belt pouch:** Toggle Pouch, #3f3836. Hangs to y -.59, so its lower .1 lies on the moving coat.
- **58, gloves:** Work Gloves of 47, #2b3444; the cuff sits inside the final wide sleeve. **Neck headband:** the present one (fitted by mist-58, not in my picture).
- **59, sedge hat:** Woven Hat of 6, dye #4b5d76 (colours only the ties). Goes over the Linen Band.
- Looked at but not used: Satchel of 4 (leather straps with metal buckles, hangs to y -.99), Bedroll of 5 (buckles, two leather shoulder straps, y -.57), Reed Mat of 18 (reed), Bamboo Scroll Tube of 15 (bamboo), Stick Cloth of 14 (stick, knot in front), Rain Mantle (cloth, 1,578 triangles).

## Sizes (own limb)
| Part | y from / to | Off the body |
|---|---|---|
| StrawCape | -.05 / 1.19 | front and back .15 to .35, side x to 1.07; neck opening radius .76 to .83 |
| StrawCap | .27 / 1.12 | .12 to .25; stays outside arm x -.525 |
| LinenBand | -.07 / .50 | band .64 to .71 from the middle, knot to .79 behind |
| BailScoop | -.49 / .10 | z .56 to .90, wearer's right |
| LacquerTube | -.02 / 1.12 | z to .95; cord in front to -.73 |
| CloakRoll | -.50 / -.04 | z .57 to .99, wearer's left (x -.91 to .11) |
| ToggleSatchel | -.49 / 1.13 | bag z .68 to .96, wearer's left; strap in front to -.69 |
| LunchBox | -.49 / -.02 | z .58 to 1.11, wearer's right |

- **Why the cape has arm parts:** as the Half Cape. The shoulder pieces turn with the arm and the torso part ends at the armpit, so nothing cuts through a raised arm. The lower edges of the layers are at the same height on arm and body (y .62 and .30).

## Hide rules (proposal, not tested)
- **StrawCape + StrawCap:** always together, as HalfCape + CapeArmL. Off with other capes, shawls, scarves, hoods lying down, shoulder plates, crossed straps, high or wide collars (FunnelTop, HighVest) and everything on the Back slot. Sleeves up to .10 off the arm at y .5 fit under it; off with puffed sleeves. HeadbandNeck off, as with Rain Mantle.
- **LinenBand:** as StickCloth: no HidesHair; off with forehead bands, hoods and head cloths. **WovenHat must stay with it.**
- **BailScoop, LunchBox:** need a sash or belt. Same place as TogglePouch, HipPouch, DrawBag, ReedMat: off with those.
- **CloakRoll:** off with CaneFlask, HipGourd, ToggleCoil, BandScroll, ReedMat. TogglePouch may stay.
- **LacquerTube:** as CaneTube. **ToggleSatchel:** as Satchel; also off with CaneFlask, HipGourd, ToggleCoil, CloakRoll (same place) and with straps, capes and vests.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_ma12.py` (does not touch `slots.json`). No ThinScale or ThinShift.
2. Catalog: seven items with the rules above; turn by 180 for tube, roll, satchel, box and scoop. KuraiClothFar: all SMALL, except StrawCape, StrawCapR/L and LinenBand.
3. Looks: 57 satchel, lunch box, Tied Band; 58 tube, roll, pouch, gloves, neck headband; 59 cape, band, scoop (hat loose, not worn in the drawing).
4. Look once in the game light: straw next to the straw sandals, lacquer, box wood.

## Other than drawn
- 59: cape shorter, ends at the sash, so sash and scoop stay visible; two layers on the arms, three on the body. Hat lighter and without the dark cap and rim ties.
- 58: tube slants over the back on a cord over the shoulder; caps dark grey instead of bronze. Roll lies on the sash on two cords, without a handle.
- 57: satchel flat on the back above the moving hem; lunch box small, cord loops to the sash.

## Small faults
- 59: with an arm straight up the cap turns away and the top of the sleeve shows. The ties of hat and cape lie over each other in the neckline.
- 57: seen from behind, a bit of the satchel strap runs over the edge of the left sleeve.
- 58: tube cord crosses the front closing between the two toggles. A lace of the glove shows beside the sleeve.
- Everything of 57 and 58 hangs behind; from the front only strap and cord show.
- Scoop 312 is under the 350 asked for, roll 720 just over 700.

**Seen (Blender, own poses, not the game's animations):** each on its own final outfit: front, side, back, sprint from front and behind, raised arms, two from close by; 59 also with hat and in a slide. The cape was checked first. Three rounds and one small correction of colours and height (58: the colours seen again, all standard views; scoop and box .01 to .02 higher, seen again).
**Not checked:** Studio, hide rules, high kick, slide of 57 and 58 with these items, hair with the band, ponytail over the tube, neck headband with the tube cord, other dyes, small body, far version, mixes with other outfits.
