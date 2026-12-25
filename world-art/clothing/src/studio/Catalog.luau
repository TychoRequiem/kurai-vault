-- KuraiClothing 2026-12-22. The one list of all clothes: villages, pieces, looks, who may wear what. Data only.
-- New model: replace the accessory in ReplicatedStorage.KuraiWardrobeNet.Kit under the same name. New piece: one add{} line.
local Catalog = {}
local Outfits = script.Parent.Outfits
local function rgb(r, g, b) return Color3.new(r, g, b) end
local function mul(c, k) return Color3.new(math.min(c.R * k, 1), math.min(c.G * k, 1), math.min(c.B * k, 1)) end

Catalog.Slots = {
	{ Id = "top", Name = "Shirt", Optional = false }, { Id = "legs", Name = "Trousers", Optional = false },
	{ Id = "over", Name = "Over it", Optional = true }, { Id = "feet", Name = "Feet", Optional = true },
	{ Id = "belt", Name = "Belt", Optional = true }, { Id = "arms", Name = "Arms", Optional = true },
	{ Id = "band", Name = "Headband", Optional = true }, { Id = "mask", Name = "Mask", Optional = true },
}

-- rank 0 = student. Special Jounin and up wear the same flak: nothing changes after Chunin.
Catalog.Ranks = {
	["Academy Student"] = 0, Genin = 1, Chunin = 2, Chuunin = 2, ["Special Jounin"] = 3, ["Special Jonin"] = 3,
	Jounin = 4, Jonin = 4, Anbu = 3, Advisor = 5, Council = 5,
}
Catalog.FLAK, Catalog.GENIN = 2, 1

-- Set = the approved outfit; Cloth/Legs = swatch colours of the drawn shirt and trousers
Catalog.Villages = {
	Leaf = { Set = "fighter_leaf", Vest = rgb(.57, .60, .50), Guard = rgb(.49, .52, .42), Band = rgb(.39, .43, .38), Wrap = rgb(.87, .84, .77), Cloth = rgb(.27, .29, .27), Legs = rgb(.25, .27, .27) },
	Sand = { Set = "fighter_sand", Vest = rgb(.74, .68, .57), Guard = rgb(.62, .56, .44), Band = rgb(.53, .46, .38), Wrap = rgb(.90, .86, .77), Cloth = rgb(.43, .36, .27), Legs = rgb(.32, .27, .22) },
	Mist = { Set = "fighter_mist", Vest = rgb(.54, .64, .74), Guard = rgb(.45, .55, .63), Band = rgb(.34, .41, .48), Wrap = rgb(.86, .87, .87), Cloth = rgb(.23, .27, .31), Legs = rgb(.24, .27, .30) },
	Cloud = { Set = "fighter_storm", Vest = rgb(.61, .64, .68), Guard = rgb(.45, .47, .50), Band = rgb(.31, .33, .35), Wrap = rgb(.84, .83, .83), Cloth = rgb(.20, .20, .23), Legs = rgb(.19, .20, .22) },
	Stone = { Set = "fighter_stone", Vest = rgb(.62, .53, .47), Guard = rgb(.51, .43, .38), Band = rgb(.42, .34, .31), Wrap = rgb(.82, .78, .71), Cloth = rgb(.30, .25, .22), Legs = rgb(.24, .21, .18) },
	Whirlpool = { Set = "fighter_whirl", Vest = rgb(.61, .47, .46), Guard = rgb(.50, .38, .36), Band = rgb(.41, .31, .29), Wrap = rgb(.84, .81, .76), Cloth = rgb(.29, .24, .24), Legs = rgb(.24, .22, .22) },
	Snow = { Set = "fighter_snow", Vest = rgb(.77, .83, .88), Guard = rgb(.59, .65, .70), Band = rgb(.40, .46, .52), Wrap = rgb(.91, .91, .91), Cloth = rgb(.34, .37, .40), Legs = rgb(.28, .31, .33) },
	Waterfall = { Set = "fighter_falls", Vest = rgb(.52, .61, .58), Guard = rgb(.41, .50, .48), Band = rgb(.32, .40, .38), Wrap = rgb(.84, .83, .79), Cloth = rgb(.25, .29, .28), Legs = rgb(.24, .27, .27) },
}

