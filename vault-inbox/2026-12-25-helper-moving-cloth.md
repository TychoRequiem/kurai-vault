# Moving cloth: skirts, dresses, coats, 2026-12-25
**ENTRIES READY 21:16** (cloth-script): Sand 8 (new line), 50, 52, 53; Sand 49 came with the second version below.
Pictures: `progress/clothing/moving-cloth-dry-test.jpg` (Sand 7 from the side, nine movements), `moving-cloth-garments.jpg` (all nine garments with their real meshes).

## SECOND VERSION (cloth-script, evening): on disk, dry test passed, NOT yet in main
Picture, before and after: `progress/clothing/moving-cloth-better.jpg`. Version that main runs: `ClothMotion_main_2026-12-25.luau` (undo = load that one).
**Load:** `cloth-motion/pack.ps1`, then `rbxasset://n2r/cloth/cloth.rbxmx` > ClothMotion into `KuraiWardrobeNet.ClothMotion`, backup first. Nothing else changes (starter, edit and film tool the same).

**New:** the dry test also plays our own clips (`animations-r6/export`: Walk2, Sprint3, Sweep, LaunchKick, Jump2, Fall2); it shows the three faults seen in the game. Slide is still made up. Angles against the torso, holes = thigh (with .07 trousers) in front of the cloth.
| Sand 7 | Before | After |
|---|---|---|
| Sweep: largest hole in the back, square studs | .27 | .03 |
| Jump out of a sprint: front panel above 70 degrees | .17 s | .06 s |
| Sprint: lowest the front hangs between steps, three columns | 78 / 86 / 79 | 53 / 65 / 57 |
| Walk, slide, stop | 0 in the leg; at rest after .60 s | 0 in the leg; at rest after .58 s |

- `Fall` 2.8: cloth that hangs too high drops faster, the more the higher; not when somebody lies low. `rise`: looks at the corners of the top end of the leg and where it meets the garment, not at the middle of the leg; the edge goes up to .4 and out to .45.
- **Leg garments:** `Hang = "Right Leg"`, `Sides = { -1, 1 }` (column 1 front, 2 back), `Open` = most degrees off the leg, `Edge = 0`. In the space of that leg, pushed by that leg only, with the wind of its own swinging.
- **Cost:** 5% more sums for one figure with Sand 7 (counted); Sand 49 alone 28% of a dress. **Not measured in Studio.**

**Deepest point in a bare leg, below the hinge zone. 0 = nothing above .02. Before > after.**
| Garment | Stand, walk, slide, stop | Sprint, jump (our clips) | Sweep (our clip) | Kick (our clip) |
|---|---|---|---|---|
| Sand 7, 52 | 0 | 0 | 0 | .27 > .07 |
| Sand 8 | 0 | 0 | 0 | 0 (made-up high kick .03) |
| Sand 9 | 0 | .03 | .19 > .24 | .21 > .14 |
| Sand 10 | 0 | .04 > .05 | .26 > .36 | .19 |
| Sand 11 | 0 | 0 | .20 > .19 | .25 > .18 |
| Sand 12 | 0 | 0 | .21 > .18 | .32 > .07 |
| Sand 48 | 0 | 0 | .20 > .15 | .33 > .07 |
| Leaf 43 | 0 | 0 | .21 > .11 | .49 > .07 |
| Leaf 44 | 0 | 0 | .32 > .28 | .39 |
| Sand 50 | 0 | .07 | .49 > .48 | .38 > .46 |
| Sand 53 | 0 | 0 | .34 > .31 | .42 > .36 |
| Sand 49 | .03 | .03 | .03 | .03 (inner corner, modelled .02 from the leg) |

Leg straight out to the side: still .16 to .48 in garments that run round the side. Sand 49: at most 18 degrees towards the leg, 57 off it.

**Only the model can solve:** 1) high kick: the thigh comes through the still dress at the belly, .5 to .47 square studs: the still part needs bones there or must end higher; 2) sprint: the middle column lies on both thighs in turn, so the front cannot hang down fully without a slit or more columns; 3) sweep: the panel now slides .4 up over the still dress and stands off at the other side for a moment; 4) sides of garments that run round the hip: a column of bones at the side.

## RESULT: works in the game (Sand 7, in main's Edit, tag KuraiClothMotion; place not saved by me, not published)
**Film:** `progress/clothing/moving-cloth-sand07.mp4` (23.6 s; last third at a quarter of the speed). Twelve moments: `moving-cloth-sand07.jpg`. The film is made in the editor with our real animation clips, own clock, the module's own steps; the test runs with the real Animator are separate (below).

