-- Leaf 47, 2026-12-25: IN main since about 17:20. Tag KuraiLeaf47. Undo: vault-inbox/2026-12-25-helper-leaf47.md
-- Backups: KuraiCombatOld.KuraiClothingCatalog_leaf47_2026-12-25, KuraiClothFar_leaf47_2026-12-25
-- ===== ServerStorage.KuraiClothing.Catalog
-- before cut("Sand", {
	draft("Leaf", 47, {
		{ "workjacket", "Work Jacket", "over", Kit = { "WorkJacket", "DressSleeveR", "DressSleeveL" }, Dyes = "own=#414c6a night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98" },
		{ "wraptank", "Belly Wrap", "top", Shirt = "rbxassetid://72609492856776", Kit = { "BellyWrap" }, Fixed = { BellyWrap = Color3.fromHex("#bfbdb7") }, Dyes = "own=#303136 navy=#363e55 pine=#4b5a49 bark=#574b46 linen=#b5ad98" },
		{ "worktrousers", "Work Trousers", "legs", Pants = "rbxassetid://131280890991911", Kit = { "WorkHip", "WorkLegR", "WorkLegL" }, Dyes = "own=#8a8272 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
	})
-- "WorkLeg" at the end of the list of wide trousers (after "WideShort")
-- before "-- nobody below Chunin ever gets one of these"
do
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if not table.find(list, name) then table.insert(list, name) end end
	end
	add("WorkJacket", { "WideTail", "ClothBeltWide" })
	for _, part in { "WrapDress", "Coat", "Cloak", "ApronTop", "LeatherApron", "DuneCoat", "WoundTunic", "WrapTop", "StrapVest", "HoodJacket", "LongCoat" } do add(part, { "BellyWrap" }) end
end
-- CUTS.Leaf, before "layers_bark"
		{ "worker", "Work Jacket", false, { top = "wraptank$", legs = "worktrousers$", over = "workjacket$", feet = "nightboots$" } },
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: WorkHip     LARGE: WorkLeg, BellyWrap
-- ===== Kit (KuraiClothTool_Add, part list from gen47.py): WorkJacket, BellyWrap from model 137281011702023; WorkHip from 94792592111350, WorkLegR/L from 85079659403969; Kit.WorkJacket: attribute Bare = 0
