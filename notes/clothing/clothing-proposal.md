---
tags: [clothing]
date: 2026-12-20
---
# Clothing proposal – Kurai: The Return (2026-12-20)

Proposal only. Nothing was changed in Studio. Lighting untouched. No TOG/Wagarashi scripts, webhooks, Adonis or anti-DDoS were copied. Only asset ids and visuals were read.

## 1. How Kurai's clothing works

- **Villages are random per player, not per rank.** `StarterPlayer.StarterCharacterScripts.MiscHandler`, `DecipherClothing(Village)` (lines 369-591), holds two tables:
  - `Villages` (lines 370-410): how many shirts and pants each village has.
  - `ClothingIDs` (lines 412-543): the actual `http://www.roblox.com/asset/?id=` urls.
  - Pants are paired to shirts by a hard-coded `if/elseif` chain (lines 553-584).
- **When it runs:** only for players who are not exempt (lines 595-664).
  - `CheckWhitelist()` exempts Advisor, Council, any title matching "kage", Jin>=1, Akatsuki and Rogue.
  - `Stats.Shirt` / `Stats.Pants` are blank for new players. `DecipherClothing` then picks a random outfit and stores it in `Stats.Shirt` / `Stats.Pants` (lines 633-641).
  - It does not run again, so the outfit is permanent unless a player's stored value is cleared.
- **Applying the outfit:** `StarterCharacterScripts.AppearanceHandler` line 806-818 (shirt) and ~835-850 (pants) builds a Shirt/Pants from `Stats.Shirt.Value`.
  - The village-folder lookup at lines 806-807 and 835 is commented out. The duplicate in `ServerStorage.Assets.StoredBodyTemplate.AppearanceHandler` lines 343-360 is commented out too.
  - So `ServerStorage.Assets.Clothes.Villages` is dead data.
  - `MiscHandlerBROKEN` is an old copy of the same logic.
- **Accessory add-ons are keyed on shirt id** (`MiscHandler` lines 666-779). Replacing a shirt id will silently drop its collar, hoodie or stripes unless these checks are updated too:
  - Stone collars (Black / Red / Grey): `ServerStorage.Assets.Accessories.Stone`.
  - Mist `Stripes` / `Hide` / `Hoodie`.
  - Cloud hoodies and collars (6 ids).
  - Whirlpool shield: commented out.
- **Flak vest is a separate tool:** `ServerStorage.JutsuTools.Flak.Script` lines 46-58 picks a flak model from `ServerStorage.Assets.Flaks`.
  - Models: Sound, Sand, Mist, Whirlpool, Cloud, Stone, Leaf, Snow, Anbu, plus MistVariant, StoneRed, StoneWhite, StoneBlack.
  - It also branches on shirt ids (7627193317 Mist; the Stone red/white/black ids).
  - Waterfall has no flak model.
- **Kage / cloak / hat cosmetics** are models, not Shirt/Pants.
  - `ReplicatedStorage.KageCloaks` has ~110 models, e.g. KazeCloak, MizuCloak, RaiCloak, TsuchiCloak, HoCloak, UzuCloak, RainCloak, the village `New*Flak` models and AnbuFlakNew.
  - Kage hats are in `ServerStorage.Assets.KageHats`: Hokage, Tsuchikage, Kazekage, Raikage, Mizukage, Uzukage, Takikage, Yukikage, Otokage.
  - Headbands: `ServerStorage.Assets.Headbands.Forehead`.
- **Rank progression:** no rank-specific Genin/Chunin/Jonin classic clothes exist.
  - Rank only changes the title and the flak tool.
  - Kage and Council are exempt from village clothes.
  - The "RankDummies" script (`ServerScriptService.DevStuff.RankDummies`) is dev-only. It is gated to PlaceId 6508720679 and uses unrelated outfits.

## 2. Current slots (all ids verified to exist, Roblox economy API)

All are Image template assets by `StormVegitto` unless noted. Pants are chosen from the shirt index.

