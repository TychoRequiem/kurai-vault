# Task queue: Kurai

**How to steer it:** write behind `You:`, or send it in chat by number ("14 first", "22 no", "31 but darker").
Nothing written = I do it as described, from top to bottom. **(?)** = I need your answer first.

## A. First, from 16:00
1. **DONE (Leaf v233). Loading screens in Leaf.** The screen stays up until everything is loaded. Built in main, only has to go to Leaf.
2. **DONE (main v1177, Leaf v234). Earth Wall.** It also blocks the caster's own jutsu (owner). a) Casts only with ground where the wall comes up, and ground within 5 studs under you or your mouse on ground in range. b) **Bug:** it blocks no jutsu projectiles, Fireball goes right through it. Every projectile jutsu must hit the wall and end there, with its own impact.
3. **LEAF BUILT (v237), look waits for the owner's yes; then the other four.** **New skybox.** Soft painted clouds with depth, no seams. Leaf first, then Sand, Mist, Stone and Cloud, each with its own mood.

You:

## B. Jutsu and combat
**VFX goes to SmexyWaffles (owner, 25 December: "i wont do more vfx, let him do that"): items 4 to 10, 14 and 52, and the effects of 51. Everybody else skips those; state in `VFX.md`. Left for the owner's agents: 12, 13 and 15 (hit sounds).**
52. **BUSY. Fireball approved ("i like it") and in main; the other new jutsu now. Better particles with the ZonitoVisuals plugin** (owner, 25 December). Plan: `vault-inbox/2026-12-25-plan-zonitovisuals.md`. One example first (round Fireball), then all new jutsu, the lightning and the PvP moves.
4. **LOOK APPROVED ("fireball is nice"). Faster and own sounds built (main v1188), sound waits for the owner's yes, then package and Leaf; then items 5 to 9.** Owner: "almost correct, it just goes from red flames to nothingness too quick, about 7 frames of dissipation" -> longer burn-out built and filmed. **New Fireball.** Read `vault-inbox/2026-12-24-vfx-method-research-2.md` and `vault-inbox/2026-12-24-vfx-method-research.md` first (owner asked for that research). Owner: "no its not" the look (v9). Do not polish v9 any further: other method, one new version straight next to the reference (`jutsufx/ink/ref-target-sheet.jpg`), shown before anything else is made. Owner: "go into more detail than 5 frames": study and compare in at least 24 moments. Items 5 to 9 wait for the yes.
5. **Fire:** Tongue of Flame, Scattering Sparks.
6. **LOOK APPROVED ("i like the new lightning"), BUSY: Thunderbolt into main, then sounds and the others: `progress/jutsu/lightning-both.mp4`. Lightning, blue** (owner, 25 Dec: textures and particles 'can look much better and more fitting'): Thunderbolt first as the example, then Storm Pearl, Forked Bolt, Thunder Needle.
7. **Wind:** Coiled Wind, Cutting Gust, Passing Sickle, Long Gale.
8. **Water:** Water Ball, Rising Tide (moving wave), Wellspring, River Jet.
9. **Stone and plants:** Thrown Stone, Stone Spike, Rising Thorns.
51. **BUSY: free PvP move concepts, sixteen, in groups of four (owner: "just create free form concepts of moves that can work against players"), `vfx-models/pvp-moves/MOVES.md`.** Earlier: twelve more concepts (owner: "more concepts."). **Owner: "any jutsu made only uses the mechanics for reference. the jutsu it makes need to look good and fitting to the game"**: look bar = Earth Wall, Fireball v10 and the village; round 1 is only a reference for the mechanics. Round 1 shown. Class skills for every class** (owner, 24 Dec: "lets do the class skills for every class, lets first make concepts for references with the same tools as what you used for the sealing jutsu vfx"). Blender animations in the style of Binding Seal, `vfx-models/class-vfx/`; list in `CLASS-SKILLS.md` there. Owner: "those old concepts arent used btw, and be a little more creative with ideas": Binding Seal, Chakra Pulse and Draw Cut only show the method. Round 1: one NEW skill for each of the six classes, shown; then the rest; then build in Roblox. Owner: "make sure anything made is ready for roblox import": meshes, sheets and a build list per skill in a `roblox/` folder.
10. **41 older jutsu** still have the old effects. Until they're redone, teachers only offer the new ones.
11. ~~M1 up and down with the camera~~ Owner: no.
12. **Air combo for the katana.** Now every hit does the same 6 damage.
13. **Jutsu scrolls** in shops and as mission rewards.
14. **Clan jutsu** redone in the new style.
15. **Sounds for jutsu and hits**, one fitting set.

You:

## C. Villages
50. **LEAF DONE except four models (v252; MODEL-BACKLOG 38 to 41). SAND DONE in the editor (v190; open points in `vault-inbox/2026-12-25-helper-sand-look-rest.md`). Next: Mist.** **Thorough check and refinement of every village** (owner: "like all villages there remain bugs and out of position places and untextured places all over the place so yes i need thorough checks on everything and quality refinement"). Starts right after A, and runs on while Fireball waits for a yes. One village at a time, finished before the next: Leaf, Sand, Mist, Stone, Cloud.
    - **Scan by script** over every part: no texture or plain plastic, floating, sunk into the ground, stuck in another model, doubled surfaces that flicker, missing collision, gaps in ground and paths, holes in walls and roofs.
    - **Look, area by area** in the Studio editor: street level, from above, behind the buildings and inside every room. Camera never inside a part. The simple picture work goes to a cheaper model, judging and fixing does not.
    - **Fix everything on the list**, by cause: a fault in a model is fixed in the model, so every copy is right. No patches from plain blocks.
    - **Refine** what is correct but plain: bare walls, empty corners, hard edges between path and ground, repeated textures.
    - **Done** = second scan finds nothing, every area looked at again, layout and lighting unchanged. The owner gets one page of before/after pictures per village.
