-- KuraiStoneSet15 2026-12-26: patch that puts Stone 60 to 65 in the Catalog and in KuraiClothFar. Use: Stone15(catalogSource, farSource) -> new sources. Loaded with pack.ps1 of this folder
local function once(src, find, put)
	local a, b = string.find(src, find, 1, true)
	assert(a, "anchor missing: " .. string.sub(find, 1, 60))
	assert(not string.find(src, find, b + 1, true), "anchor twice: " .. string.sub(find, 1, 60))
	return string.sub(src, 1, a - 1) .. put .. string.sub(src, b + 1)
end

local PIECES = [==[
-- KuraiStoneSet15 2026-12-26: Stone 60, closed top with a stand-up collar and knotted loops, balloon trousers. 60 to 65 are all new ids, for everyone, no rank
draft("Stone", 60, {
	{ "knottop", "Knotted Top", "over", Kit = { "StoneKnotTop" }, Dyes = "own=#5f4246 loam=#46403c bark=#574b46 night=#303136 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "balloon", "Balloon Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "SandGatherHip", "StoneBalloonLegR", "StoneBalloonLegL" }, Dyes = "own=#584349 mustard=#7f7966 loam=#46403c night=#303136 tan=#999580 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
})
-- KuraiStoneSet15: Stone 61, short-sleeved shirt, leather guard laced at the sides (no rank vest), narrow belt
draft("Stone", 61, {
	{ "shorttee", "Short-Sleeved Shirt", "top", Shirt = "rbxassetid://85161796291783", Kit = { "StoneShortTee", "StoneShortTeeSleeveR", "StoneShortTeeSleeveL" }, Dyes = "own=#5f4246 loam=#46403c mustard=#93845f night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "laceguard", "Laced Chest Guard", "over", Kit = { "StoneLaceGuard" }, Dyes = "own=#5c5751 loam=#46403c night=#303136 bark=#64503e pine=#4b5a49" },
	{ "flatbelt", "Narrow Belt", "belt", Kit = { "StoneFlatBelt" }, Dyes = "own=#4e4640 night=#303136 bark=#574b46" },
})
-- KuraiStoneSet15: Stone 62, a townsperson: wrap tunic, under-sleeves with ties, waist apron with a bow (three panels move as cloth, the apron makes the turns of the tunic)
draft("Stone", 62, {
	{ "folktunic", "Folk Tunic", "top", Shirt = "rbxassetid://112489851642867", Kit = { "StoneFolkTunic", "StoneFolkTunicFront", "StoneFolkTunicBack", "StoneFolkSleeveR", "StoneFolkSleeveL" }, Dyes = "own=#8a806a tan=#999580 maroon=#5f4246 loam=#46403c night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "tiesleeves", "Tied Under-Sleeves", "arms", Kit = { "StoneTieSleeveR", "StoneTieSleeveL" }, Dyes = "own=#46403c night=#303136 bandage=#bfbdb7 bark=#574b46 pine=#4b5a49 navy=#434b64" },
	{ "waistapron", "Waist Apron", "belt", Kit = { "StoneWaistApron", "StoneApronBand" }, Dyes = "own=#5f4246 loam=#46403c night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
})
table.insert(byId["strawthong"].Colours, { Id = "loam", Tint = Color3.fromHex("#46403c"), Over = Color3.fromHex("#46403c"), Dab = Color3.fromHex("#46403c") })
-- KuraiStoneSet15: Stone 63, tunic to the thigh and a cloak over the right arm only (front, side and back of the right leg move as one cloth)
draft("Stone", 63, {
	{ "sidecloak", "Side Cloak", "over", Kit = { "StoneSideCloak", "StoneSideCloakArmR", "StoneSideCloakHang" }, Dyes = "own=#46403c maroon=#5f4246 slate=#6b6561 night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "roundtunic", "Round-Neck Tunic", "top", Shirt = "rbxassetid://72609492856776", Kit = { "StoneRoundTunic", "StoneRoundTunicFront", "StoneRoundTunicBack" }, Dyes = "own=#8a806a tan=#999580 maroon=#5f4246 loam=#46403c night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
})
-- KuraiStoneSet15: Stone 64, an elder: jacket with three pegs, one maroon and one dark sleeve (the dark one keeps its colour), long cloth in front and behind (both move as cloth)
draft("Stone", 64, {
	{ "pegjacket", "Three-Peg Jacket", "over", Kit = { "StonePegJacket" }, Dyes = "own=#5c5751 dark=#3f3a39 maroon=#5f4246 night=#303136 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "oddsleeves", "Uneven Sleeves", "top", Shirt = "rbxassetid://72609492856776", Kit = { "PlainSleeveR", "NightSleeveL" }, Fixed = { NightSleeveL = STONENIGHT }, Dyes = "own=#5f4246 loam=#46403c mustard=#93845f bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
	{ "elderclothes", "Long Sash Cloths", "belt", Kit = { "MistWaistWrap", "StoneElderClothFront", "StoneElderClothBack" }, Fixed = { MistWaistWrap = STONENIGHT }, Dyes = "own=#5f4246 loam=#46403c mustard=#93845f night=#303136 bark=#574b46 pine=#4b5a49 linen=#b5ad98 navy=#434b64" },
})
-- KuraiStoneSet15: Stone 65, a stonecutter: sleeveless work shirt, long leather apron whose lower part moves, laced boots
draft("Stone", 65, {
	{ "workshirt", "Work Shirt", "top", Shirt = "rbxassetid://72609492856776", Kit = { "StoneWorkShirt" }, Dyes = "own=#bfbdb7 tan=#999580 mustard=#93845f maroon=#5f4246 loam=#46403c night=#303136 pine=#4b5a49 navy=#434b64" },
	{ "cutterapron", "Stonecutter's Apron", "belt", Kit = { "StoneCutterBib", "StoneCutterSkirt" }, Dyes = "own=#4e4640 night=#303136 bark=#574b46 tan=#86705a" },
	{ "laceboot", "Laced Boots", "feet", Kit = { "StoneLaceBootR", "StoneLaceBootL" }, Dyes = "own=#5c5751 loam=#46403c night=#303136 bark=#574b46" },
})
]==]

local GEAR = [==[
-- KuraiStoneSet15 2026-12-26: the accessories of drafts 60 to 65, for everyone
do
	local plain = rgb(1, 1, 1)
	table.insert(byId["acc_head_headscarf"].Colours, { Id = "mustard", Tint = DYE.mustard, Dab = DYE.mustard })
	for _, c in { "loam", "burlap" } do table.insert(byId["acc_hip_drawbag"].Colours, { Id = c, Tint = DYE[c], Dab = DYE[c] }) end
	gear("a_neck", { cordwhistle = { "Corded Whistle", { "CordWhistle" }, "linen", Fixed = { CordWhistle = plain } } })
	gear("a_hands", {
		ironforearm = { "Iron Forearm Guards", { "IronForearmR", "IronForearmL" }, "loam bark night hide tar" },
		stonebeads = { "Stone Wrist Beads", { "StoneBeadsL" }, "linen", Turn = -40, Fixed = { StoneBeadsL = plain } },
	})
	gear("a_head", { fieldhat = { "Field Hat", { "FieldHat" }, "garnet loam night pine linen" } })
	gear("a_face", { dustcloth = { "Dust Cloth", { "DustCloth" }, "flax dust mustard garnet night loam" } })
	gear("a_hip", {
		pouchbelt = { "Pouch Belt", { "PouchBelt" }, "loam bark night hide tar" },
		hiproll = { "Hip Roll", { "HipRoll" }, "bark burlaptan garnet night pine", Turn = 180 },
		scrollbox = { "Scroll Box", { "ScrollBox" }, "garnet loam night pine", Turn = 180 },
	})
	gear("a_back", {
		roundshield = { "Round Shield", { "RoundShield" }, "loam bark night hide tar", Turn = 180 },
		wickerbasket = { "Wicker Basket", { "WickerBasket" }, "garnet loam night bark", Turn = 180 },
		walkstaff = { "Walking Staff", { "WalkStaff" }, "loam bark night hide tar", Turn = 180 },
		mapcase = { "Bamboo Map Case", { "MapCase" }, "night loam bark tar", Turn = 180 },
	})
	gear("a_legs", {
		hipflaps = { "Hip Flaps", { "HipFlaps" }, "loam bark night hide tar" },
		malletbelt = { "Mallet Belt", { "MalletBelt" }, "loam bark night hide tar" },
	})
end
]==]

local RULES = [==[
-- KuraiStoneSet15 2026-12-26: Stone 60 to 65 with their accessories follow the older pieces of their kind
do
	local own = { "StoneKnotTop", "StoneShortTee", "StoneShortTeeSleeveR", "StoneShortTeeSleeveL", "StoneLaceGuard", "StoneFlatBelt", "StoneFolkTunic", "StoneFolkTunicFront", "StoneFolkTunicBack", "StoneFolkSleeveR", "StoneFolkSleeveL", "StoneTieSleeveR", "StoneTieSleeveL", "StoneWaistApron", "StoneApronBand", "StoneSideCloak", "StoneSideCloakArmR", "StoneSideCloakHang", "StoneRoundTunic", "StoneRoundTunicFront", "StoneRoundTunicBack", "StonePegJacket", "StoneElderClothFront", "StoneElderClothBack", "StoneWorkShirt", "StoneCutterBib", "StoneCutterSkirt", "StoneLaceBootR", "StoneLaceBootL", "StoneBalloonLegR", "StoneBalloonLegL", "CordWhistle", "IronForearmR", "IronForearmL", "FieldHat", "StoneBeadsL", "DustCloth", "PouchBelt", "HipRoll", "ScrollBox", "RoundShield", "WickerBasket", "WalkStaff", "MapCase", "HipFlaps", "MalletBelt" }
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if name ~= part and not table.find(list, name) then table.insert(list, name) end end
	end
	local function drop(part, names) for _, name in names do local at = Catalog.Hides[part] and table.find(Catalog.Hides[part], name) if at then table.remove(Catalog.Hides[part], at) end end end
	for _, name in own do Catalog.Hides[name] = nil end
	local folk, round, bib = { "StoneFolkTunic", "StoneFolkTunicFront", "StoneFolkTunicBack" }, { "StoneRoundTunic", "StoneRoundTunicFront", "StoneRoundTunicBack" }, { "StoneCutterBib", "StoneCutterSkirt" }
	for _, list in Catalog.Hides do
		local function too(old, new) if table.find(list, old) then for _, name in new do if not table.find(list, name) then table.insert(list, name) end end end end
		too("RibShirt", { "StoneShortTee" }) too("StoneLongShirt", { "StoneWorkShirt" }) too("BoatJacket", folk) too("BoatJacket", round) too("WorkBib", bib)
		too("LinenApron", { "StoneWaistApron", "StoneApronBand" }) too("StoneLongClothFront", { "StoneElderClothFront" }) too("StoneLongClothBack", { "StoneElderClothBack" }) too("StoneThongBelt", { "StoneFlatBelt" })
		for _, s in { "R", "L" } do too("TeeSleeve" .. s, { "StoneShortTeeSleeve" .. s }) too("BoatSleeve" .. s, { "StoneFolkSleeve" .. s }) too("LongWrap" .. s, { "StoneTieSleeve" .. s }) too("PlateGuard" .. s, { "IronForearm" .. s }) too("StoneBalloonLong" .. s, { "StoneBalloonLeg" .. s }) end
		too("BlanketRoll", { "RoundShield", "WickerBasket", "WalkStaff", "MapCase" }) too("CaneTube", { "RoundShield", "WalkStaff", "MapCase" }) too("WoodCanteen", { "HipRoll" }) too("TogglePouch", { "ScrollBox" })
		too("PlaitBelt", { "PouchBelt", "MalletBelt", "HipFlaps" }) too("WoodWhistle", { "CordWhistle" }) too("WovenHat", { "FieldHat" }) too("NoseCloth", { "DustCloth" })
	end
	-- 60: as the Loop Jacket of 22, its whistle is made for the collar. 64: the same
	for _, name in { "StoneKnotTop", "StonePegJacket" } do add(name, Catalog.Hides.StoneLoopJacket) end
	drop("StonePegJacket", { "HeadbandNeck" }) -- the band lies inside the collar (HeadbandNeck, attribute Under)
	-- 61: the guard goes over a thin shirt and leaves neck band and high neck alone
	add("StoneLaceGuard", Catalog.Hides.StoneLoopJacket) drop("StoneLaceGuard", { "HeadbandNeck", "RibShirt", "StoneShortTee", "StoneHighNeck", "TeeSleeveR", "TeeSleeveL" })
	-- 62, 63: tunics are shirts: only over-pieces take them off; sash, narrow belt and waist apron stay
	for _, set in { folk, round } do
		add(set[1], Catalog.Hides.BoatJacket) add(set[2], Catalog.Hides.BoatJacketFront)
		for _, name in set do drop(name, folk) drop(name, round) drop(name, { "StoneWaistApron", "StoneApronBand", "StoneFlatBelt", "MistWaistWrap", "StoneLongShirt", "StoneWorkShirt" }) end
		add(set[2], { "StoneDropFront", "StoneDropBack", "StoneLongClothFront", "StoneLongClothBack", "StoneElderClothFront", "StoneElderClothBack", "StoneCutterSkirt", "StoneCutterBib" })
	end
	add("StoneWaistApron", Catalog.Hides.LinenApron) add("StoneApronBand", Catalog.Hides.ApronBow) drop("StoneWaistApron", { "StoneApronBand" }) drop("StoneApronBand", { "StoneWaistApron" })
	-- 63: the cloak as the Hooded Cape, but only its right side; made for the tunic, and the staff hangs over it
	add("StoneSideCloak", Catalog.Hides.StoneCape) drop("StoneSideCloak", round) drop("StoneSideCloak", { "WalkStaff" })
	add("StoneSideCloakArmR", Catalog.Hides.StoneCapeArmR) add("StoneSideCloakArmR", { "PlainSleeveR", "NightSleeveR", "LongWrapR", "StoneTieSleeveR", "StoneShortTeeSleeveR", "StoneFolkSleeveR", "IronForearmR", "PlateGuardR", "ArmGuardR", "BracerR", "LaceGuardR", "SplintGuardR", "MistPinArmR" })
	add("StoneSideCloakHang", { "ThighPouch", "ThighKit", "ThighCase", "CargoPocketR", "WorkPouchR", "HakamaR", "HakamaL", "DuskLegR", "DuskLegL", "SkirtShortR", "PanelR", "PetalSkirtR", "SkirtFrontR", "SkirtFrontL", "SkirtBack", "SplitSkirtFront", "SplitSkirtBack", "SkirtBand", "BoatSashEnds", "StoneDropFront", "StoneDropBack", "StoneLongClothFront", "StoneLongClothBack", "StoneElderClothFront", "StoneElderClothBack", "HipFlaps", "StoneFolkTunicFront", "StoneFolkTunicBack" })
	-- 64
	add("StoneElderClothFront", Catalog.Hides.StoneLongClothFront)
	-- 65: as the leather apron of Sand 53
	add("StoneCutterBib", Catalog.Hides.WorkBib) add("StoneCutterSkirt", Catalog.Hides.WorkBibSkirt)
	for _, name in bib do drop(name, bib) drop(name, { "MalletBelt" }) end
	add("StoneWorkShirt", Catalog.Hides.StoneLongShirt)
	for _, s in { "R", "L" } do
		add("StoneLaceBoot" .. s, Catalog.Hides["PlainBoot" .. s])
		add("PlainSleeve" .. s, { "HalfGlove" .. s, "LongGlove" .. s, "NightGlove" .. s }) -- these gloves come through the loose sleeve; Work Gloves go over it
		add("StoneTieSleeve" .. s, { "SleeveLong" .. s, "FitSleeve" .. s, "NightSleeve" .. s, "PlainSleeve" .. s, "MistStripeSleeve" .. s, "PlateGuard" .. s, "IronForearm" .. s })
		add("IronForearm" .. s, { "Bracer" .. s, "ArmGuard" .. s, "StripeWrap" .. s, "CordWrap" .. s, "ForeWrap" .. s })
		drop("LongWrap" .. s, { "IronForearm" .. s }) -- made to lie over the bandage
	end
	-- accessories
	add("IronForearmL", { "StoneBangleL" })
	for _, name in { "WorkGloveL", "LongGloveL", "HalfGloveL", "NightGloveL" } do add(name, { "StoneBeadsL" }) end
	add("FieldHat", Catalog.Hides.WovenHat)
	for _, name in { "StoneToggleJacket", "StoneLoopJacket", "StoneKnotTop", "StonePegJacket", "StoneShoulderWrap", "StoneHighNeck", "PegJacket", "HighVest", "HighRobe", "TideCoat", "FunnelTop", "SplitCoat", "TieJacket" } do add(name, { "DustCloth" }) end
	add("PouchBelt", Catalog.Hides.CapsuleBelt) add("PouchBelt", { "MalletBelt", "HipFlaps" })
	for _, name in { "MalletBelt", "HipFlaps" } do add(name, { "RingCoil", "PlaitBelt", "CapsuleBelt", "ToolBelt", "TubeBelt" }) end
	add("MalletBelt", { "MediCase", "TwinPouches" })
	add("ScrollBox", { "TogglePouch", "RopeSack", "HornPouch", "DrawBag", "BackPouch", "WrapRoll" }) add("HipRoll", Catalog.Hides.CloakRoll or {})
	for _, name in { "RoundShield", "WalkStaff", "MapCase" } do add(name, { "CrossStraps", "RingStrap" }) end
	add("WickerBasket", Catalog.Hides.FramePack)
end
]==]

local LOOKS = [==[
		{ "knottop", "Knotted Top", false, { top = "onesleeve$", legs = "balloon$", over = "knottop$", belt = { "waistwrap$", "bark" }, feet = { "boundcuff$", "loam" }, arms = "longglovel$", band = { "band_ties$", "night" }, a_neck = "acc_neck_cordwhistle", a_hip = "acc_hip_pouchbelt", a_back = "acc_back_roundshield" } }, -- KuraiStoneSet15: Stone 60
		{ "laceguard", "Laced Guard", false, { top = "shorttee$", legs = { "balloon$", "mustard" }, over = "laceguard$", belt = "flatbelt$", feet = { "boundcuff$", "night" }, arms = "longwrap$", band = { "band_neck$", "night" }, a_hands = "acc_hands_ironforearm", a_hip = "acc_hip_hipgourd", a_legs = "acc_legs_hipflaps" } }, -- KuraiStoneSet15: Stone 61
		{ "townsfolk", "Folk Tunic", false, { top = "folktunic$", legs = { "balloonlong$", "loam" }, belt = "waistapron$", feet = { "strawthong", "loam" }, arms = "tiesleeves$", a_head = "acc_head_headscarf", a_back = "acc_back_wickerbasket" } }, -- KuraiStoneSet15: Stone 62
		{ "sidecloak", "Side Cloak", false, { top = "roundtunic$", legs = { "shortgather$", "tan" }, over = "sidecloak$", belt = "waistwrap$", feet = { "boundcuff$", "loam" }, arms = "longglovel$", band = { "band_ties$", "night" }, a_back = "acc_back_walkstaff", a_hip = "acc_hip_hiproll" } }, -- KuraiStoneSet15: Stone 63
		{ "elder", "Peg Jacket", false, { top = "oddsleeves$", legs = { "balloonlong$", "loam" }, over = "pegjacket$", belt = "elderclothes$", feet = "opensandal$", band = { "band_neck$", "night" }, a_hands = "acc_hands_stonebeads", a_hip = "acc_hip_scrollbox", a_back = "acc_back_mapcase" } }, -- KuraiStoneSet15: Stone 64
		{ "craftsfolk", "Stonecutter", false, { top = "workshirt$", legs = { "shortgather$", "maroon" }, belt = "cutterapron$", feet = "laceboot$", a_head = { "acc_head_headscarf", "mustard" }, a_hands = { "acc_hands_work", "loam" }, a_face = "acc_face_dustcloth", a_hip = { "acc_hip_drawbag", "burlap" }, a_legs = "acc_legs_malletbelt" } }, -- KuraiStoneSet15: Stone 65
]==]

local SMALL = { "StoneShortTee", "StoneShortTeeSleeve", "StoneFlatBelt", "StoneTieSleeve", "StoneApronBand", "StoneWorkShirt", "CordWhistle", "IronForearm", "StoneBeads", "PouchBelt", "HipRoll", "ScrollBox", "MapCase", "HipFlaps", "MalletBelt", "WalkStaff" }
local LARGE = { "StoneFolkTunicFront", "StoneFolkTunicBack", "StoneFolkSleeve", "StoneWaistApron", "StoneSideCloakArm", "StoneSideCloakHang", "StoneRoundTunicFront", "StoneRoundTunicBack", "StoneElderClothFront", "StoneElderClothBack", "StoneCutterBib", "StoneCutterSkirt", "StoneLaceBoot", "StoneBalloonLeg", "FieldHat", "DustCloth", "RoundShield", "WickerBasket" }
local function words(list) local t = {} for _, n in list do table.insert(t, n .. " = true, ") end return table.concat(t) end

return function(catalog, far)
	assert(not string.find(catalog, "KuraiStoneSet15", 1, true) and not string.find(far, "KuraiStoneSet15", 1, true), "already in")
	catalog = once(catalog, '\ncut("Cloud", {\n', "\n" .. PIECES .. 'cut("Cloud", {\n')
	catalog = once(catalog, "\n-- rogues only\n", "\n" .. GEAR .. "-- rogues only\n")
	catalog = once(catalog, "\n-- KuraiStoneSet14: the vest a new chunin gets.", "\n" .. RULES .. "-- KuraiStoneSet14: the vest a new chunin gets.")
	catalog = once(catalog, '\t\t{ "boulder_slate", "Slate Vest"', LOOKS .. '\t\t{ "boulder_slate", "Slate Vest"')
	far = once(far, "local SMALL = { ", "-- KuraiStoneSet15 2026-12-26: SMALL StoneShortTee to WalkStaff, LARGE StoneFolkTunicFront to WickerBasket\nlocal SMALL = { " .. words(SMALL))
	far = once(far, "local LARGE = { ", "local LARGE = { " .. words(LARGE))
	return catalog, far
end
