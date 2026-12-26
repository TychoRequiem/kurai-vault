-- KuraiCloudSet17 2026-12-26: patch that puts Cloud 25 to 30 and 66 to 70 in the Catalog and in KuraiClothFar. Use: Cloud17(catalogSource, farSource, { s26 = id, s28 = id, s29 = id }) -> new sources and the source of the module Catalog.CloudSet. The Catalog had 193,679 of the 200,000 characters a script may have in Studio, so Cloud has a module of its own
local function once(src, find, put)
	local a, b = string.find(src, find, 1, true)
	assert(a, "anchor missing: " .. string.sub(find, 1, 60))
	assert(not string.find(src, find, b + 1, true), "anchor twice: " .. string.sub(find, 1, 60))
	return string.sub(src, 1, a - 1) .. put .. string.sub(src, b + 1)
end

local PIECES = [==[
-- KuraiCloudSet17 2026-12-26: Cloud 25, vest over one shoulder. fit.cloud was the Fitted Flak: id and colour ids stay, no rank any more
local CLOUDBLACK, CLOUDWHITE, CLOUDGREY = Color3.fromHex("@BLACK"), Color3.fromHex("@WHITE"), Color3.fromHex("@GREY")
draft("Cloud", 25, {
	{ "fit", "Slant Vest", "over", Kit = { "CloudSlantVest" }, Dyes = "own=@WHITE dark=#505763 pale=@GREY night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "highneck", "High-Neck Top", "top", Shirt = "rbxassetid://72609492856776", Kit = { "StoneHighNeck" }, Dyes = "own=@BLACK grey=@SHIRT white=@WHITE wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "longglove", "Long Arm Sleeves", "arms", Kit = { "LongGloveR", "LongGloveL" }, Dyes = "own=@BLACK grey=@GREY wine=@WINE bark=#574b46 navy=#434b64" },
	{ "waistwrap", "Wound Sash", "belt", Kit = { "MistWaistWrap" }, Dyes = "own=@WINE white=@SASH night=@BLACK grey=@GREY pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "shortgather", "Short Gathered Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "SandGatherHip", "SandGatherLegShortR", "SandGatherLegShortL" }, Dyes = "own=@CHAR night=@BLACK grey=@GREY wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "shinguard", "Tied Shin Guards", "feet", Kit = { "CloudShinGuardR", "CloudShinGuardL", "MistPlainShinR", "MistPlainShinL", "MistCuffSandalR", "MistCuffSandalL", "SandFootR", "SandFootL" }, Fixed = { MistPlainShinR = CLOUDBLACK, MistPlainShinL = CLOUDBLACK, MistCuffSandalR = CLOUDBLACK, MistCuffSandalL = CLOUDBLACK }, Dyes = "own=@GREY slate=#5c5d62 night=@BLACK white=@WHITE" },
})
-- KuraiCloudSet17: Cloud 26, crossover top with a wine collar, rope belt whose ends move, pleated trousers that move with the legs. summit.cloud was the Mountain Kimono, tie.cloud the Side-Tie Tunic: ids and colour ids stay, both are this top, the shop shows summit.cloud
draft("Cloud", 26, {
	{ "summit", "Crossover Top", "over", Kit = { "CloudWrapTop" }, Dyes = "own=@WHITE grey=#8c96a2 storm=#505763 wheat=#b3a78e dusk=#6f6474 night=@BLACK pine=#4b5a49 navy=#434b64" },
	{ "tie", "Crossover Top", "over", Kit = { "CloudWrapTop" }, Dyes = "own=@WHITE grey=#8c96a2 storm=#505763 wheat=#b3a78e dusk=#6f6474" },
	{ "vneck", "V-Neck Undershirt", "top", Shirt = "rbxassetid://@S26", Kit = {}, Dyes = "own=@WHITE grey=@GREY night=@BLACK wine=@WINE bark=#574b46 navy=#434b64" },
	{ "ropebelt", "Rope Belt", "belt", Kit = { "CloudRopeBelt", "CloudRopeEnds" }, Dyes = "own=@WHITE straw=#c4b78f grey=@GREY wine=@WINE night=@BLACK" },
	{ "pleated", "Pleated Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "CloudPleatHip", "CloudPleatLegR", "CloudPleatLegL" }, Dyes = "own=@BLACK grey=@PLEAT char=@CHAR wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "stripearm", "Striped Forearms", "arms", Kit = { "CloudStripeArmR", "CloudStripeArmL" }, Dyes = "own=@WINE night=@BLACK slate=#505763 pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "opensandal", "Open Sandals", "feet", Kit = { "SandOpenSandalR", "SandOpenSandalL", "SandFootR", "SandFootL" }, Dyes = "own=@BLACK loam=#46403c bark=#574b46" },
})
byId["tie.cloud"].Old = true
-- KuraiCloudSet17: Cloud 27, cropped jacket with an ochre edge over a long tunic (two panels move as cloth), striped wrap. jacket.cloud was the Short Jacket: id and colour ids stay
draft("Cloud", 27, {
	{ "jacket", "Cropped Jacket", "over", Kit = { "CloudCropJacket", "CloudCropSleeveR", "CloudCropSleeveL" }, Dyes = "own=@BLACK ash=#77767a earth=#74624e moss=#5c6450 slate=#505763 clay=#7a5a44 night=#303136 white=@WHITE wine=@WINE navy=#434b64" },
	{ "longtunic", "Long Tunic", "top", Shirt = "rbxassetid://@S26", Kit = { "CloudLongTunic", "CloudLongTunicFront", "CloudLongTunicBack" }, Dyes = "own=@WHITE grey=@GREY night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "stripewrap", "Striped Wrap", "belt", Kit = { "CloudStripeWrap" }, Dyes = "own=@BLACK wine=@WINE slate=#505763 bark=#574b46 navy=#434b64" },
	{ "straightshort", "Straight Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "StraightHip", "StraightShortR", "StraightShortL" }, Dyes = "own=@TROU char=@CHAR night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "boundcuff", "Bound Cuff Sandals", "feet", Kit = { "MistCuffSandalR", "MistCuffSandalL", "SandFootR", "SandFootL", "SandShinWrapR", "SandShinWrapL" }, Fixed = { MistCuffSandalR = CLOUDBLACK, MistCuffSandalL = CLOUDBLACK }, Dyes = "own=@BAND night=@BLACK grey=@GREY wine=@WINE bark=#574b46" },
})
-- KuraiCloudSet17: Cloud 28, straight vest with a plaited rope over the chest (the rope stays white). flak.cloud was the Flak Vest from chunin, slopes.cloud the One-Shoulder Vest: ids and colour ids stay, no rank any more; the rank vest of Cloud is flakvest.cloud now (Catalog.RankVest); the shop shows flak.cloud
add{ Id = "flakvest.cloud", Slot = "over", Name = "Flak Vest", Village = "Cloud", Need = "Chunin", Kit = { "Vest" }, Colours = byId["flak.cloud"].Colours }
draft("Cloud", 28, {
	{ "flak", "Straight Vest", "over", Kit = { "CloudStraightVest", "CloudPlaitRope" }, Fixed = { CloudPlaitRope = CLOUDWHITE }, Dyes = "own=@GREY dark=#505763 pale=#b9bab9 storm=#5a6270 night=@BLACK wine=@WINE pine=#4b5a49 navy=#434b64" },
	{ "slopes", "Straight Vest", "over", Kit = { "CloudStraightVest", "CloudPlaitRope" }, Fixed = { CloudPlaitRope = CLOUDWHITE }, Dyes = "own=@GREY grey=#8c96a2 storm=#505763 wheat=#b3a78e dusk=#6f6474" },
	{ "tank", "Sleeveless Shirt", "top", Shirt = "rbxassetid://@S28", Kit = {}, Dyes = "own=@GREY white=@WHITE night=@BLACK wine=@WINE bark=#574b46 navy=#434b64" },
	{ "balloon", "Balloon Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "SandGatherHip", "StoneBalloonLegR", "StoneBalloonLegL" }, Dyes = "own=@BLACK white=@BALL char=@CHAR grey=@GREY wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "cordshin", "Corded Shin Wraps", "feet", Kit = { "CloudCordShinR", "CloudCordShinL", "MistCuffSandalR", "MistCuffSandalL", "SandFootR", "SandFootL" }, Fixed = { MistCuffSandalR = CLOUDBLACK, MistCuffSandalL = CLOUDBLACK }, Dyes = "own=@WHITE grey=@GREY wine=@WINE bark=#574b46" },
	{ "armguard", "Tied Forearm Guards", "arms", Kit = { "CloudArmGuardR", "CloudArmGuardL" }, Dyes = "own=@GREY slate=#5c5d62 night=@BLACK white=@WHITE" },
})
byId["slopes.cloud"].Old = true
-- KuraiCloudSet17: Cloud 29, short open jacket over a crossover tunic with a cord (two panels move as cloth). cut.cloud was the Half Wrap: id and colour ids stay
draft("Cloud", 29, {
	{ "cut", "Open Short Jacket", "over", Kit = { "CloudShortJacket", "CloudShortSleeveR", "CloudShortSleeveL" }, Dyes = "own=@WHITE earth=#74624e slate=#505763 night=#303136 grey=@GREY wine=@WINE pine=#4b5a49 navy=#434b64" },
	{ "crosstunic", "Crossover Tunic", "top", Shirt = "rbxassetid://@S29", Kit = { "CloudCrossTunic", "CloudCrossTunicFront", "CloudCrossTunicBack" }, Dyes = "own=@WINE grey=@GREY slate=#505763 night=@BLACK white=@WHITE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "longwrap", "Long Bandages", "arms", Kit = { "LongWrapR", "LongWrapL" }, Dyes = "own=@BLACK white=@BAND grey=@GREY wine=@WINE bark=#574b46" },
})
-- KuraiCloudSet17: Cloud 30, long sleeveless coat with a thin red edge, open in front and split behind (front and back move as cloth), narrow belt with a cord
draft("Cloud", 30, {
	{ "longcoat", "Long Split Coat", "over", Kit = { "CloudLongCoat", "CloudLongCoatFront", "CloudLongCoatBack" }, Dyes = "own=@BLACK slate=#505763 grey=@GREY white=@WHITE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "flatbelt", "Corded Belt", "belt", Kit = { "CloudFlatBelt" }, Dyes = "own=@BLACK slate=#505763 bark=#574b46 navy=#434b64" },
	{ "highshirt", "High-Collar Shirt", "top", Shirt = "rbxassetid://72609492856776", Kit = { "StoneHighNeck", "PlainSleeveR", "PlainSleeveL" }, Dyes = "own=@SHIRT white=@WHITE night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
})
-- KuraiCloudSet17: Cloud 66, sleeveless hooded top with a slanting front, striped arm sleeves, knee-length trousers
draft("Cloud", 66, {
	{ "hoodvest", "Hooded Vest", "over", Kit = { "CloudHoodVest" }, Dyes = "own=@WHITE grey=@GREY slate=#505763 night=@BLACK wine=@WINE pine=#4b5a49 navy=#434b64" },
	{ "stripesleeves", "Striped Arm Sleeves", "arms", Kit = { "CloudStripeSleeveR", "CloudStripeSleeveL" }, Dyes = "own=@WINE night=@BLACK slate=#505763 pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "wideshorts", "Knee-Length Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "WideHip", "WideShortR", "WideShortL" }, Dyes = "own=@SHORT char=@CHAR grey=@GREY night=@BLACK pine=#4b5a49 bark=#574b46 navy=#434b64" },
})
-- KuraiCloudSet17: Cloud 67, long tabard (front and back move as cloth) over a black shirt
draft("Cloud", 67, {
	{ "tabard", "Long Tabard", "over", Kit = { "CloudTabard", "CloudTabardFront", "CloudTabardBack" }, Dyes = "own=@GREY white=@WHITE slate=#505763 night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "nightsleeve", "Fitted High-Neck Shirt", "top", Shirt = "rbxassetid://72609492856776", Kit = { "StoneHighNeck", "NightSleeveR", "NightSleeveL" }, Dyes = "own=@BLACK grey=@SHIRT white=@WHITE wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "balloonlong", "Long Balloon Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "SandGatherHip", "StoneBalloonLongR", "StoneBalloonLongL" }, Dyes = "own=@BLACK char=@CHAR white=@BALL grey=@GREY wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
})
-- KuraiCloudSet17: Cloud 68, tea house server: crossed blouse, open waistcoat, long pleated skirt (front and back move as cloth, the drawn trousers under it have its colour), cloth shoes with socks. The blouse in char is the top of Cloud 70
draft("Cloud", 68, {
	{ "serverblouse", "Crossed Blouse", "top", Shirt = "rbxassetid://@S29", Kit = { "CloudServerBlouse", "CloudServerSleeveR", "CloudServerSleeveL" }, Dyes = "own=@STRAW char=@CHAR white=@WHITE grey=@GREY night=@BLACK wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "waistcoat", "Open Waistcoat", "over", Kit = { "CloudWaistcoat" }, Dyes = "own=@WINE slate=#505763 night=@BLACK grey=@GREY pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "pleatskirt", "Pleated Skirt", "legs", Pants = "rbxassetid://118881347112203", Kit = { "CloudPleatSkirtFront", "CloudPleatSkirtBack" }, Dyes = "own=@CHAR night=@BLACK grey=@GREY wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "clothshoes", "Cloth Shoes", "feet", Kit = { "CloudClothShoeR", "CloudClothShoeL" }, Dyes = "own=@BLACK wine=@WINE bark=#574b46 navy=#434b64" },
})
-- KuraiCloudSet17: Cloud 70, a night operative: soft cowl, skirt with pale openings (front and back move as cloth) on an ash belt, striped forearms and shins. Cloud 69 is made of pieces from above
draft("Cloud", 70, {
	{ "softcowl", "Soft Cowl", "over", Kit = { "DuneCowl" }, Dyes = "own=@BLACK char=@CHAR grey=@GREY white=@WHITE wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "slitskirt", "Open Skirt", "belt", Kit = { "CloudAshBelt", "CloudSlitSkirtFront", "CloudSlitSkirtBack" }, Fixed = { CloudAshBelt = CLOUDGREY }, Dyes = "own=@BLACK char=@CHAR slate=#505763 wine=@WINE pine=#4b5a49 bark=#574b46 navy=#434b64" },
	{ "ashbelt", "Ash Cord Belt", "belt", Kit = { "CloudAshBelt" }, Dyes = "own=@GREY white=@WHITE night=@BLACK wine=@WINE bark=#574b46" },
	{ "ashwrap", "Ash-Striped Forearms", "arms", Kit = { "CloudAshArmR", "CloudAshArmL" }, Dyes = "own=@CHAR night=@BLACK wine=@WINE pine=#4b5a49 navy=#434b64" },
	{ "ashcuff", "Ash-Striped Shins", "feet", Kit = { "CloudAshShinR", "CloudAshShinL", "MistCuffSandalR", "MistCuffSandalL", "SandFootR", "SandFootL" }, Fixed = { MistCuffSandalR = CLOUDBLACK, MistCuffSandalL = CLOUDBLACK }, Dyes = "own=@CHAR night=@BLACK wine=@WINE pine=#4b5a49 navy=#434b64" },
})
]==]
-- dyes, measured in the game light (note helper-clothing-import)
local INK = { BLACK = "#2b2b2e", WHITE = "#d0cfcb", GREY = "#96979a", WINE = "#5f4246", CHAR = "#444649", SHIRT = "#8a98a8", SASH = "#c6c9cf", PLEAT = "#98a4ab", TROU = "#8a98a8", BAND = "#c3c5ca", BALL = "#c6c9cf", SHORT = "#584349", STRAW = "#aba585" }

local GEAR = [==[
-- KuraiCloudSet17 2026-12-26: the accessories of drafts 25 to 30 and 66 to 69 (world-art/clothing/src/cloud_acc.py), for everyone
do
	local plain = rgb(1, 1, 1)
	DYE.cloudgrey = Color3.fromHex("#96979a")
	for _, id in { "band_ties.cloud", "acc_legs_togglepouch" } do
		local has = false
		for _, c in byId[id].Colours do has = has or c.Id == "night" end
		if not has then table.insert(byId[id].Colours, { Id = "night", Tint = DYE.night, Dab = DYE.night }) end
	end
	table.insert(byId["acc_legs_togglepouch"].Colours, { Id = "cloudgrey", Tint = DYE.cloudgrey, Dab = DYE.cloudgrey })
	gear("a_hands", { braidcuff = { "Plaited Cuff", { "BraidCuffL" }, "linen", Turn = -40, Fixed = { BraidCuffL = plain } } })
	gear("a_arms", {
		ironrings = { "Iron Arm Rings", { "IronRingR", "IronRingL" }, "linen", Fixed = { IronRingR = plain, IronRingL = plain } },
		shellplates = { "Shell Shoulder Plates", { "ShellPlateR", "ShellPlateL", "ShellStrap" }, "cloudgrey night chalk bark garnet", Fixed = { ShellStrap = DYE.night } },
	})
	gear("a_neck", { ringpendant = { "Brass Ring Pendant", { "RingPendant" }, "linen", Fixed = { RingPendant = plain } } })
	gear("a_hair", { cordbow = { "Cord Bow", { "CordBow" }, "garnet night linen navy", Turn = 180 }, cordpin = { "Corded Hair Pin", { "CordPin" }, "linen", Turn = 150, Fixed = { CordPin = plain } } })
	gear("a_head", { inkhat = { "Black Straw Hat", { "InkHat" }, "garnet night linen navy" } })
	gear("a_hip", {
		lacquerflask = { "Lacquered Flask", { "LacquerFlask" }, "linen", Turn = 180, Fixed = { LacquerFlask = plain } },
		lacecincher = { "Laced Broad Belt", { "LaceCincher" }, "night bark loam tar hide" },
		paperlantern = { "Paper Lantern", { "PaperLantern" }, "night bark loam", Turn = 180 },
		teapot = { "Clay Teapot", { "ClayTeapot" }, "night bark loam", Turn = 180 },
		platebelt = { "Iron Plate Belt", { "IronPlateBelt" }, "night bark loam tar hide" },
		writeboard = { "Writing Board", { "WriteBoard" }, "night bark loam", Turn = 180 },
	})
	gear("a_legs", { spintop = { "Spinning Top", { "SpinTop" }, "linen", Turn = 180, Fixed = { SpinTop = plain } }, lacquerbottle = { "Lacquered Bottle", { "LacquerBottle" }, "linen", Turn = 180, Fixed = { LacquerBottle = plain } } })
	gear("a_back", {
		handdrum = { "Hand Drum", { "HandDrum" }, "loam bark night", Turn = 180 }, teatray = { "Tea Tray", { "TeaTray" }, "night bark loam", Turn = 180 },
		bundlebag = { "Cloth Bundle", { "BundleBag" }, "chalk flax garnet night navy", Turn = 180 }, creampack = { "Soft Rucksack", { "CreamPack" }, "flax chalk garnet night pine navy", Turn = 180 },
	})
end
]==]

local RULES = [==[
-- KuraiCloudSet17 2026-12-26: Cloud 25 to 30 and 66 to 70 with their accessories follow the older pieces of their kind
do
	local function add(part, names)
		local list = Catalog.Hides[part] or {}
		Catalog.Hides[part] = list
		for _, name in names do if name ~= part and not table.find(list, name) then table.insert(list, name) end end
	end
	local function drop(part, names) for _, name in names do local at = Catalog.Hides[part] and table.find(Catalog.Hides[part], name) if at then table.remove(Catalog.Hides[part], at) end end end
	for part in table.clone(Catalog.Hides) do if string.find(part, "^Cloud") then Catalog.Hides[part] = nil end end
	for _, name in { "LacquerFlask", "LaceCincher", "HandDrum", "RingPendant", "BundleBag", "PaperLantern", "InkHat", "SpinTop", "CreamPack", "WriteBoard", "CordPin", "ClayTeapot", "TeaTray", "ShellStrap", "IronPlateBelt", "LacquerBottle", "CordBow", "BraidCuffL", "IronRingR", "IronRingL", "ShellPlateR", "ShellPlateL" } do Catalog.Hides[name] = nil end
	local tunics = { "CloudLongTunic", "CloudLongTunicFront", "CloudLongTunicBack", "CloudCrossTunic", "CloudCrossTunicFront", "CloudCrossTunicBack" }
	local folk = { "StoneFolkTunic", "StoneFolkTunicFront", "StoneFolkTunicBack", "StoneRoundTunic", "StoneRoundTunicFront", "StoneRoundTunicBack" }
	local skirt, long, backs = { "CloudSlitSkirtFront", "CloudSlitSkirtBack" }, { "CloudPleatSkirtFront", "CloudPleatSkirtBack" }, { "HandDrum", "TeaTray", "BundleBag", "CreamPack" }
	local panels = {}
	for _, t in { tunics, folk } do for _, name in t do if string.find(name, "Front$") or string.find(name, "Back$") then table.insert(panels, name) end end end
	for _, list in Catalog.Hides do
		local function too(old, new) if table.find(list, old) then for _, name in new do if not table.find(list, name) then table.insert(list, name) end end end end
		too("StoneFolkTunic", { "CloudLongTunic", "CloudCrossTunic" }) too("StoneFolkTunicFront", { "CloudLongTunicFront", "CloudCrossTunicFront" }) too("StoneFolkTunicBack", { "CloudLongTunicBack", "CloudCrossTunicBack" }) too("CrossTop", { "CloudServerBlouse" })
		too("StoneFlatBelt", { "CloudRopeBelt", "CloudRopeEnds", "CloudStripeWrap", "CloudFlatBelt", "CloudAshBelt" }) too("StoneLongClothFront", { "CloudSlitSkirtFront" }) too("StoneLongClothBack", { "CloudSlitSkirtBack" }) too("HalfSkirtFront", { "CloudPleatSkirtFront" }) too("HalfSkirtBack", { "CloudPleatSkirtBack" }) too("DuskHip", { "CloudPleatHip" })
		for _, s in { "R", "L" } do
			too("DuskLeg" .. s, { "CloudPleatLeg" .. s }) too("SandShinWrap" .. s, { "CloudShinGuard" .. s, "CloudAshShin" .. s, "CloudCordShin" .. s }) too("LongWrap" .. s, { "CloudStripeArm" .. s, "CloudStripeSleeve" .. s, "CloudAshArm" .. s }) too("PlateGuard" .. s, { "CloudArmGuard" .. s })
			too("BoatSleeve" .. s, { "CloudServerSleeve" .. s }) too("LamedPauldron" .. s, { "ShellPlate" .. s, "ShellStrap" })
		end
		too("BronzeRingL", { "IronRingL" }) too("WoodCanteen", { "LacquerFlask", "WriteBoard", "ClayTeapot" }) too("HornPouch", { "PaperLantern", "SpinTop", "LacquerBottle" }) too("RoundShield", backs) too("PouchBelt", { "IronPlateBelt", "LaceCincher" }) too("FieldHat", { "InkHat" }) too("BonePin", { "CordPin", "CordBow" }) too("PebbleNecklace", { "RingPendant" }) too("StoneBangleL", { "BraidCuffL" })
	end
	for part, list in table.clone(Catalog.Hides) do if table.find(list, "BronzeRingL") and string.sub(part, -1) == "L" then add(string.sub(part, 1, -2) .. "R", { "IronRingR" }) end end
	-- garments over the chest
	add("CloudSlantVest", Catalog.Hides.StoneLaceGuard)
	add("CloudWrapTop", Catalog.Hides.StoneLoopJacket) drop("CloudWrapTop", { "HeadbandNeck" })
	for _, name in { "CloudStraightVest", "CloudTabard" } do add(name, Catalog.Hides.StoneLoopJacket) drop(name, { "HeadbandNeck", "StoneHighNeck" }) end
	for _, name in { "CloudCropJacket", "CloudShortJacket", "CloudWaistcoat" } do
		add(name, Catalog.Hides.StoneLoopJacket) drop(name, tunics) drop(name, folk) drop(name, { "BoatJacket", "BoatJacketFront", "BoatJacketBack", "SplitCoat", "SplitCoatFront", "SplitCoatBack", "StoneHighNeck", "StoneLongShirt", "StoneWorkShirt", "StoneShortTee", "RibShirt", "CrossTop", "CloudServerBlouse", "RingPendant", "PebbleNecklace" })
	end
	drop("CloudWaistcoat", { "HeadbandNeck" })
	for _, s in { "R", "L" } do for _, name in { "CloudCropSleeve", "CloudShortSleeve" } do add(name .. s, Catalog.Hides["StoneCapeArm" .. s]) add(name .. s, { "StoneShortTeeSleeve" .. s, "StoneFolkSleeve" .. s, "CloudServerSleeve" .. s, "IronRing" .. s }) end end
	add("CloudCropSleeveL", { "BronzeRingL" }) add("CloudShortSleeveL", { "BronzeRingL" })
	add("CloudPlaitRope", { "SteelPlateR", "SteelPlateL", "LeatherPauldron", "RollPadR", "RollPadL", "ShoulderCape", "LeafMantle", "SlabGuard", "LayerShoulder", "LamedPauldronR", "LamedPauldronL", "RoundCapR", "PadSleeveR", "TwinPlatesR", "LayerPlatesR", "IronLayers", "RingStrap", "CrossStraps", "BuckleStrap", "ArmScroll", "StrawCape", "StrawCapR", "StrawCapL", "ShellPlateR", "ShellPlateL", "ShellStrap", "HandDrum", "TeaTray", "RoundShield", "MapCase", "WalkStaff", "BundleBag" })
	add("CloudLongCoat", Catalog.Hides.StoneOpenVest) add("CloudLongCoat", { "HeadbandNeck", "Collar", "HoodDown", "Cowl", "Muffler", "NeckWarmer", "ScarfRing", "ScarfTails", "Kerchief", "RopeCollar", "Neckerchief", "WoolShawl", "DrapeShawl", "Shawl", "ScaleCollar", "FleeceMantle", "NapeCloth", "RingCloth" }) add("CloudLongCoatFront", Catalog.Hides.StoneOpenVestFront)
	for _, name in { "CloudLongCoat", "CloudLongCoatFront" } do drop(name, { "CloudPleatHip", "CloudPleatLegR", "CloudPleatLegL", "CloudFlatBelt", "PaperLantern", "DuskHip", "DuskLegR", "DuskLegL" }) add(name, skirt) add(name, long) add(name, panels) end
	add("CloudHoodVest", Catalog.Hides.StoneToggleJacket) add("CloudHoodVest", { "CloudRopeBelt", "CloudRopeEnds", "CloudStripeWrap", "CloudFlatBelt", "CloudAshBelt", "StoneFlatBelt" }) add("CloudHoodVest", skirt) drop("CloudHoodVest", { "SpinTop", "CreamPack" })
	add("CloudTabardFront", Catalog.Hides.StoneLongClothFront) add("CloudTabardFront", { "StoneDropFront", "StoneDropBack", "StoneLongClothFront", "StoneLongClothBack", "StoneElderClothFront", "StoneElderClothBack", "StoneWaistApron", "LinenApron", "SkirtFrontR", "SkirtFrontL", "SkirtBack", "SplitSkirtFront", "SplitSkirtBack", "StoneCutterBib", "StoneCutterSkirt", "WorkBib", "WorkBibSkirt", "LongBib", "LongBibSkirt" }) add("CloudTabardFront", skirt) add("CloudTabardFront", long) add("CloudTabardFront", panels)
	-- tunics and blouse are shirts: only over-pieces take them off
	for i = 1, 4, 3 do add(tunics[i], Catalog.Hides.StoneFolkTunic) add(tunics[i + 1], Catalog.Hides.StoneFolkTunicFront) end
	for _, name in tunics do drop(name, tunics) drop(name, { "CloudStripeWrap", "CloudFlatBelt", "CloudAshBelt", "CloudRopeBelt" }) end
	-- skirts
	for _, set in { skirt, long } do add(set[1], Catalog.Hides.StoneLongClothFront) add(set[1], { "StoneDropFront", "StoneDropBack" }) add(set[1], panels) end
	add(long[1], skirt) add(long[1], { "StoneLongClothFront", "StoneLongClothBack", "StoneElderClothFront", "StoneElderClothBack", "CloudRopeEnds", "ShinGuardR", "ShinGuardL", "IronShinR", "IronShinL", "KneePadR", "KneePadL" })
	for _, set in { skirt, long } do for _, name in set do drop(name, set) end end
	drop(skirt[1], long) add(skirt[1], { "CloudPleatLegR", "CloudPleatLegL" })
	for _, name in { "CloudRopeBelt", "CloudStripeWrap", "CloudFlatBelt", "CloudAshBelt" } do add(name, Catalog.Hides.StoneThongBelt) end
	for _, s in { "R", "L" } do
		add("CloudPleatLeg" .. s, Catalog.Hides["DuskLeg" .. s] or {}) add("CloudPleatLeg" .. s, { "CloudShinGuard" .. s }) add("StoneBalloonLong" .. s, { "CloudShinGuard" .. s }) add("CloudClothShoe" .. s, Catalog.Hides["PlainBoot" .. s])
		for _, name in { "CloudStripeArm", "CloudStripeSleeve", "CloudAshArm" } do add(name .. s, Catalog.Hides["LongWrap" .. s]) drop(name .. s, { "CloudServerSleeve" .. s }) end
		add("PlainSleeve" .. s, { "CloudArmGuard" .. s, "CloudStripeSleeve" .. s, "CloudStripeArm" .. s, "CloudAshArm" .. s }) add("CloudArmGuard" .. s, { "Bracer" .. s, "ArmGuard" .. s, "StripeWrap" .. s, "CordWrap" .. s, "ForeWrap" .. s })
	end
	add("CloudArmGuardL", { "BraidCuffL", "StoneBangleL" })
	drop("DuneCowl", { "CloudServerBlouse" }) for i = 1, 4, 3 do drop(tunics[i], { "RingPendant" }) end -- the cowl is made to lie over the blouse (70), the pendant over the tunic (29)
	-- accessories
	add("InkHat", Catalog.Hides.FieldHat) add("IronPlateBelt", Catalog.Hides.PouchBelt) add("LaceCincher", Catalog.Hides.PouchBelt) drop("IronPlateBelt", { "LacquerBottle" }) add("CreamPack", Catalog.Hides.FramePack) drop("CreamPack", { "SpinTop" }) add("BundleBag", Catalog.Hides.FramePack)
	for _, name in { "HandDrum", "TeaTray" } do add(name, { "CrossStraps", "RingStrap" }) end
	add("ShellStrap", { "BuckleStrap", "CrossStraps", "RingStrap", "HandDrum", "TeaTray", "RoundShield", "MapCase", "WalkStaff", "BundleBag" })
end
]==]

local OWNLOOKS = [==[
-- KuraiCloudSet17 2026-12-26: Cloud alone, the Waterfall keeps its own; flakvest = the rank vest
OWN.Cloud = table.clone(OWN.Cloud)
OWN.Cloud.jacket = { "Cropped Jacket", { top = "longtunic$", legs = "straightshort$", over = "jacket$", belt = "stripewrap$", feet = "boundcuff$", band = { "band_ties$", "night" }, a_legs = { "acc_legs_togglepouch", "cloudgrey" } } } -- Cloud 27; was "Short Jacket"
OWN.Cloud.cut = { "Open Short Jacket", { top = "crosstunic$", legs = "shortgather$", over = "cut$", feet = "boundcuff$", arms = "longwrap$", band = { "band_ties$", "night" }, a_neck = { "acc_neck_ringpendant", "linen" }, a_back = { "acc_back_bundlebag", "chalk" } } } -- Cloud 29; was "Half Wrap"
OWN.Cloud.flak_light = { "Light Flak", { top = "shirt_train", legs = { "legs_long", "ash" }, over = { "flakvest$", "pale" }, feet = "sandals", belt = { "sash_wide", "night" }, arms = "guard1$", band = "band_head$" } }
OWN.Cloud.flak_sash = { "Loose Flak", { top = "loose$", legs = { "legs$", "charcoal" }, over = { "flakvest$", "dark" }, feet = { "wraps", "ash" }, belt = "belt_pouch", band = "band_larm$" } }
]==]

local LOOKS = [==[
{
		{ "summit", "Crossover Top", false, { top = "vneck$", legs = "pleated$", over = "summit$", belt = "ropebelt$", feet = "opensandal$", arms = "stripearm$", band = { "band_neck$", "night" }, a_hair = "acc_hair_cordbow" }, Start = true }, -- KuraiCloudSet17: Cloud 26; was "Mountain Kimono"
		{ "evening", "Evening Wrap", false, { top = { "vneck$", "grey" }, legs = { "pleated$", "char" }, over = { "summit$", "storm" }, belt = { "waistwrap$", "white" }, feet = "opensandal$", arms = "longwrap$", band = "band_bow$" }, Start = true }, -- KuraiCloudSet17: was "Evening"
		{ "flak_fit", "Slant Vest", false, { top = "highneck$", legs = "shortgather$", over = "fit$", belt = "waistwrap$", feet = "shinguard$", arms = "longglove$", band = { "band_ties$", "night" }, a_hands = "acc_hands_braidcuff", a_hip = "acc_hip_lacquerflask", a_legs = { "acc_legs_togglepouch", "night" } }, Start = true }, -- KuraiCloudSet17: Cloud 25; was "Fitted Flak" from chunin, now for everyone
		{ "slopes", "Straight Vest", false, { top = "tank$", legs = "balloon$", over = "flak$", belt = { "waistwrap$", "night" }, feet = "cordshin$", arms = "armguard$", band = { "band_ties$", "night" }, a_arms = "acc_arms_ironrings", a_hip = "acc_hip_lacecincher" }, Start = true }, -- KuraiCloudSet17: Cloud 28; was "One Shoulder Vest"
		{ "slopes_storm", "Storm Vest", "Male", { top = "shirt$", legs = { "legs$", "charcoal" }, over = { "flak$", "storm" }, belt = { "sash", "slate" }, feet = { "tape", "ash" }, arms = "guard1$", band = "band_larm$" } },
		{ "longcoat", "Long Split Coat", false, { top = "highshirt$", legs = { "pleated$", "grey" }, over = "longcoat$", belt = "flatbelt$", feet = "opensandal$", band = { "band_ties$", "night" }, a_hands = { "acc_hands_work", "night" }, a_hip = "acc_hip_paperlantern" } }, -- KuraiCloudSet17: Cloud 30
		{ "hoodvest", "Hooded Vest", false, { top = "vneck$", legs = "wideshorts$", over = "hoodvest$", feet = "shinguard$", arms = "stripesleeves$", band = { "band_ties$", "night" }, a_legs = "acc_legs_spintop", a_back = "acc_back_creampack" } }, -- KuraiCloudSet17: Cloud 66
		{ "tabard", "Long Tabard", false, { top = "nightsleeve$", legs = "balloonlong$", over = "tabard$", belt = "waistwrap$", feet = "opensandal$", arms = { "armguard$", "slate" }, band = { "band_neck$", "night" }, a_hip = "acc_hip_writeboard" } }, -- KuraiCloudSet17: Cloud 67
		{ "townsfolk", "Tea House", false, { top = "serverblouse$", legs = "pleatskirt$", over = "waistcoat$", belt = { "waistwrap$", "white" }, feet = "clothshoes$", a_hair = "acc_hair_cordpin", a_hip = "acc_hip_teapot", a_back = "acc_back_teatray" } }, -- KuraiCloudSet17: Cloud 68
		{ "shellplates", "Shell Plates", false, { top = "highneck$", legs = { "balloon$", "white" }, belt = "waistwrap$", feet = { "boundcuff$", "night" }, arms = "armguard$", band = { "band_ties$", "night" }, a_arms = "acc_arms_shellplates", a_hip = "acc_hip_platebelt", a_legs = "acc_legs_lacquerbottle" } }, -- KuraiCloudSet17: Cloud 69
		{ "nightcowl", "Night Cowl", false, { top = { "serverblouse$", "char" }, legs = "shortgather$", over = "softcowl$", belt = "slitskirt$", feet = "ashcuff$", arms = "ashwrap$", a_head = { "acc_head_headscarf", "night" }, a_face = { "acc_face_cloth", "coal" } } }, -- KuraiCloudSet17: Cloud 70
}]==]

local SMALL = { "CloudShinGuard", "CloudCordShin", "CloudAshShin", "CloudStripeArm", "CloudAshArm", "CloudArmGuard", "CloudPleatHip", "CloudRopeEnds", "CloudFlatBelt", "CloudAshBelt", "CloudServerBlouse", "LacquerFlask", "RingPendant", "PaperLantern", "SpinTop", "WriteBoard", "CordPin", "ClayTeapot", "ShellStrap", "LacquerBottle", "CordBow", "BraidCuff", "IronRing", "IronPlateBelt" }
local LARGE = { "CloudRopeBelt", "CloudStripeWrap", "CloudStripeSleeve", "CloudPleatLegR", "CloudPleatLegL", "CloudPleatLeg", "CloudCropSleeve", "CloudShortSleeve", "CloudServerSleeve", "CloudLongTunicFront", "CloudLongTunicBack", "CloudCrossTunicFront", "CloudCrossTunicBack", "CloudLongCoatFront", "CloudLongCoatBack", "CloudTabardFront", "CloudTabardBack", "CloudPleatSkirtFront", "CloudPleatSkirtBack", "CloudSlitSkirtFront", "CloudSlitSkirtBack", "CloudClothShoe", "CloudPlaitRope", "ShellPlate", "LaceCincher", "HandDrum", "TeaTray", "BundleBag", "CreamPack", "InkHat" }
local function words(list) local t = {} for _, n in list do table.insert(t, n .. " = true, ") end return table.concat(t) end

return function(catalog, far, shirts)
	assert(not string.find(catalog, "KuraiCloudSet17", 1, true) and not string.find(far, "KuraiCloudSet17", 1, true), "already in")
	local pieces = string.gsub(PIECES, "@(%u%d*%u*)", function(k)
		local v = k == "S26" and shirts.s26 or k == "S28" and shirts.s28 or k == "S29" and shirts.s29 or INK[k]
		return assert(v, "no value for " .. k)
	end)
	local module = "-- KuraiCloudSet17 2026-12-26: everything of Cloud 25 to 30 and 66 to 70 for the Catalog (its parent), which is close to the size limit of a script. Data and rules only; the Catalog calls the parts in the right order\n"
		.. "local CloudSet = {}\n\nfunction CloudSet.Pieces(add, draft, byId)\n" .. pieces .. "end\n\nfunction CloudSet.Gear(byId, gear, DYE, rgb)\n" .. GEAR .. "end\n\nfunction CloudSet.Rules(Catalog)\n" .. RULES .. "end\n\nfunction CloudSet.Own(OWN)\n" .. OWNLOOKS .. "end\n\nCloudSet.Looks = " .. LOOKS .. "\n\nreturn CloudSet\n"
	-- after the loop that gives every village its own side-tie tunic and fitted flak: their ids must be there to take over
	catalog = once(catalog, '\ngear("a_hair", {\n\tribbon = ', "\n-- KuraiCloudSet17 2026-12-26: Cloud 25 to 30 and 66 to 70 have a module of their own, script.CloudSet: pieces, accessories, hide rules and looks\nlocal CloudSet = require(script.CloudSet)\nCloudSet.Pieces(add, draft, byId)\n" .. 'gear("a_hair", {\n\tribbon = ')
	catalog = once(catalog, "\n-- rogues only\n", "\nCloudSet.Gear(byId, gear, DYE, rgb) -- KuraiCloudSet17\n-- rogues only\n")
	catalog = once(catalog, "\n-- KuraiStoneSet14: the vest a new chunin gets.", "\nCloudSet.Rules(Catalog) -- KuraiCloudSet17\n-- KuraiStoneSet14: the vest a new chunin gets.")
	catalog = once(catalog, "\n-- KuraiMistSet10 2026-12-26: the looks of Mist with its new vest and coat;", "\nCloudSet.Own(OWN) -- KuraiCloudSet17: Cloud alone, the Waterfall keeps its own\n-- KuraiMistSet10 2026-12-26: the looks of Mist with its new vest and coat;")
	local a = string.find(catalog, '\tCloud = {\n\t\t{ "summit", "Mountain Kimono"', 1, true)
	local b = a and select(2, string.find(catalog, '\n\t},\n}\n', a, true))
	assert(a and b, "looks of Cloud not found")
	catalog = string.sub(catalog, 1, a - 1) .. "\tCloud = CloudSet.Looks, -- KuraiCloudSet17\n}\n" .. string.sub(catalog, b + 1)
	far = once(far, "local SMALL = { ", "-- KuraiCloudSet17 2026-12-26: SMALL CloudShinGuard to IronPlateBelt, LARGE CloudRopeBelt to InkHat\nlocal SMALL = { " .. words(SMALL))
	far = once(far, "local LARGE = { ", "local LARGE = { " .. words(LARGE))
	return catalog, far, module
end