| Village | Shirts (MiscHandler 414-541) | Pants | Notes |
|---|---|---|---|
| Leaf (6 shirts/4 pants) | 7655849266, 7707358231, 7655855295 (black 1-3); 7655858199, 7655861106, 7655864723 (blue 1-3) | 7655902851, 7655905285, 7655907293, 7655908899 | by earlvr, except 7707358231 by StormVegitto. Navy look. Shirts 1-3 get pants 1-2; 4→3, 5→4, 6→3. |
| Mist (3/3) | 7626912867 (v1), 7627193317 (v2), 7626912867 | **"\t" (blank/invalid, line 458)**, 7627196610, 7626917309 | Slot 1 pants are a tab character. Shirt 1 and 3 are the same id (3 is the Hide variant when ClanType>=500). Stripes and hoodie accessories hang off these ids. |
| Stone (9/3) | black 7509242061, 7509311326, 7666635530; red 7509371808, 7509400638, 7509402353; grey 7526170970, 7666983168, 7526173719 | 7509264352 (black), 7509396271 (red), 7526171776 (grey) | Collar accessory by colour. Flak variant by colour. |
| Cloud (6/6) | 7509111734 (black), 7509120629 (blue), 7509127795 (grey), 7578767435, 7578985577, 7578983184 (bandage variants) | 7509116109, 7509123997, 7509140078, 7579018296 ×3 | Pants 4-6 are the same id. |
| Sand (6/2) | **"" (blank, line 508)**, 7526613029, 7526613910 (brown); 7526616903, 7526619143, 7666922855 (black) | 7526610968 (brown), 7526617957 (black) | Shirt slot 1 is blank, so 1 in 6 Sand players get the default or no shirt. |
| Whirlpool (6/1) | 7511201779, 7525808793, 7525811081, 7525813988, 7525853869, 7525806483 | 7525807472 only | Purple. One pants for all. Shield accessory is commented out. |
| Snow (2/2) | 9666430182, 9666397454 | 9666435801, 9666402558 | Light blue-white. |
| Waterfall (2/2) | 9057435354, 9049630658 | 9057437188, 9049633132 | Blue. No flak model. |
| Rogue / Akatsuki / Kage / Advisor | n/a | n/a | Exempt from village clothes. Akatsuki outfits are in `ServerStorage.Assets.Akatsuki.*` (Robes/Casual Shirt+Pants instances). |

**Dead copy in `ServerStorage.Assets.Clothes.Villages`** (not read by any live code):
- Leaf 3007439884 / 3007435955
- Stone 3007426852 / 3007405605
- Sand 3007432692 / 3007416687
- Cloud 7509111745 / 7509116124
- Mist 3007452909 / 3007452590
- Snow 9666397454 / 9666402558

**Odd things found**
- Mist pants slot 1 and Sand shirt slot 1 are blank (above).
- Duplicate ids: Mist shirts 1 and 3; Cloud pants 4-6.
- `MiscHandlerBROKEN` and the old `StoredBodyTemplate.AppearanceHandler` are dead copies.
- `ServerStorage.BIN.Model.*` holds ~90 stray Shirt/Pants copies of the live ids.
- `Workspace.Map` and `Workspace.MapExpansion` have 40+ `MaxhoLibre` statue Pants (id 202131208).
- `ReplicatedStorage.KageCloaks.SasukeAdult` uses ids 430028177 / 467177355. `ServerScriptService.Cosmetics.SasukeAdult` uses 667904347. These are inconsistent.
- Not touched: Kurai's Akatsuki/morph ids come from the same old TOG/Wagarashi lineage. Those ids were not re-audited beyond the extraction summaries.

## 3. What the other two places have

Raw extractions: see section 6. TOG and Wagarashi share the same ancestor as Kurai.

**Reusable village-themed ids found (all exist as Image assets, none are for sale):**

