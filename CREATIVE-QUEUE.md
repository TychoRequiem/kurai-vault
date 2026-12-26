---
tags: [creative, queue]
---
# Creative queue — agents build, owner approves after

**Rule (owner, 2026-12-22):** agents make creative choices themselves, build them fully and show the result. The owner approves or rejects the finished result. Nobody waits for a tick before building.

## How it works
- **Agents:** when something is built, add it under *To review* with the template, max ~5 lines, with a picture or clip and the backup path.
- **Owner:** tick one box, or write after `Note:`. Then say "queue reviewed", or just say it in chat.
- **Claude:** moves approved items to *Approved*. Rejected items are put back from the backup or redone as the note says.

Template:
```
### <ID> <what was built>
Result: <picture/clip/where in game> · Backup: <path>
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:
```

## To review

### CLOTHING-15 Stone 60 to 65 and Cloud 25 to 30, 66 to 70 in the wardrobe
Result: `progress/clothing/set-15.jpg` to `set-20.jpg`, main v1427 (not live). Chosen by the agent: names, dyes, which accessory goes with which look, Cloud's old Flak Vest id becomes the Straight Vest (rank vest = `flakvest.cloud`) · Backup: `KuraiCombatOld.*_stoneset15_2026-12-26`, `*_cloudset17_2026-12-26`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:
### PROGRESSION-1 Stats that grow, training on the fields, knock-out XP, price of jutsu
Result: in Leaf, numbers in `notes/classes/build-progression.md`. Chosen by the agent: all amounts, which weapon uses Strength or Dexterity, the eight training spots and their lines · Backup: `KuraiCombatOld.*_growth_2026-12-26`, `*_execution_2026-12-26`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:
### MISSIONS-1 Seven base missions in Leaf, through the clerk and the night watch
Result: `progress/missions/base-missions-leaf.jpg`, Leaf v262 (not live). Chosen by the agent: the jobs, all lines, XP and ryo, cargo on the back · Backup: `KuraiCombatOld.*NPC_missions_2026-12-26`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:
### SAND-SET5 Sand 7, 8, 9 with accessories in the wardrobe
Result: `progress/clothing/set-5.jpg` · Backup: `KuraiCombatOld.<Name>_sandset5_2026-12-25` · Note: [[2026-12-25-helper-sand-set5]]
Chosen: cowl wine red #5f3944, wrap top #4d4442, leather #463c38, headbands black as drawn; names One-Sleeve Wrap, Dune Cowl, Quilted Vest, Long Slit Skirt, Bound Sandals.
- [ ] approve  [ ] reject  Note:

### Leaf 47: Work Jacket, Belly Wrap, Work Trousers (2026-12-25)
- Open navy jacket with a linen band, dark shirt with a linen belly wrap, plain khaki trousers in the Night Boots.
- Picture: `progress/clothing/leaf-47.jpg`. Not published.
- Undo: `vault-inbox/2026-12-25-helper-leaf47.md`.
- [ ] approve  [ ] reject  Note:

### Leaf 46: High Collar Vest, Wide Shirt, Plate Sash, Wide Shorts (2026-12-25)
- Wine red open vest, grey linen shirt that hangs out below a navy sash with the village plate, navy shorts over leggings.
- Pictures: `progress/clothing/leaf-46.jpg`, `leaf-46-motion.jpg`, `leaf-46-mixes.jpg`. Not published.
- Undo: `vault-inbox/2026-12-25-helper-leaf46.md`.
- [ ] approve  [ ] reject  Note:

### Sand: lanterns glow at night, darker iron, cloth bags (2026-12-25)
- Paper lanterns glow warm from 18:00 to 6:00, inside always. Iron warm dark instead of blue, bag flaps cloth instead of wood.
- Picture: `progress/villages/sand-look-east.jpg`. Sand v176, not published.
- Undo: `vault-inbox/2026-12-25-helper-sand-look-east.md`.
- [ ] approve  [ ] reject  Note:

### Set 3 fixes: masks with the night hood, shawl with the neck headband (2026-12-25)
Result: progress/clothing/set3-fixes.jpg. A mask with ears takes the night hood off (cape stays); the wool shawl hides the neck headband. Backup: KuraiCombatOld.KuraiClothingCatalog_set3fix_2026-12-25
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### Leaf 43 and 45: eight accessories (2026-12-25)
Result: `progress/clothing/leaf-43-45-accessories.jpg` - Backup: `KuraiCombatOld` *_acc43_2026-12-25, details in [[2026-12-25-helper-leaf43-45-acc]]
Chosen: plainer than the drawings (Leaf 2 as bar); names, dark brown and wine as colours; bamboo tubes; belts sit on the hip, scrolls at the back; sash of 43 darker wine.
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### Leaf 45: night guard with hood, garments (2026-12-25)
Result: `progress/clothing/leaf-45.jpg`, `leaf-45-motion.jpg` - Backup: `KuraiCombatOld` *_leaf45_2026-12-25, details in [[2026-12-25-helper-leaf45]]
Chosen: hood hides hair and forehead band; hood and plates are two separate pieces; names and colours.
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### Leaf 43: Chunin Uniform, new closed flak vest with long split skirt (2026-12-25)
Pictures: `progress/clothing/leaf-43.jpg`, `leaf-43-motion.jpg`.
My choices: vest as the closed brother of Leaf 2's Open Vest (same green, scroll pouches, covered front flap), from chunin; sash without hanging ends, trousers a little darker than the skirt.
Undo vest: `KuraiCombatOld.*_vest43_2026-12-25`; the rest: `*_leaf43_2026-12-25`. Details: `vault-inbox/2026-12-25-helper-leaf43.md`.
- [ ] Approve - [ ] Reject - Note:
### Leaf 42: cape shoulder and four accessories (2026-12-25)
Pictures: `progress/clothing/leaf-42.jpg`, `leaf-42-motion.jpg`, `leaf-42-accessories.jpg`.
My choices: round closed cape shoulder; Map Wallet on the right shoulder, Quilted Knees, Leather Patch (left eye), Wood Whistle; the present Back Pouch as belt pouch.
Undo: `KuraiCombatOld.*_acc42_2026-12-25`. Details: `vault-inbox/2026-12-25-helper-leaf42-acc.md`.
- [ ] Approve - [ ] Reject - Note:
### Accessories of Leaf 4, 5 and 6 (2026-12-24)
16 separate items, for everyone. Pictures: `progress/clothing/leaf-4-6-accessories.jpg`, `leaf-4-6.jpg`, `leaf-4-6-acc-motion.jpg`.
My choices: names, colours, Rope Hank at the back of the hip, Head Cloth hides the hair, the Bound Holster replaced by a new model.
Undo: `KuraiCombatOld.*_acc46_2026-12-24`. Details: `vault-inbox/2026-12-24-helper-clothing-set2.md`.
- [ ] Approve - [ ] Reject - Note:

