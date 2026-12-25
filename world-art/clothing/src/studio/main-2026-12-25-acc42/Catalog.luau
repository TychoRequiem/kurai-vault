-- KuraiClothing 2026-12-22. The one list of all clothes: villages, pieces, looks, who may wear what. Data only.
-- New model: replace the accessory in ReplicatedStorage.KuraiWardrobeNet.Kit under the same name. New piece: one add{} line.
local Catalog = {}
local Outfits = script.Parent.Outfits
local function rgb(r, g, b) return Color3.new(r, g, b) end
local function mul(c, k) return Color3.new(math.min(c.R * k, 1), math.min(c.G * k, 1), math.min(c.B * k, 1)) end

-- KuraiAccessories 2026-12-23: Page = the second page of the clothing screen, Back = the character turns round. Saves without these slots stay valid.
Catalog.Slots = {
	{ Id = "top", Name = "Shirt", Optional = false }, { Id = "legs", Name = "Trousers", Optional = false },
	{ Id = "over", Name = "Over it", Optional = true }, { Id = "feet", Name = "Feet", Optional = true },
	{ Id = "belt", Name = "Belt", Optional = true }, { Id = "arms", Name = "Arms", Optional = true },
	{ Id = "band", Name = "Headband", Optional = true }, { Id = "mask", Name = "Mask", Optional = true },
	{ Id = "a_head", Name = "Head", Optional = true, Page = "Accessories" }, { Id = "a_hair", Name = "Hair", Optional = true, Page = "Accessories" },
	{ Id = "a_eyes", Name = "Eyes & Ears", Optional = true, Page = "Accessories" }, { Id = "a_face", Name = "Face", Optional = true, Page = "Accessories" },
	{ Id = "a_neck", Name = "Neck", Optional = true, Page = "Accessories" }, { Id = "a_arms", Name = "Shoulders", Optional = true, Page = "Accessories" },
	{ Id = "a_hands", Name = "Hands", Optional = true, Page = "Accessories" }, { Id = "a_back", Name = "Back", Optional = true, Page = "Accessories", Back = true },
	{ Id = "a_hip", Name = "Hips", Optional = true, Page = "Accessories" }, { Id = "a_legs", Name = "Leg gear", Optional = true, Page = "Accessories" },
}

-- rank 0 = student. Special Jounin and up wear the same flak: nothing changes after Chunin.
Catalog.Ranks = {
	["Academy Student"] = 0, Genin = 1, Chunin = 2, Chuunin = 2, ["Special Jounin"] = 3, ["Special Jonin"] = 3,
	Jounin = 4, Jonin = 4, Anbu = 3, Advisor = 5, Council = 5,
}
Catalog.FLAK, Catalog.GENIN = 2, 1

