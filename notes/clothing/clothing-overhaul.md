---
tags: [clothing]
date: 2026-12-20
---
# Clothing overhaul – Kurai: The Return (2026-12-20)

Applied live in Team Create (place 18519811112). Not published. Lighting, Workspace, combat and UI untouched. No TOG/Wagarashi scripts copied: only clothing ids.
Every edit is marked `-- KuraiClothing 2026-12-20`. Both edited scripts compile (loadstring) and the new picker/remap was unit-tested in Studio.

## How it works now
- `StarterPlayer.StarterCharacterScripts.MiscHandler`:
  - The old `Villages` count table, the `ClothingIDs` table and the if/elseif pants chain (old lines 369-591) are replaced by `ClothingPools`: each village is a list of matched `{Shirt, Pants}` pairs. `DecipherClothing` picks one pair at random, so shirt and pants always match.
  - Bugs fixed by the rewrite: Mist pants slot 1 tab character, blank Sand shirt slot 1, duplicate Mist shirt (1 = 3) and Cloud pants (4-6). A village with no pool (e.g. Rogue) now stores "" instead of erroring.
- All ids are **template image ids** (what `ShirtTemplate` needs). Marketplace Shirt/Pants catalog ids were resolved to their templates in Studio (`game:GetObjects`). Both the catalog id and the template were checked: correct type (Shirt vs Pants), not deleted, and the thumbnail state is `Completed` (not moderated), 87/87.
- Nothing was bought or uploaded. Marketplace items are used by template id only.

## Final pools (catalog id → template id; T = top, B = bottom)
Sources: **Tk** = Takamura Shop (group 5225258, full village "Shinobi"/Anbu series), **NC** = Naruto Clothing (group 4332895, "<Village>gakure Flak Jacket" sets), **AT** = Anime Troupe © (group 3044193, village flak series), **hz** = hazy reiden, **SL** = [SL] Hidden Leaf Village, **TOG** = TOG place file, **old** = previous Kurai set (StormVegitto).

