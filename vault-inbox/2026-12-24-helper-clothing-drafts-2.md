# Clothing drafts, second round (helper K, 2026-12-24)
Folder: `clothing-drafts/2026-12-24-b/`. Drawings only. **DONE:** drafts 42 to 71, five villages, plus one accessory sheet per village. All looked at. First round: [[2026-12-24-clothing-drafts]].

- Everything in one picture: `overview-2.jpg`. Per village: `sheet-<village>-2.png`, `accessories-<village>.png`. Single drawings: `<number>-<village>-<name>.png`.
- Owner's rule: "keep in mind things considered accessories need to be seperate". So per number: garments | accessories.

## Leaf
- **42 Scout, half cape:** navy high neck, one-shoulder green cape, shorts, leggings, tall sandals | headband, belt pouch
- **43 Senior, vest, long skirt:** closed green vest, navy sleeves, arm guards, sash, split long skirt | neck plate
- **44 Tea house owner:** rust wrap dress, cloth belt, half apron, straw sandals | kerchief
- **45 Night operative, hood:** hooded shoulder cape, plain chest and back plate, long gloves with guards, slim trousers | face mask, thigh pouch
- **46 Beginner, open jacket:** cropped high-collar jacket, long loose shirt, baggy knee shorts | waist plate on sash
- **47 Carpenter:** short indigo work jacket, belly wrap, tan work trousers, split-toe boots | head towel, tool belt
## Sand
- **48 Traveller, hooded cloak:** open knee-length cloak, burgundy tunic, gathered trousers | headband, buckle belt
- **49 Fighter, wide jumpsuit:** black wrap jumpsuit with wide legs, waist wrap, shoulder guards, bandaged arms | neck plate
- **50 Market seller:** long cream dress, long ochre vest, cloth belt | head cloth
- **51 Scout, cropped jacket:** short high-collar jacket, mesh shirt, wide knee shorts with side panel | headband, belt pouches
- **52 Senior, long closed coat:** diagonal long coat split at the sides, shoulder guards, wide cloth belt | neck plate
- **53 Potter:** loose tunic, long leather apron, baggy trousers | cloth cap
## Mist
- **54 Night operative, hood:** short hooded jacket, tight high neck, waist wrap, slim trousers, striped leg warmers | none
- **55 Heavy fighter, half skirt:** high neck, arm warmers, wide waist wrap, half skirt on one side, baggy trousers | headband, shoulder guard on strap
- **56 Fish seller:** short wrap jacket with tied sleeves, long waterproof apron, tall boots | kerchief
- **57 Beginner, funnel neck:** boxy pullover, striped sleeves and leg warmers, knee shorts | headband
- **58 Senior, split coat:** teal split coat under a closed grey vest, cloth belt, gloves | neck plate
- **59 Boatman, straw cape:** straw shoulder cape, indigo wrap jacket, rolled trousers | head towel
## Stone
- **60 Scout, jumpsuit:** maroon one-sleeve jumpsuit, one long glove, dark shin wraps | headband, belt
- **61 Heavy fighter, thigh plates:** one-sleeve shirt, one mesh arm, chest armour, mustard baggy trousers | neck plate, plate belt
- **62 Farmer:** mustard wrap tunic, sleeve covers, maroon apron panels front and back, work trousers | head cloth
- **63 Traveller, side cape:** cape over one side to the knee, mustard tunic, sash, baggy trousers | headband
- **64 Senior, vest, long robe:** long robe with one wide sleeve, one mesh arm, closed brown vest | neck plate
- **65 Stonecutter:** sleeveless shirt, heavy long leather apron, work gloves, boots | head cloth
## Cloud
- **66 Beginner, hooded top:** white sleeveless hooded top with gold edge, striped arm wraps, crimson shorts, shin guards | headband
- **67 Senior, long tabard:** long diagonal grey tabard, black sleeves, arm guards, very wide trousers | neck plate
- **68 Tea house server:** pale yellow wrap blouse, short crimson waistcoat, long pleated skirt | none
- **69 Heavy fighter, big shoulders:** black high neck, crimson belt, very wide white trousers, arm and shin guards | headband, shoulder plates
- **70 Night operative, split skirt:** black high neck, split waist skirt, striped arm and shin wraps | head cloth, face mask
- **71 Noodle cook:** white diagonal jacket with crimson edge, long half apron, wooden sandals | head cloth

