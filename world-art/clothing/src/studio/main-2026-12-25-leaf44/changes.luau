-- Leaf 44, 2026-12-25: IN main since about 15:50. Tag KuraiLeaf44. Undo: vault-inbox/2026-12-25-helper-leaf44.md
-- Backups: KuraiCombatOld.KuraiClothingCatalog_leaf44_2026-12-25, KuraiClothFar_leaf44_2026-12-25.
-- ===== ServerStorage.KuraiClothing.Catalog
-- before cut("Sand", {
	draft("Leaf", 44, {
		{ "wrapdress", "Wrap Dress", "over", Kit = { "WrapDress", "DressHip", "DressVeil", "DressTailR", "DressTailL", "DressSleeveR", "DressSleeveL" }, Dyes = "own=#664548 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "undershirt", "Linen Undershirt", "top", Shirt = "rbxassetid://112489851642867", Kit = {}, Dyes = "own=#bfbdb7 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "workapron", "Work Apron", "belt", Kit = { "ClothBelt", "LinenApron", "LinenFlapR", "LinenFlapL", "ApronBow" }, Fixed = { ClothBelt = Color3.fromHex("#574b46") }, Dyes = "own=#bfbdb7 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "clothbelt", "Cloth Belt", "belt", Kit = { "ClothBelt" }, Dyes = "own=#574b46 night=#303136 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
		{ "tabi", "Straw Sandals", "feet", Kit = { "TabiR", "TabiL", "StrawSoleR", "StrawSoleL" }, Fixed = { StrawSoleR = Color3.fromHex("#523639"), StrawSoleL = Color3.fromHex("#523639") }, Dyes = "own=#dedcd8 night=#303136 bark=#574b46 navy=#434b64" },
	})
-- before "-- nobody below Chunin ever gets one of these"
do
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if not table.find(list, name) then table.insert(list, name) end end
	end
	add("WrapDress", { "LongSkirt", "SkirtVeil", "SplitSkirt", "WideTail" })
	for _, s in { "R", "L" } do
		add("DressTail" .. s, { "SkirtTail" .. s, "SplitSkirtLeg" .. s, "FogSkirt" .. s, "Hakama" .. s, "SkirtShort" .. s, "Panel" .. s, "PetalSkirt" .. s, "CargoPocket" .. s, "ThighPouch", "ThighKit", "ThighPack", "ThighWrap", "KunaiHolster", "BandThigh" })
		add("DressSleeve" .. s, { "Sleeve" .. s, "SleeveShort" .. s, "SleeveLong" .. s, "FitSleeve" .. s, "TeeSleeve" .. s, "WideSleeve" .. s, "RibSleeve" .. s, "SeniorSleeve" .. s })
		add("LinenFlap" .. s, { "CargoPocket" .. s, "ThighPouch", "ThighKit", "ThighPack", "ThighWrap", "KunaiHolster", "BandThigh" })
	end
	add("LinenApron", { "WideTail" })
	add("WrapDress", { "CuffHip", "NightHip" })
	local apron = { "LinenApron", "LinenFlapR", "LinenFlapL", "ApronBow" }
	for _, part in { "ApronTop", "LeatherApron", "Coat", "Cloak", "DuneCoat", "LongCoat", "HoodJacket", "StrapVest", "WoundTunic", "WrapTop", "CoatTailR", "LongTailR", "LeafTailR", "BoulderTailR", "RidgeSkirtR", "HakamaR", "PetalSkirtR", "SkirtShortR", "SkirtR", "PanelR" } do add(part, apron) end
	for _, part in { "Cloak", "HoodJacket", "StrapVest" } do add(part, { "ClothBelt" }) end
	for _, part in { "BackPouch", "HipPouch", "HipScrolls", "ToolRoll", "Satchel", "ScrollHolder" } do add(part, { "ApronBow" }) end
end
-- CUTS.Leaf, before "layers_bark"
		{ "townsfolk", "Wrap Dress", false, { top = "undershirt$", legs = { "capri$", "night" }, over = "wrapdress$", belt = "workapron$", feet = "tabi$" } },
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: DressVeil, ApronBow, StrawSole     LARGE: ClothBelt, LinenApron, LinenFlap, Tabi
-- ===== Kit (KuraiClothTool_Add, part list from gen44.py), then by hand: Kit.WrapDress attribute Bare = 0.3

-- ===== KuraiLeaf44fix, 2026-12-25 about 16:50 (motion fix). Backups: KuraiCombatOld.KuraiClothingCatalog_leaf44fix_2026-12-25, KuraiClothFar_leaf44fix_2026-12-25, KuraiKit_leaf44fix_2026-12-25
-- Catalog: workapron Kit + "ClothBeltWide", Fixed = { ClothBelt = #463c38, ClothBeltWide = #463c38 }; clothbelt Kit + "ClothBeltWide", own=#463c38 (was #574b46)
-- Catalog.Hides: add("WrapDress", { "CuffHip", "NightHip", "ClothBeltWide" }); Cloak, HoodJacket, StrapVest also take off "ClothBeltWide"; comment line of Leaf 44 longer
-- KuraiClothFar: LARGE + ClothBeltWide
-- Kit: WrapDress, DressVeil from model 102288506515100; ClothBelt, LinenApron, LinenFlapR/L, ApronBow from 121780728660235; ClothBeltWide (new) from 84623676805997