| Checked | Result |
|---|---|
| Import (FBX, Open Cloud, one file per panel) | 14 bones, unrotated, in place, weights kept; bends with our SurfaceAppearance |
| Limbs behind the animation, sprint and high kick | .001 stud: no delay |
| Script, ms a frame at 60 a second, limit off (last version, PC busy with Blender) | 1 figure **.09**, 10 figures **.87**, 30 figures **1.02** (middle values; 95%: .15, 1.5, 1.85) |
| Engine cost of the bones | not measurable: Studio ran in the background at 9 to 10 frames a second; whole frame with and without cloth the same within 1 ms |
| Real player character, parts from the server, own Animate | walks right; after respawn nobody left in the list |
| Figures removed | 0 left behind, 0 panels put back |
| Small body (75%) | r1 to r4 .847, looks right |
| Clothing screen (Dress) in the editor | looks right, hangs in its modelled shape |
| Motion check, 312 moments | 2 points of skin in every clip: the V of the neck opening, nothing else |

**Final values** (`BASE`): Stiff 16.5, Damp .85, Air .75 (back .95), Swing .5 as in the dry test: they looked right, not changed. **New:** Puff .1 (a raised leg pushes further out: trousers are thicker), Edge .3 (hinge and top edge ride up on a raised thigh), FOOT .3 front, .1 back (room for shoes). Config: Step 1/28, Steps 4, Every 5 (nearest five every frame, the others every second), Budget 1 ms or 6% of a slow frame.
**Found in Studio and fixed:** thigh through the dress above the hinge in walk and sprint (our run swings the leg to 80 degrees and lifts it into the body); toes through the hem; at 9 frames a second people had to wait and legs came through; a character stored outside the world stayed in the list.

**Still wrong, small:** 1) sweep kick: for a moment the back of the thigh comes through the still part of the dress, a hole the size of a fist; 2) high kick: one or two frames of trouser at the belly on the way up, and the front panel crumples at the belly and unfolds in about .3 s; 3) at a jump out of a sprint the front panel stands almost straight out for about .15 s; 4) in a sprint the front panel hardly hangs down between two steps, it stays on the knees; 5) the light changes in a line at the hinge when a panel is lifted; 6) with a belt on, the edge of the panel will ride over the lower part of the belt in a sprint.
**Not checked:** foreground frame rate and engine cost, a real fight, two players, cheap mode by eye (beyond 60 studs or the tenth person: legs can come through, .34 in the dry test), other dyes, belts and wide sashes over the dress, far version, clothing screen in a run.

### Import steps for the other garments
1. Per panel: `POST /assets/v1/assets`, assetType Model, creator group 10611047, the FBX (`open_cloud_invoke` with `files`), then GET the operation for the id. Still parts: the GLB the same way. Maps: copy the four `_1k` pictures to `content/n2r/tex/<tag>_<set>_c/n/r/m.png`, `A.Images(tag, { set })`.
2. `KuraiClothTool_Add` (keeps bones now): one call per model, centres from `<outfit>_parts.json`, limb Torso.
3. **Count the bones in the Kit part** and look at one bent panel. Bones do not scale with the part: Wear and Dress do that now.
4. Entry in `ClothMotion.Garments` if it is not there; the bone above row 1 (hold) is found by itself.
5. `dry-test/run.ps1 -Only garments`, then `cloth-motion/pack.ps1` and read `rbxasset://n2r/cloth/cloth.rbxmx` into KuraiWardrobeNet.ClothMotion.
6. Look with `KuraiClothTool_Cloth` at sprint .1, .25, .6, .75, walk, slide and sweep, from the front and from behind and above. Film: `ClothMotionFilm.luau`, `tools/film.ps1`, `tofilm.py`.
Sand 8: new line is in.