Counted as garment, not accessory: arm guards, wraps, gloves, cloth belts and sashes, aprons, capes. The shoulder guards of 49 and 52 also count as garment (not on the accessory sheet), those of 55 and 69 as accessory: decide this once for all before 3D.

## How it was made
- Tool: Figma `generate_image`, default model `gpt-image-2.5-flare`, 1536 x 864, three people per picture, file "Clothing concept drafts" (key hTZ7muBiW6kDCECv31dOuL). 16 pictures: 10 for the outfits, 1 redone, 5 for accessories. Included credits only; it never refused; credits left are not shown. No web searches: used the village findings of the first note.
- **Wording that works:** the fixed text of the first note, plus: "relaxed A-pose with legs apart, arms slightly away from the body, empty open hands with five fingers. All figures the same height and athletic build", "Loose accessories have clear edges and are not merged into the cloth", "Front and back view show exactly the same outfit". Per person: type and age, hair, then clothes from top to bottom with length and colour. Townspeople: "ordinary ..., not a fighter, friendly face, no headband plate".
- **Loose accessories:** "Accessory model sheet of loose costume items, no people, no heads, no mannequins", "Strict grid of 5 columns and 2 rows, exactly ten items", then every item numbered with front or back view.

## Watch for
- Something on **one** shoulder can vanish from one view (49, first try). Ask for it on both sides, or say "clearly visible in the front view and in the back view".
- Single sleeves and side capes stay on the right side with "stays on the same arm of the person".
- Some accessory pictures come out with a transparent background: `build_sheets.py` puts the usual colour behind them.
- Painted fixes in `build_sheets.py` (`raw/` is untouched): 49 undershirt in the neckline, 60 stray black cuff on the back view.
- First try of Sand's women: `raw/rejected/sand-women-1.png`.

## Weakest
54 (leg fit is tight, plain), 62 (apron looks the same front and back), 70 (closest to a standard ninja), 66 (hair hides the headband at the back).

# HD: every outfit worked out for the 3D models (owner on 1: "yes its good, make the accessories seperately")
Folder `clothing-drafts/2026-12-24-hd/`. Per outfit `<nr>-hd.png` (front and back), `<nr>-hd-garments.png`, `<nr>-hd-accessories.png`; per six `sheet-<village>-hd-<n>.jpg` and `accessories-<village>-hd-<n>.jpg`. First tries and originals in `raw/`.

**Order:** Leaf 1-6, 42-47; Sand 7-12, 48-53; Mist 13-18, 54-59; Stone 19-24, 60-65; Cloud 25-30, 66-71.
**State, 2026-12-24 21:10 UTC: STOPPED, Figma's included credits are used up; the tool says they come back at 2026-12-25 00:00 UTC.** Nothing bought.
- **Finished:** all 12 of Leaf (37 pictures, redone ones included), with both sheets and both accessory sheets. Sand: only `7-hd.png`.
- **Still to make:** Sand 8 to 12 worn, 7 to 12 garments and accessories: the 14 prompts are ready in `prompts.txt`, in order. Then Sand 48-53, Mist, Stone, Cloud: prompts still to be written from the first drawings.
- **To redo:** Leaf accessories 42 + 43 and 46 + 47 (too modern), prompts also in `prompts.txt`. To consider: the visor of 45.
- **Estimate for the rest:** about 120 pictures plus roughly 10 redone. Today 54 pictures (16 drafts, 38 HD) came out of the credits, besides those of the first helper.

**Rule from the coordinator, 2026-12-24: nothing modern in the accessories.** Too modern in Leaf: knitted hat and striped sweatbands (46), bag with clear window (42), safety gloves (47), metal glasses frame (43). Use cloth, leather, wood, bamboo, straw, bone, horn, bronze, iron, knots and wooden pegs; no plastic-looking buckles, no clear plastic. The sentence for the prompt is in `prompts.txt`.

