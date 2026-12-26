# Block at the top of HANDOFF until 26 December, 01:45

**START HERE, 25 December, 22:32 (newest; beats every block below).** Earlier version of this block: `archive/handoff-block-2026-12-25-evening.md`.

**State**
- **Clothing: 24 of 60 approved.** Leaf (12) and Sand (12) are complete, in main with accessories (sets 5 to 8, owner: "yes approve", "yes", "yes"). Picture `progress/clothing/sand-village.jpg`. Leaf 1 to 3 stay as they are.
- **Moving cloth works** and is the standard for all long clothing: note `helper-moving-cloth`, script `KuraiWardrobeNet.ClothMotion`. Owner: "it needs to be animated cloth then so it can move", "the other ones get it as well".
- **Main** is open in the only Studio on this PC, saved v1366, and again after Leaf 43 and 44.
- **Mist outfits started 23:55: eight helpers in Blender** (mist-shared, mist-13 to mist-18, mist-54; notes `vault-inbox/2026-12-25-helper-mist-*.md`, brief `OUTFIT-BRIEF.md` is now for Mist). Then: two accessory helpers (upper body; waist and back), one helper per set into main (set 9 = 13, 14, 15; set 10 = 16, 17, 18), owner approves per set. If this chat is gone, those helpers have stopped: start fresh ones from their notes.
- **26 December, 00:58: Mist set 9 (13, 14, 15) is in main, saved v1388; set 10 (16, 17, 18) is in main's Edit, NOT SAVED YET** (SmexyWaffles is testing: save once SaveInStudio is true and TravelServer on). Both shown (`progress/clothing/set-9.jpg`, `set-10.jpg`), both wait for the owner's yes; notes `2026-12-26-helper-mist-set9`, `-mist-set10`. Coat edge of 18 repaired. Mist 54 to 59 are drawn (`progress/clothing/mist-54-59-drawings.jpg`; all 12 of Stone are drawn too, `progress/clothing/stone-drawings.jpg`, and Cloud, `cloud-drawings.jpg`, except garments of 71 and accessories 70+71: credits back 27 December, prompts at the end of `prompts.txt`). Set 11 = 54, 55, 56: modelled; mist-acc11 finishes the accessories, mist-set11 puts them into main. Set 12 = 57, 58, 59: modelled (58 finishing); mist-acc12 makes the accessories; then one helper puts it into main like set 11 (top of 57 needs a bluer dye in the game). Discord branding ready, waits for the yes (`progress/discord-branding/`).
- **State at 22:43, no helper running then.** Moving skirts of Leaf 43 and 44 are in main, saved and shown (`progress/clothing/leaf-43-44-moving.mp4`); standing they look as approved. The old chat may be closed.

**Next, in this order**
1. **Mist outfits**, as fast as possible (owner: "start making as many models at the same time as you can and finish the new clothing"). Drawn in HD: 13 to 18 and 54 (54 without accessories). Way of working that went well for Sand: one helper per outfit, offline in Blender, brief `world-art/clothing/OUTFIT-BRIEF.md` (change its Sand lines to Mist first, propose a Mist colour row from drawings 13 to 18); one helper for shared pieces; two for accessories; then one helper per set of three into main (copy the brief of `helper-sand-set8`), picture like `set-8.jpg`, save, owner approves per set.
2. **HD drawings** of Mist 55 to 59 and accessories of 54, then Stone and Cloud: image credits are back 26 December 01:00 (note `hd-drawings`, texts in `prompts.txt`).
3. **Mist village check**, round 1 half done: note `helper-mist-check` (first the three checks at its top), then lighter models (3.19M triangles, limit 1.9M), quay gaps, three looking rounds. Needs the Studio: close main first.
4. **Cloth in a sweep kick:** since the better script the cloth flies up over the chest for a moment, on Leaf 44 as far as the face; Sand 7 too. Limit how high a panel can go in `ClothMotion` (dry test first, then look in Studio). Slide and high kick are weaker points of the same kind.
   Long clothes that are still stiff: Leaf 6 long coat, Desert, Medic, Dune, Fog and Ridge coats, Road Cloak (table in `helper-moving-cloth`).
5. `Citizens` must learn to use the townsperson looks (Leaf 44, 47, Sand 50, 53).
6. One play test in main: many NPCs, clothing screen, cost of the cloth. 7. The 90 s loading screen in Leaf. 8. Villages updated by package.

**Rules from today**
- Few checks on clothes; testers find the small bugs. Show pictures, approve per set of three.
- **VFX belongs to SmexyWaffles** (`VFX.md`); he works in main from his own PC and needs no permission from the owner. While he tests, SaveInStudio, PlaceRole and TravelServer change for a moment: check them (true, Menu, on) before saving main.
- Every agent puts up a sign (`tools/working.ps1`, AGENTS.md); the vault is on GitHub, private: commit, merge and push after every finished step.
- Old plans are in `archive/backlog-removed-2026-12-25.md`. Clearing old systems out of the game is the final step of development, not before.
- Agents of the owner never publish.
