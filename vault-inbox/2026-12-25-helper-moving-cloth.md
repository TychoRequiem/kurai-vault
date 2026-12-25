# Moving cloth: skirts, dresses, coats, 2026-12-25
**Script written and tested outside Studio only. Never run in Roblox: cost, bone import and timing are still unproven.**
Pictures: `progress/clothing/moving-cloth-dry-test.jpg` (Sand 7 from the side, nine movements), `moving-cloth-garments.jpg` (all nine garments with their real meshes).

**Files** (`world-art/clothing/src/studio/cloth-motion/`)
| File | Goes to | What |
|---|---|---|
| `ClothMotion.luau` | `ReplicatedStorage.KuraiWardrobeNet.ClothMotion` (ModuleScript) | everything, with the garment entries |
| `KuraiClothMotion.client.luau` | `StarterPlayerScripts.KuraiClothMotion` (LocalScript) | starts it |
| `ClothMotionEdit.luau` | `KuraiCombatOld.KuraiClothTool_Cloth` (ModuleScript) | poses with moving cloth in the editor |
| `ClothMotionTest.client.luau` | `StarterPlayerScripts`, during the test only | all movements, then the cost with 1, 10, 30 figures |
| `dry-test/run.ps1` | stays here | the test outside Studio; `-Only moves`, `crowd` or `garments` |

## In Studio (progress, helper cloth-test, tag KuraiClothMotion)
- **Import works (FBX, Open Cloud, one file per panel):** 14 bones, unrotated and in place, weights kept, bends in the picture with our SurfaceAppearance. Models: front 131211330344296, back 78260085890723, still parts (glb) 70703076133409. Maps v07: 136397445480106, 79502228570315, 90457836902508, 75226784959002.
- **The engine does not scale bones with the part** (seen at 60%: cloth stays too long). So change 3 was needed, in Wear and in the clothing screen.
- Changed, backups `KuraiCombatOld.<Name>_clothmotion_2026-12-25`: KuraiClothTool_Add, StarterGui.KuraiWardrobe.Dress (backup KuraiWardrobeDress), KuraiClothing.Wear (KuraiClothingWear), Catalog (KuraiClothingCatalog), KuraiClothFar.
- Kit: SandDress, SandHip, LongWrapR/L, DressFront, DressBack added.
- Catalog: outfit 7 in (`draft("Sand", 7`), look `sunshawl` = "Split Dress", hide rules; KuraiClothFar + SandHip, LongWrap. Sandals start in #463c38 (bark #574b46 came out orange, #85593e; it stays as second colour). Dress in game light #b89772, same hue as the drawing (#a38a6d), a little lighter: left as is.
- Scripts in: KuraiWardrobeNet.ClothMotion, KuraiClothMotion (LocalScript), KuraiCombatOld.KuraiClothTool_Cloth. `cloth-motion/pack.ps1` makes one file Studio can read.
- Edit test: all nine moves look like cloth at once. Fixed: thigh through the top edge in walk and sprint (new `Puff` .1: raised leg pushes further out; new `Edge` .14: the held top edge gives way).
- **Test run (two runs, real Animator):** limbs behind the animation .001 stud. A real player character (server-made parts, own Animate) walking: moves right. After respawn nobody left in the list. Panels put back: 0.
- **Cost, script, per frame at 60 frames a second, no limit on:** 1 figure .14 ms, 10 figures 1.01, 30 figures 1.54 (PC busy with Blender, Studio in the background). The limit of 1 ms then spreads the rest. Engine cost of the bones: no difference seen, but the background window makes that number weak.
- Found and fixed there: at 9 frames a second the 1 ms limit starved people and legs came through: limit is now 1 ms or 6% of the frame; fewer, longer steps (Step 1/28, Steps 4); only the nearest 5 every frame (`Every`), the others every second; characters stored outside the world stay without work and join when they come back.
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

## MUST change elsewhere, otherwise there are no bones (not mine, not edited)
1. **`KuraiClothTool_Add`:** `h:ClearAllChildren()` deletes the bones. Instead: `for _, c in h:GetChildren() do if not c:IsA("Bone") then c:Destroy() end end`
2. **`KuraiWardrobeNet.Dress`, `place`:** its clean-up deletes them too, for the clothing screen. Add `or child:IsA("Bone")` to the exceptions.
3. **`Wear.Dress`, small bodies:** it scales `h.Size` and only the attachments directly under the handle. If step 3 below shows that bones do not scale along, add after `h.Size *= scale`: `for _, b in h:GetDescendants() do if b:IsA("Bone") and b.Parent ~= h then b.Position *= scale end end`
4. **Motion check:** it reads panels in their modelled shape, so its numbers for them mean nothing.

## Test in Studio, in this order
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