| Where | Village | Shirt | Pants | By | Visually checked? |
|---|---|---|---|---|---|
| TOG `Workspace/NPC/trainer/Mist Trainer` | Mist | 8146571961 "Mist Village [T]" | 8146573020 "Mist Village [B]" | StormVegitto | yes. Light blue ribbed top, white wrap legs. Clearly Mist and nicer than Kurai's grey. |
| TOG trainers | Cloud | (7509111734 already used) | 8168555564 "Cloud Variant7 [B]" | StormVegitto | no (pants only) |
| TOG trainers | Leaf | 7655858199 (already used) | 8168602139 "Leaf Variant1 [B]" | StormVegitto | no |
| TOG trainers | Sand | 7526613029 (already used) | 8168630794 (named "Leaf Variant6 [B]", mislabelled) | StormVegitto | no |
| TOG `ReplicatedStorage`/Waterfall, Snow trainers | Snow, Waterfall | same as Kurai | same | | n/a |
| Wag `ServerStorage/Clothings/Sand` | Sand | 420107382 | 420108599 | NarutoFinalBondGroup | yes. Tan, bomb-logo art on the template, off-style. |
| Wag `Clothings/Mist` | Mist | 420115697 | 4919622933 | NarutoFinalBondGroup / kevuyay | yes (shirt). Grey with a logo. Skip. |
| Wag `Clothings/Cloud` | Cloud | 2198809049 | 2395519550 | BigBusiness445 / tirike123 | yes. Grey top with white collar and red-ring leg bands, good Cloud feel. |
| Wag `Clothings/Stone` | Stone | 6494670699 | 6434125089 (named "Hidden Stone Jonin Flak (pants)") | MiaHolland19 / DemonicDescent | yes (shirt). It is a Roblox pants template. Not usable as is. |
| Wag `Clothings/Sound` | Sound | 612382213 | 612382596 | MrSoulSlasher | yes (shirt). Grey with logo watermarks. Mediocre. |
| Wag `Clothes/Villages/Rogue` | Rogue | 12373646422 | 12373756137 | Bend_Dev2 | yes. Red and black ninja. Good Rogue look. |
| Wag `Clothes/Villages/MainBranchHyuga` | Hyuga clan | 10681842548 | 10681867669 | 0parkiller0 | yes. Black and white Hyuga look. |
| Wag `ServerStorage/Clothings/Rogue` | Rogue alt | 12003594130 | 12003599020 | XVII_1063 | no. Named "Light Armor". Weak fit. |
| Wag `SubClassSpawns/Trainers/Anbu` | Anbu | 762004082 | 793500581 | waz2k9 / kian1239 | yes (shirt). Heavy graffiti on the template. Poor. |
| Wag Kage costumes (`ReplicatedStorage/costumes/raikage` etc.) | Kage | 740103498 / 740103744 (Raikage); 5004034336 / 5005339143 (Gaara) | | RELLvex / uNoMercy | no |
| Wag/TOG accessories | Kage hats | meshes 433798805, textures 433798821 (Hokage), 447385081 (Tsuchi), 447381539 (Kaze), 447387599 (Rai), 447381964 (Mizu), 8153553552 / 6902284966 (Uzu), 6901887806 (Oto), 6901892798 (Ame) | | | n/a. Kurai already has KageHats for most villages. |

TOG's `Workspace/NPC/trainer/*` and Wag's `ServerStorage/Clothings/*` are the closest thing to village outfits. Neither has Genin/Chunin/Jonin tiers.

## 4. Per village / rank proposals

Kurai's village looks are already consistent (one colour per village, StormVegitto-made). The real gaps are the missing rank tier, the broken slots, and one clearly better Mist set. The marketplace has only paid items: every Classic Shirt/Pants result I found costs **R$5+ and none is free**. They are listed as optional, and the owner must buy or re-upload them.

