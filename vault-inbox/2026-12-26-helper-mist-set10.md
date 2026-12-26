# Set 10 in main: Mist 16, 17, 18 with accessories, 2026-12-26 (helper, tag KuraiMistSet10)
**In main's Edit. Not saved by me, not published, no play test.** Pictures: `progress/clothing/set-10.jpg`, the teal Rain Coat `mist-18-rain.jpg`.

| Look (Mist) | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `flak` "High-Collar Vest" (16), was Flak, chunin | stripesleeve, gathered, flak, stripecuff, band_ties, acc_face_nosecloth, acc_hip_togglecoil, acc_legs_togglepouch | 8,264 | 5 |
| `banded` "Teal Turtleneck" (17), was Banded | bare, mottledshort, banded, waistwrap, boundcuff, longglove, head band inkblue, acc_arms_crossstraps, acc_hip_hipgourd | 7,956 | **7** |
| `cut` "Wrap Coat" (18), was High Coat | closeneck, longgathered, cut, ropesash, cuffsandal, neck band inkblue, acc_back_paperumbrella, acc_legs_medicase | 9,764 | 6 |

- 17 wears the gourd, not the pouch: calmer, and 13 and 16 already have the pouch.
- **New look, id and colour ids kept, for everyone:** `flak.mist` (still from chunin), `banded.mist`, `cut.mist` "Wrap Coat", `rain.mist` "Rain Coat" (the same coat in teal). The three vest parts are also in `Catalog.FlakParts`.
- **New .mist:** `stripecuff`, `cordcuff` (for 54); `bare`, `mottledshort`, `longglove`; `ropesash`, `closeneck`, `longgathered`, `cuffsandal`.
- **New for everyone:** `acc_face_nosecloth`, `acc_arms_crossstraps`, `acc_hip_togglecoil`, `acc_hip_hipgourd`, `acc_hip_reedmat`, `acc_back_paperumbrella`, `acc_legs_medicase`; colour `inkblue` on `band_neck.mist`.
- **Six other looks of Mist wear the new vest or coat, so I put them together again** (the vest takes off every belt, they would have lost parts): `flak_light`, `flak_dark`, `flak_sash`, `flak_panels` (now "Pale Flak"), `runner` "Dark Wrap Coat", `rain`. Snow shared this list and keeps the old one.
- Old and new catalogue compared: 496 to 512 ids; no id, colour id or look gone, no part hidden in the changed looks, 187 other looks the same.
- **Side effect:** banded and rain were for men only. Now everyone, so Mist NPCs may get other clothes than before (as with set 9).

## Colours, seen at clock 8.3
- Vest **#586276** (#55627a was too blue; lighter and cooler than tunic 15). Short mottled trousers **#72839a**: #7b8496 looked reddish on 17. 15 still has #7b8496 and is a little redder.
- Shirt under the coat **#3b404b** (#343a4a gets blue on drawn clothes). Teal #30505f, coat #4c5b70, sash #2b3444, umbrella #4b5d76.
- **Dark edge of 18, brown and shiny in the sun: found and repaired (second round).** Cause: `hq.put` treats all undyed paint as leather, roughness .56 against .91 for cloth, and without twill. New in `hq.py` and `hd.py`: `c.Cl = 1` (or a mask) = undyed but cloth; default off, so other outfits do not change. Used for band, collar and rope of 18; roughness is now the same as the coat (231 against 232). Colour DARK #0a1b38, DARK2 #091120. The brown line beside the band is much fainter: the dye now stops inside the dark; from close by a trace is left in the sun.
- In the game: band #22232d standing, sash #292830; in the sun both dark grey-blue, matt.
## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v16 | 84893608561348; HighVestFront 131670898933991, Back 89737337247720 | 103388073511373, 93753491720557, 100171501752444, 126398240607078 |
| v17 | 86060594198686 | 83220343859841, 87111719998567, 139724148589599, 107668400111965 |
| v18 | 134627937749340; TideCoatFront **74157294465270**, Back **138820122105659** | **123461138125699, 134728311650797, 86917129660050, 79941291596007** (older models and maps of v18: not used) |
| NoseCloth | 132642658757882 | maps of mu |
| MistStripeSleeve, version B | 137708883089767 | maps of ms, unchanged |