16. **Sand and Mist update:** new combat, loading screens, jutsu and clothing.
17. **Mist faster:** it has too much detail for slower PCs. Same look, lighter models.
18. **Mist quay edges:** thin gaps of light where some ledges meet the land.
19. **Lift Stone's quality so it looks good and really fits a stone village, without a full restart** (owner: "well not keep its task elevate the quality to fit stone and look good just dont fully restart"). Done together with Stone's turn in item 50. Layout, streets and interiors stay; the existing buildings are improved. Direction: walls that look carved from the rock in warm earth tones instead of pale castle brick, flatter roofs instead of pointed tower caps, more wood and cloth, richer ground. One house and one street first, shown to the owner, then the rest.
20. **Finish Stone and Cloud**, then connect them so people can travel there.
21. **Big root done (Leaf v254), bark strands too; wooden boards still open.** **Leaf details:** wooden boards, last bark strands on the big tree, anything you point out.
22. **More life in the villages:** more people with daily routines, small events in the street.
23. **Mines in Leaf and Sand too.**
24. **Planting:** seeds in the food shops, players grow food at the farm.

You:

## D. Characters and clothing
25. **SETS 1 TO 3 APPROVED; set 3 is the standard for all clothing (`world-art/clothing/CLOTHING-STANDARD.md`). SET 4 (Leaf 44, 46, 47) finished and shown, waits for the owner's yes. Leaf 1 to 3 stay as they are (owner: "i dont want to restart on leaf 1 to 3 it looks good enough"); next is Sand.** Older: **SET 1 APPROVED (Leaf 1 to 3, "i like the first naruto outfits"). **NEW, owner: "i want to redo all game clothing, get higher definition versions with more details to get more accessories"**: all game clothing, HD drawings first (one outfit per picture, loose garments, 4 to 6 accessories each), then 3D from those in sets of three. Sets 1 and 2 (Leaf 1 to 6, 16 accessories) APPROVED. **Owner, 25 Dec: "i want more variations per village, more like 10 outfits per"**: all 12 drawn outfits per village go into 3D; next Leaf 42, 43, 45; HD drawings of all of Leaf done, the rest after the image credits return (25 December 01:00); 30 more drafts, 42 to 71, are drawn and shown (`clothing-drafts/2026-12-24-b/`). Accessories are always separate items ("it does 3 clothes then waits for approval then boom"). Redesign all village clothing in 3D from the drafts** (owner, 24 Dec: "use the drafts to completely redesign all village clothing in the game.", "do it per outfit for the clothing start to finish", then "you can do it per 3 outfits": sets of three, each outfit modelled, checked, built into main's wardrobe and saved; the set is shown before the next set starts). Drafts 1 to 30, `clothing-drafts/2026-12-24/`; steps in HANDOFF. **Drawn drafts first** (owner, 24 Dec; dress as in the show, not themed on the village's name): new styles per village and everything we have redrawn, in `clothing-drafts/2026-12-24/`; the owner picks, then 3D. **More clothing per village**, also for women.
26. **More accessories** that fit the style, simple-looking ones replaced.
27. **Village crest** by the health bar.
28. **Models still to make properly:** the training rock you drag, the trash bag you carry, the open ones in the model list.

You:

## E. Mistakes to fix, in one round
29. Giving up a mission does nothing.
30. The training rock and the trash mission can give errors.
31. 9 recipes can't be made because the tool is missing.
32. Some missions pay nothing.
33. Rotten plants block the soil. Fishing rods don't follow their limits.
34. The menu's Leave button kicks you out of the game.
35. The game asks Roblox for saved data too often, which can slow down loading.
36. 5 weapons miss part of their code.

You:

## F. Closed testing and selling
37. **Gamepass check in the villages too**, so nobody gets in by joining a friend.
38. **Everyone above Tester in without the pass.** Done in main (v1174): Tester, Staff, Developer, Head Developer, Executive, Founder.
39. **Application form** for wave 0.5.
40. **Testers' post** for Discord: how to report bugs, no leaks.
41. **A lasting extra for paying testers:** a title or an outfit.
42. **Tax system remade** (owner: "that system will be remade"). Leave the current taxes alone. First a short proposal of how it should work, then build.
43. **New wipe purchase, 200 Robux, in the main menu** (owner). New developer product; a clear question first about what is lost; only wipes after a confirmed payment and only once per purchase; then back to character creation (Services.WipeToMenu exists). The old products 1752233704 "Clan Reroll" and 1219431882 "Wipe" go off sale when the new one works.
44. **Before release:** rare test clans and endless health off, leftover anime names out.

You:

## G. Ideas, only if you say yes
45. **Boss fights** in the wild, with rewards.
46. **Chunin exam** as an event with several rounds.
47. **Village wars** over areas on the map.
48. **Tutorial:** the first ten minutes for a new academy student.
49. **New trailer** once the jutsu are done.

You:

## For you to try while playing
I check in the Studio editor and only start a test run for code that could really break something. These are for you:
- The loading screen as a brand-new player, and when entering a village.
- Buying the gamepass, and joining with a Tester account.
- Earth Wall: cast it and throw a jutsu at your own wall; try it in the air and at the edge of a cliff.

- Sand: lanterns that light up at dusk, crafting at the craft table by the gate, and the stair at (2810, 24053) that was moved.
- The new slide (Ctrl while sprinting) and staying on a branch after a tree jump without input (main v1195).

## New ideas or complaints
You:
