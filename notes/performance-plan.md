---
tags: [performance, streaming, loading]
date: 2026-12-26
status: budget for the new map on top; the rest is about the old map, measuring run cancelled
---
# Performance plan (map reloads, frame drops)

## Budget for the new map
Owner, 26 December: "i dont want to use this map anymore. we've decided to clear up the map and do a complete creative restart." PC only. **R** = Roblox's advice, **K** = my proposal for Kurai, not tested.

| What | Limit from the first day | |
|---|---|---|
| Triangles, heaviest view | 800,000 (old main street: 2.24M) | R |
| Draw calls, heaviest view | 600 (old main street: 1,014) | R |
| Graphics card time, heaviest view | 7 ms on the owner's PC in the real game (old: 11 to 14 ms in Studio) | K |
| Player process in the village | 2.2 GB, no growth over 10 respawns (old: 2.7 GB) | K |
| Textures | 512 or smaller for most, 1024 only for large surfaces; one tileable set per material, colour through `SurfaceAppearance.Color` | R |
| Different meshes per village | 300 (old: 1,108, of which 543 used once) | K |

**Building rules**
- **Instancing:** upload a mesh once and copy it in Studio. Same mesh + same SurfaceAppearance = one draw call (R).
- **Structure:** one Model per house or prop group, under about 64 studs, neighbours together, static things apart from things that move. No giant Models, no Folders where SLIM must work (R).
- **Far versions:** SLIM on houses, cliffs and tree groups, not on small props (R; beta, so try it on the first house). RenderFidelity Automatic.
- **Lights and shadows:** lamps without shadows; CastShadow off on small parts; measure the first street with GlobalShadows on and off (K).
- **Collision:** Box or Hull; Precise only where you walk or climb on the shape. Decoration without collision, touch and query.
- **Streaming:** min 64, target 1024, StreamOutBehavior Opportunistic, ModelStreamingBehavior Improved, PauseOutsideLoadedArea (R). Set them before building, so scripts are tested with them.
- **Place:** build near (0, 0, 0), with the SpawnLocations inside the village. Nothing left over far away.
- **Check:** first house, first street, then every district: Shift+F2 in the heaviest view, F9 for memory. Over the limit = fix before building on.