-- colour lists. A tint multiplies the light base texture of a part; a drawn shirt starts at white.
local MUTED = { { "ash", rgb(.55, .55, .54) }, { "earth", rgb(.56, .47, .37) }, { "moss", rgb(.46, .51, .40) }, { "slate", rgb(.42, .49, .57) }, { "clay", rgb(.53, .42, .39) }, { "night", rgb(.30, .31, .34) } }
local WRAPS = { { "bone", rgb(.87, .84, .77) }, { "ash", rgb(.66, .65, .63) }, { "dust", rgb(.72, .62, .49) }, { "night", rgb(.40, .40, .42) } }
local function own(tint, more, swatch)
	local list = { { Id = "own", Tint = tint, Dab = mul(tint, swatch or .7) } }
	for _, c in more or {} do table.insert(list, { Id = c[1], Tint = c[2], Dab = mul(c[2], swatch or .7) }) end
	return list
end
local function uniform(tint) -- village flak: only shades of the village colour
	return { { Id = "own", Tint = tint, Dab = mul(tint, .7) }, { Id = "dark", Tint = mul(tint, .78), Dab = mul(tint, .54) }, { Id = "pale", Tint = tint:Lerp(rgb(.8, .8, .78), .35), Dab = mul(tint:Lerp(rgb(.8, .8, .78), .35), .7) } }
end
-- Over = tint of the cloth layer (sleeves, trouser legs) on top of the drawn shirt or trousers
local function layer(c)
	local g = .3 * c.R + .59 * c.G + .11 * c.B
	return mul(c:Lerp(Color3.new(g, g, g), .45), .5 * (g / .283) ^ .45 / g)
end
local function drawn(dab, over)
	over = over or layer(dab)
	local list = {}
	for _, c in { { "own", rgb(1, 1, 1) }, { "dark", rgb(.74, .74, .76) }, { "cool", rgb(.80, .87, .97) }, { "warm", rgb(.98, .87, .76) } } do
		table.insert(list, { Id = c[1], Tint = c[2], Dab = Color3.new(dab.R * c[2].R, dab.G * c[2].G, dab.B * c[2].B), Over = Color3.new(over.R * c[2].R, over.G * c[2].G, over.B * c[2].B) })
	end
	return list
end

-- trousers: the drawn colours, and two that go with every shirt
local function trousers(dab, over)
	local list = drawn(dab, over)
	table.insert(list, { Id = "navy", Tint = rgb(.62, .70, .92), Dab = rgb(.18, .22, .31), Over = rgb(.27, .30, .37) })
	table.insert(list, { Id = "charcoal", Tint = rgb(.68, .68, .70), Dab = rgb(.19, .19, .20), Over = rgb(.31, .31, .33) })
	return list
end
local function loose(first) -- long loose trousers: the cloth layer carries the colour
	local list = { first }
	for _, c in { { "navy", rgb(.27, .30, .37) }, { "charcoal", rgb(.31, .31, .33) }, { "earth", rgb(.50, .41, .32) }, { "moss", rgb(.39, .43, .34) }, { "ash", rgb(.56, .56, .55) } } do
		if c[1] ~= first.Id then table.insert(list, { Id = c[1], Tint = rgb(.7, .7, .72), Dab = mul(c[2], .7), Over = c[2] }) end
	end
	return list
end
local DARKS = { { "navy", rgb(.29, .32, .39) }, { "earth", rgb(.48, .40, .32) }, { "moss", rgb(.40, .45, .35) }, { "ash", rgb(.60, .60, .58) } }

local pieces, byId = {}, {}
Catalog.Pieces, Catalog.ById = pieces, byId
-- Need: nil = everyone, "Genin", "Chunin", "Anbu", "Medic" or "Rogue". Village: only that village.
local function add(p)
	assert(not byId[p.Id], p.Id)
	p.Kit = p.Kit or {}
	local set = p.Set and Outfits:FindFirstChild(p.Set)
	if set then
		local cloth = set:FindFirstChildOfClass(p.Slot == "top" and "Shirt" or "Pants")
		p[p.Slot == "top" and "Shirt" or "Pants"] = cloth and (p.Slot == "top" and cloth.ShirtTemplate or cloth.PantsTemplate) or ""
	end
	table.insert(pieces, p)
	byId[p.Id] = p
end