### LC4 Leaf: big root on the square remodelled as one grown shape
Result: `progress/leaf/root-installed.jpg`, Leaf v254 · Backup: `ServerStorage.KuraiLeafCheck_2026-12-24/BigRoot_old`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### LC3 Leaf: linen paper windows, big tree beside the lane, paths of 4 tall houses to their doors, new flower box, rocks under the fisher hut
Result: `progress/leaf/leaf-check-3.jpg`, Leaf v252 · Backup: attributes and `ServerStorage.KuraiLeafCheck_2026-12-24`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### LC2 Leaf: canal without earth banks, dark green blackboards, warm linen lanterns, metal wall units, paths of 4 townhouses in front of their doors
Result: `progress/leaf/leaf-check-2.jpg`, Leaf v246 · Backup: attributes `LeafCheckOld`/`LeafCheckPivot`, terrain copies in `ServerStorage.KuraiLeafCheck_2026-12-24`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### LC1 Leaf: bamboo in several greens, pottery jars, dark window glass, dark iron, linen cloth
Result: `progress/leaf/leaf-check-1.jpg`, Leaf v241 · Backup: old values in attribute `LeafCheckOld`, samples in `ServerStorage.KuraiLeafCheck_2026-12-24`
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### FIRE10 Fireball v10: head and hit from the reference, tail from our own fire simulation
Result: progress/jutsu/fireball-v10.mp4 and fireball-v10-30-moments.jpg, main v1179 (not published) · Backup: KuraiCombatOld.InkFire_v10_2026-12-24 (= v9)
- [ ] Keep (then the other fire jutsu at this level)
- [x] Change (say what)
- [ ] Undo
Note: owner, 24 Dec: almost correct, the red flames vanish too quickly, longer dissipation.

### CLOTH4 Leaf 4, 5 and 6 in HD: hooded jacket with cargo shorts, wrapped vest with bracers, long coat with braided belt
Result: progress/clothing/leaf-4.jpg, leaf-5.jpg, leaf-6.jpg and -motion.jpg, in game in the wardrobe · Backup: ServerStorage.KuraiCombatOld.*_leaf4hd_*, *_leaf5_*, *_leaf6_* (2026-12-24)
- [ ] Approve  - [ ] Reject
Note: my choices: the old Leaf field shirt, trousers, short jacket, loose trousers and arm guards now look like 4 and 5; the coat also as a short version. Accessories of 4-6 follow.

### CLOTH1 Clothing drafts 1 to 41, drawings only
Result: clothing-drafts/2026-12-24/overview.png · Backup: nothing replaced
- [ ] Keep numbers:
- [ ] Change (say what)
Note:

### SKY1 Leaf: new painted sky, smaller sun (21 to 11), old see-through cloud layer off
Result: progress/sky-leaf-2026-12-24.jpg, Leaf v237 (not published) · Backup: Leaf ServerStorage.KuraiLightingBackup_2026-12-24
- [ ] Keep (then Sand, Mist, Stone and Cloud get their own)
- [ ] Change (say what)
- [ ] Undo
Note:

### ACC1 Accessories and village clothing for women and men, ten village accessories, sex in character creation, clothing textures at 1024
Result: progress/clothing/village-gear.jpg and villages-1024.jpg, in game in the wardrobe · Backup: ServerStorage.KuraiCombatOld.*_women_* and KuraiClothingCatalog_villagegear_2026-12-24
- [ ] Keep
- [ ] Change (say what) or undo
Note:

