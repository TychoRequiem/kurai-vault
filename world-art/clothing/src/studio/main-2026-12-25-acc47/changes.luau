-- KuraiAcc47 2026-12-25: what was added to main for the accessories of Leaf 47 and the trouser strip. Undo: vault-inbox/2026-12-25-helper-leaf47.md
-- ===== ServerStorage.KuraiClothing.Catalog, before "-- rogues only"
DYE.bark, DYE.flax, DYE.navy = Color3.fromHex("#574b46"), Color3.fromHex("#bfbdb7"), Color3.fromHex("#3c4766") -- KuraiAcc47
gear("a_neck", { knotted = { "Neckerchief", { "Neckerchief" }, "flax navy moss madder walnut coal" } }) -- KuraiAcc47
add{ Id = "workbelt", Slot = "belt", Name = "Work Belt", Kit = { "WorkBelt", "WorkPouchR", "WorkPouchL" }, Colours = dyes("bark hide umber tar tan") } -- KuraiAcc47
gear("a_hip", { linereel = { "Line Reel", { "LineReel" }, "navy coal umber moss flax", Turn = 180 } }) -- KuraiAcc47
gear("a_hands", { work = { "Work Gloves", { "WorkGloveR", "WorkGloveL" }, "bark hide umber tar tan" } }) -- KuraiAcc47
-- before "-- nobody below Chunin ever gets one of these"
do
	for _, list in Catalog.Hides do
		local function too(old, new) if table.find(list, old) and not table.find(list, new) then table.insert(list, new) end end
		too("Kerchief", "Neckerchief") too("Muffler", "Neckerchief") too("WoolShawl", "Neckerchief")
		too("Belt", "WorkBelt") too("Belt", "WorkPouchR") too("Belt", "WorkPouchL")
		too("CargoPocketR", "WorkPouchR") too("CargoPocketL", "WorkPouchL")
	end
	local function hide(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if not table.find(list, name) then table.insert(list, name) end end
	end
	hide("Neckerchief", { "HeadbandNeck", "Collar" })
	hide("LineReel", { "BraidBelt", "ApronBow" })
	for _, s in { "R", "L" } do
		hide("WorkPouch" .. s, { "CargoPocket" .. s })
		hide("WorkGlove" .. s, { "HalfGlove" .. s, "NightGlove" .. s, "LongGlove" .. s, "Bracer" .. s, "ArmGuard" .. s, "StripeWrap" .. s })
	end
end
-- ===== StarterPlayerScripts.KuraiClothFar
-- SMALL: WorkBelt, WorkPouch, LineReel, WorkGlove     LARGE: Neckerchief
-- ===== Kit (KuraiClothTool_Add, part list from gen_acc47.py), maps 137198517846293, 90579183214001, 109140068970851, 109381970431310
-- model 94578317329023: WorkHip, WorkLegR/L (replaced), WorkPouchR/L, LineReel, WorkGloveR/L;  model 114909056654184: Neckerchief, WorkBelt
-- attributes: Neckerchief ThinScale .96, 1, .80, ThinShift 0, -.07, 0;  LineReel ThinOn "Hip", ThinScale .94, 1, .89