-- Set = the approved outfit; Cloth/Legs = swatch colours of the drawn shirt and trousers
Catalog.Villages = {
	Leaf = { Set = "fighter_leaf", Vest = rgb(.57, .60, .50), Guard = rgb(.49, .52, .42), Band = rgb(.29, .33, .44), Wrap = rgb(.87, .84, .77), Cloth = rgb(.27, .29, .27), Legs = rgb(.25, .27, .27) },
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
-- Need: nil = everyone, "Genin", "Chunin", "Jonin", "Anbu", "Medic" or "Rogue". Village: only that village.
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

-- KuraiAccessories 2026-12-23. For everybody, mixed freely; one per place. DYE = worn plant and earth dyes, HIDE = leathers. The first colour is the one it starts with.
local DYE = {
	madder = rgb(.40, .17, .13), indigo = rgb(.17, .22, .33), moss = rgb(.25, .29, .18), ochre = rgb(.52, .37, .17), walnut = rgb(.28, .20, .14), linen = rgb(.62, .56, .45),
	slate = rgb(.33, .38, .42), coal = rgb(.15, .15, .17), plum = rgb(.29, .17, .24), teal = rgb(.17, .31, .30), fog = rgb(.55, .57, .58), clay = rgb(.48, .28, .20),
	hide = rgb(.33, .28, .24), tan = rgb(.47, .35, .23), tar = rgb(.18, .16, .15), oxblood = rgb(.31, .15, .13), olive = rgb(.27, .27, .19),
	ink = rgb(.10, .10, .11), red = rgb(.50, .13, .10), blue = rgb(.14, .24, .40), green = rgb(.16, .30, .20), gold = rgb(.55, .38, .14), wool = rgb(.78, .76, .73), dun = rgb(.44, .39, .34), khaki = rgb(.42, .41, .35), ash = rgb(.34, .34, .35), -- KuraiAcc46
	natural = rgb(.70, .70, .68), army = rgb(.40, .43, .33), -- KuraiAcc42
}
local function dyes(words)
	local list = {}
	for word in string.gmatch(words, "%a+") do table.insert(list, { Id = word, Tint = DYE[word], Dab = DYE[word] }) end
	return list
end
local function gear(slot, list)
	for id, p in list do
		add{ Id = "acc_" .. string.sub(slot, 3) .. "_" .. id, Slot = slot, Name = p[1], Kit = p[2], Colours = dyes(p[3]), Need = p.Need, Turn = p.Turn, Gender = p.Gender, Fixed = p.Fixed }
	end
end
gear("a_head", {
	hood = { "Hood", { "HoodUp" }, "indigo moss coal ochre plum linen slate" }, cowl = { "Cowl", { "Cowl" }, "coal madder indigo walnut linen teal moss" },
	circlet = { "Cord Circlet", { "CordCirclet" }, "madder linen indigo coal ochre teal" }, straw = { "Straw Hat", { "StrawHat" }, "slate madder coal moss linen", Need = "Rogue" },
})
gear("a_hair", {
	fox = { "Fox Side Mask", { "SideFox" }, "red ink blue green gold" }, hawk = { "Hawk Side Mask", { "SideHawk" }, "blue red ink green gold" }, wolf = { "Wolf Side Mask", { "SideWolf" }, "green ink red blue gold" },
	sticks = { "Hair Sticks", { "HairSticks" }, "walnut madder coal teal ochre", Turn = 150 }, flower = { "Flower Pin", { "FlowerPin" }, "plum madder linen indigo ochre", Turn = 40 }, feather = { "Feather Pin", { "FeatherPin" }, "slate walnut linen madder coal", Turn = -70 },
})
gear("a_eyes", {
	goggles = { "Goggles", { "GogglesUp" }, "walnut tar tan moss oxblood" }, glasses = { "Round Glasses", { "RoundGlasses" }, "hide tar oxblood" },
	visor = { "Slit Visor", { "SlitVisor" }, "madder indigo coal ochre teal" }, patch = { "Eyepatch", { "Eyepatch" }, "tar hide oxblood tan" },
})
gear("a_face", {
	cloth = { "Face Cloth", { "HalfMask" }, "teal coal indigo madder linen moss walnut" }, jaw = { "Jaw Wraps", { "JawWrap" }, "linen fog ochre coal walnut" },
	steel = { "Steel Mask", { "SteelMask" }, "tar hide oxblood tan" }, fangs = { "Fang Mask", { "FangMask" }, "madder coal indigo green gold" }, filter = { "Filter Mask", { "FilterMask" }, "hide tar tan olive oxblood" },
})
gear("a_neck", {
	muffler = { "Muffler", { "Muffler" }, "ochre madder indigo moss linen coal plum" }, kerchief = { "Kerchief", { "Kerchief" }, "madder indigo moss ochre teal coal" }, scarf = { "Long Scarf", { "ScarfRing", "ScarfTails" }, "teal madder linen indigo coal ochre moss", Turn = 180 },
	rope = { "Rope Collar", { "RopeCollar" }, "linen ochre walnut madder coal" }, beads = { "Prayer Beads", { "BeadNecklace" }, "walnut coal madder teal linen" }, tusks = { "Fang Necklace", { "FangNecklace" }, "madder coal indigo moss" }, stone = { "Stone Necklace", { "StoneNecklace" }, "teal clay fog plum moss" },
})
gear("a_arms", {
	steel = { "Steel Shoulders", { "SteelPlateR", "SteelPlateL" }, "hide tar oxblood olive" }, leather = { "Leather Shoulder", { "LeatherPauldron" }, "hide tar tan oxblood olive" }, rolls = { "Rolled Pads", { "RollPadR", "RollPadL" }, "moss ochre slate madder linen coal" },
	scrolls = { "Arm Scrolls", { "ArmScroll" }, "slate madder ochre moss plum" }, cape = { "Shoulder Cape", { "ShoulderCape" }, "indigo madder moss coal linen plum teal" },
})
gear("a_hands", {
	open = { "Fingerless Gloves", { "FingerlessGloveR", "FingerlessGloveL" }, "hide tar tan oxblood olive" }, gloves = { "Leather Gloves", { "LeatherGloveR", "LeatherGloveL" }, "hide tar tan oxblood olive" }, wraps = { "Hand Wraps", { "HandWrapR", "HandWrapL" }, "linen fog ochre coal madder" },
})
gear("a_back", {
	rack = { "Scroll Rack", { "ScrollRack", "Harness" }, "hide tar tan olive", Turn = 180 }, bigscroll = { "Big Scroll", { "BigScroll", "SlingStrap" }, "madder indigo moss ochre coal", Turn = 180 }, gourd = { "Gourd", { "Gourd", "SlingStrap" }, "indigo madder walnut linen moss", Turn = 180 },
	pack = { "Travel Pack", { "TravelPack", "Harness" }, "moss ochre slate walnut coal", Turn = 180 }, chest = { "Medicine Chest", { "MedicineChest", "Harness" }, "moss madder indigo linen", Turn = 180 },
	umbrella = { "Umbrella", { "Umbrella", "SlingStrap" }, "madder indigo linen teal coal ochre", Turn = 180 }, cape = { "Short Cape", { "ShortCape" }, "plum moss indigo madder coal linen slate", Turn = 180 },
})
gear("a_hip", {
	pouches = { "Twin Pouches", { "TwinPouches" }, "hide tar tan olive oxblood" }, toolbelt = { "Tool Belt", { "ToolBelt" }, "hide tar tan olive" }, backpouch = { "Back Pouch", { "BackPouch" }, "hide tar tan olive oxblood", Turn = 180 }, toolroll = { "Tool Roll", { "ToolRoll" }, "ochre moss walnut slate madder", Turn = 180 },
	scrolls = { "Hip Scrolls", { "HipScrolls" }, "madder indigo moss ochre", Turn = 180 }, flask = { "Bamboo Flask", { "BambooFlask" }, "ochre moss madder", Turn = 180 }, tags = { "Paper Tags", { "PaperTags" }, "linen fog ochre" }, bells = { "Bells", { "BellCharm" }, "madder indigo coal linen" }, coins = { "Coin String", { "CoinString" }, "madder indigo coal moss" },
})
gear("a_legs", {
	shins = { "Shin Guards", { "ShinGuardR", "ShinGuardL" }, "indigo madder moss coal ochre" }, knees = { "Knee Pads", { "KneePadR", "KneePadL" }, "hide tar tan olive oxblood" },
	thigh = { "Thigh Wrap", { "ThighWrap" }, "linen fog ochre coal" }, holster = { "Kunai Holster", { "KunaiHolster" }, "tar hide tan olive", Turn = -60 },
})
-- four more ways to wear the headband of the village: the plate shows the one symbol of KuraiSymbols
for name, v in Catalog.Villages do
	for id, b in { brow = { "Brow Guard", "BrowGuard" }, wrap = { "Head Wrap", "BandCap" }, cloth = { "Head Cloth", "HeadCloth" }, tilt = { "Tilted Band", "BandTilt" }, thigh = { "Thigh Band", "BandThigh" } } do
		add{ Id = "band_" .. id .. "." .. string.lower(name), Slot = "band", Name = b[1], Village = name, Need = "Genin", Kit = { b[2] }, Colours = own(v.Band:Lerp(DYE.slate, .25), { { "night", DYE.coal }, { "madder", DYE.madder }, { "indigo", DYE.indigo }, { "moss", DYE.moss }, { "ochre", DYE.ochre } }, .9) }
	end
end

-- KuraiWomen 2026-12-23: the cuts of each village, for women and for men. Gender = who sees it first in the lists; everybody may wear it.
-- No symbols on clothes (owner): only the headbands show the one of the village.
local function ways(words)
	local list = {}
	for id, hex in string.gmatch(words, "(%a+)=(#%x+)") do table.insert(list, { Id = id, Tint = Color3.fromHex(hex), Dab = mul(Color3.fromHex(hex), .85) }) end
	return list
end
local CLOTH = {
	Leaf = "own=#737b62 pine=#4f5c4c bark=#7d6650 linen=#a39a80 night=#3f4440", Sand = "own=#b0a188 sun=#a3885f rust=#8a5c46 bone=#cdc0a4 dusk=#6b5a50",
	Mist = "own=#62768a deep=#414f5e fog=#8d99a1 ink=#34383f reed=#5a6d68", Cloud = "own=#c0c2c2 grey=#8c96a2 storm=#505763 wheat=#b3a78e dusk=#6f6474",
	Stone = "own=#96724a clay=#7a5a44 slate=#6b6561 rust=#7c4b3a peat=#4a3f36", Whirlpool = "own=#8a5f58 teal=#4f7270 linen=#a89a86 wine=#653c40 night=#3c3a40",
	Snow = "own=#a9b6c2 grey=#7d8994 frost=#c6ccd0 pine=#53655f night=#3d434c", Waterfall = "own=#6f8a80 teal=#47625f reed=#7d7f5c linen=#a7a590 night=#383f3e",
}
local SASH = "bark=#7a6248 rust=#8a5140 night=#3f4148 slate=#5e6a72 linen=#a39a80 plum=#5c4650"
-- { id, name, slot, kit, gender, colours, fixed }
local function cut(village, list)
	local v = Catalog.Villages[village]
	for _, c in list do
		local colours = ways(c[6] or CLOTH[village])
		if c[3] == "top" or c[3] == "legs" then
			for _, x in colours do x.Over, x.Tint = x.Tint, c[3] == "top" and rgb(1, 1, 1) or rgb(.7, .7, .72) end
		end
		add{ Id = c[1] .. "." .. string.lower(village), Slot = c[3], Name = c[2], Village = village, Gender = c[5], Set = c[3] == "top" and v.Set or c[3] == "legs" and "training" or nil, Kit = c[4], Fixed = c[7], Colours = colours }
	end
end
cut("Leaf", {
	
	
	{ "layer", "Layered Vest", "over", { "LayerVest", "LeafTailR", "LeafTailL" }, "Male" }, { "layershort", "Short Layers", "over", { "LayerVest" }, "Male" },
})
-- KuraiCloth 2026-12-24: the outfits after the drafts (clothing-drafts/2026-12-24, map: world-art/clothing/REDESIGN-MAP.md). Old ids and colour ids stay valid.
	-- Dyes = colours; a drawn shirt or trousers takes the same colour as the parts over it. Toes = bare skin, Fit.skin gives them the wearer's own colour.
	local SKIN = Color3.fromHex("#d9a883")
	local function draft(village, number, list)
		for _, p in list do
			local colours = ways(p.Dyes)
			for _, x in colours do x.Over = x.Tint end
			local fixed = p.Fixed or {}
			for _, k in p.Kit do if string.find(k, "Toes") then fixed[k] = SKIN end end
			-- KuraiCloth4: a draft may take the place of a piece from the lists above; id and colour ids stay the same
			local was = byId[p[1] .. "." .. string.lower(village)]
			if was then
				table.remove(pieces, table.find(pieces, was))
				byId[was.Id] = nil
			end
			add{ Id = p[1] .. "." .. string.lower(village), Slot = p[3], Name = p[2], Village = village, Gender = p.Gender, Need = p.Need, Shirt = p.Shirt, Pants = p.Pants, Kit = p.Kit, Fixed = fixed, Colours = colours, Draft = number }
		end
	end
	-- KuraiCloth1: zip jacket
	draft("Leaf", 1, {
		{ "tie", "Zip Jacket", "over", Gender = "Female", Kit = { "ZipJacket", "ZipSleeveR", "ZipSleeveL" }, Dyes = "own=#74393f pine=#56654f bark=#86705a linen=#b5ad98 night=#45474e" },
		{ "petal", "Net Shirt", "top", Gender = "Female", Shirt = "rbxassetid://79617537742899", Kit = {}, Dyes = "own=#3c3b40 pine=#414a40 bark=#574738 linen=#a39a80 night=#29292c" },
		{ "petalskirt", "Split Wrap", "belt", Gender = "Female", Kit = { "SplitSkirt", "SplitSkirtLegR", "SplitSkirtLegL" }, Dyes = "own=#54575f pine=#56654f bark=#6e5a48 linen=#b5ad98 night=#3a3b41" },
		{ "shorts", "Slim Shorts", "legs", Gender = "Female", Pants = "rbxassetid://113970017460262", Kit = { "SlimShortR", "SlimShortL", "ShortHip" }, Dyes = "own=#302f31 navy=#454d66 bark=#64523f ash=#77767a" },
		{ "shinwrap", "Wrap Sandals", "feet", Kit = { "OpenSandalR", "OpenSandalL", "ShinWrapR", "ShinWrapL", "BareToesR", "BareToesL" }, Dyes = "own=#414c6a night=#2f2e31 bark=#64503e" },
	})
	-- KuraiCloth2: open vest
	draft("Leaf", 2, {
		{ "fit", "Open Vest", "over", Gender = "Female", Need = "Chunin", Kit = { "OpenVest" }, Dyes = "own=#617066 dark=#4f5b53 pale=#8b978c" },
		{ "under", "High Neck", "top", Shirt = "rbxassetid://118342358208638", Kit = { "FitSleeveR", "FitSleeveL" }, Dyes = "own=#363e55 night=#303136 pine=#4b5a49 ash=#77787f" },
		{ "capri", "Calf Trousers", "legs", Pants = "rbxassetid://70716044498478", Kit = { "CapriHip", "CapriR", "CapriL" }, Dyes = "own=#363e55 night=#303136 pine=#4b5a49 ash=#77787f" },
	})
	-- KuraiCloth3: wrap top
	draft("Leaf", 3, {
		{ "grove", "Wrap Top", "over", Gender = "Female", Kit = { "WrapTop" }, Dyes = "own=#dedcd8 pine=#6d7a64 bark=#8f7a64 linen=#b5ad98 night=#4c4e56" },
		{ "bare", "Sleeveless", "top", Shirt = "rbxassetid://72609492856776", Kit = {}, Dyes = "own=#dedcd8 night=#303136 navy=#434b64" },
		{ "sidesash", "Side Sash", "belt", Kit = { "SideSash", "SashTailL" }, Dyes = "own=#a05c3e navy=#434b64 night=#303136 linen=#b5ad98 plum=#5c4650" },
		{ "longglove", "Long Gloves", "arms", Kit = { "LongGloveR", "LongGloveL" }, Dyes = "own=#363e55 night=#303136 bark=#64503e linen=#b5ad98" },
		{ "puff", "Tucked Capris", "legs", Pants = "rbxassetid://122084443685557", Kit = { "PuffCapriR", "PuffCapriL", "PuffHip" }, Dyes = "own=#363e55 night=#303136 pine=#4b5a49 ash=#77787f" },
		{ "tallboot", "Tall Sandals", "feet", Kit = { "TallBootR", "TallBootL", "ToesR", "ToesL" }, Dyes = "own=#37373a navy=#434b64 bark=#64503e" },
	})
	-- KuraiCloth4: hooded jacket. Fixed = parts with a colour of their own
	local NAVY = Color3.fromHex("#3c4766")
	draft("Leaf", 4, {
		{ "cut", "Hooded Jacket", "over", Gender = "Male", Kit = { "HoodJacket", "HoodDown", "HoodSleeveR", "HoodSleeveL" }, Dyes = "own=#42454f earth=#64503e slate=#4a5668 night=#2c2c31" },
		{ "jacket", "Hooded Vest", "over", Kit = { "HoodJacket", "HoodDown" }, Dyes = "own=#42454f ash=#77767a earth=#64503e moss=#56604a slate=#4a5668 clay=#6b4d44 night=#2c2c31" },
		{ "long", "Cargo Shorts", "legs", Pants = "rbxassetid://129634169236826", Kit = { "CargoShortR", "CargoShortL", "CargoPocketR", "CargoPocketL", "CargoHip", "LeggingR", "LeggingL" }, Fixed = { LeggingR = NAVY, LeggingL = NAVY }, Dyes = "own=#969187 navy=#363e55 charcoal=#3b3b3f earth=#6f5a45 moss=#5b644c ash=#77767a" },
		{ "netlong", "Long Net Shirt", "top", Shirt = "rbxassetid://76980955517175", Kit = {}, Dyes = "own=#3c3b40 pine=#414a40 bark=#5a4738 navy=#363e55" },
	})
	-- KuraiCloth5: wrapped vest, tee, bloused trousers, bracers
	draft("Leaf", 5, {
		{ "flak", "Wrap Vest", "over", Gender = "Male", Need = "Chunin", Kit = { "StrapVest" }, Dyes = "own=#666c5c dark=#4a4f46 pale=#8a907e" },
		{ "shirt", "Short Sleeves", "top", Shirt = "rbxassetid://85161796291783", Kit = { "TeeSleeveR", "TeeSleeveL" }, Dyes = "own=#3c4766 dark=#2c303d cool=#4a5c76 warm=#66574a" },
		{ "legs", "Tied Trousers", "legs", Pants = "rbxassetid://103457594787307", Kit = { "BloomR", "BloomL", "BloomHip" }, Dyes = "own=#3c4766 dark=#2c303d cool=#4a5c76 warm=#66574a navy=#363e55 charcoal=#3b3b3f" },
		{ "guards", "Bracers", "arms", Kit = { "BracerR", "BracerL" }, Dyes = "own=#574b46 dark=#383335 pale=#7f7265" },
		{ "guard1", "Left Bracer", "arms", Kit = { "BracerL" }, Dyes = "own=#574b46 dark=#383335 pale=#7f7265" },
	})
	-- KuraiCloth6: long coat (its tails move with the legs), ribbed shirt with one long sleeve
	draft("Leaf", 6, {
		{ "layer", "Long Coat", "over", Gender = "Male", Kit = { "LongCoat", "CoatLining", "LongTailR", "LongTailL" }, Dyes = "own=#33453f pine=#4f5c4c bark=#64503e linen=#a39a80 night=#303136" },
		{ "layershort", "Short Coat", "over", Gender = "Male", Kit = { "LongCoat", "CoatHem" }, Dyes = "own=#33453f pine=#4f5c4c bark=#64503e linen=#a39a80 night=#303136" },
		{ "ribbed", "Ribbed Shirt", "top", Gender = "Male", Shirt = "rbxassetid://77853554132926", Kit = { "RibSleeveR", "RibNeck" }, Dyes = "own=#363e55 night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "braid", "Braided Belt", "belt", Kit = { "BraidBelt" }, Dyes = "own=#6d3638 navy=#434b64 night=#303136 linen=#b5ad98 bark=#64503e" },
		{ "strapped", "Strap Sandals", "feet", Kit = { "StrapShaftR", "StrapShaftL", "OpenSandalR", "OpenSandalL", "BareToesR", "BareToesL" }, Dyes = "own=#414c6a night=#2f2e31 bark=#64503e" },
		{ "forewrap", "Left Bandage", "arms", Kit = { "ForeWrapL" }, Dyes = "own=#dedcd8" },
	})
	-- KuraiCloth42 2026-12-25: scout with half cape (its sleeve moves with the left arm), ribbed high neck, shorts over leggings, tall boots
	local LEGGING = Color3.fromHex("#36373f")
	draft("Leaf", 42, {
		{ "halfcape", "Half Cape", "over", Gender = "Female", Need = "Chunin", Kit = { "HalfCape", "CapeArmL" }, Dyes = "own=#586762 bark=#6e5a48 slate=#4a5668 linen=#a39a80 night=#3a3b41" },
		{ "highneck", "Ribbed High Neck", "top", Gender = "Female", Shirt = "rbxassetid://108792007104104", Kit = { "RibTank" }, Dyes = "own=#354062 night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "cuffed", "Cuffed Shorts", "legs", Gender = "Female", Pants = "rbxassetid://107377502827165", Kit = { "CuffHip", "CuffShortR", "CuffShortL", "CalfLegR", "CalfLegL" }, Fixed = { CalfLegR = LEGGING, CalfLegL = LEGGING }, Dyes = "own=#a2968a navy=#454d66 moss=#5b644c charcoal=#4a4a4e earth=#6f5a45" },
		{ "buckle", "Buckled Belt", "belt", Kit = { "ScoutBelt" }, Dyes = "own=#3a393c bark=#64503e tan=#86705a" },
		{ "highboot", "Tall Boots", "feet", Kit = { "HighBootR", "HighBootL", "BareToesR", "BareToesL" }, Dyes = "own=#3a4461 night=#2f2e31 bark=#64503e" },
		{ "wristwrap", "Right Bandage", "arms", Kit = { "ForeWrapR" }, Dyes = "own=#dedcd8" },
	})
	-- KuraiCloth43 2026-12-25: senior, closed vest with high collar (from jonin), long split skirt (its halves move with the legs), gathered trousers, plated gloves
	local WINE = Color3.fromHex("#5c2c38")
	draft("Leaf", 43, {
		{ "senior", "High Collar Vest", "over", Need = "Jonin", Kit = { "SeniorVest" }, Dyes = "own=#5c685a dark=#4a544a pale=#8a907e" },
		{ "longsleeve", "Long Sleeves", "top", Shirt = "rbxassetid://98238741614301", Kit = { "SeniorSleeveR", "SeniorSleeveL" }, Dyes = "own=#363f5e night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "longskirt", "Long Split Skirt", "belt", Kit = { "WaistWrap", "LongSkirt", "SkirtVeil", "SkirtTailR", "SkirtTailL" }, Fixed = { WaistWrap = WINE }, Dyes = "own=#363f5e night=#303136 pine=#4b5a49 bark=#64503e linen=#b5ad98" },
		{ "waistwrap", "Wound Sash", "belt", Kit = { "WaistWrap" }, Dyes = "own=#5c2c38 navy=#434b64 night=#303136 linen=#b5ad98 pine=#56654f" },
		{ "gathered", "Gathered Trousers", "legs", Pants = "rbxassetid://118881347112203", Kit = { "BaggyHip", "BaggyLegR", "BaggyLegL" }, Dyes = "own=#2e3652 night=#303136 pine=#4b5a49 bark=#64503e ash=#77787f" },
		{ "plated", "Plated Gloves", "arms", Kit = { "PlateGuardR", "PlateGuardL", "HalfGloveR", "HalfGloveL" }, Dyes = "own=#363f5e night=#303136 bark=#64503e" },
		{ "halfglove", "Half Gloves", "arms", Kit = { "HalfGloveR", "HalfGloveL" }, Dyes = "own=#363f5e night=#303136 bark=#64503e linen=#b5ad98" },
	})
	cut("Sand", {
	{ "dune", "Dune Coat", "over", { "DuneCoat", "DuneTailR", "DuneTailL" }, "Female" }, { "dunewrap", "Dune Wrap", "over", { "DuneCoat" }, "Female" }, { "wound", "Wound Tunic", "over", { "WoundTunic" }, "Male" },
	{ "woundsash", "Wound Sash", "belt", { "WoundSash" }, nil, "rust=#8a5140 earth=#7a6248 dusk=#5f5048 linen=#b5a688 night=#45413f" }, { "bound", "Bound Trousers", "legs", { "BoundLegR", "BoundLegL" }, nil, "own=#8d8168 sun=#a3885f rust=#7d5745 dusk=#5f5048 night=#45413f" },
})
cut("Mist", {
	{ "fog", "Fog Coat", "over", { "FogCoat", "FogSkirtR", "FogSkirtL" }, "Female" }, { "fogshort", "Fog Jacket", "over", { "FogCoat" }, "Female" }, { "banded", "Banded Tunic", "over", { "BandTunic" }, "Male" },
	{ "rain", "Rain Mantle", "over", { "RainMantle" } }, { "stripe", "Striped Wraps", "arms", { "StripeWrapR", "StripeWrapL" }, nil, "own=#6f7f8d deep=#4c5a68 fog=#98a2a8 ink=#3c4048" }, { "cord", "Cord Belt", "belt", { "CordBelt" }, nil, "own=#4c5a68 ink=#34383f fog=#8d99a1 bark=#6b5a4a" }, { "fogskirt", "Wrap Skirt", "belt", { "CordBelt", "FogSkirtR", "FogSkirtL" }, "Female", nil, { CordBelt = Color3.fromHex("#4c5a68") } },
})
cut("Stone", {
	{ "ridge", "Ridge Coat", "over", { "RidgeCoat", "RidgeSkirtR", "RidgeSkirtL" }, "Female" }, { "ridgeshort", "Ridge Jacket", "over", { "RidgeCoat" }, "Female" }, { "boulder", "Quilted Coat", "over", { "BoulderCoat", "BoulderTailR", "BoulderTailL" }, "Male" },
	{ "bouldershort", "Quilted Jacket", "over", { "BoulderCoat" }, "Male" }, { "rope", "Rope Belt", "belt", { "RopeBelt" }, nil, "own=#6b5a48 peat=#463c34 rust=#7c4b3a slate=#6b6561" }, { "ridgeskirt", "Split Skirt", "belt", { "RopeBelt", "RidgeSkirtR", "RidgeSkirtL" }, "Female", nil, { RopeBelt = Color3.fromHex("#6b5a48") } }, { "knee", "Padded Knees", "legs", { "KneeLegR", "KneeLegL" }, nil, "own=#6b5a48 clay=#7a5a44 slate=#5f5b58 peat=#463c34" },
})
cut("Cloud", {
	{ "summit", "Mountain Kimono", "over", { "SummitKimono" }, "Female" }, { "summitsleeve", "Kimono Sleeves", "top", { "SummitSleeveR", "SummitSleeveL" }, "Female" }, { "slopes", "One-Shoulder Vest", "over", { "SummitVest" }, "Male" },
	{ "hakama", "Hakama", "legs", { "HakamaR", "HakamaL" }, nil, "own=#8c96a2 storm=#505763 night=#3c4048 wheat=#8f8470" }, { "obi", "Wide Obi", "belt", { "SummitObi" }, "Female", "own=#6b7786 night=#3c4048 rust=#7d4a40 wheat=#a89a7c plum=#5f4d5e" },
})
add{ Id = "bowsash", Slot = "belt", Name = "Bow Sash", Gender = "Female", Kit = { "BowSash" }, Colours = ways(SASH) }
for name, v in Catalog.Villages do
	local key = "." .. string.lower(name)
	if not byId["tie" .. key] then add{ Id = "tie" .. key, Slot = "over", Name = "Side-Tie Tunic", Village = name, Gender = "Female", Kit = { "TieTunic" }, Colours = ways(CLOTH[name]) } end
	if not byId["fit" .. key] then add{ Id = "fit" .. key, Slot = "over", Name = "Fitted Flak", Village = name, Gender = "Female", Need = "Chunin", Kit = { "FitVest" }, Colours = uniform(v.Vest) } end
	add{ Id = "band_bow" .. key, Slot = "band", Name = "Bow Band", Village = name, Gender = "Female", Need = "Genin", Kit = { "BandBow" }, Colours = own(v.Band:Lerp(DYE.slate, .25), { { "night", DYE.coal }, { "madder", DYE.madder }, { "indigo", DYE.indigo }, { "moss", DYE.moss }, { "ochre", DYE.ochre } }, .9) }
end
gear("a_hair", {
	ribbon = { "Ribbon", { "HairRibbon" }, "madder indigo moss plum ochre linen coal", Turn = 180, Gender = "Female" }, kanzashi = { "Blossom Pin", { "Kanzashi" }, "plum madder linen indigo ochre", Turn = 40, Gender = "Female" },
})
gear("a_eyes", { earrings = { "Earrings", { "Earrings" }, "gold", Turn = 60, Gender = "Female" } })
gear("a_neck", { shawl = { "Shawl", { "DrapeShawl" }, "linen madder indigo moss plum fog coal", Gender = "Female" } })
gear("a_hip", { drawpouch = { "Drawstring Pouch", { "DrawPouch" }, "indigo madder moss plum ochre linen", Gender = "Female" } })
gear("a_legs", { thighpack = { "Thigh Pack", { "ThighPack" }, "tan", Turn = -60 } })
-- KuraiCloth4 2026-12-24: accessories never come with a garment (owner): the pouch and the thigh holster of draft 2 are two items of their own
gear("a_hip", { waistpouch = { "Waist Pouch", { "HipPouch" }, "indigo coal walnut linen moss", Turn = 180 } })
gear("a_legs", { thighkit = { "Bound Holster", { "ThighKit" }, "linen", Turn = 60, Fixed = { ThighKit = rgb(1, 1, 1) } } })
-- KuraiVillageGear 2026-12-24: gear from the five villages, for everyone
gear("a_arms", { leafmantle = { "Leaf Mantle", { "LeafMantle" }, "moss olive ochre madder teal slate" }, slabs = { "Slab Guard", { "SlabGuard" }, "hide tan tar oxblood olive" } })
gear("a_hip", {
	herbs = { "Herb Bundle", { "HerbBundle" }, "moss olive ochre plum" }, waterskin = { "Water Skin", { "WaterSkin" }, "hide tan tar oxblood", Turn = 180 }, lantern = { "Storm Lantern", { "StormLantern" }, "linen madder ochre teal" },
})
gear("a_head", { suncloth = { "Sun Cloth", { "SunCloth" }, "ochre linen madder indigo coal walnut" } })
gear("a_neck", { scales = { "Scale Collar", { "ScaleCollar" }, "slate teal indigo coal moss plum" }, fleece = { "Fleece Mantle", { "FleeceMantle" }, "wool dun fog walnut coal" } })
gear("a_back", { ropecoil = { "Rope Coil", { "RopeCoil" }, "linen ochre walnut coal madder", Turn = 180 } })
gear("a_eyes", { slits = { "Slit Goggles", { "SlitGoggles" }, "walnut tar tan slate" } })
-- KuraiAcc46 2026-12-24: the accessories of drafts 4 to 6 (world-art/clothing/src/acc_46.py), for everyone
gear("a_arms", { strap = { "Buckle Strap", { "BuckleStrap" }, "hide tan tar oxblood olive" }, layers = { "Layered Guard", { "LayerShoulder" }, "hide tan tar oxblood olive", Turn = 40 } })
gear("a_back", {
	bedroll = { "Bedroll", { "Bedroll", "PackStraps" }, "khaki moss walnut slate madder", Turn = 180, Fixed = { PackStraps = DYE.hide } }, carrier = { "Scroll Carrier", { "ScrollCase", "PackStraps" }, "hide tan tar oxblood olive", Turn = 180 },
	satchel = { "Satchel", { "Satchel", "SatchelStrap" }, "khaki moss dun coal indigo", Turn = 180 },
})
gear("a_hip", { hank = { "Rope Hank", { "RopeHank" }, "linen", Turn = 180, Fixed = { RopeHank = rgb(1, 1, 1) } }, canteen = { "Canteen", { "Canteen" }, "hide", Turn = 180, Fixed = { Canteen = rgb(1, 1, 1) } } })
gear("a_hands", { beads = { "Wooden Beads", { "WoodBeadsL" }, "walnut hide tar oxblood tan" }, cuffs = { "Plate Cuffs", { "PlateCuffR", "PlateCuffL" }, "tar hide tan oxblood" } })
gear("a_eyes", { dark = { "Dark Glasses", { "DarkGlasses" }, "wool madder teal ochre" }, hoops = { "Ear Hoops", { "EarHoops" }, "wool gold ash", Turn = 40 } })
gear("a_head", { woven = { "Woven Hat", { "WovenHat" }, "slate madder indigo moss coal" } })
gear("a_neck", { warmer = { "Neck Warmer", { "NeckWarmer" }, "ash fog slate walnut moss" }, tag = { "Tag Necklace", { "TagNecklace" }, "hide", Fixed = { TagNecklace = rgb(1, 1, 1) } } })
-- KuraiAcc42 2026-12-25: the accessories of draft 42 (world-art/clothing/src/acc_42.py), for everyone
gear("a_back", { mapwallet = { "Map Wallet", { "MapWallet", "MapStrap" }, "army khaki walnut indigo coal madder", Turn = 180, Fixed = { MapStrap = rgb(1, 1, 1) } } })
gear("a_legs", { quilted = { "Quilted Knees", { "QuiltKneeR", "QuiltKneeL" }, "natural fog dun moss slate coal" } })
gear("a_eyes", { leatherpatch = { "Leather Patch", { "LeatherPatch" }, "walnut hide oxblood tan tar", Turn = -25 } })
gear("a_neck", { whistle = { "Wood Whistle", { "WoodWhistle" }, "hide", Fixed = { WoodWhistle = rgb(1, 1, 1) } } })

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
	Cloak = { "Sash", "Belt", "HeadbandNeck" }, Scarf = { "HeadbandNeck" }, CoatTailR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR" }, CoatTailL = { "TrouserL", "TrouserShortL", "LongLegL" },
	LongLegR = { "BootsR", "ShinTapeR" }, LongLegL = { "BootsL", "ShinTapeL" }, PanelR = { "ThighPouch" }, SkirtShortR = { "ThighPouch", "TrouserR", "TrouserShortR" }, SkirtShortL = { "TrouserL", "TrouserShortL" }, HighCoat = { "HeadbandNeck" }, Shawl = { "HeadbandNeck" }, Hood = { "HeadbandNeck" }, HeadbandWaist = { "WideSash" },
	HoodUp = { "HeadbandNeck", "Collar", "Hood", "Muffler", "NeckWarmer", "ScarfRing", "SideFox", "SideHawk", "SideWolf", "HairSticks", "FlowerPin", "FeatherPin", "GogglesUp", "HairRibbon", "Kanzashi", "Earrings", "BandBow", "HoodDown" },
	Cowl = { "HoodDown", "HalfMask", "JawWrap", "HairSticks", "FlowerPin", "FeatherPin", "HeadbandHead" }, StrawHat = { "HairRibbon", "Kanzashi", "HairSticks", "FlowerPin", "FeatherPin", "GogglesUp", "SideFox", "SideHawk", "SideWolf" }, WovenHat = { "HairRibbon", "Kanzashi", "HairSticks", "FlowerPin", "FeatherPin", "GogglesUp", "SideFox", "SideHawk", "SideWolf" }, NeckWarmer = { "HeadbandNeck", "Collar" }, Satchel = { "RopeHank", "BackPouch", "ToolRoll", "HipPouch", "HipScrolls" },
	Muffler = { "HeadbandNeck", "Collar" }, ScarfRing = { "HeadbandNeck", "Collar" }, Kerchief = { "HeadbandNeck", "Collar" }, RopeCollar = { "HeadbandNeck", "Collar" }, BrowGuard = { "CordCirclet" }, BandCap = { "CordCirclet" }, HeadCloth = { "CordCirclet" }, ToolBelt = { "ThighPouch" },
	-- KuraiWomen 2026-12-23
	PetalSkirtR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR", "BoundLegR", "KneeLegR", "HakamaR" }, PetalSkirtL = { "TrouserL", "TrouserShortL", "LongLegL", "BoundLegL", "KneeLegL", "HakamaL" },
	LeafTailR = { "ThighPouch", "TrouserR", "TrouserShortR", "SkirtShortR", "PanelR", "SplitSkirtLegR" }, LeafTailL = { "TrouserL", "TrouserShortL", "SkirtShortL", "PanelL", "SplitSkirtLegL" },
	-- KuraiCloth 2026-12-24
	LongGloveR = { "SleeveLongR", "FitSleeveR" }, LongGloveL = { "SleeveLongL", "FitSleeveL" },
	ZipSleeveR = { "SleeveR", "SleeveShortR", "SleeveLongR", "FitSleeveR" }, ZipSleeveL = { "SleeveL", "SleeveShortL", "SleeveLongL", "FitSleeveL" },
	HoodSleeveR = { "SleeveR", "SleeveShortR", "SleeveLongR", "FitSleeveR" }, HoodSleeveL = { "SleeveL", "SleeveShortL", "SleeveLongL", "FitSleeveL" }, HoodJacket = { "HeadbandNeck", "ScoutBelt", "Belt", "Sash", "WideSash", "BowSash" }, StrapVest = { "ScoutBelt", "Belt", "Sash", "WideSash", "BowSash", "SideSash", "SashTailL" }, -- KuraiCloth4, 5: their hems come down over a belt
	LongTailR = { "ThighPouch", "HakamaR", "SkirtShortR", "PanelR", "PetalSkirtR", "SplitSkirtLegR" }, LongTailL = { "HakamaL", "SkirtShortL", "PanelL", "PetalSkirtL", "SplitSkirtLegL" }, LongCoat = { "HeadbandNeck", "SplitSkirt" }, -- KuraiCloth6
	HalfCape = { "HeadbandNeck", "Collar" }, CapeArmL = { "SleeveL", "SleeveShortL", "SleeveLongL", "FitSleeveL" }, ForeWrapR = { "SleeveLongR", "FitSleeveR" }, -- KuraiCloth42
	SeniorVest = { "Collar" }, SkirtTailR = { "ThighPouch", "HakamaR", "SkirtShortR", "PanelR", "PetalSkirtR" }, SkirtTailL = { "HakamaL", "SkirtShortL", "PanelL", "PetalSkirtL" }, HalfGloveR = { "SleeveLongR", "FitSleeveR" }, HalfGloveL = { "SleeveLongL", "FitSleeveL" }, -- KuraiCloth43
	MapWallet = { "ToolRoll" }, -- KuraiAcc42
	BracerR = { "SleeveLongR" }, BracerL = { "SleeveLongL" }, ForeWrapL = { "SleeveLongL", "FitSleeveL" },
	ThighKit = { "CargoPocketR" }, KunaiHolster = { "CargoPocketL" }, ThighPack = { "CargoPocketL" }, ThighWrap = { "CargoPocketL" }, BandThigh = { "CargoPocketL", "CargoPocketR" }, ThighPouch = { "CargoPocketR", "CargoPocketL" },
	SplitSkirtLegR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR" }, SplitSkirtLegL = { "TrouserL", "TrouserShortL", "LongLegL" },
	DuneTailR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR", "SkirtShortR", "PanelR", "PetalSkirtR", "HakamaR" }, DuneTailL = { "TrouserL", "TrouserShortL", "LongLegL", "SkirtShortL", "PanelL", "PetalSkirtL", "HakamaL" },
	FogSkirtR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR", "SkirtShortR", "PanelR", "PetalSkirtR", "BoundLegR", "KneeLegR", "HakamaR" }, FogSkirtL = { "TrouserL", "TrouserShortL", "LongLegL", "SkirtShortL", "PanelL", "PetalSkirtL", "BoundLegL", "KneeLegL", "HakamaL" },
	RidgeSkirtR = { "ThighPouch", "TrouserR", "TrouserShortR", "LongLegR", "SkirtShortR", "PanelR", "PetalSkirtR", "BoundLegR", "KneeLegR", "HakamaR" }, RidgeSkirtL = { "TrouserL", "TrouserShortL", "SkirtShortL", "PanelL", "PetalSkirtL", "HakamaL" },
	BoulderTailR = { "ThighPouch", "TrouserR", "TrouserShortR", "SkirtShortR", "PanelR", "PetalSkirtR", "HakamaR" }, BoulderTailL = { "TrouserL", "TrouserShortL", "SkirtShortL", "PanelL", "PetalSkirtL", "HakamaL" },
	BoundLegR = { "BootsR", "ShinTapeR" }, BoundLegL = { "BootsL", "ShinTapeL" }, KneeLegR = { "BootsR", "ShinTapeR", "KneePadR" }, KneeLegL = { "BootsL", "ShinTapeL", "KneePadL" },
	HakamaR = { "BootsR", "ShinTapeR", "KneePadR", "ShinGuardR", "ThighPouch" }, HakamaL = { "BootsL", "ShinTapeL", "KneePadL", "ShinGuardL", "ThighPack", "ThighWrap", "KunaiHolster" },
	StripeWrapR = { "SleeveLongR" }, StripeWrapL = { "SleeveLongL" }, FogCoat = { "HeadbandNeck" }, DuneCoat = { "HeadbandNeck" }, RainMantle = { "HeadbandNeck" }, SummitVest = { "HeadbandNeck" }, DrapeShawl = { "HeadbandNeck", "Collar" }, BandBow = { "CordCirclet" },
	ArmWrapR = { "SleeveLongR", "FitSleeveR" }, ArmWrapL = { "SleeveLongL", "FitSleeveL" }, ArmGuardR = { "SleeveLongR", "FitSleeveR" }, ArmGuardL = { "SleeveLongL", "FitSleeveL" },
	}
-- KuraiCloth4: what hides the thigh pouch (skirts, coat tails) hides the holster of draft 2 as well
for part, list in Catalog.Hides do
	if table.find(list, "WideSash") then table.insert(list, "WaistWrap") end -- KuraiCloth43
	if part ~= "ToolBelt" and table.find(list, "ThighPouch") then table.insert(list, "ThighKit") end
	for _, side in { "R", "L" } do -- KuraiCloth4: what hides old trousers hides the new wide ones too
		if table.find(list, "Trouser" .. side) then for _, name in { "CargoShort", "CargoPocket", "PuffCapri", "Bloom", "CuffShort", "BaggyLeg" } do table.insert(list, name .. side) end end
		if table.find(list, "Sleeve" .. side) then table.insert(list, "TeeSleeve" .. side) end -- KuraiCloth5
		if table.find(list, "SleeveLong" .. side) then table.insert(list, "RibSleeve" .. side) end -- KuraiCloth6
		if table.find(list, "KneePad" .. side) then table.insert(list, "QuiltKnee" .. side) end -- KuraiAcc42
		-- KuraiCloth43: other sleeves and wraps hide its long sleeve, coat tails its skirt halves; gloves and bracers fit over that sleeve
		if table.find(list, "SleeveLong" .. side) and part ~= "HalfGlove" .. side and part ~= "Bracer" .. side then table.insert(list, "SeniorSleeve" .. side) end
		if table.find(list, "Trouser" .. side) or table.find(list, "SplitSkirtLeg" .. side) then table.insert(list, "SkirtTail" .. side) end
	end
end
for _, name in { "MaskFox", "MaskCat", "MaskHawk", "MaskWolf", "MaskBear", "MaskHare" } do
	Catalog.Hides[name] = { "HeadbandHead", "BrowGuard", "BandCap", "HeadCloth", "BandTilt", "BandBow", "GogglesUp", "RoundGlasses", "DarkGlasses", "SlitVisor", "Eyepatch", "LeatherPatch", "HalfMask", "JawWrap", "SteelMask", "FangMask", "FilterMask", "CordCirclet" }
end
-- KuraiCloth42: every closed or open garment over the chest covers the ribbed high neck; the drawn shirt below has the same colour
for _, p in pieces do
	if p.Slot == "over" and p.Draft ~= 42 then
		for _, name in p.Kit do
			if name ~= "Collar" and name ~= "RoadStrap" and not string.find(name, "[RL]$") then
				local list = Catalog.Hides[name] or {}
				Catalog.Hides[name] = list
				if not table.find(list, "RibTank") then table.insert(list, "RibTank") end
			end
		end
	end
end
-- nobody below Chunin ever gets one of these
Catalog.FlakParts = { Vest = true, ChestArmor = true, HalfVest = true, CropVest = true, FitVest = true, OpenVest = true, StrapVest = true, HalfCape = true, SeniorVest = true }

-- what a village does differently in the looks below. "$" = the village's own piece.
local OWN = {
	Leaf = { -- KuraiCloth4
		field = { nil, { feet = "shinwrap$" } },
		flak = { "Wrap Vest", { top = "shirt$", legs = "legs$", over = "flak$", feet = "shinwrap$", arms = "guards$", band = { "band_cloth$", "indigo" }, a_arms = { "acc_arms_strap", "hide" }, a_legs = { "acc_legs_thighkit", "linen" } } }, -- KuraiCloth5, KuraiAcc46
		flak_sash = { "Vest & Capris", { top = "under$", legs = "capri$", over = { "flak$", "dark" }, feet = "shinwrap$", arms = "guard1$", band = "band_larm$" } },
		flak_panels = { "Pale Vest", { top = { "shirt$", "dark" }, legs = { "legs$", "charcoal" }, over = { "flak$", "pale" }, feet = { "shinwrap$", "night" }, arms = "guards$", band = "band_head$" } },
		elite = { nil, { arms = "guards_dark" } },
		cut = { "Hooded Jacket", { top = "netlong$", legs = "long$", over = "cut$", feet = "shinwrap$", band = "band_head$" } },
		jacket = { "Hooded Vest", { top = "under$", legs = "capri$", over = "jacket$", feet = "shinwrap$", band = "band_head$" } },
	},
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

-- KuraiWomen 2026-12-23: the looks of the new cuts. "$" = the village's own piece. Start = also offered to a new character (no headband, no flak).
local CUTS = {
	Leaf = {
		{ "grove", "Wrap Top", "Female", { top = "bare$", legs = "puff$", over = "grove$", belt = "sidesash$", feet = "tallboot$", arms = "longglove$", band = "band_head$" }, Start = true }, -- KuraiCloth3
		{ "autumn", "Zip Jacket", "Female", { top = "petal$", legs = "shorts$", over = "tie$", belt = "petalskirt$", feet = "shinwrap$", band = "band_head$" }, Start = true }, -- KuraiCloth1
		{ "flak_fit", "Open Vest", "Female", { top = "under$", legs = "capri$", over = "fit$", feet = "shinwrap$", band = "band_neck$", a_hip = "acc_hip_waistpouch", a_legs = "acc_legs_thighkit" }, Flak = true }, -- KuraiCloth2
		{ "layers", "Long Coat", "Male", { top = "ribbed$", legs = { "legs$", "charcoal" }, over = "layer$", belt = "braid$", feet = "strapped$", arms = "forewrap$", band = "band_larm$" }, Start = true }, -- KuraiCloth6
		{ "scout", "Scout Cape", "Female", { top = "highneck$", legs = "cuffed$", over = "halfcape$", belt = "buckle$", feet = "highboot$", arms = "wristwrap$", band = "band_head$" }, Flak = true }, -- KuraiCloth42
		{ "senior", "Senior Vest", false, { top = "longsleeve$", legs = "gathered$", over = "senior$", belt = "longskirt$", feet = "shinwrap$", arms = "plated$", band = "band_neck$" }, Jonin = true }, -- KuraiCloth43: for everyone from jonin
		{ "layers_bark", "Short Coat", "Male", { top = "shirt$", legs = { "capri$", "night" }, over = { "layershort$", "bark" }, belt = { "braid$", "night" }, feet = "shinwrap$", arms = "guard1$", band = "band_rarm$" } },
	},
	Sand = {
		{ "dune", "Dune Coat", "Female", { top = { "loose$", "ash" }, legs = { "legs_school", "charcoal" }, over = "dune$", belt = "woundsash$", feet = "wraps", arms = "armwraps", band = "band_head$" }, Start = true },
		{ "sunshawl", "Sun Shawl", "Female", { top = "loose$", legs = { "bound$", "dusk" }, over = { "tie$", "rust" }, belt = { "woundsash$", "linen" }, feet = "sandals", arms = { "armwraps", "dust" }, band = "band_bow$", a_neck = "acc_neck_shawl" }, Start = true },
		{ "flak_fit", "Fitted Flak", "Female", { top = "loose$", legs = "bound$", over = "fit$", belt = "woundsash$", feet = "sandals", arms = "armwrap1", band = "band_bow$" }, Flak = true },
		{ "wound", "Wound Cloth", "Male", { top = { "loose$", "earth" }, legs = "bound$", over = "wound$", belt = { "sash_wide", "clay" }, feet = "sandals", arms = { "armwraps", "dust" }, band = "band_head$" }, Start = true },
		{ "wound_rust", "Red Dunes", "Male", { top = "shirt$", legs = "long$", over = { "wound$", "rust" }, belt = { "woundsash$", "linen" }, feet = "sandals", arms = "guard1$", band = "band_wrap$" } },
	},
	Mist = {
		{ "fog", "Fog Coat", "Female", { top = "shirt$", legs = { "legs_school", "navy" }, over = "fog$", belt = "cord$", feet = "tape", arms = "stripe$", band = "band_head$" }, Start = true },
		{ "tide", "Tide", "Female", { top = "shirt$", legs = { "legs$", "navy" }, over = { "tie$", "fog" }, belt = { "cord$", "ink" }, feet = "tape", arms = { "stripe$", "deep" }, band = "band_bow$" }, Start = true },
		{ "flak_fit", "Fitted Flak", "Female", { top = "shirt$", legs = { "legs_school", "navy" }, over = "fit$", belt = { "fogskirt$", "deep" }, feet = "tape", arms = "stripe$", band = "band_head$" }, Flak = true },
		{ "banded", "Banded", "Male", { top = { "shirt_train", "cool" }, legs = { "legs_long", "navy" }, over = "banded$", belt = { "cord$", "ink" }, feet = "sandals", arms = "stripe$", band = "band_head$" }, Start = true },
		{ "rain", "Rain Mantle", "Male", { top = "shirt$", legs = { "legs$", "navy" }, over = { "rain$", "deep" }, belt = "cord$", feet = "tape", arms = { "armwraps", "night" }, band = "band_head$" } },
	},
	Stone = {
		{ "ridge", "Ridge Coat", "Female", { top = "shirt$", legs = { "legs$", "charcoal" }, over = "ridge$", belt = "rope$", feet = { "wraps", "night" }, arms = "armwraps", band = "band_head$" }, Start = true },
		{ "redclay", "Red Clay", "Female", { top = "onesleeve$", legs = "knee$", over = { "tie$", "rust" }, belt = { "bowsash", "night" }, feet = "sandals", arms = "armwraps", band = "band_bow$", a_neck = { "acc_neck_shawl", "linen" } }, Start = true },
		{ "flak_fit", "Fitted Flak", "Female", { top = "onesleeve$", legs = "knee$", over = "fit$", belt = "rope$", feet = "sandals", arms = "guard1$", band = "band_head$" }, Flak = true },
		{ "boulder", "Quilted Coat", "Male", { top = "shirt$", legs = { "legs$", "charcoal" }, over = "boulder$", belt = { "sash_wide", "earth" }, feet = { "wraps", "night" }, arms = "armwraps", band = "band_head$" }, Start = true },
		{ "boulder_slate", "Slate Jacket", "Male", { top = "onesleeve$", legs = "knee$", over = { "bouldershort$", "slate" }, belt = "rope$", feet = "sandals", arms = "guard1$", band = "band_larm$" } },
	},
	Cloud = {
		{ "summit", "Mountain Kimono", "Female", { top = "summitsleeve$", legs = "hakama$", over = "summit$", belt = "obi$", feet = "sandals", band = "band_head$" }, Start = true },
		{ "evening", "Evening", "Female", { top = "loose$", legs = { "legs$", "charcoal" }, over = { "tie$", "storm" }, belt = { "obi$", "plum" }, feet = { "wraps", "ash" }, arms = { "armwraps", "ash" }, band = "band_bow$", a_neck = { "acc_neck_shawl", "fog" } }, Start = true },
		{ "flak_fit", "Fitted Flak", "Female", { top = "summitsleeve$", legs = { "hakama$", "storm" }, over = "fit$", belt = "obi$", feet = "sandals", band = "band_head$" }, Flak = true },
		{ "slopes", "One Shoulder Vest", "Male", { top = "loose$", legs = { "hakama$", "storm" }, over = "slopes$", belt = { "sash_wide", "night" }, feet = "sandals", arms = "armwrap1", band = "band_head$" }, Start = true },
		{ "slopes_storm", "Storm Vest", "Male", { top = "shirt$", legs = { "legs$", "charcoal" }, over = { "slopes$", "storm" }, belt = { "sash", "slate" }, feet = { "tape", "ash" }, arms = "guard1$", band = "band_larm$" } },
	},
}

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
		return list[#list]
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
	-- KuraiWomen 2026-12-23
	if home then
		for _, c in CUTS[village] or {} do
			local worn = {}
			for slot, v in c[4] do
				local piece = string.gsub(type(v) == "table" and v[1] or v, "%$", k)
				worn[slot] = { piece, type(v) == "table" and v[2] or Catalog.ById[piece].Colours[1].Id }
			end
			local made = look(c[1], c[2], c.Jonin and "Jonin" or c.Flak and "Flak" or "Plain", worn)
			made.Gender, made.Start = c[3] or nil, c.Start
		end
		if not CUTS[village] then
			look("flak_fit", "Fitted Flak", "Flak", { top = "shirt" .. k, legs = { "legs" .. k, "charcoal" }, over = "fit" .. k, feet = "wraps", belt = { "bowsash", "night" }, arms = "guards" .. k, band = "band_bow" .. k }).Gender = "Female"
		end
		local tie = not CUTS[village] and look("sidetie", "Side Tie", "Plain", { top = "shirt_train", legs = { "legs_school", "charcoal" }, over = "tie" .. k, feet = "wraps", belt = { "bowsash", "bark" }, arms = "armwraps", band = "band_head" .. k })
		if tie then tie.Gender, tie.Start = "Female", true end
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