**Faults in the scripts: fix them whatever the map is**
1. `StarterCharacterScripts.Jin` copies `JinBeastCage` (2,874 objects) into the world at every spawn; I found nothing that removes it. Take both out, with the two `JinMeditate`.
2. Spawning: `LoadCharacter` uses the far SpawnBox. Put the spawn in the village; before `LoadCharacter`, load that area (`ChooseName` 96, `QoL_Server` 70, `Misc.Respawn` 80). Details: section 5, step 1.
3. `tilting test`` changes `RootJoint.C0` every frame, and `Tilt` runs next to it: make it one script, through `Motor6D.Transform`.
4. `EconomyManager` reads shop prices one by one (320 to 856 throttled reads per test start): one record for all prices.
5. Dead ids asked for at every start: 6670282148, 147722165, 147722098, 6002235044, 614009996 (in the owner's log), 12124872034.
6. The loading screen preloads the whole Workspace: use `tools/patch_loading.luau` (written, not tested).

**Everything below is about the old map.** Its measuring run was cancelled. Still useful: the causes in section 1 and the two-minute check in section 6.

Owner: "the game sometimes fully reloads the map, im also getting framedrops that i wasnt in the base game".
Leaf only, read only, nothing changed. **P** = proven (code, count or log), **L** = likely, **G** = guess. Clean-up rounds stay in [[cleanup-old-systems]].

## 1. Why the map reloads
1. **P (code):** all 9 SpawnLocations stand in `Workspace.SpawnBox` at (-60, 40, -73). The village is at (7, 303, 24151): 24,000 studs away. `LoadCharacter` puts you in SpawnBox; only then `StarterCharacterScripts.MiscHandler` lines 1244/1250 move you to `ClanSpawn`.
2. **P (code):** Play in the menu streams the village first (`LoadMenu.Load.Script` 29) and moves you at once (49). Death (`PlayerInteraction.ChooseName` 96, `MiscHandler` 2065) and reset (`QoL_Server` 70, `Misc.Respawn` 80) do not.
3. **P (Roblox docs):** parts stream in around your character. With StreamOutBehavior Default the client drops parts when memory is low, farthest first, never inside the min radius (64 here).
4. **L (1 + 2 + 3):** after a death or reset with little free memory the village is the farthest thing for a moment, gets dropped, and comes in again. Not seen happening yet.
5. **P (log of the owner's own player):** Windows gave low memory warnings (18:51); 380 MB was free at 18:51:09. Those lines are from the menu place. In Leaf (from 18:57:38) I saw no such line. "Streaming Distance budget -0" is no proof: it is also there with 2,579 MB free.
6. **P:** `StarterCharacterScripts.Jin` copies `JinBeastCage` (2,874 objects) into the world on the client at every spawn. I found nothing that removes it, and client copies never stream out (docs).
7. **G:** the drop also happens without dying, when other programs take the memory. Then only less memory use helps.
Ruled out for Leaf by reading the scripts: ReplicationFocus is not set anywhere. The loading screen comes back only on Play or travel, not after a death.

## 2. Our own programs or the game?
| On this PC, 26 December about 19:05 | Memory (private) |
|---|---|
| Studio | 9.8 GB |
| 3 python + 3 ffmpeg (renders) | 12.3 GB |
| 16 claude processes | 2.7 GB |
| Roblox player in Leaf | 2.7 GB (1.2 GB of it in RAM) |

- The PC has 15.8 GB. Our tools took about nine times what the game takes. **L:** part of the reloads and drops this evening came from that. Studio also uses the same graphics card (13% against 45% for the game, one sample).
- **Compare fairly:** play once with Studio and all renders closed.
- **Memory budget (proposal):** player process at most 2.2 GB in the village, and no growth over 10 respawns. A PC with 8 GB keeps roughly 3 to 4 GB for games (estimate), so 2.7 GB is tight there.

## 3. Where the frame drops come from
| Suspect | Evidence | |
|---|---|---|
| Too much to draw | Main street 2.24M triangles, 1,014 draw calls, 11 to 14 ms graphics card (Studio, 23 December, before the lighter bamboo). Roblox names about 800k and 600 for most devices | P numbers, L as main cause |
| Whole village always loaded | 19,092 parts within 2,000 studs of the square; 17,334 within 1,024; 7,072 within 350 | P |
| No cheap far version | 0 models on SLIM or StreamingMesh; far houses are drawn from their separate parts | P |
| Shadows | 9,622 parts cast shadows; cost never measured | G |
| Body joint changed every frame | `tilting test`` line 17 sets `RootJoint.C0`, `Tilt` keeps the same C0 values and runs every frame too (its end not read); Roblox advises `Motor6D.Transform`, because C0 changes can rebuild the character, and ours carry many accessories | L |
| Spikes at spawn | Jin cage 2,874 objects, `Main` interface 485 objects rebuilt, clothes put on again | L |
| Old scripts every frame | `Input` 11 RenderStepped lines, `LocalF` goes through all name tags every frame | G, measure |
| Data store flood at server start | `EconomyManager` reads shop values one by one: 320 + 323 + 856 throttled reads in two tests. Costs loading time, not frames | P |

Already fine, leave alone: 380 lights without shadows, 61 half-transparent parts, 47 colour maps for 14,599 meshes, 14,458 meshes on RenderFidelity Automatic, 116 loose parts.

