# Clothing drafts, drawn (agent, 2026-12-24)
Folder: `clothing-drafts/2026-12-24/`. Drawings only, no 3D, nothing changed in Studio. The owner picks by number, then 3D.

**State: STOPPED at the chat-memory lock (243k warning), PARTLY DONE.** New styles for all five villages are finished; the existing pieces are only started. Figma never refused; credits left are unknown.

## Finished sheets (all looked at)
Everything in one picture: `overview.png`.
- `sheet-leaf.png` 1-6: zip jacket, open vest, wrap top, hooded jacket, strapped vest, long coat
- `sheet-sand.png` 7-12: long split dress, cowl and drape, vest and long skirt, vest and head cloth, drape and scrolls, open robe
- `sheet-mist.png` 13-18: high neck, short kimono jacket, vest and camouflage, vest and face mask, crossed straps, wrap coat
- `sheet-stone.png` 19-24: one sleeve and vest (woman), tunic and hooded cape, half kimono, one sleeve and vest (man), open jacket, half robe and apron
- `sheet-cloud.png` 25-30: one-strap vest (woman), wrap top and wide trousers, short jacket, one-strap vest (man), open white jacket, long black coat
- `sheet-existing-uniforms-1.png` 31-33: the existing fighter uniform for Leaf, Sand, Mist
- `sheet-existing-tops.png` 34-41: Field, School, Training, Loose, One Sleeve, Desert, Medic and Road Shirt

## Still to draw (set B), one picture per line
1. Fighter uniform Cloud, Stone, Whirlpool. 2. Snow, Waterfall, student.
3. Elite guard, desert, wanderer. 4. Medic, training, hooded vest.
5. Village cuts (`progress/clothing/villages-1024.jpg`): Leaf woman, Leaf man, Sand woman. 6. Sand man, Mist woman, Mist man. 7. Stone woman, Stone man, Cloud woman. 8. Cloud man, rogue open coat, rogue light road.
9. Townspeople (`world-art/clothing/villagers-2026-12-23.jpg`): provisions, smith, cloth. 10. Seals, herbs, sweeper. 11. Shrine, rogue shoulder pad (child's clothes: as loose pieces, no figure).
12. Loose pieces 4 x 2, worn over: Short Jacket, Flak Vest, High Collar, Desert Coat, Medic Coat, Chest Armour, Road Cloak, Open Coat. 13. Legs and feet: Field, Loose and Long Trousers, Training Legs, Waist Cloth, Sash & Panels, Shin Wraps, Sandals. 14. Belts and arms: Belt & Pouch, Cloth Sash, Wide Sash, Arm Guards, Steel Guards, Arm Wraps, Torn Wrap, Shoulder Pad.
15. Six masks, front and three-quarter view (`world-art/clothing/masks-anbu-2026-12-22.jpg`).
16. Ten village accessories (`progress/clothing/village-gear.jpg`). 17-19. First accessory set (`world-art/accessories/checks/overview.jpg`).
Name-themed existing pieces need a plain version under the new direction: Leaf cut's leaf hem, Cloud cut's scalloped sleeve edge, Leaf Mantle, Scale Collar, Slab Guard, Fleece Mantle.

**How to go on:** generate_image, 1536 x 864, one call per picture. Fixed wording that works: "Character clothing model sheet, clean flat anime line art with thin dark outlines and simple two-tone cel shading, plain flat grey-beige background (#d3ccc3). Exactly six full-body figures in one evenly spaced row: three different adults, each shown twice side by side, first FRONT view then BACK view, relaxed A-pose [...] Full body from hair to shoes fully visible with margin, no overlap, nothing cropped. Look of a classic 2000s shinobi action anime, simple solid colours, few details. Every garment is built as separate simple shells per body part", then one short paragraph per person, then "Headbands are plain dark cloth with a completely plain blank metal plate, no engraving. No symbols, emblems, crests, logos, text, letters, numbers, weapons." Loose pieces: "strict grid of 4 columns and 2 rows". The full prompts are not saved; the pictures are in the Figma file. Save as `raw/<name>.png`, add a row to SHEETS in `build_sheets.py`, run it: numbers continue by themselves.
**Watch for:** grey swept-back hair with the green vest, or spiky red hair with a tan drape and jars, came out like named characters from the show; both were redrawn. Sometimes a view is drawn twice (Leaf men; the script cuts it out).

- **Tool:** Figma image generation on the owner's free Starter plan. New draft file made there: "Clothing concept drafts" (key hTZ7muBiW6kDCECv31dOuL). It uses AI credits included in the plan; nothing bought.
- **Order:** 1) Leaf test sheet, 2) new styles per village (set A), 3) existing pieces redrawn (set B), 4) overview.
- **Body shape to fit:** R6 blocks: torso, arm and leg each one piece, no waist or elbow. Clothes are separate shells per limb.

