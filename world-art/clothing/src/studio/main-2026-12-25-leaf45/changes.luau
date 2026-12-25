-- Leaf 45, 2026-12-25: what was added to main (no full copies: Studio cannot write to this disk). Undo = KuraiCombatOld *_leaf45_2026-12-25.
-- ===== ServerStorage.KuraiClothing.Catalog, before cut("Sand", {
	draft("Leaf", 45, {
		{ "nighthood", "Night Hood", "a_head", Need = "Anbu", Kit = { "NightHood", "NightCape", "NightCapeArmR", "NightCapeArmL" }, Dyes = "own=#3e4656 night=#303136 pine=#4b5a49 bark=#64503e ash=#77787f" },
		{ "nightplates", "Steel Plates", "over", Need = "Anbu", Kit = { "NightPlates" }, Dyes = "own=#bcc1ca dark=#85898f bronze=#b79a78" },
		{ "nightneck", "Dark High Neck", "top", Shirt = "rbxassetid://108792007104104", Kit = { "NightTank" }, Dyes = "own=#333948 navy=#363e55 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "nightlegs", "Night Trousers", "legs", Pants = "rbxassetid://103457594787307", Kit = { "NightHip", "NightLegR", "NightLegL" }, Dyes = "own=#3e4554 night=#303136 navy=#363e55 pine=#4b5a49 bark=#64503e" },
		{ "nightgloves", "Guarded Gloves", "arms", Kit = { "NightGloveR", "NightGloveL" }, Dyes = "own=#2b303d navy=#363e55 bark=#64503e" },
		{ "nightboots", "Night Boots", "feet", Kit = { "NightBootR", "NightBootL", "BareToesR", "BareToesL" }, Dyes = "own=#2c3240 navy=#3a4461 bark=#64503e" },
	})
-- Catalog.Hides
	NightHood = { "HeadbandHead", "HeadbandNeck", "Collar", "Hood", "Muffler", "NeckWarmer", "ScarfRing", "SideFox", "SideHawk", "SideWolf", "HairSticks", "FlowerPin", "FeatherPin", "GogglesUp", "HairRibbon", "Kanzashi", "Earrings", "BandBow", "HoodDown", "HeadCloth", "BandCap", "BandTilt" }, -- KuraiCloth45
	NightCape = { "HalfCape", "CapeArmL", "Scarf", "Kerchief", "RopeCollar", "Shawl", "DrapeShawl", "LayerShoulder" }, NightGloveR = { "SleeveLongR", "FitSleeveR" }, NightGloveL = { "SleeveLongL", "FitSleeveL" }, -- KuraiCloth45
-- loop over Catalog.Hides: "NightLeg" added to the list of wide trousers
-- loop over pieces: if p.Slot == "over" and p.Draft ~= 42 and p.Draft ~= 45 then ... table.insert(list, "RibTank") table.insert(list, "NightTank")
-- Catalog.FlakParts: NightCape = true, NightPlates = true
-- CUTS.Leaf, after "senior"
		{ "nightguard", "Night Guard", false, { top = "nightneck$", legs = "nightlegs$", over = "nightplates$", feet = "nightboots$", arms = "nightgloves$", a_head = "nighthood$" }, Anbu = true }, -- KuraiCloth45
-- Catalog.Looks: c.Anbu and "Anbu" or c.Jonin and "Jonin" or c.Flak and "Flak" or "Plain"
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: NightGlove, NightHip, NightTank    LARGE: NightLeg, NightBoot
-- ===== Kit attributes: NightHood HidesHair = true; NightCape Bare = 0; NightPlates Bare = 0