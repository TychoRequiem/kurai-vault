---
tags: [clothing, agent, kurai]
---
# Clothing: where it stands (23 December, 04:00)
## For the clothing screen (UI agent)
Both fields you asked for are in `Wardrobe.List` now:
- `Hides` (top level): `{ [part name] = { part names it hides } }`, e.g. `CoatTailR` hides `TrouserR`.
- `Pieces[i].Kit`: names of all parts in `KuraiWardrobeNet.Kit`, sleeves and trouser legs included. `Parts` is unchanged (empty for shirts and trousers).
- **Tint of a part:** `piece.Fixed and piece.Fixed[partName] or colour.Over or colour.Tint`. `Colours[i].Tint` colours the drawn shirt or trousers, `Over` the cloth layer on top. `Fixed` is new: a few two-part pieces keep one part in its own colour (the strap on "Coat & Strap").
- The screen still sends only `{ [slot] = { Id, Colour } }` to `Wear` and `SaveOutfit`. Nothing extra for sleeves or trouser legs: the server adds them.
- New headband place: `HeadbandWaist` (attribute `Band` = "Waist"), limb Torso.

## For the villagers (NPC agent)
- Call `require(ServerStorage.KuraiClothing.Wear).Citizen(person)` with `person.Id`, `person.Sex` ("M" or "F") and `person.Age`. It gives an outfit folder like the ones in `Outfits`. **It is shared: clone from it, never destroy it.**
- In `KuraiNPC.Looks`, `Looks.Pick`, before `local made = citizen(from, person)`:
```lua
local wear = from.Clothing:FindFirstChild("Wear")
local ok, clothes = pcall(function() return require(wear).Citizen(person) end)
if ok and clothes then return clothes end
```
- Own outfit for `tokue`, `kanbei`, `orie`, `sadao`, `mitsu`, `tamotsu`, `shizue`, `mame` (table `PEOPLE` in `KuraiClothing.Citizens`). Everybody else is put together by sex and age, always the same for the same Id.
- Leave `look.Plain` (dye, pieces left out) out for these people: the colours are already chosen.
- `KuraiClothing` and `KuraiWardrobeNet` must be copied to the Leaf again before this works there.