## Existing items (source for set B)
- 14 outfits: fighter Leaf, Sand, Mist, Cloud, Stone, Whirlpool, Snow, Waterfall; student, guard, desert, wanderer, medic, training.
- Village cuts for women and men (2026-12-23): Leaf, Sand, Mist, Stone, Cloud.
- Wardrobe pieces: `world-art/clothing/src/studio/Catalog.luau`. Townspeople: `Citizens.luau`.
- Six masks: fox, cat, hawk, wolf, bear, hare.
- Accessories: ten village ones (`villagegear.py`) and the first set (`world-art/accessories/src/fine.py`).

## New direction (owner, 2026-12-24 evening)
"try not to make the village clothing about the name of their village and more about the references from the show". No leaves, dunes, rocks, clouds or fog as decoration. The village shows in cut, layers and colours. Pictures from before this are in `raw/old-direction/` (kept, not used).

**What makes each village recognisable** (many fan characters and uniform sheets looked at per village; nothing saved, nothing copied)
- **Leaf:** dark navy or black base with a high collar; short-sleeved or cropped jacket on top, olive vest for higher ranks; mesh at neck, arms or thighs; three-quarter trousers with taped shins; right thigh pouch on white wraps, pouch at the back of the belt; navy open-toe sandals; one bold accent colour (red, orange); plate on forehead, neck, waist or arm.
- **Sand:** faded tan, brown, black and burgundy; long narrow sleeveless dresses and robes split at the sides; cowl scarves, head cloths, one-sided drapes and capes; arms bandaged to above the elbow; crossed straps and thick belts carrying jars and scrolls; beige vest with shoulder guards; sandals with a toe strap.
- **Mist:** slate grey, blue-grey, dark teal; tight high necks that can cover the chin or mouth; plain grey vest over narrow-striped sleeves and striped leg warmers; cropped wrap jackets with a wide waist wrap; camouflage trousers; long arm warmers and gloves.
- **Stone:** dull red and maroon with a brown vest; one sleeve only, the other arm bare or in mesh; one long cloth panel hanging from the hip on one side; mustard or tan baggy trousers; head cloths and hoods; dark wraps, black gloves.
- **Cloud:** white or light grey one-strap vest running diagonally over a dark sleeveless top; bare shoulders; long forearm and shin guards, striped wraps; very wide trousers or a split hakama; rope or thick cloth belt; crimson, gold and black accents.

**Looked at:** DuckDuckGo image results for "naruto konoha oc character", "naruto suna oc", and "naruto sunagakure / kirigakure / iwagakure / kumogakure oc character outfit" (mostly DeviantArt and Pinterest); [How to Dress Up Naruto OC](https://www.deviantart.com/nuttynuti/art/How-to-Dress-Up-Naruto-OC-2of2-189133774). Seen only as search excerpts: [Sand uniform](https://boruto.fandom.com/wiki/Sunagakure), [Cloud uniform](https://louser.fandom.com/wiki/Naruto:Kumogakure). The main Naruto wiki refused to load, so Mist and Stone rest on the pictures and the dress-up guide.

## Tools to ask the owner for
None yet.