### Ids and undo
- Models: front 131211330344296, back 78260085890723, still parts 70703076133409. Maps v07: 136397445480106, 79502228570315, 90457836902508, 75226784959002.
- Catalog: outfit 7 (`tie.sand`, `bare.sand`, `longwrap.sand`, `gathered.sand`, `opensandal.sand`), look `sunshawl` = "Split Dress", for everyone. Sandals start in #463c38: bark #574b46 was seen as #85593e, orange; it stays as second colour. Dress seen as #b89772, same hue as the drawing (#a38a6d), a little lighter: value kept.
- All changes: `src/studio/main-2026-12-25-sand07/changes.luau`. Backups `KuraiCombatOld.<Name>_clothmotion_2026-12-25`: KuraiClothTool_Add, KuraiWardrobeDress (= StarterGui.KuraiWardrobe.Dress), KuraiClothingWear, KuraiClothingCatalog, KuraiClothFar.
- **Undo movement only:** remove StarterPlayerScripts.KuraiClothMotion; the panels hang still. **Undo everything:** put the five backups back (KuraiClothFar's copy is switched off: switch on), remove KuraiClothMotion, KuraiWardrobeNet.ClothMotion and the six Kit parts (SandDress, SandHip, LongWrapR/L, DressFront, DressBack). If somebody edited these scripts later, take out only the marked lines.

**Files** (`world-art/clothing/src/studio/cloth-motion/`)
| File | Goes to | What |
|---|---|---|
| `ClothMotion.luau` | `ReplicatedStorage.KuraiWardrobeNet.ClothMotion` (ModuleScript) | everything, with the garment entries |
| `KuraiClothMotion.client.luau` | `StarterPlayerScripts.KuraiClothMotion` (LocalScript) | starts it |
| `ClothMotionEdit.luau` | `KuraiCombatOld.KuraiClothTool_Cloth` (ModuleScript) | poses with moving cloth in the editor |
| `ClothMotionTest.client.luau` | `StarterPlayerScripts`, during the test only | all movements, then the cost with 1, 10, 30 figures |
| `dry-test/run.ps1` | stays here | the test outside Studio; `-Only moves`, `crowd`, `garments` or `real`; `-Source` = another version |

## Method
- **The engine does:** bending the mesh (skinned MeshPart with Bones), the weld to the torso, animation of the legs. **We do:** where each bone hangs. I found no built-in cloth, spring bone or secondary motion in the documentation or announcements (two searches, not proof that it does not exist).
- Every bone is a point in the space of the torso. It swings to where the cloth would hang now (gravity, air, speeding up, turning), keeps its distance to the point above, and is pushed out of the leg boxes, always to the panel's own side, so it cannot come out at the back. Cloth that meets a raised leg lies along it.
- **Reads the limbs as drawn this frame** (`PreRender`), so every combat animation counts, not just walking speed.
- Torso space: a teleport cannot whip it. After dressing, respawn or teleport it falls into place before it is seen.
- One loop per client for everybody. Nothing on the server, nothing replicated.
- Not used: springs and constraints (real physics parts per panel), layered clothing (made for R15 with cages), SmartBone (third party; more than we need).

## Who moves how, and cost
| Distance | What |
|---|---|
| nearest 10 in view, within 60 studs | full; beyond 25 studs every second frame |
| next 20, within 120 studs | one turn per column, every second frame |
| the rest | modelled shape, no work |

- **Hard limit 1.0 ms a frame** (`Config.Budget`), checked before every character: who does not fit waits a frame and goes first in the next. It can run over by one character.
- **Estimate, not measured:** .1 to .2 ms for one fully moving character, .01 to .02 for a cheap one; ten full ones come out near the limit. The engine's own cost for the bones is not in that. If the test shows more: `Full` to 6, `Half` to 15.
- Measured by `ClothMotionTest`, by `ClothMotion.Stats` and in the MicroProfiler under `KuraiClothMotion`.

## Dry test
The real source is turned into JavaScript (no Luau program is on this PC). Leg movements are made up, not our animations; the body is the bare R6 box without trousers.
| Sand 7, at 144, 60, 30 and 10 frames a second | Result |
|---|---|
| deepest point in a leg, below the hinge zone | 0 in nearly all; .004 worst (thrown, 144) |
| hinge zone (top .35) | .27 in a high kick, .07 sitting: the thigh rises above the hinge there |
| back to rest after a sprint (within .06 stud) | .64 / .60 / .51 / .48 s |
| speed of the cloth | at most 54 studs/s, in a kick; only the reset at a teleport is a jump. Nothing runs away |
| standing | sways under .02 stud, no jitter |
| length | hem to hinge up to 7% longer in a sprint, 38% at the hinge in a high kick |
| width between columns | 95% under 1.22 times; 1.75 for moments in a sprint |

**All nine garments with their real meshes, 60 fps:** stand, walk, sprint, stop, slide, jump, high kick: **0**. Leg forwards and outwards: .02. Slide with legs turned out: 0 to .07, Leaf 43 .31 for a moment while the body drops. **Leg straight out to the side (85 degrees): .23 to .41 in every garment that runs round the side**, sweep .03 to .13. Sand 8 (narrow end) .05 to .07 sitting and in a sweep.
**Crowd, 40 characters:** levels, time limit, clothes off and on, bones that arrive later, stopping: all right.

## A new garment
1. Panel on the **torso**, never on a limb. Bones unrotated, in chains: root > hold > c1_r1 > c1_r2 ..; row 1 on the hinge line. Bones only on the front or back face, never at the side. Bone names must differ from part names.
2. One line in `ClothMotion.Garments` under the attribute `Part`: `{ Bones = "F_c%d_r%d", Side = -1, Columns = 3, Rows = 4 }`. Lengths, clearances and tail are read from the bones.
3. Options: `Cut = { 2 }` slit behind column 2 | `Follow = 1` runs round the side, goes along with a leg that swings out | `Drop` narrow loose end | `Like = "Other"` lies on another panel with the same grid and copies its turns | `Tail`, `Stiff`, `Air`, `Push`.
4. Add it to `SETS` in `dry-test/garments.js` and run `run.ps1 -Only garments`.

**In it now:** Sand 7, 8, 9, 10, 11, 12, 48, Leaf 43, 44. Asked for and done: the cut (9), chains of any length, sideways following (9, 11, 12), tail .54 and the apron that copies the dress (44), loose end slides off the leg past the knee (8).

## Changes elsewhere: DONE 1 to 3
1. **`KuraiClothTool_Add`:** `h:ClearAllChildren()` deletes the bones. Instead: `for _, c in h:GetChildren() do if not c:IsA("Bone") then c:Destroy() end end`
2. **`KuraiWardrobeNet.Dress`, `place`:** its clean-up deletes them too, for the clothing screen. Add `or child:IsA("Bone")` to the exceptions.
3. **`Wear.Dress`, small bodies:** it scales `h.Size` and only the attachments directly under the handle. If step 3 below shows that bones do not scale along, add after `h.Size *= scale`: `for _, b in h:GetDescendants() do if b:IsA("Bone") and b.Parent ~= h then b.Position *= scale end end`
4. **Motion check:** it reads panels in their modelled shape, so its numbers for them mean nothing.

## Test in Studio: DONE for Sand 7
1. Import Sand 7 (still parts, then the two FBX). Check 14 bones per panel, unrotated. Make the changes above, backups first.
2. Put the module and the edit tool in place. Dressed test figure: `print(E.Start(rig))`. Wanted: `attached true`, r1 at (.5, -.62, -.57) in front, r1 to r4 1.129 studs.
3. The same on a figure at 75%: r1 to r4 must be .847. If not: change 3.
4. `E.Show("sprint", .3)`, `"slide"`, `"highkick"`, `"sweep"`, `"thrown"` with a picture each. Then `E.Stop()`, before saving.
5. Test run with Sand 7 on: put in the starter and the test script. Read in the output: "limbs behind the animation" (wanted 0.000), the three cost lines, and the last line (both 0).
6. Remove the test script, stop the run, put live player data back.

**Undo:** remove the LocalScript. The panels then hang still in their modelled shape.

## Risks
- **Bones and SurfaceAppearance together:** not found in writing for our case. Check at the first import.
- **Timing:** if the limbs are read a frame late, the thigh shows for a moment in fast kicks. Step 5 measures it.
- **Animation of far characters is throttled by the engine:** legs may step there; the cloth follows the drawn legs.
- **Garments that run round the side** stretch there: the widest 1% of the edges is 2.2 to 2.5 times as wide in a sprint, up to 3.8 sitting. May show in the pattern of the cloth.
- Falling after a high kick takes about .3 s and looks light. `Stiff` higher makes it heavier.
- Trousers are thicker than the bare leg (.05 to .14); the cloth keeps .1 to .18 off the leg.
- In the cheap mode the leg is up to one step ahead (.34 stud in a sprint, .47 in a slide), only beyond 60 studs or the tenth character.

## Approved garments that would gain
| Garment | Work |
|---|---|
| Leaf 43 skirt, 44 dress and apron | panels are modelled, entries are in; only Studio |
| Leaf 6 long coat (LongTailR/L), Desert, Medic, Dune, Fog, Ridge coats | tails now hang on the legs: model front and back panels on the torso as Sand 12, one line each |
| Split Wrap, Waist Cloth, Layered Vest tails | same, smaller |
| Road Cloak | long back panel from the shoulder. A made-up cape of 5 rows ran cleanly except .30 into the back in a high kick; needs a look |
| Leaf 42 half cape | most work: it lies over the arm, and the script pushes only to front and back. Needs a panel that is pushed sideways by an arm, plus a new model |
| Side Sash, long scarves | narrow ends like Sand 8 |

## Sources
- [Bone](https://create.roblox.com/docs/reference/engine/classes/Bone): `Transform` is not replicated.
- [Skinned MeshParts](https://devforum.roblox.com/t/skinned-meshparts-are-live/831011): scripts may set `Bone.Transform` without an Animator; 1 to 4 bones per point; parts joined by welds; earlier trouble with scaling.
- [Task scheduler](https://create.roblox.com/docs/en-us/performance-optimization/microprofiler/task-scheduler.md) and [modelling rules](https://create.roblox.com/docs/en-us/art/modeling/specifications.md).
- [Animator throttling](https://devforum.roblox.com/t/live-clientanimatorthrottling-phase-3-rollout/4568218): always on since April 2026.
- [Bones cost time even at rest](https://devforum.roblox.com/t/add-boneshouldupdatelet-us-stop-bones-not-doing-anything-from-hurting-performance/954296): a player's report, old.
- Local library: Ropes Chains and Soft Bodies, Bones and Skinned Meshes, Procedural Animation, Luau Performance (native code is documented for the server only, so not counted on).
