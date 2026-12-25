# Which old clothes become which draft
Drafts: `clothing-drafts/2026-12-24/sheet-<village>.png`. Women 1-3, 7-9, 13-15, 19-21, 25-27; men 4-6, 10-12, 16-18, 22-24, 28-30.
Rule: the old piece id and its colour ids stay, the look changes. New slots a draft needs get a new id `<name>.<village>`. "Doubt" = to be confirmed by the owner. Leaf 1 to 6 are built (accessories of 4-6 not yet), the rest is a plan.

**About 10 outfits per village (owner, 25 December):** all drawn outfits go into the game. Leaf 1-6 and 42-47, Sand 7-12 and 48-53, Mist 13-18 and 54-59, Stone 19-24 and 60-65, Cloud 25-30 and 66-71. Numbers from 42 up are new pieces with new ids and replace nothing.

**Style: `CLOTHING-STANDARD.md` is fixed and comes first (owner, 25 December).** **Rules for every outfit (owner):** 1) right in every animation: shells cover the whole limb including its top, overlap at hip and shoulder, same colours in the layer underneath, checked with `src/studio/motion_check.luau`; 2) accessories are always separate items; 3) built from the HD drawings.

## Leaf
| Old id (slot) | Draft | New piece | State |
|---|---|---|---|
| tie.leaf (over) | 1 | Zip Jacket, short sleeves | built |
| petal.leaf (top) | 1 | Net Shirt | built |
| petalskirt.leaf (belt) | 1 | Split Wrap skirt | built |
| new shorts.leaf, shinwrap.leaf | 1, 2 | Slim Shorts, Wrap Sandals | built |
| fit.leaf (over, chunin) | 2 | Open Vest | built |
| new under.leaf, capri.leaf | 2 | High Neck, Calf Trousers | built |
| acc_hip_waistpouch, acc_legs_thighkit (was kit.leaf) | 2 | Waist Pouch, Bound Holster | built, accessories |
| grove.leaf (over) | 3 | Wrap Top | built |
| new bare, sidesash, longglove, puff, tallboot (.leaf) | 3 | Sleeveless, Side Sash, Long Gloves, Tucked Capris, Tall Sandals | built |
| cut.leaf (over), new netlong.leaf | 4 | Hooded Jacket, Long Net Shirt | built, HD |
| flak.leaf (over, chunin) | 5 | Wrap Vest | built, HD |
| layer.leaf, layershort.leaf (over) | 6 | Long Coat, Short Coat | built, HD, doubt |
| new ribbed, braid, strapped, forewrap (.leaf) | 6 | Ribbed Shirt, Braided Belt, Strap Sandals, Left Bandage | built, HD |
| shirt.leaf, legs.leaf (5), long.leaf, jacket.leaf (4) | 4, 5 | Short Sleeves, Tied Trousers, Cargo Shorts, Hooded Vest | built, HD, doubt |
| guards.leaf, guard1.leaf (arms) | 5 | Bracers, Left Bracer | built, HD |

Looks: autumn = 1, flak_fit = 2, grove = 3, cut = 4, flak = 5, layers = 6. Townspeople: Orie and Shizue wear the wrap top.

## The other villages (plan)
| Village | Women: old id -> draft | Men: old id -> draft |
|---|---|---|
| Sand 7-12 | tie -> 7 long split dress; dune, dunewrap -> 8 cowl and drape; fit -> 9 vest and long skirt | flak -> 10 vest and head cloth; wound, cut -> 11 drape and scrolls; coat_desert -> 12 open robe |
| Mist 13-18 | tie -> 13 high neck; fog, fogshort -> 14 short kimono jacket; fit -> 15 vest and camouflage | flak -> 16 vest and face mask; banded -> 17 crossed straps; cut, rain -> 18 wrap coat |
| Stone 19-24 | fit -> 19 one sleeve and vest; ridge, ridgeshort -> 20 tunic and hooded cape; tie -> 21 half kimono | flak -> 22 one sleeve and vest; bouldershort, jacket -> 23 open jacket; boulder, cut -> 24 half robe and apron |
| Cloud 25-30 | fit -> 25 one-strap vest; summit, tie -> 26 wrap top, wide trousers; jacket -> 27 short jacket | flak, slopes -> 28 one-strap vest; cut -> 29 open white jacket; new id -> 30 long black coat |