### MIST-POLISH Mist Village: smithy, fish and vegetables modelled, boat decks fit the hull, props away from windows, gorge seam closed
Result: `progress/villages/mist-polish-2026-12-24.jpg` | Backup: `ServerStorage["KuraiMistReplaced_2026-12-23"].polish` (Mist place, v145)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### SAND-POLISH Sand Village: worn street end, street follows the round square, earth edge round shop floors, spice colours, lamp hooks, rock pass fades to black, 7 stairs to the roof bridges
Result: `progress/villages/sand-polish-2026-12-24.jpg` | Backup: `ServerStorage["KuraiSandReplaced_2026-12-23"].polish` (Sand place, v168)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU2 lightning: Thunderbolt (6-4-3) redrawn in gold instead of blue, without the storm cloud, gathers in the raised hand
Result: `progress/jutsu/thunderbolt-dummy.mp4`, `thunderbolt-vs-source.jpg` | Backup: `ServerStorage.KuraiCombatOld.InkLightning_blue_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU3 Thrown Stone (6-2-4): faceted rock in the ground's own look, thin low haze, breaks into 9 solid pieces that sink away
Result: `progress/jutsu/thrown-stone-dummy.mp4`, `thrown-stone-vs-source.jpg` | Numbers: damage 15, speed 56, range 80 | Backup of the jutsu list: `KuraiCombatOld.JutsuBook_bolt_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU4 Storm Pearl (new, 5-1-3, rank D): a knot of jagged lightning, thrown by hand
Result: `progress/jutsu/storm-pearl-dummy.mp4`, `storm-pearl-vs-source.jpg` | Numbers: damage 14, speed 70, range 80 | Undo: same jutsu list backup
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU5 Tongue of Flame (new, 2-3-1, rank D): one short breath of fire from the mouth, about 20 studs, same fire as the Fireball
Result: `progress/jutsu/tongue-of-flame-dummy.mp4`, `tongue-of-flame-vs-source.jpg` | Numbers: damage 15 once per target, goes through a row | Undo: `KuraiCombatOld.JutsuBook_flame_2026-12-23` + `InkView_flame_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU6 Water: Water Ball (2-4-5, rank E) from the Blender water ball, and Rising Tide (2-1-3-5), an animated wave with one wide splash
Result: `progress/jutsu/water-ball-dummy.mp4`, `rising-tide-dummy.mp4` | Numbers: damage 15 and 22 | Backup: `ServerStorage.KuraiCombatOld.InkWater_ww_2026-12-23`, `JutsuBook_ww_2026-12-23`, `InkParts_wavelocal_2026-12-24` (first wave: `InkWater_wave1_2026-12-24` + `InkParts_wave1_2026-12-24`)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### WATER2 Wellspring (new, 4-1-5, rank D): water wells up at the spot, then one twisting column of about ten studs
Result: `progress/jutsu/wellspring-dummy.mp4` | Numbers: damage 18, reach 50, radius 4.5, 0.6 s warning, no push | Backup: `ServerStorage.KuraiCombatOld.InkWater_wave2_2026-12-24`, `JutsuBook_spring_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU7 Wind: Coiled Wind (new, 1-3-2, rank D), a ball of white-green bands, and Cutting Gust (4-3-2) redrawn in the same style
Result: `progress/jutsu/coiled-wind-dummy.mp4`, `cutting-gust-dummy.mp4` | Numbers: damage 18 and 13 | Backup: `ServerStorage.KuraiCombatOld.InkWind_ww_2026-12-23`, same jutsu list backup
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### WIND2 Passing Sickle (existing row, 1-5-4-2, rank C) redrawn: a wide crescent that lies flat and sweeps past at waist height
Result: `progress/jutsu/passing-sickle-dummy.mp4` | Numbers: damage 16, speed 46, reach 70, width 14, goes through | Backup: `ServerStorage.KuraiCombatOld.InkWind_sickle_2026-12-24`, `JutsuBook_sickle_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU8 Rising Thorns (new, earth, 2-1-4, rank D): five stone thorns break out of the soil towards the target, each taller than the last, same rock as the Earth Wall
Result: `progress/jutsu/rising-thorns-dummy.mp4`, `rising-thorns-vs-earth-wall.jpg` | Numbers: damage 15 once per target, about 26 studs | Undo: `KuraiCombatOld.JutsuBook_thorns_2026-12-24` + `InkView_thorns_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU9 Scattering Sparks (2-3-4-1) redone: three half-size fireballs in a narrow fan. Whoever burns after a new fire jutsu now shows small flames instead of red scraps
Result: `progress/jutsu/scattering-sparks-dummy.mp4` | Numbers: damage 5.5 per ball, 70 studs | Undo: `KuraiCombatOld.JutsuBook_sparks_2026-12-24`, burning: `DamageService_burnlook_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU10 Two rules left as they are: Thunderbolt comes from above, so it can hit behind a wall; Earth Wall still rises when its caster is hit while calling it
- [ ] Keep  - [ ] Change (say what)
Note:

### JUTSU11 Forked Bolt (4-1-4-3) redone: one thin gold bolt from the hand that splits towards up to three who stand close together
Result: `progress/jutsu/forked-bolt-dummy.mp4` | Numbers: damage 14 per target (was 27 on one), 40 studs, chakra 36 (was 50) | Undo: `KuraiCombatOld.*_fork_2026-12-24`
Bursts of Fireball, Sparks and Pearl no longer go see-through against a body: `bursts-old-left-new-right.jpg` | Undo: `InkFire_solid_2026-12-24`, `InkLightning_solid_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU12 Fireball v8 (3-2-1): same fire, cleaner. Round ball from behind, no grey haze round the tail, no straight cut at the soil, no loose sparks or streak, no glow on the floor, solid burst
Result: `progress/jutsu/fireball-v8-dummy.mp4`, `fireball-v7-left-v8-right.jpg` | Undo: `KuraiCombatOld.InkFire_v7_2026-12-24` + `InkFX_v7_2026-12-24` + `InkFlame_glow_2026-12-24` (all three)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU13 River Jet (6-3-5): one jet of flowing water out of both hands, frayed at the back, foam running into a white head, the Water Ball splash but smaller; 14 damage, pushes about 10 studs back, range 32
Result: `progress/jutsu/river-jet-dummy.mp4` | Undo: `KuraiCombatOld.InkWater_jet_` (first look: `InkWater_stream_`), `InkJutsu_jet_`, `JutsuBook_jet_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU14 Thunder Needle (1-2-3): one straight, thin golden needle, very fast, tiny flash on the hit; 14 damage, range 70
Result: `progress/jutsu/thunder-needle-dummy.mp4` | Undo: `KuraiCombatOld.InkLightning_jet_2026-12-24` + `JutsuBook_jet_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU15 Stone Spike (1-6-4): one rough, dark brown rock spear rises beside the caster, turns level, flies slowly and snaps into 4 chunks; 18 damage, pushes about 4 studs back, range 80
Result: `progress/jutsu/stone-spike-dummy.mp4` | Undo: `KuraiCombatOld.InkRock_spike_2026-12-24` + `JutsuBook_spike_2026-12-24`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### JUTSU16 Long Gale (3-6-2): one broad, soft gust at body height: from behind three pale-green curved fronts, from the side long streaks; goes through everyone; 12 damage, pushes about 7 studs back, range 75 (was 45)
Result: `progress/jutsu/long-gale-dummy.mp4` | Undo: `KuraiCombatOld.InkWind_spike_2026-12-24` + `JutsuBook_spike_2026-12-24` (that book also undoes JUTSU15)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### STONE1 Stone Village, first version: canyon village with round clay towers, stepped roofs, rock arch, pool, leader tower with hanging bridge
Result: `world-art/stone/stone-round1-2026-12-23.jpg`, place version 25, not published | Backup: place version 2; moved objects: `ServerStorage["KuraiStoneReplaced_2026-12-23"].OldPlaces`
Round 2 (looked like Sand): grey rock, block walls, slate roofs, moss, cool light: `world-art/stone/stone-round2-2026-12-23.jpg`, version 36, undo version 25 | Backup: `ServerStorage.KuraiLightingBackup_2026-12-23_stone`
Round 3 (polish, worn tracks, stone yards, teapots): `progress/villages/stone-round3-2026-12-24.jpg`, undo version 36
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### CLOUD1 Cloud Village, first version: valley of rock pillars, blue leader tower, 45 houses, high red bridges, sea of clouds
Result: `progress/villages/cloud-round2-2026-12-23.jpg` (round 1 left, round 2 right), place version 47, not published | Backup: place version 21 (round 1), 2 (before); moved objects: `ServerStorage["KuraiCloudReplaced_2026-12-23"].OldPlaces`
Light, air, water and ground colours changed (clear cool morning) | Backup: `ServerStorage.KuraiLightingBackup_2026-12-23_cloud`
Old objects now modelled (kitchen, boards, furnace, ores, rocks, waste tubs): `progress/villages/cloud-models-2026-12-24.jpg`, v55 | Backup: `ServerStorage["KuraiCloudOldModels_2026-12-24"]`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### FACE1 Fighting turns you to where the camera looks (M1, block, cast, weapons, throws), free again 0.6 s after the last action
Result: main v1042, Leaf v220, Sand v161 | Backup: `ServerStorage.KuraiCombatOld.CombatV2_facelock_2026-12-23` and `AnimateR6_facelock_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### RVFX1 Chakra dash (thin blue ribbons, ground ring, dust) and substitution (smoke, modelled log, leaves) on R
Result: `world-art/r-visuals-2026-12-23.mp4` and `.jpg` (old next to new) | Backup: `ServerStorage.KuraiCombatOld.*_rvfx_2026-12-23`, old log still in `ServerStorage.Assets.Log`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### MODELS2 Ore rocks with coal and iron veins, a wooden signal mast per village, goods at every shop plate in Leaf and Sand
Result: `world-art/models-2-2026-12-23.jpg`, price board with a coin and plain craft board in main, new vegetable beds in Leaf: `world-art/models-3-2026-12-23.jpg` | Backup: `ServerStorage["KuraiModelsReplaced_2026-12-23"]` in Mist, Leaf, Sand, main
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### ROPE1 Rock training: pull ropes are round twisted ropes that match the rope on the rock (new strand picture, no extra parts)
Result: `world-art/village-update-2026-12-23/mist-fix-rope.jpg` (also `leaf-`, `sand-`) | Backup: `ServerStorage.KuraiCombatOld.Trainings_Rock_fixes_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### SYM1 Village symbols: one picture per village; drawn symbol on every headband plate, a scratch for rogues, plain steel and cloth on the old bands, Whirlpool as sixth
Result: `world-art/symbols-2026-12-23.jpg` | Backup: `ServerStorage.KuraiCombatOld.*_symbols_2026-12-23`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### MIST-PR Mist: goods and wave cloths in the shops, new counters, benches, signs, sails, dried fish, braziers, waterfalls, water steps
Result: `world-art/mist/mist-photoround-2026-12-23.jpg` | Backup: `ServerStorage["KuraiMistReplaced_2026-12-23"].photoround`
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### SL3 Other sword clips: dash cut, execution, big blade, double swords, two run poses, handle fixed
Result: `animations-r6/katana-rest-2026-12-23.mp4` + `.jpg` | Backup: attribute `OldIdSlices` per clip
Chosen: execution is one long cut down instead of a stab; double swords cut right, left blade stays out
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo

