# Kurai clothing system (R6)

## Slots and thickness layers (studs out from the body)
| Slot | Welds to | Layer | Slot | Welds to | Layer |
|---|---|---|---|---|---|
| head | Head | .02-.09 | arms (guard) | Left/Right Arm | .09-.18 |
| face | Head | .02-.06 | hands | Left/Right Arm | .05-.10 |
| neck | Torso | ring outside head radius .66 | waist | Torso | .17-.24 |
| torso inner | Torso | .02-.05 | legs | Left/Right Leg | .05-.17 |
| arms (sleeve) | Left/Right Arm | .04-.09 | legs (skirt, greave) | Left/Right Leg | .20-.30 |
| torso outer | Torso | .10-.20 | feet | Left/Right Leg | .05-.15 |
| shoulders | Left/Right Arm | .12-.30 | back | Torso | starts at .20 |

A piece never leaves its layer, so any mix works. Waist sits over torso outer; skirts and coat tails sit over legs.

## Attachment
- One rigid MeshPart per piece, one `Weld` to its body part. `CanCollide`, `CanQuery`, `CanTouch` off, `Massless` on.
- `.glb` geometry is stored relative to the centre of the body part. Studio recentres meshes on import, so use `C0 = CFrame.new(offset_from_part_centre)` from `models/manifest.json`.
- Shoulder and hip pieces belong to the limb, not the torso: they swing with it, so nothing opens up.
- Coat tails are 4 pieces on `Motor6D`s at waist height. The client turns each front tail to about .9 x its leg's forward swing and each back tail to .9 x the backward swing. No physics.

## Naming
`<piece>[_L|_R]`, village art `badge_<village>`, `patch_<village>`. Textures `<atlas>_color_tint / _normal / _roughness / _metalness`.

## Recolouring
- Colour map alpha = tint mask (white = dyeable cloth, black = leather, metal, wraps). Dyeable cloth is stored grey.
- `SurfaceAppearance.AlphaMode = TintMask`, then set `SurfaceAppearance.Color`. Scripts may set `Color` at runtime; texture maps can only be set in Studio, so each piece ships with its SurfaceAppearance in place. Check TintMask in Studio on one piece first: the docs list it but don't describe it.
- Each piece uses one of three village colours: primary, secondary, accent (`tint` in the manifest). One palette row per village.

## Data
- Catalogue module, one row per item: `{id, slot, meshes = {name = bodyPart}, tint, covers = {slots}, stage, village?, class?, earn}`.
- Saved per player: `owned = {[itemId]=true}`, `worn = {[slot]=itemId}`, `dye = {[slot]=colourIndex}`, `set = "auto"|"custom"`. About 300 bytes. Save ids only, never colours or mesh ids.
- `covers` hides pieces that can't be seen (a vest hides the undershirt), so they cost nothing.

## Swapping
1. Client asks to wear an item. 2. Server checks owned, stage, village, slot. 3. Server clones the piece from `ServerStorage`, sets the colour, welds it, removes the old one, saves `worn`.
- On rank-up, `set = "auto"` players get the new stage set at once; old pieces stay owned.
- Dress on `CharacterAdded` before the character is parented, so there's no pop-in.

## Performance rules
- Budget: 12,000 triangles per outfit, 4,000 per hero piece, one 1024 texture set per family (`shinobi`, `villages`, shared `emblems`). All pieces of a family share the same four textures.
- No per-frame server code. Coat tails move on the client, only for characters within 60 studs.
- Welded parts per character: 25 or fewer. Merge finished sets into 6 meshes (one per body part) if crowds get heavy.
- Low-detail crowd meshes aren't made yet; until then set `RenderFidelity = Automatic`.

## Studio build, once the look is approved
1. Import `models/*.glb` with the 3D importer; add one SurfaceAppearance per atlas. 2. Store them in `ServerStorage.KuraiWardrobe.<family>`.
3. Catalogue module + `WardrobeService` (server) + `CoatSway` (client). 4. Test on an R6 dummy: run, block, dash, sit. 5. Hook into rank-up and the shop. 6. Owner publishes.

## Source
`src/wardrobe.py` and `src/pieces.py` write the Sculta scripts in `src/sculta/`; Sculta builds every mesh. `src/bake.py` only does UVs, baking and export; `src/render.py` only does pictures.
