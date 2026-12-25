---
tags: [agent, character-creation, ui, saving]
---
# First-join character creation (behind a flag, not play-tested)

Pictures of every step: `branding/creation/character-creation-2026-12-22.jpg`
Flag: `ReplicatedStorage.KuraiFlags.CharacterCreator`, now **false** = the old name picker, unchanged.

## Flow
Body + skin > face (20 per gender) > hair + colour > village (rolled) > clan (rolled) > clan look or family name > clothes > first name > confirm. Back works until confirm; the two story steps are told once and never rerolled. A character that already lived and only misses a name and/or gender gets just those steps, and nothing else is written.

## Where
- `ServerScriptService.PlayerInteraction.KuraiCreator`: `Options` (every list and odd), `Rolls`, `Creator` (server), `Stage`, `Rig`, `Hair`, `NamePicker` (the screen: `Screen`, `Scene`, `Figure`, `Start`).
- `DataStore.Handler.LastNames`: family names. `ServerStorage.Assets.Faces.Families`: the 40 young faces.
- Changed: `ChooseName` (one block; any error falls back to the old picker), `Handler.ClanInfo` (a family name gives empty clan info instead of an error), `Handler` (ClanSpawn wait now 1 s instead of endless).
- Backups: `ServerStorage.KuraiCombatOld.ChooseName_creator_2026-12-22`, `Handler_creator_2026-12-22`, `ClanInfo_creator_2026-12-22`.
- The set is drawn inside the screen (two ViewportFrames), not built at (0,3000,3000): same light on every device, nothing in the world, no Lighting change.

## Saving
No new keys. The roll is worked out from numbers the record already saves (village, ClanType, FamilyID, MadeAt, Height), so leaving and coming back gives the same roll. Nothing is written before confirm; Gender and Name go last. The family name is stored in `Clan`. The face is stored in `FacialMarking` as 1000 + face number.

## Tests (Edit, mock players and records)
Passed: odds per village over 3000 rolls each, same roll after leaving, 15 kinds of invalid choice (nothing written), too fast / other player / second confirm refused, no elements or rarity sent, clan and no-clan records, name-only / gender-only / both, finished characters untouched, flag off = old picker, broken creator = old picker, whole screen flow with animations and black fade.
**Only a real join can prove:** saving through the real Handler, the player's own avatar hair, idle animation, gamepad and touch, the hand-over to the title's Play, the look in the village.

## Before turning the flag on
1. Apply this AppearanceHandler patch, or the chosen face shows as one of the 12 old ones. Directly after the line `local faceVariant = faceSet and faceMark and ...` (about line 1209):
```lua
	-- KuraiCreator 2026-12-22: 1000 + n is face n of the new families, chosen in the character creation
	if faceMark and faceMark.Value > 1000 and faceAssets:FindFirstChild("Families") and faceAssets.Families:FindFirstChild(gender) then
		faceVariant = faceAssets.Families[gender]:FindFirstChild(tostring(math.floor(faceMark.Value) - 1000)) or faceVariant
	end
```
   Checked on a copy: compiles, picks the right face, old numbers keep their face.
2. New package versions: PlayerInteraction, DataStore, Assets (and the AppearanceHandler package after the patch).
3. One real join with a test account.

## Open choices (defaults, not approved; all in `Options`)
1. Odds per clan inside its village: rare 15 %, epic 7 %, legendary 3 % (Uchiha, Senju, Uzumaki); the rest no clan. That makes no clan 97 % in Whirlpool, 72 % in Leaf, 33 % in Mist.
2. The picked skin stays; a clan look changes hair and eyes. Only Hoshigaki bring their own skin.
3. Hair: own avatar hair, 6 free Roblox-made hairs, or none. Two buns look much alike.
4. Nobody starts with a face marking.

## Open issues
- Clothes are the outfits the game hands out now. `KuraiClothing` had only loose 3D parts when this was finished. To switch: add a ModuleScript `ServerStorage.KuraiClothing.StartingClothes` returning `{ Leaf = { { shirtId, pantsId }, ... }, ... }`. 3D pieces are not shown in the creator yet.
- Village marks on the banner exist only for Leaf and Sand; the others show a plain cloth.
- Adult and old faces are not uploaded; faces do not age yet.
- The packed face sheets (UVOffset cells) from the faces note do not work on a character's head; separate images do.
- Name/gender repair shows the character without hair.
- Two players without a clan who pick the same family name and share a FamilyID (1-3) count as family.
- Already there before: the game sends a changed element value to that player's client (`StatChanged`). The screen shows ???, but an exploiter can read it.
- One name in the picture (Maeda) was replaced afterwards: the title font joins "ae".