### SL2 Katana: air cuts 1-5, draw cut and spin slash as real slices, handle fixed
Result: `animations-r6/katana-air-2026-12-23.mp4` | Backup: attribute `OldIdSlices` per clip
Chosen: air string down-left, flat backhand, flat forehand, rising backhand, long cut down; spin turns left once
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo

### SL1 Katana: five slices instead of stabs, handle fixed in the fist, new running cut, air dash runs straight on
Result: `animations-r6/katana-slices-2026-12-23.mp4` | Backup: attribute `OldIdSlices` per clip, `Input_slices_2026-12-23`; running cut off with `RunCutOld` = true
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo

### HR2 All hair from the Roblox catalogue: 44 styles in the creator and on the townspeople; our own hair is gone
Result: world-art/hair/hair-catalogue-2026-12-23.jpg · Backup: ServerStorage.KuraiCombatOld.<Name>_cathair_2026-12-23
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### SAND-R4 Training yard, way in, Mist road, darker cloth colours
Result: world-art/sand/sand-round4-2026-12-23.jpg · Backup: ServerStorage.KuraiSandReplaced_2026-12-23.round4 (colours: attribute r4col)
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Note:

### LR5 Leaf: mission office furnished, tea house on the east road opened up with a room inside
Result: `world-art/leaf/leaf-rooms-2026-12-23.jpg` · Backup: `ServerStorage.KuraiLeafReplaced_2026-12-23.round5` (Leaf)
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:
### NP3 People of the Sand (32) and the Mist (33): names, work, clothes, lines; new head cloth, straw hats
Result: `world-art/npc/npc-sand-mist-2026-12-23.jpg` · Backup: `ServerStorage.KuraiCombatOld.KuraiNPCLooks_npc3_2026-12-23`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: in main only, system still off; undo = delete SandPlan, MistPlan and Extras in KuraiNPC, put Looks back

### LF1 White Scarf is the white fur collar; Kunai Scroll and Grilled Fish work again; own hair colour stays
Result: main, stand in Workspace.Shops; scroll floats before the chest and throws 9 village kunai; Grilled Fish = browned fish, 60 hunger; six one-colour clans keep the clan's hair. Backup: ServerStorage.KuraiCombatOld.<Name>_loose_2026-12-23
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### MF1 Creator dressed in the 3D sets Student and Training; ~ as back key in menus; Settings word moved beside Roblox's buttons
Result: `ui-v3/menufix-2026-12-23.jpg` · Backup: `ServerStorage.KuraiCombatOld.<Name>_menufix_2026-12-23`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: each set in village cloth or dark, no headband; replaces the flat shirts of CC1

### S3 Sand round three: caravan camp, way station and caravan outside the gate, wheel tracks, sand against the cliffs
Result: `world-art/sand/sand-round3-2026-12-23.jpg`, Sand v103 · Undo: `ServerStorage.KuraiSandReplaced_2026-12-23`, new props have attribute r3
My choice: no camels (no model), one new wheel-track texture, plain planks over the dead Academy column
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:


### L15 Leaf round three: gate square, stone tunnel arches, hall stairs, lane along the inside of the wall
Result: `world-art/leaf/leaf-round3-2026-12-23.jpg`, Leaf v126 · Undo: `ServerStorage.KuraiLeafReplaced_2026-12-23` (do not roll back to 119: that also removes the missions from v122)
My choice: round cobbled square with guard post and "Leaf Village" sign outside the gate, closed doors in the east pass, a trodden path along the wall instead of grass, wooden hoods over the modern air units
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:

### HR1 14 new hairstyles, and new hair for the 37 Leaf people
Result: `world-art/hair/hair-2026-12-23.jpg`, `world-art/leaf/npc-people-round3-2026-12-23.jpg`, Main 947 · Undo: `KuraiCombatOld.*_hair_2026-12-23`
My choice: 7 women's, 5 men's, 2 for older people; locs and curls among them; only two buns left in the village (Umeko, Hamako)
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:
### MS1 Mission props and words in the three villages
Result: `world-art/missions-2026-12-23.jpg`, Sand v96, Mist v56, Leaf v122 · Undo: `KuraiCombatOld.*_missions_2026-12-23`
My choice: wooden signal mast instead of the antenna, old sail mast to cut in Sand, barrels instead of modern bins, a second board outside each village, new zone lines, "Hooded hunters" instead of Akatsuki
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:
### L14 Leaf all-out night: solid mountain, closed edge, Training Fields, special places, furnished shops, working shops and boards, tunnel road to Mist
Result: `world-art/leaf/leaf-village-allout-2026-12-22.jpg` and `leaf-round2-2026-12-23.jpg`, Leaf v116 · Undo: Leaf version 38 (all), 86 (special places), 97 (function), 113 (Mist road)
My choice: old battlefield became training fields; clan yard, graveyard, stone garden, playground; red runner on the hall stairs
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:
### UC1 Shop and board words, ink landscapes for villages without pictures
Result: `ui-v3/connected-2026-12-23.jpg`, main v927 · Undo: `KuraiCombatOld.*_uiconnect_2026-12-23`
My choice: shop titles and keeper lines, slip names and texts, ink drawings for Cloud, Stone, Whirlpool and others
- [ ] Keep   - [ ] Change (say what)   - [ ] Undo
Note:

### M1 Mist village, first full version: round hall in the water, canals, towers, harbour, forest, cliffs
Result: `world-art/mist/mist-village-2026-12-22.jpg`, place Mist Village · Undo: place version 3 (all), `ServerStorage.KuraiLightingBackup_2026-12-22_mist` (light, sky, water)
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### M2 Mist village, round two: slate cliffs, furnished rooms, market streets, water and forest; light clearer
Result: `world-art/mist/mist-round2-2026-12-23.jpg` | Undo: place version 35, `ServerStorage["KuraiMistReplaced_2026-12-23"]`
Light: Density .33>.29, Offset 0>.22, Haze 5>2.1, Brightness 1.7>2.2, Exposure .22>.15, Ambient .48>.50, OutdoorAmbient .65>.57, grade contrast .08>.15, saturation -.22>-.08, water darker with waves (first backup: `KuraiLightingBackup_2026-12-22_mist`)
- [ ] Keep  - [ ] Change  - [ ] Undo
Note:
### UI4 Night ink built in the game: every screen, your character on the main menu, Clothing screen (2026-12-22)
Result: `ui-v3/main-menu-2026-12-22.jpg`, `ui-v3/night-ink-round2-2026-12-23.jpg`, `ui-v3/night-ink-in-studio-2026-12-22.jpg` · Backup: `ServerStorage.KuraiCombatOld.<Name>_nightink_2026-12-22`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: shop and mission board look ready, but nothing opens them yet; not play-tested; details in [[2026-12-22-agent-night-ink-ui]]