## State
- **All 14 outfits are the detailed version now**, in `ServerStorage.KuraiClothing.Outfits` (same names) and in `ReplicatedStorage.KuraiWardrobeNet.Kit` (37 parts). Saved as place version 896, not published. NPCs that use these outfits get the new pieces too.
- **Undo:** version 889 in the version history still has the old pieces.
- New parts: `Sleeve`, `SleeveShort`, `SleeveLong`, `Trouser`, `TrouserShort` (R and L). In `Catalog` they belong to the shirt and trouser pieces; `Over` is their tint. The clothing screen is not sent these parts, so its preview shows the drawn sleeves only.
- **Fixed in `Wear`:** dressing someone without a village (a rogue with no former village) gave an error.
- **Medic** = PlayerData `Class` is "Medical"; Title with "Medic" is the fallback.
- **Saving:** the coordinator put the patch in `DataStore.Handler` (backup `Handler_wardrobe_20261223`).
- **Paused at (place version 922, saved, not published):** wardrobe filled for all villages (159 pieces, 15 looks each, Sand 16, rogue 4), villagers module, soft headband tails, sandal soles. Every look of Leaf, Sand, Mist, Cloud, Stone and rogue seen front and back; Leaf, rogue and the 8 villagers also running. Snow, Whirlpool and Waterfall borrow the Mist, Stone and Cloud choices and were only tested by script, not looked at.
- `test.luau` after the last change: 130,518 checks, 0 wrong. Most parts 13. Test pictures on the symbol spots sit well on the thicker vest, front and back.
- **Shop flak (new):** `ServerStorage.Assets.Flaks.<village>` is now the wardrobe vest in the village colour (Sound: dark grey; Anbu: the chest armour with arm guards). Picture and worn. Tool scripts, prices and ranks unchanged. `Wear`: a worn vest or armour stays and hides the bought one; any other coat, collar or cape is hidden while the bought one is on, so never two. The bought vest does not show village symbols yet (all empty today).
- `KuraiInk`: one line, attribute `IconTurn` on a mesh = picture from the other side. Pouches 1 to 4 were already remade, left alone.
- **Backups** in `ServerStorage.KuraiCombatOld`: `Flaks_old_20261223`, `Wear_flak_20261223`, `KuraiInk_flak_20261223`, `ClothKit_full_20261223` (the kit with full triangles; `Outfits`: place version 922).
- **Triangles:** heaviest look (Mist, Panel Flak) 17,330 with head and hair (was 20,300), clothes 9,456. Body, head and hair take about 7,800. Trimmed: vest, wraps, taped shins, sandals, guards, headband, sleeves, trousers (`src\trim.py`, `models\hq_trim.glb`).
- **Far version:** `StarterPlayerScripts.KuraiClothFar`, one pass a second. From 70 studs small pieces are not drawn, from 200 studs only vests, coats and masks. Works on pieces with the tag `KuraiCloth` (on `Kit` and `Outfits`), so a copy to another place needs this script too.
- Dash (3 directions) and sword cuts (4 ground, 1 air) posed in Edit on vest, waist cloth, coat and cloak: no gaps seen. Snow, Whirlpool, Waterfall looked at: fine.
- `test.luau`: 130,514 checks, 0 wrong. Temporary folders are gone.
- **Not measured: frame time.** Studio in the background is held at 12.5 frames a second.
- Sheets in `world-art/clothing/`: `wardrobe-leaf-`, `villagers-`, `wardrobe-sand-`, `wardrobe-mist-`, `wardrobe-cloud-`, `wardrobe-stone-`, `wardrobe-rogue-` + `2026-12-23.jpg`.
- Uploads: wait until a new map loads before using it. A map set tried too early stays blank in that Studio session, even after the map works.
- `install.luau` and `_install_full.luau` are out of date: do not run them.
- Source: `world-art\clothing\src\hq.py` (shared parts, sets v c g f) and `hq2.py` (coat, cloak, scarf, sash, collar, plates, wraps, sleeves; sets x y), `hq3.py` (short jacket, chest strap, padded sleeve; set z), `hq4.py` (coats, wraps, skirts, long trousers, taped shins; sets w k l), `hq5.py` (villager clothes; set r). Modules: `src\studio\`.

## Check in the playtest
1. Clothing screen as Genin: list opens, no flak can be worn, headband can go to head, neck and arms.
2. Wear a look, die, respawn: clothes come back. In a fight: refused with "Not in a fight".
3. As Chunin: flak vest with run, dash, air dash and sword swings, katana on hip and back. Look for the vest edge through the upper arms, the thigh pouch against the arm, trousers through the wraps.
4. Saving: wear and save an outfit, leave, join again.
5. Buy a Flak as Chunin and put it on: over a jacket, over a coat, and while already wearing a vest: always one vest, health +35 on and off again. Die with it on. Then change clothes on the clothing screen while it is on.
6. Far version: walk away from somebody past 70 and 200 studs and back; nothing stays missing up close.
7. Frame time with many dressed people in view.
8. Afterwards: put rank and class back, and wear the clothes from before.
---
# Older: round 1
![[clothing-set-2026-12-22.jpg]]

14 full outfits (thin shirt + pants + slim 3D pieces), no emblems. **Ready but not live**: players get them only after the two patches below. Saved as place version 845, not published.

## Where
- `ServerStorage.KuraiClothing`: `Outfits` (per outfit Shirt, Pants, Accessories; attributes Title, Village, Slots), `Parts` (16 shared meshes + ArmBand), `Symbols`, `Wear` (dresses a character), `_Build` (rebuild helper, unused by the game).
- Outfits: fighter_leaf, sand, mist, storm (Cloud), stone, whirl, snow, falls; student, guard (mask optional), desert, wanderer, medic, training. 1,366 to 2,678 triangles each.
- Files: `world-art/clothing/` (templates, models, `src`). All asset ids: `src/ids.json`.

## Add a symbol in 3 steps
1. Upload a square PNG with a transparent background.
2. Open `KuraiClothing.Symbols.<village>` (`Any` covers villages that have no folder of their own).
3. Paste `rbxassetid://...` in `Plate`, `Back`, `Chest` or `LeftShoulder`. Empty = stays blank.

| Spot | Size in studs | Pixel box in the 585x559 shirt template (to paint it in yourself) |
|---|---|---|
| Plate (forehead, neck or shoulder band) | 0.34 x 0.17 | none, 3D piece |
| Back | 0.95 x 0.95 (guard 0.80 x 0.44) | x 461-521, y 90-150 |
| Chest (vest pocket, wearer's right) | 0.24 x 0.20 | x 249-277, y 100-128 |
| Left shoulder | 0.55 x 0.55 | x 388-424, y 366-402 |

Painted back and chest boxes only show without a vest or coat (student, training). Those two have no 3D back or chest spot; use the template there.

## Patches to apply (both compile against today's source, not applied)
Back up both scripts first (`KuraiCombatOld`).
1. `StarterCharacterScripts.AppearanceHandler`: insert `src/patch_appearance.luau` just before the only `for i,v in pairs(character:GetDescendants()) do` that is followed by the `CollisionGroup == "Default"` check (about line 1029). Adds the 3D pieces to our shirts; the blank band replaces the old textured one, following the player's headband choice.
2. `StarterCharacterScripts.MiscHandler`: insert `src/patch_pools.luau` just before `local function DecipherClothing(Village)`. New village pools: fighter, student, training (Sand also desert). **This rewrites the saved shirt and pants of existing players once** (45 old shirts retired). For new players only: leave out the `LegacyClothing[...] = retired` line.

Medic, guard and wanderer are in no pool yet; set a player's shirt and pants to those ids to use them.

## Checked
Fit front and back on all 14, four skin tones, a character at 85% and 80% size, run, dash, seated and guard poses set by hand, all pieces attached and following the joints.

## Open
- Not play-tested: no real join, no real animations, no 30-player test, not next to real hair, tools or scabbards. No separate female body was tried; the game uses one body, scaled.
- Heavy Flak vest: ours is meant to hide under it, not tested.
- Weak: scarf looks a bit like wood grain, guard armour reads more as padded cloth than metal, and strong morning sun warms all colours.
- Old headbands for waist and durag keep their old textures.