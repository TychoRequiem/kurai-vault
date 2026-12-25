-- Leaf 43, 2026-12-25: what was added to main (no full copies: Studio cannot write to this disk). Undo = KuraiCombatOld *_leaf43_2026-12-25.
-- ===== ServerStorage.KuraiClothing.Catalog
-- before cut("Sand", {
	local WINE = Color3.fromHex("#5c2c38")
	draft("Leaf", 43, {
		{ "senior", "High Collar Vest", "over", Need = "Chunin", Kit = { "SeniorVest" }, Dyes = "own=#5c685a dark=#4a544a pale=#8a907e" },
		{ "longsleeve", "Long Sleeves", "top", Shirt = "rbxassetid://98238741614301", Kit = { "SeniorSleeveR", "SeniorSleeveL" }, Dyes = "own=#363f5e night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "longskirt", "Long Split Skirt", "belt", Kit = { "WaistWrap", "LongSkirt", "SkirtVeil", "SkirtTailR", "SkirtTailL" }, Fixed = { WaistWrap = WINE }, Dyes = "own=#363f5e night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "waistwrap", "Wound Sash", "belt", Kit = { "WaistWrap" }, Dyes = "own=#5c2c38 navy=#434b64 night=#303136 linen=#b5ad98 pine=#56654f" },
		{ "gathered", "Gathered Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "BaggyHip", "BaggyLegR", "BaggyLegL" }, Dyes = "own=#2e3652 night=#303136 pine=#4b5a49 bark=#64503e ash=#77787f" },
		{ "plated", "Plated Gloves", "arms", Kit = { "PlateGuardR", "PlateGuardL", "HalfGloveR", "HalfGloveL" }, Dyes = "own=#363f5e night=#303136 bark=#64503e" },
		{ "halfglove", "Half Gloves", "arms", Kit = { "HalfGloveR", "HalfGloveL" }, Dyes = "own=#363f5e night=#303136 bark=#64503e linen=#b5ad98" },
	})
-- Catalog.Hides
	SeniorVest = { "Collar" }, SkirtTailR = { "ThighPouch", "HakamaR", "SkirtShortR", "PanelR", "PetalSkirtR" }, SkirtTailL = { "HakamaL", "SkirtShortL", "PanelL", "PetalSkirtL" }, HalfGloveR = { "SleeveLongR", "FitSleeveR" }, HalfGloveL = { "SleeveLongL", "FitSleeveL" }, -- KuraiCloth43
-- in the loop over Catalog.Hides ("BaggyLeg" also added to the list of wide trousers)
	if table.find(list, "WideSash") then table.insert(list, "WaistWrap") end -- KuraiCloth43
		if table.find(list, "SleeveLong" .. side) and part ~= "HalfGlove" .. side and part ~= "Bracer" .. side then table.insert(list, "SeniorSleeve" .. side) end
		if table.find(list, "Trouser" .. side) or table.find(list, "SplitSkirtLeg" .. side) then table.insert(list, "SkirtTail" .. side) end
-- Catalog.FlakParts: SeniorVest = true
-- CUTS.Leaf, after "scout"
		{ "senior", "Senior Vest", false, { top = "longsleeve$", legs = "gathered$", over = "senior$", belt = "longskirt$", feet = "shinwrap$", arms = "plated$", band = "band_neck$" }, Flak = true }, -- KuraiCloth43: a chunin outfit (owner, 25 December)
-- Catalog.Looks:  c.Jonin and "Jonin" or c.Flak and "Flak" or "Plain"   and   made.Gender, made.Start = c[3] or nil, c.Start
-- ===== ServerStorage.KuraiClothing.Wardrobe
	if need == "Jonin" then return who.Rank >= Catalog.Ranks.Jonin end -- KuraiCloth43
-- GROUP: Jonin = function(w) return w.Rank >= Catalog.Ranks.Jonin end
-- WORD = { Flak = "Chunin", Jonin = "Jonin" }
-- Wardrobe.Looks: if (open or WORD[look.Group]) and ...
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: HalfGlove, PlateGuard, BaggyHip, SkirtVeil, SeniorSleeve    LARGE: BaggyLeg, SkirtTail, WaistWrap

-- ########## New vest, 2026-12-25 (owner: "just not the correct vest"). Undo = KuraiCombatOld.KuraiClothingCatalog_vest43_2026-12-25 (or only the two lines below) and the folder KuraiKit_vest43_2026-12-25 (SeniorVest, SeniorSleeveR/L)
-- Catalog, draft("Leaf", 43): was "High Collar Vest", own=#5c685a dark=#4a544a pale=#8a907e
	{ "senior", "Closed Flak Vest", "over", Need = "Chunin", Kit = { "SeniorVest" }, Dyes = "own=#617066 dark=#4f5b53 pale=#8b978c" },   -- same dyes as the Open Vest of Leaf 2
-- CUTS.Leaf: "Senior Vest" -> "Chunin Uniform"
-- Kit.SeniorVest: model 113060340282767, offset 0.0014, 0.4470, -0.0617. Kit.SeniorSleeveR/L: same shape, new maps (one shared sheet v43): 107379920931238 107452380478757 122152847916352 74498143422532
-- Hides and KuraiClothFar: unchanged