### Item models remade: scrolls, bombs, seals, food, tools, ores, pouches, weights, fish (2026-12-22)
Result: `world-art/props/items-2026-12-22.jpg` · Backup: main version 861, Leaf version 44
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: my choices: own seal signs, cloth bombs, wooden spoon, kunai grip in the village colour. Kunai, shuriken, loose eye and Sealed Beast plate are in since 2026-12-23 (main v903); details in [[2026-12-22-agent-items]]

### NPC2 Townspeople, round 2: 37 people, 12 of them new
Result: `world-art/leaf/npc-people-round2-2026-12-23.jpg` (test stage, not in the Leaf yet) · Backup: `ServerStorage.KuraiCombatOld`, `*_npc2_2026-12-23`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: names, lines, job clothes, faces, day routines and the limit of 20 in view were my choice; details in [[2026-12-22-agent-npc-system]]

### NPC1 First NPC system: 23 Leaf people with daily routines, names, stories and memory
Result: `world-art/leaf/npc-people-2026-12-23.jpg` (test stage, not in the Leaf itself; two new people: Sota, Genin, and Ayane, Chunin) · Backup: first looks in `ServerStorage.KuraiCombatOld.KuraiNPC*_looks_2026-12-22`; off by default (flag `NPCSystem`)
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: names, lines, looks, routines and discounts were my choice; details in [[2026-12-22-agent-npc-system]]

### CL6 Shop flak is the new vest in village colour; Anbu Flak is the chest armour with arm guards
  Result: `world-art/clothing/flak-shop-2026-12-23.jpg` - Backup: `KuraiCombatOld.Flaks_old_20261223`
  - [ ] Keep  - [ ] Change  - [ ] Undo

### CL5 Wardrobe for all villages, 8 villagers by job, 4 rogue looks
Result: `world-art/clothing/wardrobe-leaf-2026-12-23.jpg` (also `-sand-`, `-mist-`, `-cloud-`, `-stone-`, `-rogue-`) and `villagers-2026-12-23.jpg` · Backup: place version 898
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: my choices: cut per village (Sand loose, Mist high collar, Cloud one shoulder, Stone one long sleeve), a different elite mask per village, colours and outfits of the villagers; details in [[2026-12-22-agent-clothing]]

### CL4 First new genin and first rogue: short side-closed jacket; chest strap with padded sleeve
Result: `world-art/clothing/style-check.jpg` · Backup: nothing replaced, not in the wardrobe yet (`KuraiClothing.Try`)
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
### CL3 All 14 outfits in detail: padded vests, folded cloth, real buckles
Result: `world-art/clothing/quality-13-outfits.jpg` (old next to new) and `quality-leaf-chunin.jpg` · Backup: place version 889 has the old pieces
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### CL2 Six animal masks for the elite guard: fox, cat, hawk, wolf, bear, hare
Result: `world-art/clothing/masks-anbu-2026-12-22.jpg` · Backup: old mask sources `src/mask.py` · In the clothing library, nobody wears one yet
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### CL1 Player clothing: 14 emblem-free outfits with slim 3D vests, boots, belts, coats
Result: `world-art/clothing/clothing-set-2026-12-22.jpg` · Backup: nothing replaced, not live yet (`ServerStorage.KuraiClothing`)
- [ ] Keep
- [ ] Change (say what)
- [ ] Undo
Note:

### CC1 First-join character creation (night hall, rolled village and clan)
Result: `branding/creation/character-creation-2026-12-22.jpg` · Backup: `ServerStorage.KuraiCombatOld.ChooseName_creator_2026-12-22` (flag off = old picker)
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: open choices (clan odds, skin, hair, markings) in [[2026-12-22-agent-character-creation]]

### AN1 New basic and combat animations: upright idle, walk without leg clipping
Result: `animations-r6/check/immersive-2026-12-22.jpg` · Undo list: `ServerStorage.KuraiCombatOld["Animations_immersive_2026-12-22"]`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: details in [[2026-12-22-claude-animations-immersive]]

### L1 Leaf academy: star-watch dome, open-book sign, hall and two classrooms
Result: `world-art/leaf/chk_academy2_out.jpg` (Blender), Leaf north · Backup: `ServerStorage.KuraiLeafReplaced_2026-12-22.academy_old`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: walked through in play 2026-12-22, doors, rooms and stairs work

### L2 Leaf main hall: round base, gabled hall on top, ground hall, stairs, office
Result: `world-art/leaf/chk_kagehall_out.jpg` (Blender) · Backup: same folder, `tower_old`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: walked through in play 2026-12-22, doors, rooms and stairs work

### L3 Night Kettle noodle shop + four walk-in market shops
Result: `world-art/leaf/chk_nightkettle.jpg`, `chk_shop2.jpg` (Blender) · Backup: same folder, `shops_old`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: walked through in play 2026-12-22, doors, rooms and stairs work

### L4 Leaf HD textures, window boxes, lamps, curtains; plain mountain without faces
Result: in Leaf · Backup: `ServerStorage.KuraiHDTextures_2026-12-22`, `monument_faces` in the folder above
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: the East valley shares the new textures

### L5 Lighting: clearer air, soft clouds
Result: whole game · Backup: `ServerStorage.KuraiLightingBackup_2026-12-22`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note:

### L6 Star gate, matching walls, warm Leaf colours, brush-painted signs, faded reds
Result: `world-art/leaf/brush-marks-2026-12-22.jpg` · Backup: `ServerStorage.KuraiLeafReplaced_2026-12-22` (`gate_blue_old`, `marks_old`), old colours in attributes `KR_CoolOld`, `KR_RedOld`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note:

### L7 Open land outside the gate: pass, river, bridge, forest, ruined fort, lookout, hut, training posts
Result: `world-art/leaf/outside-2026-12-22.jpg` · Undo: delete `Leaf.Outskirts` and `Leaf.Forest`, paste `ServerStorage["KuraiTerrainBackup_2026-12-22_south"]`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: walked in play 2026-12-22; same region, no loading

### L8 Passive water walking from Chunin, hold Left Ctrl to dive
Result: in game · Undo: remove `ServerScriptService.KuraiWaterWalk` and `StarterPlayerScripts.KuraiWaterWalkClient`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: start rank is one setting in the server script

### L9 Giant forest around the village, tree jumping tuned to it, 11 clearings to fight in
Result: `world-art/leaf/forest-2026-12-22.jpg` · Undo: delete `Leaf.Forest`, move `outskirts_trees_old` back to `Leaf.Outskirts`; script `KuraiCombatOld["Input_treejump_2026-12-22"]`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: 7 tree types, 270 giant/jump trees; branches start above head height

### L10 Drawn village marks (Leaf, Cloud, Sand, Mist, Stone, Snow, Waterfall, Whirlpool); Leaf's is on the gate and main hall
Result: `world-art/leaf/marks/village-marks.jpg` · Undo: delete `LeafDoor`, `LeafPlaque`, `LeafCrest` parts; gate mark back from `ServerStorage["KuraiLeafReplaced_2026-12-22_marks_star"]`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: headbands untouched; the other seven are drawn, not placed yet

