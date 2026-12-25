-- Leaf 46, 2026-12-25: IN main since about 15:00. Tag KuraiLeaf46. Undo: vault-inbox/2026-12-25-helper-leaf46.md
-- Back up first: KuraiCombatOld.KuraiClothingCatalog_leaf46_<date>, KuraiClothFar_leaf46_<date>.
-- ===== ServerStorage.KuraiClothing.Catalog
-- before cut("Sand", {     (LEGGING is a local above, from KuraiCloth42; no Gender, no Need)
	draft("Leaf", 46, {
		{ "shortvest", "High Collar Vest", "over", Kit = { "ShortVest" }, Dyes = "own=#4a2338 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "wideshirt", "Wide Shirt", "top", Shirt = "rbxassetid://95095786276057", Kit = { "WideBody", "WideTail", "WideSleeveR", "WideSleeveL" }, Dyes = "own=#bfbdb7 night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98 navy=#434b64" },
		{ "platesash", "Plate Sash", "belt", Kit = { "PlateSash" }, Dyes = "own=#363e55 night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "wideshorts", "Wide Shorts", "legs", Pants = "rbxassetid://72247625318635", Kit = { "WideHip", "WideShortR", "WideShortL", "CalfLegR", "CalfLegL" }, Fixed = { CalfLegR = LEGGING, CalfLegL = LEGGING }, Dyes = "own=#3c4766 night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
	})
-- in the first loop over Catalog.Hides
	if table.find(list, "WideSash") then table.insert(list, "WaistWrap") table.insert(list, "PlateSash") end
	-- "WideShort" at the end of the list of wide trousers (after "NightLeg")
	if table.find(list, "Sleeve" .. side) then table.insert(list, "TeeSleeve" .. side) table.insert(list, "WideSleeve" .. side) end
-- in the loop that hides RibTank and NightTank, right after that line
	if p.Draft ~= 46 and not table.find(list, "WideBody") then table.insert(list, "WideBody") end
-- before "-- nobody below Chunin ever gets one of these": long hems, skirts and thin low belts: the wide shirt is tucked in
for _, name in { "Coat", "Cloak", "ApronTop", "LeatherApron", "DuneCoat", "WoundTunic", "WrapTop", "StrapVest", "HoodJacket", "LongCoat", "LongSkirt", "SplitSkirt", "ScoutBelt", "Belt", "CuffHip", "NightHip" } do
	local list = Catalog.Hides[name] or {}
	Catalog.Hides[name] = list
	table.insert(list, "WideTail")
end
-- CUTS.Leaf, before "layers_bark" (no Start: a new character has no headband and should not start with a village plate)
		{ "fighter", "High Collar Vest", false, { top = "wideshirt$", legs = "wideshorts$", over = "shortvest$", belt = "platesash$", feet = "shinwrap$" } },
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: WideHip, WideBody, WideSleeve     LARGE: WideTail, WideShort, PlateSash
-- ===== Kit (with KuraiClothTool_Add, part list from gen46.py), then by hand:
-- Kit.ShortVest: attribute Bare = 0
-- Kit.PlateSash.Handle: Attachment "Symbol_Plate", attribute Size as on Kit.HeadbandNeck, so Wear puts the village picture on the plate. y = middle of the sash (YP - HP / 2 in leaf_46hd.py)
local K = game.ReplicatedStorage.KuraiWardrobeNet.Kit
local at = Instance.new("Attachment") at.Name = "Symbol_Plate"
at.CFrame = K.PlateSash:GetAttribute("Offset"):ToObjectSpace(CFrame.new(0, -0.5425, -0.684))
at:SetAttribute("Size", K.HeadbandNeck.Handle.Symbol_Plate:GetAttribute("Size")) at.Parent = K.PlateSash.Handle