for name, v in Catalog.Villages do
	local key = "." .. string.lower(name)
	add{ Id = "shirt" .. key, Slot = "top", Name = "Field Shirt", Village = name, Set = v.Set, Kit = { "SleeveR", "SleeveL" }, Colours = drawn(v.Cloth) }
	add{ Id = "legs" .. key, Slot = "legs", Name = "Field Trousers", Village = name, Set = v.Set, Kit = { "TrouserR", "TrouserL" }, Colours = trousers(v.Legs) }
	add{ Id = "long" .. key, Slot = "legs", Name = "Loose Trousers", Village = name, Set = "training", Kit = { "LongLegR", "LongLegL" }, Colours = loose({ Id = "own", Tint = rgb(.7, .7, .72), Dab = mul(v.Guard, .62), Over = mul(v.Guard:Lerp(rgb(.46, .46, .45), .4), .84) }) }
	add{ Id = "jacket" .. key, Slot = "over", Name = "Short Jacket", Village = name, Kit = { "ShortJacket" }, Colours = own(v.Guard:Lerp(rgb(.50, .50, .48), .35), MUTED) }
	add{ Id = "flak" .. key, Slot = "over", Name = "Flak Vest", Village = name, Need = "Chunin", Kit = { "Vest" }, Colours = uniform(v.Vest) }
	add{ Id = "guards" .. key, Slot = "arms", Name = "Arm Guards", Village = name, Kit = { "ArmGuardR", "ArmGuardL" }, Colours = uniform(v.Guard) }
	add{ Id = "guard1" .. key, Slot = "arms", Name = "Left Guard", Village = name, Kit = { "ArmGuardL" }, Colours = uniform(v.Guard) }
	for id, b in { head = { "Forehead Band", "Head" }, neck = { "Neck Band", "Neck" }, waist = { "Waist Band", "Waist" }, larm = { "Left Arm Band", "ArmL" }, rarm = { "Right Arm Band", "ArmR" } } do
		add{ Id = "band_" .. id .. key, Slot = "band", Name = b[1], Village = name, Need = "Genin", Kit = { "Headband" .. b[2] }, Colours = own(v.Band, { { "night", rgb(.27, .28, .31) }, { "clay", rgb(.50, .36, .33) } }) }
	end