### B1 Game page: new icon, 3 thumbnails, description (live on Roblox)
Result: owner chose the play screen still as thumbnail 1 and icon: `branding/roblox/v2/thumb-0-play-screen`, `icon-play-512` (shinobi set kept, `branding/sheet-v2.jpg`) · Undo: old ids in `branding/roblox/page-before-2026-12-22.json`
- [ ] Keep  - [ ] Change  - [ ] Undo
### C1 Air counter needs a knocked-up fighter within 8 studs
Result: script `Kurai.AirGate` · Backup: `ServerStorage.KuraiCombatOld`, `_hang_2026-12-22`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: not tested in a real fight

### F1 New hand-inked faces: 6 masculine, 6 feminine, 23 new scars, paints, cloths and beards
Result: `faces/faces-in-game-2026-12-22.jpg` (on in the game) · Backup: `ServerStorage["KuraiFacesReplaced_2026-12-22"]`, undo mode in `faces/swap.luau`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: details in [[2026-12-22-claude-faces]]
### K1 Main katana remade, same one on the tool stall and in the hotbar
Result: `world-art/props/katana-2026-12-22.jpg` · Backup: `ServerStorage["KuraiKatanaReplaced_2026-12-22"]`, shop in `ServerStorage["KuraiLeafReplaced_2026-12-22_owner"].shops`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: Masamune and Spirit Sword still use the old blade model. Details in [[2026-12-22-claude-katana-spawnfix]]

### UI1 Play menu + HUD and hotbar refined
Result: `ui-gritty/refine/compare-*.jpg` · Backup: `ServerStorage.KuraiCombatOld.*_uirefine_2026-12-22`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: menu, Play button and hotbar seen working in play; the other screens are still in the old style

### F1 Faces in sets of three: 40 families x young/adult/old, 21 scars, 16 markings, 11 new Kid/Rogue/Boss
Result: `faces/families-part1..3-2026-12-22.jpg` (drawings, not in the game yet)
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: details in [[2026-12-22-claude-faces]]

### L11 Leaves redone as solid leaf puffs on every tree, 69 trees fewer; ferns, ivy and window boxes in the same style
Result: `world-art/leaf/leaf-refine-2026-12-22.jpg`, `leaves-puffs-2026-12-22.jpg` · Backup: `ServerStorage["KuraiLeafReplaced_2026-12-22_owner"]` (`crowns`, `leafcards`, `thinned`)
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: trunks and branches untouched; undo steps in [[2026-12-22-claude-leaf-refine]]

### L12 New Leaf main office: wide stairs, terrace, two side towers, leaf crest, paved avenue and academy path
Result: `world-art/leaf/leaf-refine-2026-12-22.jpg` · Backup: same store, `office` and `academy_site`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: no spikes on the roof, wider upper tier; the front balcony has no door yet

### L13 Four market shops: tools, fruit, pottery, cloth, each with its own goods, curtain colour and painted sign
Result: `world-art/leaf/leaf-refine-2026-12-22.jpg` · Backup: same store, `shops` and `signs`
- [ ] Keep  - [ ] Change  - [ ] Undo
Note: signs face along the street; lamps in Leaf turned down

## Sand village and Leaf pass (Claude, 2026-12-22)
- Sand first version, still being improved: world-art/sand/sand-village-2026-12-22.jpg
- Leaf has a gate and dark tunnel in the east cliff, the road towards Sand
- Sand has its own desert light and warmer sand: world-art/places-leaf-sand-2026-12-22.jpg (old values: `ServerStorage.KuraiLightingBackup_2026-12-22_sand` in the Sand place)
- Undo: see vault-inbox/2026-12-22-claude-sand-and-places

## Loading screen (Claude, 2026-12-22)
- Black, softly breathing mark, village name; carried through travel: branding/loading/loading-screens.jpg
- Undo: delete `ReplicatedFirst.KuraiLoading`, put `KuraiTravelClient_loading_2026-12-22` back in `KuraiClient`

## Approved

## Medieval house + knight, Blight look (Claude, 2026-12-22)
- House: silvery weathered timber, moss, boarded repairs, dim smoky inside (shots/house_blight_*.jpg)
- Knight: ridged slotted helm, dark dull steel, stag emblem (shots/knight_helm2.jpg)
- Undo: see vault-inbox/2026-12-22-claude-house-finetune


## Medieval town + open helmets (Claude, 2026-12-22)
- Town: walled, cobbled square with well and stalls, 10 building types, chapel, gate, fir woods, duller grass (shots/town_*.jpg)
- Helmets: faces visible, satin steel (shots/both_suits.jpg)
- Undo: see vault-inbox/2026-12-22-claude-medieval-town

## Weapon grips + dash (Claude, 2026-12-22)
- 23 Dec: katana points right in the sprint and lifts over the shoulder into the first cut; every throwable leaves the right hand, kunai point first. Clips: world-art/props/clips
- Running (big weapons): blade trails low behind; big weapons lie flat, dual blades trail both sides. Standing: big weapons rest low at the hip instead of over the shoulder
- One dash for ground and air, a long sprint stride that ends in the run
- Picture: world-art/props/tool-grips-2026-12-22.jpg. Undo: see vault-inbox/2026-12-22-agent-tool-grips

### Leaf lived in: gate yard, yards and squares, bigger classrooms (2026-12-22)
Picture: `world-art/leaf/leaf-village-lived-in-2026-12-22.jpg`
Undo: delete `Leaf.GateYard`, `Life`, `Squares`; old academy and props are in `ServerStorage.KuraiLeafReplaced_2026-12-22`.

### Leaf surroundings: eight squares around the village (2026-12-22)
Marsh, giant stump, battlefield, falls, tea house and bamboo, shrine hill, old fort, gorge
Picture: `world-art/leaf/leaf-surroundings-2026-12-22.jpg`
Undo: see [[2026-12-22-agent-leaf-surroundings]]

### Sand village, all-out round: houses, cliffs, gate, hall and shops inside, closed high edge, side yards (2026-12-23)
Result: `world-art/sand/sand-village-final-2026-12-23.jpg` and `sand-village-allout-2026-12-22.jpg` · Undo: version 5 of the Sand place
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Light calmer (exposure .3 to .02, less saturated); old values in `ServerStorage.KuraiLightingBackup_2026-12-22` in the Sand place
Note: walked in two playtests; frame rate, dash and wall jump by key not tested. Details in [[2026-12-22-agent-sand-refine]]
### Sand village, round two: own colours per shop and hall, painted beehive houses, caravan camp at the gate, water stores with sails (2026-12-23)
Result: `world-art/sand/sand-round2-2026-12-23.jpg` · Undo: version 76 of the Sand place
- [ ] Keep  - [ ] Change (say what)  - [ ] Undo
Also: ranks written out on the mission board (Academy Student, Genin, Chunin, Jounin), training rock tinted to sand stone
Note: details in [[2026-12-23-agent-sand-round2]]
### Names of the eight areas around Leaf + wilderness line (2026-12-22)
Drowned Marsh, The Great Stump, The Old Battlefield, The Great Falls, Bamboo Tea House, Shrine Hill, Old Fort Valley, The Gorge. Wilderness text no longer names another game.
Undo: `ReplicatedStorage.Location` (Leaf), `KuraiCombatOld.LocationMain_wild_2026-12-22` (main).