| Village | # | Outfit | Shirt cat → tmpl | Pants cat → tmpl | Add-ons |
|---|---|---|---|---|---|
| Leaf | 1 | Tk Shinobi leaf v1 Black (green flak) | 4616123687 → 4616123624 | 4616125109 → 4616125095 | |
| | 2 | Tk Shinobi leaf v2 Blue | 4616313388 → 4616313357 | 4616247812 → 4616247802 | |
| | 3 | NC Konohagakure Flak Jacket | 2219440739 → 2219440726 | 2219439863 → 2219439857 | |
| | 4 | AT Leaf Flak (2) | 1152028063 → 1152028054 | 1152036968 → 1152036961 | |
| | 5 | hz Konoha Shinobi Uniform | 9219121461 → 9219121452 | 9219123320 → 9219123308 | |
| | 6 | SL Hidden Leaf Chunin | 921778196 → 921778193 | 921778365 → 921778363 | |
| Mist | 1 | NC Kirigakure Flak Jacket | 2226926239 → 2226926226 | 2227001352 → 2227001344 | |
| | 2 | NC Kirigakure Anbu | 2276058031 → 2276058017 | 2276058642 → 2276058622 | |
| | 3 | AT Mist Flak (4) | 1152131012 → 1152131008 | 1152130820 → 1152130818 | |
| | 4 | AT Mist Ninja | 4690469693 → 4690469681 | 4690470441 → 4690470427 | |
| | 5 | TOG Mist Village (light blue) | img 8146571961 | img 8146573020 | Stripes (ClanType ≤499) / Hide (≥500), the old v1 role |
| | 6 | old Mist v2 (kept) | img 7627193317 | img 7627196610 | Stripes + Hoodie, MistVariant flak |
| Stone | 1 | NC Iwagakure Flak Jacket (maroon) | 2226926040 → 2226926037 | 2226927162 → 2226927148 | StoneRed flak |
| | 2 | AT Stone Flak 2 | 1152138228 → 1152138227 | 1152138390 → 1152138384 | CollarGrey, StoneBlack flak |
| | 3 | Tk Kazesuna Shinobi (red) | 7081354200 → 7081354195 | 7081373040 → 7081373028 | CollarRed, StoneRed flak |
| | 4 | Tk Kazesuna Shinobi v5 (red) | 7081359103 → 7081359099 | 7077729626 → 7077729620 | CollarRed, StoneRed flak |
| | 5 | Tk Stone Anbu | 7261711680 → 7261711671 | 7261735858 → 7261735851 | CollarBlack, StoneWhite flak |
| | 6 | old Stone Red 1 (kept) | img 7509371808 | img 7509396271 | CollarRed, StoneRed flak |
| Cloud | 1 | Tk Shinobi Cloud Grey (strap flak) | 4618219300 → 4618219293 | 4618221895 → 4618221889 | GreyHoodie |
| | 2 | Tk Shinobi Cloud Black | 4618220115 → 4618220109 | 4618223270 → 4618223264 | BlackHoodie |
| | 3 | Tk Shinobi Cloud v1 Grey | 4620638137 → 4620638126 | 4632200500 → 4632200488 | GreyCollar |
| | 4 | Tk Shinobi Cloud v1 Black | 4620639616 → 4620639603 | 4632204976 → 4632204963 | BlackCollar |
| | 5 | NC Kumogakure Flak Jacket | 2226926463 → 2226926457 | 2227001662 → 2227001653 | |
| | 6 | AT NEW Cloud Flak | 2539017137 → 2539017122 | 2539027900 → 2539027895 | |
| Sand | 1 | NC Sunagakure Flak Jacket | 2226926690 → 2226926682 | 2227001898 → 2227001886 | |
| | 2 | AT Sand Flak | 1152133017 → 1152133011 | 1152133155 → 1152133148 | |
| | 3 | Tk Sand Anbu | 7261709028 → 7261709022 | 7261735077 → 7261735071 | |
| | 4 | Tk Sand Shinobi v2 (tan) | 7081360999 → 7081360994 | 7081374755 → 7081374750 | |
| | 5 | Tk Sand Shinobi v8 (tan) | 7081365148 → 7081365140 | 7081374755 → 7081374750 | |
| | 6 | Tk Sand Shinobi v4 | 7081362507 → 7081362504 | 7081374273 → 7081374268 | |
| Whirlpool | 1-6 | Tk Uzumaki Shinobi v1/v2/v3/v4/v5/base (red-white, Uzumaki crest) | 7077699959→7077699955, 7077700429→7077700426, 7077701110→7077701104, 7077701983→7077701979, 7077702607→7077702604, 7077699133→7077699127 | 7077729626→7077729620 (v1, v2), 7077725786→7077725780, 7081373040→7081373028, 7077728328→7077728324, 7077726341→7077726336 | (shield hook was already commented out, left as is) |
| Snow | 1 | AT Yukigakure Flak | 597342811 → 597342807 | 598370763 → 598370758 | |
| | 2-3 | old Snow 1 / 2 (kept) | img 9666430182, 9666397454 | img 9666435801, 9666402558 | |
| Waterfall | 1 | AT Waterfall Flak | 2005838126 → 2005838113 | 2005839048 → 2005839042 | |
| | 2 | Tk Takigakure variation | 6467479319 → 6467479307 | 6467525616 → 6467525583 | |
| | 3 | Tk Takigakure variation grey | 6467523505 → 6467523480 | 6467527572 → 6467527557 | |
| | 4 | Tk Takigakure variation2 | 6467481346 → 6467481321 | 6467539669 → 6467539643 | |
| | 5 | Tk WaterFall Anbu | 7261760498 → 7261760488 | 7261758039 → 7261758019 | |
| | 6 | old Waterfall 2 (kept) | img 9049630658 | img 9049633132 | |

**Old → new:**
- Leaf: the 6 navy plain tops (earlvr/StormVegitto) → green-flak Konoha sets.
- Mist: grey v1/v1-dup → Kiri flak/Anbu/AT sets + TOG light-blue. v2 kept.
- Stone: 9 plain black/red/grey tops → Iwa flak, Kazesuna red, Anbu, AT. Red 1 kept.
- Cloud: plain hoodie tops → Kumo strap-flak sets.
- Sand: plain brown/black → Suna flak, Anbu, tan shinobi.
- Whirlpool: plain **purple** → **red/white Uzumaki** (canon Uzushio colours). This changes the village's look; revert by restoring the backup if purple must stay.
- Snow: + Yuki flak.
- Waterfall: plain blue → Taki sets + one old kept.

Other outfit groups: no NPC or other group draws from these pools. Rogue, Akatsuki, Kage, Advisor and Jin are still exempt (unchanged). Akatsuki, cloak and morph outfits were not touched.

## Hooks updated
- `MiscHandler` add-ons (now ~568-680):
  - Stone collars: Black → Tk Stone Anbu. Red → old Red 1 + both Kazesuna. Grey → AT Stone Flak 2.
  - Mist: Stripes/Hide moved from the retired v1 to TOG Mist. v2 keeps Stripes + Hoodie.
  - Cloud: Black/Grey Hoodie → Tk Cloud Black/Grey. Black/Grey Collar → Tk Cloud v1 Black/Grey.
  - The Blue Hoodie/Collar branches still use the old ids, which are no longer issued, so they are now dead.
