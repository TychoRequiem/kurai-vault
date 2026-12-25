# Clothing standard (fixed)

**Owner, 25 December 2026, on set 3 (Leaf 42, 43, 45): "yes i like it, make everything with this as the standard. dont deviate from the general style so it all fits in one system".** Earlier: "leaf 2 one is the perfect style". This file beats the drawings: where a drawing differs, change the drawing's detail, not the style. A change to this file needs the owner's yes.

**Look at these before you start and next to every result:** `progress/clothing/leaf-43.jpg` (Leaf 2 and 43), `leaf-42.jpg`, `leaf-45.jpg`, `leaf-43-45-accessories-worn.jpg`.

## Shape
- Close to the R6 body, simple shells with clean edges; cloth stands off a little at hem, collar and cuff. No bulky padding, no thin plates that float.
- Three to five large, calm areas of colour per outfit. **One** eye-catcher (a cape, a vest, a sash, a hood), the rest quiet.
- Folds: a few soft, broad ones where the body bends. No busy wrinkles, no noise.
- Open-toed sandals or low boots, bandage or wraps at the shin, as in sets 1 to 3.

## Colour (dyes of the approved outfits; pick from these first)
| Role | Values |
|---|---|
| Navy, the base of Leaf | #363e55, #3c4766, #414c6a, #434b64 |
| Night | #303136, #2f2e31, #45474e |
| Leaf green (vest, cape) | #617066, #586762, #56654f, #4b5a49 |
| Bark, leather | #64503e, #574b46, #86705a, #463c38 (dark belt, set 4, approved) |
| Linen, bandage | #dedcd8, #b5ad98, #a39a80, #bfbdb7 (greyer, set 4, approved) |
| Sand, work trousers | #8a8272 (set 4, approved) |
| Accent, one per outfit, small | wine #4a2338, red brown #74393f, #6d3638, rust #a05c3e |
- Muted, a little grey, never bright or pure. A new village keeps the same greyness and brightness and only changes the hue of its base and accent (write its row here with the first outfit).
- Every piece also comes in the shared dyes night, pine, bark, linen, navy, so pieces of different outfits mix.

**Sand (approved with set 5, owner, 25 December: "yes approve"):**
| Role | Values |
|---|---|
| Sand base | #989286, #8a8272, #aaa598 |
| Dark | #303136, #3f3a39, #4d4442 (warm top) |
| Leather | #463c38 (#574b46 turns orange in game light) |
| Linen | #d0cfcb, #bfbdb7 |
| Accent | wine #5f3944 |
| Headband | black |

**Long clothing is moving cloth** (owner: "it needs to be animated cloth then so it can move"): whole panels with bones hanging from the hip, never stiff halves on the legs. How: `OUTFIT-BRIEF.md` and note `helper-moving-cloth`.

## Material and detail
- Same painted cloth everywhere: fine twill, soft shading, a visible seam line with small stitches along edges. Same brightness and stitch size as sheet v43 and l43 (`src/leaf_43hd.py`); reuse those paint functions, do not invent new ones.
- Metal small and dull (#8c8f8a to #8d9298): snaps, simple buckles, a guard plate. No gold, except a small button.
- Leather dark and plain, with one line of stitching.
- **Not allowed:** zips, trouser flies and jeans pockets, rubber lug soles, plastic clips, shiny fabric, prints, logos, readable signs, glowing parts, piles of straps and pouches.

## Build
- Shells per R6 limb, covering the whole limb including its top, overlap at hip and shoulder, the same colours in the layer underneath.
- At most about 11,200 triangles for a whole look with sandals and headband; at most 2 new sheets of 1024 per outfit; vest about 2,000, accessory 350 to 700.
- New ids, nothing a player owns disappears. Everything for everyone (no age or gender lock); rank only where the drawing shows a rank vest.
- Accessories are separate items, each in its own slot, with hide rules so nothing goes through anything else.

## Done means
**Owner, 25 December: "we dont need to do this many checks on clothes, specific bugs will be found by testers." Keep it to this, on one figure; no long pose lists, no extra fixing rounds for small faults.**
1. One picture next to Leaf 2 and Leaf 43 (front, side, back, same light): same maker, same world.
2. One look at sprint, slide and a kick, and one run of `src/studio/motion_check.luau` (skin 0).
3. Fix only what everyone sees (standing, walking, running). Small faults in single poses go in the note, for the testers.
4. The main chat looks once, then the owner sees the set of three.

## Corrections to the drawings of set 4
- **46:** no button and fly on the shorts, no lug soles (use the soles of the present sandals); vest wine red like the sash of 43, not brighter; belt plate = the present Leaf plate.
- **44 (townsperson):** the red much greyer (#74393f to #a05c3e range), apron in linen #b5ad98; tie band plain.
- **47 (townsperson):** plain work trousers without jeans pockets, rivets or fly; jacket in the navy row; leather belt with two plain pouches as an accessory.