### UI3 Night ink, the new look for the whole game UI (2026-12-22)
Owner picked the style ("style one looks amazing"); full set: `ui-v3/night-ink-calm-set.jpg` (calmer after owner's note, own mark and colour per village). Main menu shows the player's own created character. Being built in Studio; backups get the tag `nightink_2026-12-22`.

**Owner, 2026-12-22:** for now only the basic weapons (katana, kunai, shuriken) get grip and animation work; other weapons are added over time. Nothing is deleted.

### Leaf round 4: gates, five small scenes, ground (2026-12-23)
Picture (before/after): `world-art/leaf/leaf-round4-2026-12-23.jpg`
Chosen: tiled roof on the north arch, plank doors at both east gates, school garden, cart being loaded, well yard, moored boat with fish rack, tea corner; about half the grass now trodden earth; lighter classrooms (local lights only).
Neutral names outside the village: "Flame Burst", "Clan: None".
Undo: `ServerStorage.KuraiLeafReplaced_2026-12-23.round4` (Leaf), see [[2026-12-23-agent-leaf-round4]]

### M3 Mist village, round three: lighter wood and rock, stone kiln, calmer rooms (2026-12-23)
Result: `world-art/mist/mist-round3-2026-12-23.jpg`, Mist v65
Chosen: slate rock in the gorge with four stone lanterns, stone kiln for the brick furnace, rust and coal ores with a small glint, wooden plates, dusk-blue panes.
Light: grade contrast .15 > .07, room lamps .78 > .50 and less yellow
Undo: place version 56 (all), `ServerStorage["KuraiMistReplaced_2026-12-23"].Round3`, `KuraiLightingBackup_2026-12-23_mist3`

### G1 Guests in Leaf, and the kitchen (2026-12-23)
Chosen: people who live in the same village may share a squad; in E, D and C missions the other squad still comes from another own village.
Kitchen shows only Grilled Fish; nine dishes hidden until their food exists.
Undo: `KuraiCombatOld.<Name>_guests_2026-12-23`, see [[2026-12-23-agent-guests]]

### HM1 Hawk mask remade (2026-12-23)
Result: `world-art/clothing/hawk-mask-2026-12-23.jpg`, clothing screen > Hawk Mask
Chosen: hooked black beak, angry brow line, feathers painted on the sides in low relief instead of sticking out
Undo: `KuraiCombatOld.MaskHawk_hawk_2026-12-23` and `KitMaskHawk_hawk_2026-12-23`

### MM1 Mist smelter modelled (2026-12-23)
Result: `world-art/mist/smelter-2026-12-23.jpg`, Mist 6261,306,24190
Chosen: rough stone body, cracked clay shoulder, iron bands and open grate door, stone trough in front, box bellows left, tool rack right; the counter number is on the lintel
Undo: `KuraiMistReplaced_2026-12-23.models`

### Mist round four: polish (2026-12-23)
Result: `world-art/mist/mist-round4-2026-12-23.jpg`, Mist (not published)
Chosen: roofs slightly deeper green and brighter window paper so the village shows across the lake (haze untouched); soft paper with fibres instead of flat orange; ribbed string lanterns; lit ore field with a path; small training corner on the terrace; rock lip on 4 waterfalls
Undo: `KuraiMistReplaced_2026-12-23.round4`; colours are kept as attributes `r4col`, `r4e`, `r4neon`

### MM2 Campfires, boards, training rocks, ore counter, coils, training gear (2026-12-23)
Result: `world-art/models-1-2026-12-23.jpg`, Mist, Leaf, Sand (not published)
Chosen: kettle over the fire; roofed notice board with painted labels instead of floating text; three roped rock shapes in each village's stone; ore counter with scales and a coin cloth; posts with rope and a leather pad; roofed staff rack
Undo: `ServerStorage.KuraiModelsReplaced_2026-12-23` in each village

### Sand photo round (2026-12-23)
Result: `world-art/sand/sand-photoround-2026-12-23.jpg`, Sand (not published)
Chosen: red, cream and ochre woven cloth everywhere; one paved shop street; great hall with council ring round a sand map; way station at the gate; straw dummies with a red headband
Undo: `KuraiSandReplaced_2026-12-23.photoround`

### Leaf photo round (2026-12-23)
Result: `world-art/leaf/leaf-photoround-2026-12-23.jpg`, Leaf v174
Chosen: red and cream paper lanterns, red-white parasols, moon sign at the inn, iron water grates, sand track to the east road
Proposal, not placed: rounder tree crowns, `world-art/leaf/leaf-crowns-proposal-2026-12-23.jpg`
Undo: `KuraiLeafReplaced_2026-12-23.photoround`

### Leaf townspeople: faces and mission clerk (2026-12-23)
Result: `world-art/leaf/npc-in-leaf-2026-12-23.jpg`, all faces `world-art/leaf/npc-heads-2026-12-23.jpg`, Leaf v188 (not published)
Chosen: catalogue hair that leaves both eyes free; the clerk stands on a low wooden platform behind the desk
Undo: Leaf v187 has the people switched off; scripts `KuraiNPC*_npc3_2026-12-23` in `KuraiCombatOld`; platform `MissionOffice.ClerkDais`

### Townspeople in the Sand (32) and the Mist (33) (2026-12-23)
Result: `world-art/sand/npc-in-sand-2026-12-23.jpg`, `world-art/mist/npc-in-mist-2026-12-23.jpg`; Sand v146, Mist v126 (not published)
Chosen: keepers on low wooden platforms behind the counters; customers, tea guests and talking pairs at the market, gate, well and harbour; new hair for three people (Itoha, Kazue, Seiji)
Undo: Sand v142 and Mist v123 have the people switched off; scripts `KuraiNPC*_npc5_2026-12-23` in `KuraiCombatOld`; platforms `KeeperDais`

### Lighter bamboo in Leaf (2026-12-23)
Result: `world-art/leaf/lighter-plants-2026-12-23.jpg` (old | new), Leaf v189 (not published)
Chosen: fewer rings on the canes, the three lowest joints stay real; leaves unchanged
Undo: `ServerStorage["KuraiLightMeshes_2026-12-23"]` (old canes, instructions in attribute Undo)

### Dango skewer (2026-12-23)
Result: `world-art/dango-2026-12-23.jpg`
Chosen: pink, white and green in calm colours, light glaze, bamboo stick
Undo: delete `ReplicatedStorage.KuraiItemLooks.Dango` in main (new, nothing replaced)

### Harvest items: carrot, tomato, pepper, soup (2026-12-23)
Result: `world-art/harvest-2026-12-23.jpg` (not in the game yet)
Chosen: long red Japanese pepper, dark turned wooden bowl, greens and stalks upright in the hand
Undo: nothing placed yet

### Craft bench and ore buyer in Sand and Leaf (2026-12-23)
Result: `world-art/stands-2026-12-23.jpg`, Sand v153, Leaf v198 (not published)
Chosen: Sand sandstone piers and red/cream cloth, Leaf red tiled roof and green cloth; beside the weapon shops; one Leaf lantern moved 3 studs
Undo: delete `KuraiRegions.<village>.CraftStands`, replace `MineStuff.Mist` with `ServerStorage["KuraiStandsOld_2026-12-23"].MistFolder`, empty `MineStuff.<village>.Craft`, lantern back to `OldPosition`

### "No ore, no ryo." at the ore buyer (2026-12-23)
Result: `world-art/stands-in-game-2026-12-23.jpg` (bottom right), replaces "Go get ore!"
Undo: `ServerStorage.KuraiCombatOld.SellOre_ore_2026-12-23`


### Sentence when the trip to the menu fails after a wipe (2026-12-23)
"This life has ended. Join again to begin a new one." (was "You wiped."); normally only the black travel screen shows, without text
Undo: `FAREWELL` in `ServerScriptService.Services.WipeToMenu`

### Main menu: rain with depth (2026-12-23)
Drops at 3 to 43 units distance, behind and in front of the character; rings and splashes on the painted water, stones, plate and shoulders; low mist; quiet rain sound (Heavy Rain SFX at 0.11, softened)
Look: `world-art/menu-rain-2026-12-23.jpg` + `.mp4`
Undo: `ServerStorage.KuraiCombatOld.Load_rain3d_2026-12-23`

### Wooden boards at the craft bench, ore buyer and shops (2026-12-23)
Result: `world-art/craft-boards-2026-12-23.jpg`, in main (not published)
Chosen: dark wood like the shop plates, light letters, ingredients as pictures; price without $ ("79 ryo, 19 left")
Undo: `ServerStorage.KuraiCombatOld.*_boards_2026-12-23`, delete `KuraiCounters.Boards`

## Leaf: entrance of the Hokage's office (2026-12-23)
Result: `world-art/leaf/indoors-2026-12-23.jpg`, Leaf v208 (not published)
Chosen: stone rim cut open across the door, the two steps in front removed, flat stone threshold, red carpet runs through to the hall carpet; stone plinth now down to the ground all round (`world-art/leaf/plinth-2026-12-23.jpg`)
Undo: `ServerStorage["KuraiWalkFix_2026-12-23"]` in Leaf (attributes How and Added)

### Leaf paths and curbs (2026-12-23)
Result: `world-art/leaf/paths-2026-12-23.jpg`, in Leaf (not published)
Chosen: one row of curb stones in the wall's stone texture, flat joint stones where two pavings meet, round stone edge with earth at the trees; about 60 props moved off the curbs
Undo: `ServerStorage["KuraiPathsOld_2026-12-23"]`, attributes `OrigCFrame`/`OrigSize`/`OrigPivot`

## 2026-12-23 Test phase: everyone gets a clan (main)
- Every new character gets a clan; chance weights common clans 1, rarer 3, rarest 5 (Uchiha 37%, Senju 33%, Hyuga 22%, Sarutobi 9% in Leaf).
- Off again: `ReplicatedStorage.KuraiFlags.TestClans` = false (old odds return). Backups `*_testclans_2026-12-23`.

## 2026-12-23 Posture bar in the ink hud (main)
- Gold brush stroke above health, grows from the middle, red when the guard breaks. Replaces the straight bar beside the character.
- Undo: `KuraiCombatOld.KuraiPostureBar_postureink_2026-12-23`.

- **Fireball v9** (2026-12-24): glowing core, smooth folds, warm light on the ground; on a hit it swells, tears open, burns out into thin smoke. Also used by Scattering Sparks. Look: `progress/jutsu/fireball-v9-dummy.mp4`, `fireball-v9-vs-target.jpg`. Undo: `ServerStorage.KuraiCombatOld.InkFire_v9_2026-12-24`.

- **Mist ledges** (2026-12-24): flat threshold stones, one capped corner post per side, end stones at every quay opening, new edge stone round the hall. Look: `progress/villages/mist-ledges-2026-12-24.jpg`. Undo: `ServerStorage.KuraiMistReplaced_ledges_2026-12-24` (Mist).

### Clothing Leaf 1 to 3 (24 December)
- Picture: `progress/clothing/leaf-1-3.jpg`, each next to its drawing: `leaf-1.jpg`, `leaf-2.jpg`, `leaf-3.jpg`.
- Chosen: Leaf headbands navy as drawn; real toes in the wearer's skin colour; Orie and Shizue wear the wrap top.
- Undo: `vault-inbox/2026-12-24-helper-clothing-set1.md`.

- **Clothing set 1, corrected (2026-12-24, helper J):** Leaf 2 vest softer olive, sash and skirt closed in motion, pouch and thigh holster are separate accessories (Waist Pouch, Bound Holster). Pictures: progress/clothing/leaf-1-3-fixed.jpg, hd-test.jpg. Undo: KuraiCombatOld.KuraiClothing*_leaf4_2026-12-24.

## 25 December 2026: waiting for the owner's look
- PvP moves, films in `progress/pvp-moves/`: 01 Skipping Stone (enemy catches themselves on their hands), 03 Wire Snap, 07 Thunder Step (lightning breaks beyond 22 studs).
- PvP moves, same folder: 02 Shoulder Check, 04 Smoke Step (now a counter; the free escape is 04-smoke-step-old.mp4), 05 Water Lash (starts on the side you hold; own painted water). Nothing in the game yet.
- PvP moves, same folder: 06 Heel Drop (front flip, breaks a block), 09 Hook Wind (wind that comes in from the side), 10 Tag Kick (paper tag with an own seal, blast = the Fireball burst). Nothing in the game yet.
- Blue lightning `progress/jutsu/lightning-blue.jpg`; real Fireball sounds `progress/jutsu/fireball-v12-real-sound.mp4`. Undo in WORKBOARD, 25 December.
- HD drawings Sand, Mist 13 to 18, elders 72 to 79: `clothing-drafts/2026-12-24-hd/sheet-*.jpg`.

- **Sand, round rugs with star and border (7 houses) and ribbed lanterns (13 houses)**, 25 December: `progress/villages/sand-look-west.jpg`. Undo: `ServerStorage.KuraiCombatOld.SandLook2_2026-12-25` in Sand.

- **PvP moves 11 Mire, 12 Throat Catch (collar grab, one swing, 16 studs throw, start-up 0.50 s), 13 Burning Wheel (third hit throws the enemy over you)**, 25 December: `progress/pvp-moves/11-mire.mp4`, `12-throat-catch.mp4`, `13-burning-wheel.mp4`. Not in the game yet.


- **Small particles of the new jutsu: Earth Wall dust, stone crumbs, water drops**, 25 December: `progress/jutsu/zonito-dust.jpg`, `zonito-crumbs.jpg`, `zonito-drops.jpg`. Undo: `ServerStorage.KuraiCombatOld.*_zonito_2026-12-25` (InkFX, InkView, InkRock, InkWater together).

### Academy lessons (26 December, written, not in the game yet)
- Chosen: four chalk drawings (`missions/art/chalk-sheet.jpg`), Juro the genin who takes the hits, genjutsu is done to the pupil, the last move is the dragon of the own element. Text in `missions/School.luau`.