Village belts, sleeves, trousers and arm pieces (woundsash, bound, stripe, cord, fogskirt, rope, ridgeskirt, knee, hakama, obi, summitsleeve, loose, onesleeve) go with the draft that shows that place; if no draft shows it, the old piece stays.

## Not replaced by the drafts
Medic clothes, elite guard armour and masks, rogue road clothes, student and training clothes, all accessories, headband shapes. Whirlpool, Snow and Waterfall have no drafts.

## Triangles (whole look, headband included)
| | Old | New |
|---|---|---|
| Leaf 1 (autumn) | 9,698 | 8,736 |
| Leaf 2 (flak_fit) | 10,864 | 9,714 |
| Leaf 3 (grove) | 11,622 | 8,160 |
| Leaf 4 (cut), without headband | - | 9,246 |
| Leaf 5 (flak), without headband | - | 10,780 |
| Leaf 6 (layers), without arm band | - | 10,932 |

Budget = the old look it replaces: Sand 8,350-10,600, Mist 8,100-9,160, Stone 7,150-10,380, Cloud 6,940-10,750, Leaf men 6,790-9,100.

## Doubts for the owner
1. Leaf headbands are navy now instead of green (all ways to wear it, men too).
2. The shared pieces "Shin Wraps", "Sandals", "Arm Wraps" and "Belt" stay the old ones: every village uses them.
3. The Open Vest is still for chunin and up, as the Fitted Flak was.
4. Most townspeople keep their robes: the drafts show fighters.

## Accessories are always separate (owner, 2026-12-24)
"keep in mind things considered accessories need to be seperate": never part of a garment's mesh and never coming along with it. Headbands, arm bands, masks, glasses, earrings, scarves, necklaces, pouches, holsters, bags, scroll and weapon carriers, loose straps. A garment keeps only what closes it. Gloves, arm guards and wraps stay loose pieces in their own slots.

| Draft | Accessories | State |
|---|---|---|
| 1 | headband | built |
| 2 | neck band, Waist Pouch, Bound Holster | built |
| 3 | headband | built |
| 4 | headband; satchel, neck warmer, canteen, plate cuffs, tag necklace | headband built, rest to do |
| 5 | Buckle Strap, Head Cloth, Bound Holster (new model), Bedroll, Layered Shoulder, Rope Hank | to do |
| 6 | arm band; Scroll Carrier, Wooden Beads, Dark Glasses, Woven Hat, Ear Hoops | arm band exists, rest to do |

### Accessories of Leaf 4 to 6 (KuraiAcc46, built, not approved)
| Draft | Item | Id | Slot | Triangles |
|---|---|---|---|---|
| 5 | Buckle Strap | acc_arms_strap | Shoulders | 562 |
| 5 | Head Cloth | band_cloth.<village> | Headband | 586 |
| 5 | Bound Holster (new model, old id) | acc_legs_thighkit | Leg gear | 404 |
| 5 | Bedroll | acc_back_bedroll | Back | 768 + 336 straps |
| 5 | Layered Guard | acc_arms_layers | Shoulders | 452 |
| 5 | Rope Hank | acc_hip_hank | Hips | 522 |
| 6 | Scroll Carrier | acc_back_carrier | Back | 718 + 336 straps |
| 6 | Wooden Beads | acc_hands_beads | Hands | 816 |
| 6 | Dark Glasses | acc_eyes_dark | Eyes & Ears | 502 |
| 6 | Woven Hat | acc_head_woven | Head | 632 |
| 6 | Ear Hoops | acc_eyes_hoops | Eyes & Ears | 336 |
| 4 | Satchel | acc_back_satchel | Back | 390 + 240 strap |
| 4 | Neck Warmer | acc_neck_warmer | Neck | 528 |
| 4 | Canteen | acc_hip_canteen | Hips | 612 |
| 4 | Plate Cuffs | acc_hands_cuffs | Hands | 160 + 160 |
| 4 | Tag Necklace | acc_neck_tag | Neck | 382 |