- `ServerStorage.JutsuTools.Flak.Script` 50-58:
  - MistVariant: old v2.
  - StoneRed: Red 1, Kazesuna ×2, Iwa flak.
  - StoneWhite: Stone Anbu.
  - StoneBlack: AT Stone Flak 2.
  - **Found bug:** `Assets.Flaks` has no `MistVariant`/`StoneRed`/`StoneWhite`/`StoneBlack` models (only Sound, Sand, Mist, Whirlpool, Cloud, Stone, Leaf, Snow, Anbu). Those players previously got **no flak**. Each lookup now falls back to the village flak (`... or villageFlak`).

## Remap for existing players (MiscHandler, right after `local isEligible = CheckWhitelist()`)
- `RemapLegacyClothing(Village, Stats.Shirt, Stats.Pants)` runs for eligible players with a non-blank shirt:
  - Shirt already in the village pool, but pants wrong or broken (e.g. the old Mist "\t") → only the pants are fixed to the matching pair.
  - Shirt is a retired old village id (`LegacyClothing` lists every old shirt/pants id in slot order) → new pair = `pool[((oldSlot-1) % #pool)+1]` of the player's **current** village. This is deterministic.
  - Unknown/custom shirt → left untouched.
- `Stats.Shirt`/`Stats.Pants` are updated once (saved by the normal data flow, no DataStore calls). Any Shirt/Pants already on the character with the old template is swapped in place.
- Tested in Studio: Mist v1 → Kiri flak; Mist v2 with wrong pants → pants fixed; Leaf Blue3 → SL Chunin; Stone Grey3 → Kazesuna; Sand Black3 → Sand v8; Whirl 6 → Uzumaki base; Snow kept → unchanged; unknown → unchanged.

## NPCs
- I scanned every Humanoid model in Workspace, ServerStorage and ReplicatedStorage. None wears a village Shirt/Pants. Shop keepers have no clothing; trainers/dummies use unrelated ids. **No NPC changes made.**
- Dead data was left alone: `ServerStorage.Assets.Clothes.Villages`, `MiscHandlerBROKEN` and `BIN`.

## Backups
`ServerStorage.KuraiClothingBackup` (disabled clones):
- `MiscHandler_original_2026-12-20`
- `FlakScript_original_2026-12-20`

## Gaps
- **Snow:** only 3 outfits. The only good marketplace find is AT Yukigakure Flak; the Winter Ninja / Ice Ninja sets are off-style. Missing: a white/ice-blue chunin/jonin set.
- **Waterfall:** no flak model in `Assets.Flaks`, so the Flak tool does nothing for Waterfall (pre-existing).
- **Stone/Mist variant flak models** don't exist. They now fall back to the plain village flak. Add `StoneRed/StoneWhite/StoneBlack/MistVariant` models to `Assets.Flaks` if variants are wanted.
- **Rank tiers:** none (picker is still random per player). The pools contain Anbu/flak looks that could later be gated by rank.
- **Rogue/Hyuga:** Wag sets exist (12373646422/12373756137, 10681842548/10681867669) but Rogue is exempt and there is no hook. Not applied.
- **Mist Hide:** now tied to the TOG Mist template. The Hide/Stripes parts were built for StormVegitto templates, so fit should be checked.

## Playtest checklist
1. For each village (Leaf, Mist, Stone, Cloud, Sand, Whirlpool, Snow, Waterfall):
   - Clear `Stats.Shirt` and `Stats.Pants` and respawn several times.
   - Each time, shirt and pants should load (no grey or blank limbs) and match the table.
2. Add-ons:
   - Stone: Anbu → black collar; Kazesuna/old red → red collar; AT Stone 2 → grey collar.
   - Mist: v2 → stripes + hoodie; TOG Mist → stripes (Hide when ClanType ≥500).
   - Cloud: Tk Grey/Black → hoodies; v1 Grey/Black → collars.
   - Check for clipping over the new flak tops.
3. Flak tool:
   - Equip it for every village.
   - Stone and Mist-v2 players should now get the plain village flak (before, they got nothing). Waterfall still gets none.
4. Remap:
   - Set `Stats.Shirt` to an old id, e.g. `http://www.roblox.com/asset/?id=7655864723`, and Village to Leaf, then respawn. The player should get the SL Chunin pair and the Stats values should update.
   - Also try Mist `7626912867` with Pants `"\t"`.
   - Set a kept id (Snow 9666430182): it should stay unchanged.
5. Kage, Advisor, Jin, Akatsuki and Rogue players should still get no village clothes.

## Contact sheets (scratchpad)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_final.png`: final pools, shirt/pants side by side.
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_current.png`: old Kurai templates.
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_candS.png` and `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_candP.png`: Takamura/NC candidates.
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_pairsA.png` and `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet_pairsB.png`: all paired candidates.
- Search data: `m.json`, `m2.json`, `m3.json`, `m4.json`. Tools: `msearch.py`, `mfilter.py`, `sheet2.py`.