| Village / role | Current | Proposed | Source | Reason | Checked |
|---|---|---|---|---|---|
| **Mist, pants slot 1** | `"\t"` (line 458) | 7626917309 (Variant1 [B], same set as shirt 1) | Kurai | Fixes a blank pants slot. Mist v1 pairs with v1 pants. | ids verified |
| **Mist, new tier** | grey v1/v2 | Add 8146571961 / 8146573020 as a 4th Mist outfit (light-blue Mist Village) | TOG | Better looking and more Mist-like. Bump `Villages.Mist` to 4/3. No accessory hook is needed. | yes |
| **Sand, shirt slot 1** | `""` (line 508) | 7526613029 (Brown 2) or add a Brown 1 | Kurai | Fixes the blank shirt. | ids verified |
| **Cloud, pants 4-6** | 7579018296 ×3 | 8168555564 (Variant7) for slot 6 | TOG | Removes the triple duplicate. Not visually checked. | id verified |
| **Cloud, alt look** | black/blue/grey hoodies | 2198809049 / 2395519550 | Wag | Grey top with white collar and red leg bands, reads as Cloud. | yes |
| **Leaf, pants variety** | 4 pants | add 8168602139 | TOG | One more pants option. | id verified, not visually checked |
| **Leaf, optional paid** | navy black/blue | 9219121461 shirt / 9219123320 pants "Konoha Shinobi Uniform" (hazy reiden, R$5) | marketplace | Green Konoha flak-vest look with a blue undershirt. The most recognisably Leaf option I found. | yes (thumbnail) |
| **Leaf Jonin/Chunin, optional paid** | none | 3832823961 / 3832329450 "Konoha Flak Jacket" (PZ Outfits, R$5) | marketplace | A second green flak tier for higher ranks. | yes (thumbnail) |
| **Leaf Anbu, optional paid** | none (the `Anbu` flak model exists) | 9213159263 / 9219140784 "Konoha Anbu" (hazy reiden, R$5) | marketplace | Grey Anbu armour. A far better look than Wag's graffiti Anbu template. | yes (thumbnail shirt) |
| **Rogue** | uses accessory-only look | 12373646422 / 12373756137 | Wag | Red and black ninja. Rogue is exempt from village clothes, so this would be a new slot. | yes |
| **Hyuga clan** | none | 10681842548 / 10681867669 | Wag | Black and white Hyuga look. Clan wear. | yes |
| **Stone, Whirlpool, Snow, Waterfall, Sound** | StormVegitto sets | keep | Kurai | Consistent and verified. | partly |
| **Kage / Council** | models only | keep the `KageCloaks` models and `KageHats` | Kurai | Already more complete than either other place. | n/a |
| **Genin → Kage rank progression** | none | If wanted, tie the flak tool and an extra shirt tier to `Stats.Title`; it is not possible with the current random picker | n/a | Needs new logic. Not an asset swap. | n/a |

## 5. Gaps

- **Mist:** only grey sets plus one TOG upgrade. No usable Mist jonin look.
- **Stone:** Wag's Stone set is a pants template, so it is not usable.
- **Sand, Whirlpool, Snow, Waterfall:** no better outfit in either file.
- **Rank tiers (Genin/Chunin/Jonin/Anbu/Kage):** none anywhere in classic clothing.
- **Marketplace search:** poor for non-Leaf villages (the search keywords return mostly unrelated fashion items), and paid only. I did not find a good free Kumo/Iwa/Kiri/Suna/Uzu/Yuki/Taki outfit.
- **Waterfall:** no flak model.

## 6. Apply plan (not done)

1. `StarterPlayer.StarterCharacterScripts.MiscHandler`, `ClothingIDs` table:
   - Line 458: replace `"	"` with `"http://www.roblox.com/asset/?id=7626917309"`.
   - Line 508: replace `""` with `"http://www.roblox.com/asset/?id=7526613029"`.
   - Lines 453-461 (Mist): optionally append the TOG pair 8146571961 / 8146573020, and update `Villages.Mist` (lines 382-385) from 3/3 to 4/4. The pants-pairing chain at lines 556-561 treats `shirtAmount == 3` specially, so recheck it.
   - Lines 495-503 (Cloud pants): replace the last 7579018296 with `8168555564`.
   - Lines 442-448 (Leaf pants): add `8168602139` and bump `Villages.Leaf.Pants` to 5. The Leaf pairing at lines 562-571 is index-based and would need a new branch.
2. If adding or changing any shirt id, update the same ids in the accessory/flak checks:
   - `MiscHandler` lines 666-779 (collars, stripes, hoodies).
   - `ServerStorage.JutsuTools.Flak.Script` lines 50-58.
3. Dead copies, optional cleanup: `ServerStorage.Assets.Clothes.Villages` (never read) and `MiscHandlerBROKEN`.
4. Rogue and Hyuga: no existing hook. They need new logic, e.g. a `CheckWhitelist` branch, so decide first whether Rogue should wear this.
5. Anything bought from the marketplace (R$5 each) must be owned by the account or group that publishes the game. Image-type ids (what the live game uses) must be re-uploaded as the owner's own assets before use.

## 7. Raw extraction files

- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\cloth_extract.py` (extractor, with zstd support)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\tog.json` and `wag.json` (full Shirt/Pants/Accessory/script id dumps)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\tog_pairs.txt` and `wag_pairs.txt` (deduplicated shirt/pants pairs per path)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\ids_check.txt` (type/creator for ~90 ids)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\market_raw.txt` (catalog search results)
- `C:\Users\matvo\AppData\Local\Temp\claude\s\815120408181\scratchpad\sheet1.png` (thumbnail contact sheet)
