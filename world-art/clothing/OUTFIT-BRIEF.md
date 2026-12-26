# Brief for every outfit helper (Mist, from 25 December 2026; Sand is finished)

One helper makes one outfit, offline in Blender, up to a good picture. Going into Studio is a separate step later, by one helper for several outfits at once. Your own prompt says which outfit and what is special about it.

## Read, nothing broader
1. `AGENTS.md`, and `CLOTHING-STANDARD.md` in full.
2. `vault-inbox/2026-12-25-helper-sand07.md`: construction, colours, "Moving skirt". Sand 7 is the example, picture `progress/clothing/sand-07-wip.jpg`.
3. Source to copy from: `src/sand_07hd.py`, `gen07.py`, `skirt_07.py`, `skirt_fbx.py`, `build_s07.ps1`, `look_sand.py`, `pic_s07.py`. Make your own files with your own number; never edit those of another outfit or shared files.
4. Your drawing: `clothing-drafts/2026-12-24-hd/<nr>-hd.png` and `<nr>-hd-garments.png`. Style bar: `progress/clothing/leaf-43.jpg`, `leaf-44.jpg`, `leaf-47.jpg`.

## Rules
- **Everything long that hangs is moving cloth.** Owner: "this is not it man it needs to be animated cloth then so it can move". Skirts, coat tails, drapes, hanging sash ends, long aprons: whole panels hanging from the torso with bones, as in Sand 7 (still top edge, chains of 4, at most 4 bones per point, moving part from y -.62 down unless the garment needs otherwise). Never halves fixed to the legs. Give each panel its own prefix, and write its bone table in your note. At most 3 panels and 30 bones per outfit.
- Shells per R6 limb cover the whole limb including its top, overlap at hip and shoulder, same colours underneath. Layers at least .03 apart. No edge halfway down a flat area. No flat bright top of the thigh.
- Look at most about 11,200 triangles, aim for 9,000; at most one new 1024 sheet, two only if it cannot be done otherwise.
- **Mist colours, MEASURED in the game light (26 December, 00:15, picture `progress/clothing/mist-dyes-game-light.jpg`; these replace the first proposal).** Our light turns plain greys brown and teal green, so the dyes are bluer than what you see: slate #4b5d76, #4c5b70; teal #2c4a5a, #30505f (NOT #35484d: comes out dark green); charcoal tunic of 15 #44485a, long vest of 16 #565b6e; light grey #666a7c, #6c7084; dark trousers #2f3340, #343a4a; black-dark (headband, sandals, gloves, bands) #2d313c (NOT #303136: brownish); linen #c6c9cf; leather #463c38; wooden toggles #7d6a55. Teal is the accent, no red. Painted stripes: light #6a6e82, dark #414558. **The preview in Blender is warmer than the game: do not tune colours there any more.** Light cloth needs `calm()` against blotches. The Sand and Leaf rows are in CLOTHING-STANDARD.
- Not allowed: zips, trouser flies, jeans pockets, modern buckles, plastic, shiny cloth, prints, stains and splatters, busy noise, piles of straps. Closings are wrapped, hooked, tied or wooden toggles.
- **Accessories are not yours:** headbands, head cloths, belts with gear, pouches, scroll cases, shoulder plates that are strapped on, gloves, necklaces. Leave room for them and list them in your note.
- **Shared Mist pieces** come from the helper "mist-shared" (`models/hq_mistshared.glb`, note `helper-mist-shared`): sandal with ankle cuff, striped sleeve and striped shin, pinstriped arm and shin piece, mottled gathered trousers, linen waist wrap, shin wrap with crossed cords. Do not make your own; use the nearest present piece in your pictures until they are ready. Plain gathered trousers and plain shin bandages: reuse `sandshared` (SandGatherLeg, SandGatherLegShort, SandGatherHip, SandShinWrap) in a Mist dye.
- `sandshared` holds TWO gathered legs since 20:05: `SandGatherLeg` (ends at leg y -.312) and `SandGatherLegShort` (-.162, for 11 and 48). Hide in your look files every shared part you do not use, or both legs show at once.
- Item ids: work out from `REDESIGN-MAP.md` and the catalog copy which old ids get your look and which are new. Nobody loses clothing: old ids and their colour ids stay. Only write the list, change nothing. Numbers from 42 up are all new ids. Part names must be new: check `src/slots.json` and `models/*_parts.json`; the same name would replace an existing part. Sheet and model tags: v13 to v18, v54.

## How to work
- **Blender only through `tools/blender-slot.ps1`** (same arguments as blender.exe, but write `'::'` instead of `--`). Several helpers model at the same time and memory is short; it waits its turn. Small renders, no Blender left open. Change copied build scripts so they use it.
- **No Roblox Studio.** Another helper works in it.
- Sign up before you change files: `tools/working.ps1 take <your name> -Person Tycho -Where "<your files>" -Doing "<outfit>"`, `touch` every hour, `free` when done.
- Few checks (owner: "we dont need to do this many checks on clothes, specific bugs will be found by testers"): standing front, side, back, walk, sprint from the side and behind, slide. At most three rounds. Fix what everyone sees; the rest goes in the note.
- Do not edit HANDOFF, TASK-QUEUE, WORKBOARD, CLOTHING-STANDARD or REDESIGN-MAP.

## Deliver
- `progress/clothing/<village>-<nr>-wip.jpg`: drawing next to the render, standing front, side, back, and the poses. Open it and check it.
- `vault-inbox/2026-12-25-helper-<village><nr>.md`: files, triangles per piece, colours, bone tables, id list, accessories to make, small faults, exactly what is left for Studio. One link line in `vault-inbox/_inbox-index.md`. Write progress into it after each step.
- Final message to the coordinator, short: ready or not, triangles, sheets, panels and bones, departures from the drawing, visible faults, not checked.