**Settings:** Figma `generate_image`, `gpt-image-2.5-flare` (default), no reference picture possible. Worn: ask 1408 x 2048, comes out 1024 x 1536 (the most it gives). Garments and accessories: ask 2048 x 1365, comes out 1536 x 1024. File hTZ7muBiW6kDCECv31dOuL.
**Per two outfits 5 pictures:** 2 worn, 2 garments, 1 accessories (4 x 2: top row for the first outfit, bottom row for the second; `get.py` cuts it).

**Fixed text, worn:** "High-definition costume construction drawing for a 3D modeller: ONE adult woman shown exactly twice side by side, left FRONT view, right BACK view, same size, filling the whole height of the frame with a small margin, full figure from hair to shoes, nothing cropped, no overlap. Clean anime line art, crisp thin dark outlines, three-tone cel shading, classic 2000s shinobi action anime look, muted slightly faded colours, clothing worked out in high detail: visible weave texture per material, double topstitching, seams, hems, closures, linings, a few folds, light wear only at the edges. Plain flat grey-beige background (#cbc1b4). Strictly orthographic, relaxed A-pose, legs apart, arms slightly away from the body, empty open hands with five fingers, serious neutral face, slim athletic build, practical modest straight-cut clothing. Big colour areas stay calm and readable." Then skin and hair, then one line per garment (colour as hex, material, cut, length, closure, back). End: "The back view is exactly the same outfit. No bag, no pouch. Metal is completely plain. No symbols, emblems, logos, text, labels, letters, numbers, weapons."
**Fixed text, garments:** "High-definition costume parts sheet for a 3D modeller: the loose garments of one outfit laid out separately, no people, no body, no mannequin, no skin. [same style] Strict grid of 4 columns and 2 rows, exactly eight items, one centred in each cell, as large as the cell allows, clear empty space between them, no grid lines, no overlap. Garments keep the shape they have when worn, empty, orthographic view, straight cut. Row 1: 1) ..."
**Fixed text, accessories:** the same with "loose shinobi costume accessories", "a clear empty strip between the two rows", "Items keep the shape they have when worn, but are empty. Simple sturdy shapes, no thin dangling details."

**Scripts there:** `get.py <look-over.png> <name>=<asset id> ...` fetches and makes one picture to look over; `fix.py <nr> front|back` mirrors one figure; `sheets.py <village>` builds the sheets; `compare.py <nr>` puts Leaf old and new side by side.
**Watch for:** one-sided things (sleeve, cape, strap, sash) land on the wrong side in the front view more often than not, even when the prompt names the side of the picture: mirror that figure with `fix.py`. Say "closed heel", otherwise the sandals are open at the back. Say "hood lying down" or "hood worn up".

## Running list of accessories (outfit number)
- **Leaf, done:** 1 headband, plated gloves, neck scarf, thigh holster, scroll tube, goggles | 2 neck plate, belt pouch, telescope, hair cuff | 3 headband with long ends, ankle weights, gourd bottle, shoulder bundle | 4 headband, messenger bag, neck gaiter, round flask, plated wristbands, tag necklace | 5 head cloth with plate, chest harness, thigh pouch on wraps, tool roll, leather shoulder guard, rope coil | 6 armband, back scroll carrier, bead necklace, round dark glasses, bamboo hat, ring earrings | 42 map case, knee pads, eye patch, whistle necklace | 43 layered shoulder plates, double scroll holder, reading glasses, shawl with clasp | 44 kerchief, folding fan, coin purse | 45 hard half mask, capsule belt, visor, cable reel bracer | 46 backpack, knit cap, knitted wristbands | 47 towel, tool belt, ink-line reel, work gloves
- **Sand, planned (prompts ready, not drawn):** 7 headband, scroll case, half veil, bangles | 8 neck plate, water bag, slit goggles of bone, disc earrings | 9 headband with neck cloth, puppeteer gloves, bamboo document tube | 10 head cloth with plate, jar belt, drinking horn | 11 back scroll carrier, straw sun hat, blanket roll, bone plate necklace | 12 face wrap, upper-arm bands, medicine box, ear cuffs
- Small differences Leaf: 3 the sash knot is drawn on the other hip than in the first drawing: **the side of the 3D model counts**; 44 the bow at the back is on the brown belt when worn, on the apron in the garment picture. The worn picture counts.