end
add{ Id = "shirt_school", Slot = "top", Name = "School Shirt", Set = "student", Kit = { "SleeveShortR", "SleeveShortL" }, Colours = drawn(rgb(.44, .40, .31), rgb(.60, .585, .54)) }
add{ Id = "legs_school", Slot = "legs", Name = "Trousers", Set = "student", Kit = { "TrouserShortR", "TrouserShortL" }, Colours = trousers(rgb(.26, .27, .28)) }
add{ Id = "shirt_train", Slot = "top", Name = "Training Shirt", Set = "training", Kit = { "SleeveShortR", "SleeveShortL" }, Colours = drawn(rgb(.51, .51, .50), rgb(.76, .75, .73)) }
add{ Id = "legs_train", Slot = "legs", Name = "Training Legs", Set = "training", Kit = { "TrouserR", "TrouserL" }, Colours = trousers(rgb(.27, .27, .28)) }
add{ Id = "legs_long", Slot = "legs", Name = "Long Trousers", Set = "training", Kit = { "LongLegR", "LongLegL" }, Colours = loose({ Id = "charcoal", Tint = rgb(.7, .7, .72), Dab = rgb(.22, .22, .23), Over = rgb(.31, .31, .33) }) }
add{ Id = "collar", Slot = "over", Name = "High Collar", Kit = { "Collar" }, Colours = own(rgb(.49, .48, .46), MUTED) }
add{ Id = "wraps", Slot = "feet", Name = "Shin Wraps", Kit = { "BootsR", "BootsL" }, Colours = own(rgb(.87, .84, .77), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
add{ Id = "tape", Slot = "feet", Name = "Taped Shins", Kit = { "ShinTapeR", "ShinTapeL" }, Colours = own(rgb(.38, .38, .40), DARKS) }
add{ Id = "sandals", Slot = "feet", Name = "Sandals", Kit = { "SandalR", "SandalL" }, Colours = own(rgb(.42, .42, .43), { WRAPS[1], WRAPS[3] }) }
add{ Id = "belt", Slot = "belt", Name = "Belt", Kit = { "Belt" }, Colours = own(rgb(1, 1, 1), { { "dark", rgb(.68, .66, .65) } }, .42) }
add{ Id = "belt_pouch", Slot = "belt", Name = "Belt & Pouch", Kit = { "Belt", "ThighPouch" }, Colours = own(rgb(1, 1, 1), { { "dark", rgb(.68, .66, .65) } }, .42) }
add{ Id = "sash", Slot = "belt", Name = "Cloth Sash", Kit = { "Sash" }, Colours = own(rgb(.48, .41, .34), MUTED) }
add{ Id = "armwraps", Slot = "arms", Name = "Arm Wraps", Kit = { "ArmWrapR", "ArmWrapL" }, Colours = own(rgb(.86, .83, .78), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
add{ Id = "armwrap1", Slot = "arms", Name = "Right Wrap", Kit = { "ArmWrapR" }, Colours = own(rgb(.86, .83, .78), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
add{ Id = "sash_wide", Slot = "belt", Name = "Wide Sash", Kit = { "WideSash" }, Colours = own(rgb(.45, .38, .33), MUTED) }
add{ Id = "panels", Slot = "belt", Name = "Sash & Panels", Kit = { "Sash", "PanelR", "PanelL" }, Colours = own(rgb(.46, .42, .37), MUTED) }
-- the cut that belongs to a village: one piece each
for name, c in {
	Leaf = { "Hooded Vest", { "LapelVest", "Hood" }, rgb(.43, .45, .39) }, Sand = { "Shoulder Cloth", { "Shawl" }, rgb(.74, .65, .50) }, Mist = { "High Coat", { "HighCoat" }, rgb(.46, .55, .64) },
	Cloud = { "Half Wrap", { "HalfWrap" }, rgb(.60, .63, .68) }, Stone = { "Lapel Vest", { "LapelVest" }, rgb(.56, .46, .39) }, Whirlpool = { "Lapel Vest", { "LapelVest" }, rgb(.55, .42, .41) },
	Snow = { "High Coat", { "HighCoat" }, rgb(.70, .76, .82) }, Waterfall = { "Half Wrap", { "HalfWrap" }, rgb(.46, .56, .52) },
} do
	add{ Id = "cut." .. string.lower(name), Slot = "over", Name = c[1], Village = name, Kit = c[2], Colours = own(c[3], { MUTED[2], MUTED[4], MUTED[6] }) }
end
-- second cut of a village: loose sleeves (Sand), one long and one short sleeve (Stone, Whirlpool)
local PLAIN = "rbxassetid://101284193682044"
for name, c in { Sand = rgb(.72, .63, .49), Cloud = rgb(.62, .62, .61), Waterfall = rgb(.50, .57, .53) } do
	local list = {}
	for _, x in { { "own", c }, { "ash", rgb(.60, .59, .57) }, { "earth", rgb(.56, .46, .36) }, { "slate", rgb(.42, .49, .57) } } do table.insert(list, { Id = x[1], Tint = x[2], Dab = mul(x[2], .8), Over = x[2] }) end
	add{ Id = "loose." .. string.lower(name), Slot = "top", Name = "Loose Shirt", Village = name, Shirt = PLAIN, Kit = { "RobeSleeveR", "RobeSleeveL" }, Colours = list }
end
for name, c in { Stone = rgb(.38, .31, .27), Whirlpool = rgb(.40, .31, .30) } do
	local dyed = drawn(mul(c, .8), c)
	for _, x in dyed do x.Tint = mul(x.Over, 1.55) end
	add{ Id = "onesleeve." .. string.lower(name), Slot = "top", Name = "One Sleeve", Village = name, Set = "training", Kit = { "SleeveR", "SleeveShortL" }, Colours = dyed }
end
add{ Id = "waistcloth", Slot = "belt", Name = "Waist Cloth", Kit = { "WideSash", "SkirtShortR", "SkirtShortL" }, Colours = own(rgb(.50, .43, .35), MUTED) }
-- Sand only
add{ Id = "shirt_desert", Slot = "top", Name = "Desert Shirt", Village = "Sand", Set = "desert", Kit = { "SleeveLongR", "SleeveLongL" }, Colours = drawn(rgb(.56, .49, .38), rgb(.80, .78, .73)) }
add{ Id = "legs_desert", Slot = "legs", Name = "Desert Legs", Village = "Sand", Set = "desert", Kit = { "TrouserR", "TrouserL" }, Colours = drawn(rgb(.45, .39, .30)) }
add{ Id = "coat_desert", Slot = "over", Name = "Desert Coat", Village = "Sand", Kit = { "Coat", "CoatTailR", "CoatTailL", "Scarf" }, Colours = own(rgb(.70, .63, .53), { MUTED[2], MUTED[5] }) }
-- medics and the elite guard
add{ Id = "shirt_medic", Slot = "top", Name = "Medic Shirt", Need = "Medic", Set = "medic", Kit = { "SleeveLongR", "SleeveLongL" }, Colours = drawn(rgb(.32, .38, .35), rgb(.90, .89, .86)) }
add{ Id = "legs_medic", Slot = "legs", Name = "Medic Trousers", Need = "Medic", Set = "medic", Kit = { "TrouserR", "TrouserL" }, Colours = drawn(rgb(.29, .30, .31)) }
add{ Id = "coat_medic", Slot = "over", Name = "Medic Coat", Need = "Medic", Kit = { "Coat", "CoatTailR", "CoatTailL" }, Colours = own(rgb(.94, .93, .90), { { "ash", rgb(.72, .72, .71) } }, .8) }
add{ Id = "shirt_guard", Slot = "top", Name = "Dark Underlay", Need = "Anbu", Set = "guard", Colours = drawn(rgb(.19, .19, .21)) }
add{ Id = "legs_guard", Slot = "legs", Name = "Dark Trousers", Need = "Anbu", Set = "guard", Kit = { "TrouserR", "TrouserL" }, Colours = drawn(rgb(.20, .21, .23)) }
add{ Id = "armor_guard", Slot = "over", Name = "Chest Armour", Need = "Anbu", Kit = { "ChestArmor" }, Colours = own(rgb(.73, .76, .80), { { "dark", rgb(.46, .48, .52) } }) }
for name, v in Catalog.Villages do
	add{ Id = "armor." .. string.lower(name), Slot = "over", Name = "Village Armour", Village = name, Need = "Anbu", Kit = { "ChestArmor" }, Colours = uniform(v.Vest:Lerp(rgb(.70, .72, .75), .35)) }
end
add{ Id = "guards_dark", Slot = "arms", Name = "Steel Guards", Need = "Anbu", Kit = { "ArmGuardR", "ArmGuardL" }, Colours = own(rgb(.60, .63, .67), { { "dark", rgb(.42, .44, .48) } }) }
-- porcelain masks: the tint colours the painted strokes
for id, name in { fox = "Fox Mask", cat = "Cat Mask", hawk = "Hawk Mask", wolf = "Wolf Mask", bear = "Bear Mask", hare = "Hare Mask" } do
	add{ Id = "mask_" .. id, Slot = "mask", Name = name, Need = "Anbu", Kit = { "Mask" .. string.upper(string.sub(id, 1, 1)) .. string.sub(id, 2) }, Colours = own(rgb(.62, .10, .085), { { "ink", rgb(.10, .10, .11) }, { "blue", rgb(.12, .24, .42) }, { "green", rgb(.14, .32, .20) } }, 1) }
end
-- rogues only
add{ Id = "shirt_road", Slot = "top", Name = "Road Shirt", Need = "Rogue", Set = "wanderer", Kit = { "SleeveLongR", "SleeveLongL" }, Colours = drawn(rgb(.36, .34, .32), rgb(.47, .45, .45)) }
add{ Id = "legs_road", Slot = "legs", Name = "Road Trousers", Need = "Rogue", Set = "wanderer", Kit = { "TrouserR", "TrouserL" }, Colours = drawn(rgb(.23, .22, .24)) }
add{ Id = "cloak_road", Slot = "over", Name = "Road Cloak", Need = "Rogue", Kit = { "Cloak", "CoatTailR", "CoatTailL" }, Colours = own(rgb(.47, .46, .48), { MUTED[2], MUTED[6] }) }
add{ Id = "coat_road", Slot = "over", Name = "Open Coat", Need = "Rogue", Kit = { "OpenCoat" }, Colours = own(rgb(.36, .35, .37), { MUTED[2], MUTED[3], MUTED[5] }) }
add{ Id = "coat_strap", Slot = "over", Name = "Coat & Strap", Need = "Rogue", Kit = { "OpenCoat", "RoadStrap" }, Fixed = { RoadStrap = rgb(1, 1, 1) }, Colours = own(rgb(.36, .35, .37), { MUTED[2], MUTED[3], MUTED[5] }) }
add{ Id = "strap_road", Slot = "over", Name = "Road Strap", Need = "Rogue", Kit = { "RoadStrap" }, Colours = own(rgb(1, 1, 1), { { "dark", rgb(.68, .66, .65) } }, .42) }
add{ Id = "wrap_road", Slot = "over", Name = "Torn Wrap", Need = "Rogue", Kit = { "HalfWrap" }, Colours = own(rgb(.48, .42, .38), { MUTED[3], MUTED[5], MUTED[6] }) }
add{ Id = "pad_road", Slot = "arms", Name = "Shoulder Pad", Need = "Rogue", Kit = { "PadSleeveR" }, Colours = own(rgb(.46, .43, .40), { MUTED[3], MUTED[6] }) }
add{ Id = "pad_wrap", Slot = "arms", Name = "Pad & Wrap", Need = "Rogue", Kit = { "PadSleeveR", "ArmWrapL" }, Fixed = { ArmWrapL = rgb(.66, .63, .58) }, Colours = own(rgb(.46, .43, .40), { MUTED[3], MUTED[6] }) }

local order = {}
for i, s in Catalog.Slots do order[s.Id] = i end
table.sort(pieces, function(a, b)
	if a.Slot ~= b.Slot then return order[a.Slot] < order[b.Slot] end
	if (a.Village ~= nil) ~= (b.Village ~= nil) then return a.Village ~= nil end
	return a.Id < b.Id
end)

-- a worn part that hides others while both are on
Catalog.Hides = {
	Cloak = { "Sash", "Belt", "HeadbandNeck" },
	MaskFox = { "HeadbandHead" }, MaskCat = { "HeadbandHead" }, MaskHawk = { "HeadbandHead" }, MaskWolf = { "HeadbandHead" }, MaskBear = { "HeadbandHead" }, MaskHare = { "HeadbandHead" },
	Scarf = { "HeadbandNeck" }, CoatTailR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR" }, CoatTailL = { "TrouserL", "TrouserShortL", "LongLegL" },
	LongLegR = { "BootsR", "ShinTapeR" }, LongLegL = { "BootsL", "ShinTapeL" }, PanelR = { "ThighPouch" }, SkirtShortR = { "ThighPouch", "TrouserR", "TrouserShortR" }, SkirtShortL = { "TrouserL", "TrouserShortL" }, HighCoat = { "HeadbandNeck" }, Shawl = { "HeadbandNeck" }, Hood = { "HeadbandNeck" }, HeadbandWaist = { "WideSash" },
	ArmWrapR = { "SleeveLongR" }, ArmWrapL = { "SleeveLongL" }, ArmGuardR = { "SleeveLongR" }, ArmGuardL = { "SleeveLongL" },
}
-- nobody below Chunin ever gets one of these
Catalog.FlakParts = { Vest = true, ChestArmor = true, HalfVest = true, CropVest = true }

-- what a village does differently in the looks below. "$" = the village's own piece.
local OWN = {
	Sand = {
		patrol = { "Layered", { top = "loose$", legs = "long$", over = "cut$", feet = "sandals", belt = { "waistcloth", "clay" }, band = "band_head$" } },
		runner = { "Loose Shirt", { top = { "loose$", "earth" }, legs = { "legs_school", "charcoal" }, feet = { "wraps", "dust" }, belt = { "sash_wide", "ash" }, band = "band_neck$" } },
		flak_light = { "Loose Flak", { top = "loose$", legs = "long$", over = "flak$", feet = "sandals", belt = { "sash_wide", "clay" }, band = "band_head$" } },
		flak_sash = { "Waist Cloth Flak", { top = "shirt$", legs = { "legs$", "charcoal" }, over = "flak$", feet = { "wraps", "dust" }, belt = { "waistcloth", "earth" }, arms = "armwrap1", band = "band_larm$" } },
		elite = { nil, { mask = "mask_hawk" } },
	},
	Mist = {
		patrol = { "Banded Arms", { top = { "shirt_train", "cool" }, legs = { "legs_long", "charcoal" }, over = { "collar", "slate" }, feet = "sandals", belt = { "sash_wide", "night" }, arms = { "armwraps", "night" }, band = "band_waist$" } },
		runner = { "Dark High Coat", { top = "shirt_train", legs = { "legs_school", "navy" }, over = { "cut$", "night" }, feet = "tape", belt = "belt", arms = "armwraps", band = "band_head$" } },
		flak_light = { "Banded Flak", { top = { "shirt_train", "cool" }, legs = { "legs_long", "navy" }, over = "flak$", feet = "sandals", belt = "belt", arms = { "armwraps", "night" }, band = "band_head$" } },
		flak_sash = { "Slate Flak", { top = { "shirt$", "cool" }, legs = { "legs$", "navy" }, over = { "flak$", "pale" }, feet = { "tape", "navy" }, belt = { "waistcloth", "slate" }, arms = "guards$", band = "band_larm$" } },
		elite = { nil, { mask = { "mask_hare", "blue" } } },
	},
	Cloud = {
		patrol = { "One Shoulder", { top = "shirt_train", legs = { "legs_long", "ash" }, over = { "cut$", "night" }, feet = "sandals", belt = { "sash_wide", "night" }, arms = "guard1$", band = "band_waist$" } },
		runner = { "Light Shirt", { top = "loose$", legs = { "legs_school", "charcoal" }, feet = { "tape", "ash" }, belt = { "waistcloth", "night" }, arms = "armwrap1", band = "band_head$" } },
		flak_light = { "Light Flak", { top = "shirt_train", legs = { "legs_long", "ash" }, over = { "flak$", "pale" }, feet = "sandals", belt = { "sash_wide", "night" }, arms = "guard1$", band = "band_head$" } },
		flak_sash = { "Loose Flak", { top = "loose$", legs = { "legs$", "charcoal" }, over = { "flak$", "dark" }, feet = { "wraps", "ash" }, belt = "belt_pouch", band = "band_larm$" } },
		elite = { nil, { mask = { "mask_cat", "ink" } } },
	},
	Stone = {
		patrol = { "Heavy Lapels", { top = { "onesleeve$", "dark" }, legs = { "legs_long", "charcoal" }, over = { "cut$", "night" }, feet = "sandals", belt = { "waistcloth", "clay" }, band = "band_waist$" } },
		runner = { "One Sleeve", { top = "onesleeve$", legs = { "legs$", "charcoal" }, feet = { "wraps", "night" }, belt = { "sash_wide", "earth" }, arms = { "guard1$", "dark" }, band = "band_head$" } },
		flak_light = { "One Sleeve Flak", { top = "onesleeve$", legs = "long$", over = "flak$", feet = "sandals", belt = "belt", arms = "guard1$", band = "band_head$" } },
		flak_sash = { "Heavy Flak", { top = { "shirt$", "dark" }, legs = { "legs$", "charcoal" }, over = { "flak$", "dark" }, feet = { "wraps", "night" }, belt = { "waistcloth", "ash" }, arms = "guards$", band = "band_larm$" } },
		elite = { nil, { mask = { "mask_bear", "ink" } } },
	},
}
OWN.Snow, OWN.Waterfall, OWN.Whirlpool = OWN.Mist, OWN.Cloud, OWN.Stone

-- looks = ready-made combinations. Group: "Plain" (student, genin), "Flak" (chunin and up), "Anbu", "Medic", "Rogue"
function Catalog.Looks(village)
	local k = "." .. string.lower(village or "")
	local home = Catalog.Villages[village or ""] ~= nil
	local list = {}
	local function look(id, name, group, worn)
		local own = OWN[village or ""] and OWN[village][id]
		if own then
			name = own[1] or name
			if own[1] then worn = {} end
			for slot, v in own[2] do
				local piece, colour = v, nil
				if type(v) == "table" then piece, colour = v[1], v[2] end
				worn[slot] = { (string.gsub(piece, "%$", k)), colour or "own" }
			end
		end
		for slot, v in worn do worn[slot] = type(v) == "table" and { Id = v[1], Colour = v[2] } or { Id = v, Colour = "own" } end
		table.insert(list, { Id = id, Name = name, Group = group, Worn = worn })
	end
	if home then
		look("field", "Field", "Plain", { top = "shirt" .. k, legs = "legs" .. k, feet = "wraps", belt = "belt", arms = "armwrap1", band = "band_head" .. k })
		look("cut", Catalog.ById["cut" .. k].Name, "Plain", { top = { "shirt" .. k, "warm" }, legs = "long" .. k, over = "cut" .. k, feet = "sandals", belt = "belt_pouch", arms = "guard1" .. k, band = "band_larm" .. k })
		look("jacket", "Short Jacket", "Plain", { top = "shirt_train", legs = { "legs_long", "navy" }, over = "jacket" .. k, feet = "sandals", band = "band_head" .. k })
		look("patrol", "Patrol", "Plain", { top = { "shirt_school", "warm" }, legs = { "legs" .. k, "charcoal" }, over = { "jacket" .. k, "earth" }, feet = { "wraps", "night" }, arms = "armwrap1", band = "band_waist" .. k })
		look("panels", "Panels", "Plain", { top = { "shirt" .. k, "dark" }, legs = { "legs" .. k, "navy" }, feet = "tape", belt = { "panels", "ash" }, arms = "guard1" .. k, band = "band_head" .. k })
	end
	look("school", "Student", "Plain", { top = "shirt_school", legs = { "legs_school", "charcoal" }, over = "collar", feet = "wraps", belt = "belt", band = home and "band_head" .. k or nil })
	look("training", "Training", "Plain", { top = "shirt_train", legs = "legs_train", feet = { "wraps", "ash" }, belt = "sash", arms = "armwraps", band = home and "band_neck" .. k or nil })
	look("runner", "Runner", "Plain", { top = { "shirt_train", "dark" }, legs = { "legs_school", "navy" }, feet = { "tape", "navy" }, belt = { "sash_wide", "clay" }, arms = "armwrap1", band = home and "band_rarm" .. k or nil })
	if village == "Sand" then
		look("desert", "Desert", "Plain", { top = "shirt_desert", legs = "legs_desert", over = "coat_desert", feet = "wraps", belt = "sash", band = "band_head" .. k })
	end
	if home then
		look("flak", "Flak", "Flak", { top = "shirt" .. k, legs = "legs" .. k, over = "flak" .. k, feet = "wraps", belt = "belt_pouch", arms = "guards" .. k, band = "band_head" .. k })
		look("flak_light", "Light Flak", "Flak", { top = "shirt_train", legs = { "legs_school", "charcoal" }, over = "flak" .. k, feet = "tape", belt = "belt", arms = "armwraps", band = "band_larm" .. k })
		look("flak_dark", "Dark Flak", "Flak", { top = { "shirt" .. k, "dark" }, legs = { "legs_long", "charcoal" }, over = { "flak" .. k, "dark" }, feet = "sandals", belt = "belt_pouch", arms = "guard1" .. k, band = "band_head" .. k })
		look("flak_sash", "Sash Flak", "Flak", { top = "shirt" .. k, legs = { "legs" .. k, "navy" }, over = "flak" .. k, feet = "wraps", belt = "sash_wide", arms = "armwrap1", band = "band_larm" .. k })
		look("flak_panels", "Panel Flak", "Flak", { top = "shirt" .. k, legs = { "legs" .. k, "charcoal" }, over = { "flak" .. k, "pale" }, feet = { "tape", "navy" }, belt = { "panels", "night" }, arms = "guards" .. k, band = "band_head" .. k })
	end
	look("elite", "Elite Guard", "Anbu", { top = "shirt_guard", legs = "legs_guard", over = home and "armor" .. k or "armor_guard", feet = { "wraps", "night" }, belt = "belt", arms = home and "guards" .. k or "guards_dark", mask = "mask_fox" })
	look("medic", "Medic", "Medic", { top = "shirt_medic", legs = "legs_medic", over = "coat_medic", feet = "wraps", belt = "belt", band = home and "band_head" .. k or nil })
	look("road", "Road", "Rogue", { top = "shirt_road", legs = "legs_road", over = "cloak_road", feet = { "wraps", "night" } })
	look("road_coat", "Open Coat", "Rogue", { top = "shirt_road", legs = { "legs_long", "charcoal" }, over = "coat_strap", feet = "sandals", belt = "sash_wide" })
	look("road_light", "Light Road", "Rogue", { top = { "shirt_road", "dark" }, legs = "legs_train", over = "wrap_road", feet = { "tape", "earth" }, belt = "sash", arms = "armwrap1" })
	look("road_pad", "Shoulder Pad", "Rogue", { top = { "shirt_road", "warm" }, legs = { "legs_long", "earth" }, over = "strap_road", feet = "sandals", belt = { "panels", "night" }, arms = "pad_wrap" })
	return list
end

return Catalog