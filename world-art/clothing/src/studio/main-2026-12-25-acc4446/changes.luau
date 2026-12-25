-- KuraiAcc4446 2026-12-25: what was added to main for the accessories of Leaf 44 and 46. Undo = take these lines out and delete the eight Kit parts.
-- Backups: KuraiCombatOld.KuraiClothingCatalog_acc4446_2026-12-25, KuraiClothFar_acc4446_2026-12-25
-- ===== ServerStorage.KuraiClothing.Catalog
-- before "-- rogues only":
-- KuraiAcc4446 2026-12-25: the accessories of drafts 44 and 46 (world-art/clothing/src/acc_4446.py), for everyone
for word, hex in { navy = "#363e55", night = "#303136", pine = "#4b5a49", bark = "#574b46", flax = "#bfbdb7", russet = "#5c3638", claret = "#4a2338" } do DYE[word] = DYE[word] or Color3.fromHex(hex) end
gear("a_back", { framepack = { "Frame Pack", { "FramePack", "FrameStraps" }, "navy night pine bark linen claret", Turn = 180 } })
gear("a_head", { headscarf = { "Linen Headscarf", { "HeadScarf" }, "flax navy night pine bark russet", Turn = 150 }, earcap = { "Ear Flap Cap", { "EarCap" }, "claret navy night pine bark linen", Turn = 20 } })
gear("a_hip", { fan = { "Folded Fan", { "FoldFan" }, "russet navy night pine linen" } })
gear("a_legs", { beadpouch = { "Bead Pouch", { "CordPouch" }, "russet navy night pine bark linen" } })
gear("a_hands", { cordwraps = { "Corded Wraps", { "CordWrapR", "CordWrapL" }, "flax linen night bark navy" } })

-- before "-- nobody below Chunin ever gets one of these":
-- KuraiAcc4446: scarf and cap take off what sits on the forehead and in the hair, full masks take them off; capes go before the pack, the pack before what lies on the back and the shoulders; wraps before hard arm guards
do
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if not table.find(list, name) then table.insert(list, name) end end
	end
	for _, list in Catalog.Hides do
		if table.find(list, "HeadCloth") then for _, name in { "HeadScarf", "EarCap" } do if not table.find(list, name) then table.insert(list, name) end end end
	end
	for _, part in { "HeadScarf", "EarCap" } do add(part, { "HeadbandHead", "BrowGuard", "BandCap", "HeadCloth", "BandTilt", "BandBow", "HeadTie", "CordCirclet", "GogglesUp", "SideFox", "SideHawk", "SideWolf", "HairSticks", "FlowerPin", "FeatherPin", "HairRibbon", "Kanzashi" }) end
	add("EarCap", { "Earrings", "EarHoops" })
	for _, part in { "HalfCape", "NightCape" } do add(part, { "FramePack", "FrameStraps" }) end
	add("FramePack", { "WoolShawl", "ShoulderCape", "LeafMantle", "Shawl", "DrapeShawl", "FleeceMantle", "ScarfTails", "BuckleStrap", "HoodDown", "ToolRoll" })
	for _, s in { "R", "L" } do add("CordWrap" .. s, { "Bracer" .. s, "PlateGuard" .. s, "ArmGuard" .. s, "NightGlove" .. s, "StripeWrap" .. s, "SleeveLong" .. s }) end
	add("CordPouch", { "TwinPouches", "PaperTags", "CoinString" })
	add("ToolBelt", { "CordPouch" })
end
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: FrameStraps, CordWrap, FoldFan, CordPouch     LARGE: FramePack     (HeadScarf and EarCap stay, as the other hats: the hair is off under them)
-- ===== Kit (KuraiClothTool_Add, set a44), attributes by hand:
-- FrameStraps ThinScale .91, .925, .76; FramePack ThinShift 0, 0, -.155; FoldFan and CordPouch ThinOn "Hip", ThinShift 0, 0, .17; HeadScarf and EarCap HidesHair
-- WideBody (Leaf 46) attribute Bare = .35 (it had none): without a vest the straps of every pack sank into the wide shirt
