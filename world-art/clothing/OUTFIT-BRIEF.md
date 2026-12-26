# CLOUD, from 26 December 2026 (for outfits 25 to 30 and 66 to 71 these lines beat all below)

Overview: `progress/clothing/cloud-drawings.jpg`; per outfit `clothing-drafts/2026-12-24-hd/<nr>-hd.png` and `<nr>-hd-garments.png` (71 has no garment drawing yet), one-line descriptions in `prompts.txt` there. Accessories are a later job.
- **Colours to start from (owner's yes with the first set, measured in the game light later, do not tune them in Blender):** cloud white #d0cfcb, light grey #9a9b9b, ink black #2b2b2e, charcoal #434346, accent crimson #5f3944 (the wine red measured in the game) unless it hardly reads as red next to black, then #7f363d; thin edge ochre #a08a55; only 68 also straw #c4b78f. White must stay clearly lighter than linen #b5ad98, not yellow. One accent per outfit.
- **White turns cream in our painted sheets:** take about 70% of the warm cast out of your sheet with `white()` from `src/cloud_25hd.py` (note of 25).
- **Shared Cloud pieces** come from helper `cloud-shared` (note `2026-12-26-helper-cloud-shared`, its reuse table comes first): sandals, shin wraps and guards, arm sleeves plain and striped, gathered trousers, wound sashes. Do not make these yourself; use Stone, Mist or Sand ones as stand-ins until they exist.
- **Tags:** `v<nr>`, unless `src/slots.json` has it; part names begin with `Cloud`. **Files:** `progress/clothing/cloud-<nr>-wip.jpg`, `vault-inbox/2026-12-26-helper-cloud<nr>.md`. Before you choose a file prefix, check with `git ls-files world-art/clothing/src` that nobody has it.
- **Closest finished examples:** closed jacket and sash Stone 22; long front and back cloth Stone 24 and 64; open long vest with tails Stone 23; robe or coat in panels Stone 21, Mist 18; wide trousers Sand 49; apron over a skirt Stone 62, Leaf 44.
- **Dry test** moving cloth with the present `ClothMotion.luau` on disk (cloth-kick included), your own copy.

---
# STONE, from 26 December 2026 (these lines beat the Mist ones below; everything else below still holds)

Outfits 19 to 24 and 60 to 65. Overview of all twelve: `progress/clothing/stone-drawings.jpg`; per outfit `clothing-drafts/2026-12-24-hd/<nr>-hd.png` and `<nr>-hd-garments.png` (accessories are a later job).
- **Colours to start from (owner's yes comes with the first set; they are measured in the game light later, do not tune them in Blender):** maroon dye #5f3944 (the wine red of Sand, measured in the game), brown #574b46, dark brown trousers #463c38, mustard #9a7a48 (was #8c7c4e: olive green next to the drawing), tan #989286, black-dark #303136, linen #b5ad98, wooden toggles #7d6a55. Maroon is the accent; no teal, no blue.
- **Shared Stone pieces** are made by helper `stone-shared` (note `2026-12-26-helper-stone-shared`, model `hq_stoneshared`). Do not make these yourself: sandals, shin wraps, gathered trousers, long gloves or arm wraps, plain sleeves, plain wound waist sash. Make the garments that belong to your outfit alone. Until the shared model is there, use the Mist and Sand ones as stand-ins.
- **Tags:** sheets and models `v<nr>` with your outfit's number, unless `src/slots.json` already has it; then `v<nr>s`. Part names begin with `Stone` or a new name of your own.
- **Files:** `progress/clothing/stone-<nr>-wip.jpg`, `vault-inbox/2026-12-26-helper-stone<nr>.md`.
- **Example of the newest way of working:** the notes `2026-12-25-helper-mist17.md` (closed jacket) and `2026-12-25-helper-mist18.md` (coat), next to Sand 7 for moving panels.

---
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
- **Mist colours, as used in the game in sets 9 and 10 (these beat every older list; pictures `progress/clothing/set-9.jpg`, `set-10.jpg`).** Our light turns plain greys brown and teal green, so the dyes are bluer than what you see: slate #4b5d76, #4c5b70; teal #2c4a5a, #30505f; charcoal #424b5c; lighter grey vest #586276; skirt grey #5c687c; stripes #636f84; mottled #7b8496 (long), #72839a (short); dark trousers #363f50; black-dark (headband, sandals, gloves, bands) #2b3444; pale blue-grey (new, 55 and 57) #6f8198 as a start; linen #c6c9cf; leather #463c38; wooden toggles #7d6a55. Teal is the accent, no red. **The Blender preview is warmer than the game: do not tune colours there.** Light cloth needs `calm()` against blotches. The Sand and Leaf rows are in CLOTHING-STANDARD.
- **Painted cloth shines unless you say so:** undyed painted parts (`tint=0`) get the roughness of leather. Set `c.Cl = 1` on everything that is cloth (option in `hq.py`/`hd.py`, found with the coat of 18), or it turns brown and glossy in the sun.
- **Tops of sleeves and trouser legs** show in every sprint: give them their own piece of the sheet at normal scale, never a stretched patch. Halves of a back or front overlap a little: a hairline shows from exactly behind.
- Not allowed: zips, trouser flies, jeans pockets, modern buckles, plastic, shiny cloth, prints, stains and splatters, busy noise, piles of straps. Closings are wrapped, hooked, tied or wooden toggles.
- **Accessories are not yours:** headbands, head cloths, belts with gear, pouches, scroll cases, shoulder plates that are strapped on, gloves, necklaces. Leave room for them and list them in your note.
- **Shared Mist pieces are ready** (`models/hq_mistshared.glb`, note `helper-mist-shared`; hide every part you do not use): MistCuffSandal with SandFoot, MistStripeSleeve, MistStripeShin, MistPinArm, MistPinShin, MistPlainShin, MistMottleLeg, MistMottleLegShort, MistMottleHip, MistWaistWrap, MistCordShin. From `sandshared`: SandGatherLeg, SandGatherLegShort, SandGatherHip, SandShinWrap, LongWrap (v07). Also in the game: LongGlove (Leaf 3), Work Gloves (47), straw sandals (44). Do not make these again.
- `sandshared` holds TWO gathered legs since 20:05: `SandGatherLeg` (ends at leg y -.312) and `SandGatherLegShort` (-.162, for 11 and 48). Hide in your look files every shared part you do not use, or both legs show at once.
- Item ids: work out from `REDESIGN-MAP.md` and the catalog copy which old ids get your look and which are new. Nobody loses clothing: old ids and their colour ids stay. Only write the list, change nothing. Numbers from 42 up are all new ids. Part names must be new: check `src/slots.json` and `models/*_parts.json`; the same name would replace an existing part. Sheet and model tags: v55 to v59.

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