Drawn: mist18_shirt 85387770963278. 25 new Kit parts, no old one replaced except the two striped sleeves. Bones 8, 8, 14, 14, unrotated.
**By hand:** `Bare` HighVest .1, TealTop .4, TideCoat .2 (estimates). New part `HeadbandNeckCoat` = HeadbandNeckIn made wider (the close neck of 18 is .636, the old ring .62). `HeadbandNeck.Under` = `DuneCowl DuskTop HighRobe:In TideCoat:Coat HighVest:In`.

## Striped sleeve (15 and 16)
Both Kit parts replaced from `hq_mistcapb.glb`. The pale block on top is gone: stripes. Sprint row in `set-9.jpg` taken again (all three figures, same light).

## Moving cloth
Four lines in `ClothMotion.Garments`, on disk and in main (39,565 characters, the same); 16 and 18 also in `dry-test/garments.js`. Dry test: 0 in the leg in stand, walk, sprint, slide; high kick .05 (16); sweep .09 / .10; leg straight out to the side .21 (16), .38 (18).

## Hide rules (block "KuraiMistSet10", last one in the Catalog)
- High vest: as the Toggle Vest and tunic 15; every belt off. Rope Coil (own belt), Thigh Case, Medicine Case and neck headband stay.
- Wrap coat: as the robe of 52; neck headband, close neck and Medicine Case stay. Turtleneck: as the Dusk Top; neck headband off.
- Crossed Straps: off under every vest, coat and tunic except the turtleneck, also with capes, shawls, big packs, Scroll Tube and umbrella.
- Umbrella and Scroll Tube take off flask, gourd and coil; Banded Scroll also the mat; mat takes off the Toggle Pouch. Coil off with every belt except the linen wrap. Nose Cloth as the Half Mask.

## Undo
Backups `KuraiCombatOld.<Name>_mistset10_2026-12-26`: KuraiClothingCatalog, KuraiClothMotionModule, KuraiClothFar (switched off: switch on); also KuraiClothingWear and KuraiClothingWardrobe (not changed). Put the first three back, set `HeadbandNeck.Under` to `DuneCowl DuskTop HighRobe:In`, remove the new Kit parts. Old sleeves: `KitSleeve_mistset10_2026-12-26`; panels of 18 before the second round: `KitPanels_mistset10c_2026-12-26`. Vest, BandTunic, HighCoat, RainMantle are still in the Kit. If the scripts were edited later, take out only what is marked KuraiMistSet10.

## Checked
Each look front, side, back and from exactly behind (no hairlines); sprint and slide from the front; Rain Coat and the four other vest looks and `runner` once, standing. Gloves of 17 on bare arms: **no line of skin**. Motion check, 312 moments each: **not 0**, 6 to 7 points in every clip, all low on the legs, the same numbers as set 9 (the open side of the sandal, not looked up again). For 18 also 6 "flat" points at the top of the chest: the shirt in the V.

## Small faults
- 16, sprint: a bit of chin shows in the V of the collar under the mask. In a slide the front of the vest bunches up at the belly.
- 18: in a slide the front panel covers the Medicine Case and the trousers show. In a sprint the painted edge still waves a little: the weights between the bone columns are smooth now (`skirt_18.py`), dry test the same.
- Spiky hair comes through the back of the high collar of 16; the bow of the neck headband of 18 is partly under the umbrella.
- Rain Coat, sprint: one tiny light speck in the middle of the flat top of each sleeve; not looked up.
- 17: seven sheets is a lot.
- In sprint the plain top of the coat sleeve shows coarse twill.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, other dyes, neck headband with the high vest, Reed Mat and Corded Cuff Sandals on a figure, the changed sandals of `flak_light` (pinstriped now), small body, far version, high kick and sweep by eye, sprint from behind.

## Next import (54)
1. In the Kit: MistCordShin; id `cordcuff.mist`. Uploaded: everything of ms, mw, mu.
2. Painted, undyed cloth: set `c.Cl = 1`, or it comes out smooth as leather and brown in the sun. Check the painted dark parts of 54.
3. For a second moving pose make a **new figure**: a second `E.Start` on a bent one takes the bent shape as rest.
4. A new picture asset can take half a minute before Studio shows it (flat blue cloth until then).