## 4. Measures, best first
Risk = risk for the look.
| # | Measure | Gain | Effort | Risk | Who |
|---|---|---|---|---|---|
| 1 | Spawn in the village (section 5, step 1) | map reload after death: large if 1.4 is right | small | none | clean-up session |
| 2 | Jin + `JinBeastCage` out (already round 2) | 2,874 objects per respawn | small | none | clean-up session |
| 3 | `tilting test`` off, or through `Transform` | character cost per frame, unknown | small | the lean when walking changes | combat/animation |
| 4 | SLIM on houses, cliffs and tree groups | largest for drawing: fewer draw calls far away | middle | middle: compare pictures | map agent |
| 5 | StreamOutBehavior Opportunistic, ModelStreamingBehavior Improved | memory after travelling far; Roblox recommends both | small | parts come in later; test scripts that expect parts | map agent |
| 6 | StreamingTargetRadius 2000 to 1024, only after 4 | little on the square (91% stays), half at the training fields | small | far cliffs disappear without SLIM | map agent |
| 7 | Shadow off for small far parts | unknown, measure first | middle | middle | map agent |
| 8 | PredictiveStreamingMode, only after 1 | spawn area ready before you return | small | none | map agent |
| 9 | Precise collision to Hull/Box on 2,232 meshes | memory; little for frames | middle | none, but jumping on trees can change | map agent |
| 10 | Shop values in one record instead of hundreds | faster, safer server start | middle | none | data work |
| 11 | Dead sound and picture ids out | cleaner log, little speed | small | none | clean-up session |

Not worth it now: Parallel Luau (no heavy calculation found), more shared textures (47 already), SLIM for avatars (Roblox excludes R6 bodies, which ours are).
SLIM rules (docs): static models without Humanoid, group neighbours, under about 64 studs, not thousands of models (Leaf alone has 2,375), place published with Team Create. SLIM is in beta.

## 5. First five steps
Before each: restore version, saving off in tests and read back in the running server. After each: the same measurement as before.
1. **Spawn in the village.** In Leaf: one SpawnLocation at `ClanSpawn.Leaf` (7, 303.4, 24151.7; there are two parts with that name, 5 studs apart), invisible, no collision, Neutral, Duration 0; set `Enabled = false` on the 9 in SpawnBox (undo: turn them on again). `MiscHandler` then only moves you a few studs.
   - Extra safety for deaths: a function in `SpawnResolver` that sets `player.ReplicationFocus` to the ClanSpawn part and calls `RequestStreamAroundAsync(position, 5)` in a pcall; call it before `LoadCharacter` in ChooseName 96, QoL_Server 70 and Misc.Respawn 80; set the focus back to nil once the character stands there.
   - Who uses SpawnBox: I found no script that names it. `MiscHandler` 1158 to 1174 looks for SpawnLocations, but I found no call to that function. Its `Setup` script is empty.
   - Sand, Mist and main: same check in each place (position of SpawnLocations against `ClanSpawn`); not opened by me.
2. **Jin and JinBeastCage out** together; `JinMeditate` (twice in `ServerStorage.Jutsus.Specs`) expects the cage in the world, so take that out with it.
3. **Switch off `tilting test``**, compare walking on video and the frame time; `Tilt` runs next to it.
4. **SLIM trial on one street** (about 10 houses): pictures from 100, 300 and 800 studs before and after, draw calls before and after. Continue only if the owner sees no difference.
5. **Streaming settings** (rows 5, 6, 8) one at a time, after 1 to 4. A script cannot read ModelStreamingBehavior here: look in Properties first.

## 6. Not measured yet
Frame time at the gate, square, main street, forest and training fields; memory by category; a run through the village and back; three respawns. Planned in Leaf after `tiktok`. Studio only gives comparisons, not the real frame rate.

**Owner, two minutes in the real game (Studio and renders closed):**
1. Shift+F2: note draw calls and triangles on the square and in the main street. Ctrl+F6 opens the MicroProfiler: is the graphics card or the processor the longest?
2. F9, Memory: note the total. Then reset your character three times and note it again.
3. Shift+F3, then Shift+1 until the Streaming page: watch it during the reset. If the coloured area jumps away from the village, cause 1.4 is confirmed.
4. When the map reloads: what did you do just before (died, reset, travelled, nothing)?

## 7. To ask the owner
- Does the reload come after dying or resetting, or also while walking?
- May far houses look slightly simpler (SLIM), if you cannot see it in the pictures?

Sources: create.roblox.com/docs: workspace/streaming, streaming/techniques, streaming/slim, performance-optimization/improve and design (updated 18 December 2026); Studio skill rbx-scene-analysis.