### Accessories of Leaf 42 (acc42, built, not approved)
| Draft | Item | Id | Slot | Triangles |
|---|---|---|---|---|
| 42 | Map Wallet | acc_back_mapwallet | Back | 380 + strap 160 |
| 42 | Quilted Knees | acc_legs_quilted | Leg gear | 348 + 348 |
| 42 | Leather Patch | acc_eyes_leatherpatch | Eyes & Ears | 394 |
| 42 | Wood Whistle | acc_neck_whistle | Neck | 346 |
| 42 | belt pouch: the present Back Pouch (tar) | acc_hip_backpouch | Hips | exists |

Sheet a42: upper half 42, lower half 43 and 45.

### Accessories of Leaf 43 and 45 (acc43, built, not approved)
| Draft | Item | Id | Slot | Triangles |
|---|---|---|---|---|
| 43 | Iron Shoulders | acc_arms_laced | Shoulders | 346 + 346 |
| 43 | Scroll Holder | acc_hip_scrollholder | Hips | 596 |
| 43 | Horn Glasses | acc_eyes_horn | Eyes & Ears | 518 |
| 43 | Wool Shawl | acc_neck_woolshawl | Neck | 456 |
| 45 | Leather Half Mask | acc_face_halfmask | Face | 416 |
| 45 | Bamboo Belt | acc_hip_bamboo | Hips | 568 |
| 45 | Slit Guard | acc_eyes_slitguard | Eyes & Ears | 344 |
| 45 | Reel Bracer (left) | acc_hands_reel | Hands | 356 |
| 45 | thigh pouch: the present Bound Holster | acc_legs_thighkit | Leg gear | exists |
| 45 | cloth mask: the present Face Cloth (coal) | acc_face_cloth | Face | exists |

Sheet a42 is now full.

### Accessories of Leaf 47 (KuraiAcc47, built, not approved)
| Draft | Item | Id | Slot | Triangles |
|---|---|---|---|---|
| 47 | Neckerchief | acc_neck_knotted | Neck | 352 |
| 47 | Work Belt (two open pouches, on the legs) | workbelt | Belt | 450 + 152 + 152 |
| 47 | Line Reel | acc_hip_linereel | Hips | 472 |
| 47 | Work Gloves | acc_hands_work | Hands | 344 + 344 |

Sheet s47: trousers and these; used to y 1617 of 2048.

### Accessories of Leaf 44 and 46 (acc4446, built, not approved)
| Draft | Item | Id | Slot | Triangles |
|---|---|---|---|---|
| 44 | Linen Headscarf | acc_head_headscarf | Head | 432 |
| 44 | Folded Fan | acc_hip_fan | Hips | 226 |
| 44 | Bead Pouch | acc_legs_beadpouch | Leg gear | 632 |
| 46 | Frame Pack | acc_back_framepack | Back | 486 + straps 240 |
| 46 | Ear Flap Cap | acc_head_earcap | Head | 658 |
| 46 | Corded Wraps | acc_hands_cordwraps | Hands | 332 + 332 |

Sheet a44: these six; used to y 1562 of 2048.

### Garments of Leaf 46 (KuraiLeaf46, built, not approved)
| Piece | Id | Slot | Triangles |
|---|---|---|---|
| High Collar Vest | shortvest | over | 1,356 |
| Wide Shirt | wideshirt | top | 2,686 |
| Plate Sash | platesash | belt | 336 |
| Wide Shorts (with the leggings of 42) | wideshorts | legs | 1,400 + 1,040 |

### Garments of Leaf 44 (KuraiLeaf44, built, not approved)
| Piece | Id | Slot | Triangles |
|---|---|---|---|
| Wrap Dress | wrapdress | over | 3,575 |
| Linen Undershirt (drawn) | undershirt | top | 0 |
| Work Apron (with the belt) | workapron | belt | 1,461 |
| Cloth Belt | clothbelt | belt | 180 |
| Straw Sandals (with split-toe socks) | tabi | feet | 1,892 |
