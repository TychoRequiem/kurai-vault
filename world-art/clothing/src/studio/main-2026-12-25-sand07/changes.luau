-- Sand 7 with moving cloth, 2026-12-25: IN main (Edit). Tag KuraiClothMotion. Undo: vault-inbox/2026-12-25-helper-moving-cloth.md
-- Backups: KuraiCombatOld.<Name>_clothmotion_2026-12-25: KuraiClothTool_Add, KuraiWardrobeDress, KuraiClothingWear, KuraiClothingCatalog, KuraiClothFar
-- ===== KuraiCombatOld.KuraiClothTool_Add, instead of h:ClearAllChildren()
		for _, c in h:GetChildren() do if not c:IsA("Bone") then c:Destroy() end end -- KuraiClothMotion 2026-12-25: moving cloth needs its bones
-- ===== StarterGui.KuraiWardrobe.Dress, place()
		elseif not (child:IsA("DataModelMesh") or child:IsA("Decal") or child:IsA("Bone")) then
-- after "part.Size *= scale"
	for _, bone in part:GetDescendants() do if bone:IsA("Bone") then bone.Position *= (grow or Vector3.one) * scale end end
-- ===== ServerStorage.KuraiClothing.Wear, Dress(), after "h.Size *= scale"
				for _, b in h:GetDescendants() do if b:IsA("Bone") and b.Parent ~= h then b.Position *= scale end end
-- ===== ServerStorage.KuraiClothing.Catalog
-- before cut("Sand", {
	draft("Sand", 7, {
		{ "tie", "Split Dress", "over", Kit = { "SandDress", "DressFront", "DressBack" }, Dyes = "own=#989286 sun=#928468 rust=#74564c bone=#bfbdb7 dusk=#5f5550 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "bare", "Sleeveless", "top", Shirt = "rbxassetid://72609492856776", Kit = {}, Dyes = "own=#989286 night=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "longwrap", "Long Bandages", "arms", Kit = { "LongWrapR", "LongWrapL" }, Dyes = "own=#d0cfcb night=#303136 bark=#574b46" },
		{ "gathered", "Gathered Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "SandHip", "BaggyLegR", "BaggyLegL" }, Dyes = "own=#303136 pine=#4b5a49 bark=#574b46 linen=#b5ad98 navy=#434b64" },
		{ "opensandal", "Open Sandals", "feet", Kit = { "OpenSandalR", "OpenSandalL", "BareToesR", "BareToesL" }, Dyes = "own=#463c38 night=#2f2e31 bark=#574b46" },
	})
-- before "-- KuraiAcc47: neckerchief ..."
do
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if not table.find(list, name) then table.insert(list, name) end end
	end
	add("SandDress", { "LongSkirt", "SkirtVeil", "SplitSkirt", "WideTail", "CuffHip", "NightHip", "ClothBeltWide", "BellyWrap", "LinenApron", "LinenFlapR", "LinenFlapL", "ApronBow", "Collar", "HeadbandNeck", "ThighPouch", "ThighKit", "ThighPack", "ThighWrap", "KunaiHolster", "BandThigh" })
	for _, s in { "R", "L" } do
		add("DressFront", { "SkirtTail" .. s, "SplitSkirtLeg" .. s, "FogSkirt" .. s, "Hakama" .. s, "SkirtShort" .. s, "Panel" .. s, "PetalSkirt" .. s, "CargoPocket" .. s })
		add("LongWrap" .. s, { "SleeveLong" .. s, "FitSleeve" .. s, "SeniorSleeve" .. s, "RibSleeve" .. s, "ForeWrap" .. s, "StripeWrap" .. s, "CordWrap" .. s, "ArmWrap" .. s, "Bracer" .. s, "ArmGuard" .. s, "PlateGuard" .. s, "LongGlove" .. s, "NightGlove" .. s })
	end
end
-- CUTS.Sand, instead of the old "Sun Shawl" line
		{ "sunshawl", "Split Dress", false, { top = "bare$", legs = "gathered$", over = "tie$", feet = "opensandal$", arms = "longwrap$", band = "band_head$" }, Start = true },
-- ===== StarterPlayerScripts.KuraiClothFar: SMALL + SandHip, LongWrap
-- ===== New: KuraiWardrobeNet.ClothMotion, StarterPlayerScripts.KuraiClothMotion, KuraiCombatOld.KuraiClothTool_Cloth (sources: ../cloth-motion, pack.ps1)
-- ===== Kit (KuraiClothTool_Add): set v07, maps { 136397445480106, 79502228570315, 90457836902508, 75226784959002 }
--   70703076133409 SandDress (attribute Bare = 0.3), SandHip, LongWrapR/L | 131211330344296 DressFront (0,-1.37,-.6469) | 78260085890723 DressBack (0,-1.37,.6465)