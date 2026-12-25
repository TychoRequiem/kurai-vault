local SOURCES = { Catalog = [=====[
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
local MUTED = { { "ash", rgb(.55, .55, .54) }, { "earth", rgb(.56, .47, .37) }, { "moss", rgb(.46, .51, .40) }, { "slate", rgb(.42, .49, .57) }, { "clay", rgb(.56, .41, .37) }, { "night", rgb(.30, .31, .34) } }
local WRAPS = { { "bone", rgb(.87, .84, .77) }, { "ash", rgb(.66, .65, .63) }, { "dust", rgb(.72, .62, .49) }, { "night", rgb(.40, .40, .42) } }
local function own(tint, more, swatch)
	local list = { { Id = "own", Tint = tint, Dab = mul(tint, swatch or .7) } }
	for _, c in more or {} do table.insert(list, { Id = c[1], Tint = c[2], Dab = mul(c[2], swatch or .7) }) end
	return list
end
local function uniform(tint) -- village flak: only shades of the village colour
	return { { Id = "own", Tint = tint, Dab = mul(tint, .7) }, { Id = "dark", Tint = mul(tint, .78), Dab = mul(tint, .54) }, { Id = "pale", Tint = tint:Lerp(rgb(.8, .8, .78), .35), Dab = mul(tint:Lerp(rgb(.8, .8, .78), .35), .7) } }
end
local function drawn(dab)
	local list = {}
	for _, c in { { "own", rgb(1, 1, 1) }, { "dark", rgb(.74, .74, .76) }, { "cool", rgb(.80, .87, .97) }, { "warm", rgb(.98, .87, .76) } } do
		table.insert(list, { Id = c[1], Tint = c[2], Dab = Color3.new(dab.R * c[2].R, dab.G * c[2].G, dab.B * c[2].B) })
	end
	return list
end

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
	add{ Id = "shirt" .. key, Slot = "top", Name = "Field Shirt", Village = name, Set = v.Set, Colours = drawn(v.Cloth) }
	add{ Id = "legs" .. key, Slot = "legs", Name = "Field Trousers", Village = name, Set = v.Set, Colours = drawn(v.Legs) }
	add{ Id = "flak" .. key, Slot = "over", Name = "Flak Vest", Village = name, Need = "Chunin", Kit = { "Vest" }, Colours = uniform(v.Vest) }
	add{ Id = "guards" .. key, Slot = "arms", Name = "Arm Guards", Village = name, Kit = { "ArmGuardR", "ArmGuardL" }, Colours = uniform(v.Guard) }
	add{ Id = "guard1" .. key, Slot = "arms", Name = "Left Guard", Village = name, Kit = { "ArmGuardL" }, Colours = uniform(v.Guard) }
	for id, b in { head = { "Forehead Band", "Head" }, neck = { "Neck Band", "Neck" }, larm = { "Left Arm Band", "ArmL" }, rarm = { "Right Arm Band", "ArmR" } } do
		add{ Id = "band_" .. id .. key, Slot = "band", Name = b[1], Village = name, Need = "Genin", Kit = { "Headband" .. b[2] }, Colours = own(v.Band, { { "night", rgb(.27, .28, .31) }, { "clay", rgb(.50, .36, .33) } }) }
	end
end
add{ Id = "shirt_school", Slot = "top", Name = "School Shirt", Set = "student", Colours = drawn(rgb(.44, .40, .31)) }
add{ Id = "legs_school", Slot = "legs", Name = "Trousers", Set = "student", Colours = drawn(rgb(.26, .27, .28)) }
add{ Id = "shirt_train", Slot = "top", Name = "Training Shirt", Set = "training", Colours = drawn(rgb(.51, .51, .50)) }
add{ Id = "legs_train", Slot = "legs", Name = "Training Legs", Set = "training", Colours = drawn(rgb(.27, .27, .28)) }
add{ Id = "collar", Slot = "over", Name = "High Collar", Kit = { "Collar" }, Colours = own(rgb(.49, .48, .46), MUTED) }
add{ Id = "wraps", Slot = "feet", Name = "Shin Wraps", Kit = { "BootsR", "BootsL" }, Colours = own(rgb(.87, .84, .77), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
add{ Id = "belt", Slot = "belt", Name = "Belt", Kit = { "Belt" }, Colours = own(rgb(1, 1, 1), { { "dark", rgb(.68, .66, .65) } }, .42) }
add{ Id = "belt_pouch", Slot = "belt", Name = "Belt & Pouch", Kit = { "Belt", "ThighPouch" }, Colours = own(rgb(1, 1, 1), { { "dark", rgb(.68, .66, .65) } }, .42) }
add{ Id = "sash", Slot = "belt", Name = "Cloth Sash", Kit = { "Sash" }, Colours = own(rgb(.48, .41, .34), MUTED) }
add{ Id = "armwraps", Slot = "arms", Name = "Arm Wraps", Kit = { "ArmWrapR", "ArmWrapL" }, Colours = own(rgb(.86, .83, .78), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
add{ Id = "armwrap1", Slot = "arms", Name = "Right Wrap", Kit = { "ArmWrapR" }, Colours = own(rgb(.86, .83, .78), { WRAPS[2], WRAPS[3], WRAPS[4] }) }
-- Sand only
add{ Id = "shirt_desert", Slot = "top", Name = "Desert Shirt", Village = "Sand", Set = "desert", Colours = drawn(rgb(.56, .49, .38)) }
add{ Id = "legs_desert", Slot = "legs", Name = "Desert Legs", Village = "Sand", Set = "desert", Colours = drawn(rgb(.45, .39, .30)) }
add{ Id = "coat_desert", Slot = "over", Name = "Desert Coat", Village = "Sand", Kit = { "Coat", "CoatTailR", "CoatTailL", "Scarf" }, Colours = own(rgb(.70, .63, .53), { MUTED[2], MUTED[5] }) }
-- medics and the elite guard
add{ Id = "shirt_medic", Slot = "top", Name = "Medic Shirt", Need = "Medic", Set = "medic", Colours = drawn(rgb(.32, .38, .35)) }
add{ Id = "legs_medic", Slot = "legs", Name = "Medic Trousers", Need = "Medic", Set = "medic", Colours = drawn(rgb(.29, .30, .31)) }
add{ Id = "coat_medic", Slot = "over", Name = "Medic Coat", Need = "Medic", Kit = { "Coat", "CoatTailR", "CoatTailL" }, Colours = own(rgb(.94, .93, .90), { { "ash", rgb(.72, .72, .71) } }, .8) }
add{ Id = "shirt_guard", Slot = "top", Name = "Dark Underlay", Need = "Anbu", Set = "guard", Colours = drawn(rgb(.19, .19, .21)) }
add{ Id = "legs_guard", Slot = "legs", Name = "Dark Trousers", Need = "Anbu", Set = "guard", Colours = drawn(rgb(.20, .21, .23)) }
add{ Id = "armor_guard", Slot = "over", Name = "Chest Armour", Need = "Anbu", Kit = { "ChestArmor" }, Colours = own(rgb(.73, .76, .80), { { "dark", rgb(.46, .48, .52) } }) }
add{ Id = "guards_dark", Slot = "arms", Name = "Steel Guards", Need = "Anbu", Kit = { "ArmGuardR", "ArmGuardL" }, Colours = own(rgb(.60, .63, .67), { { "dark", rgb(.42, .44, .48) } }) }
-- porcelain masks: the tint colours the painted strokes
for id, name in { fox = "Fox Mask", cat = "Cat Mask", hawk = "Hawk Mask", wolf = "Wolf Mask", bear = "Bear Mask", hare = "Hare Mask" } do
	add{ Id = "mask_" .. id, Slot = "mask", Name = name, Need = "Anbu", Kit = { "Mask" .. string.upper(string.sub(id, 1, 1)) .. string.sub(id, 2) }, Colours = own(rgb(.62, .10, .085), { { "ink", rgb(.10, .10, .11) }, { "blue", rgb(.12, .24, .42) }, { "green", rgb(.14, .32, .20) } }, 1) }
end
-- rogues only
add{ Id = "shirt_road", Slot = "top", Name = "Road Shirt", Need = "Rogue", Set = "wanderer", Colours = drawn(rgb(.36, .34, .32)) }
add{ Id = "legs_road", Slot = "legs", Name = "Road Trousers", Need = "Rogue", Set = "wanderer", Colours = drawn(rgb(.23, .22, .24)) }
add{ Id = "cloak_road", Slot = "over", Name = "Road Cloak", Need = "Rogue", Kit = { "Cloak", "CoatTailR", "CoatTailL" }, Colours = own(rgb(.47, .46, .48), { MUTED[2], MUTED[6] }) }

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
	Scarf = { "HeadbandNeck" }, CoatTailR = { "ThighPouch" },
}
-- nobody below Chunin ever gets one of these
Catalog.FlakParts = { Vest = true, ChestArmor = true, HalfVest = true, CropVest = true }

-- looks = ready-made combinations. Group: "Plain" (student, genin), "Flak" (chunin and up), "Anbu", "Medic", "Rogue"
function Catalog.Looks(village)
	local k = "." .. string.lower(village or "")
	local home = Catalog.Villages[village or ""] ~= nil
	local list = {}
	local function look(id, name, group, worn)
		for slot, v in worn do worn[slot] = type(v) == "table" and { Id = v[1], Colour = v[2] } or { Id = v, Colour = "own" } end
		table.insert(list, { Id = id, Name = name, Group = group, Worn = worn })
	end
	if home then
		look("field", "Field", "Plain", { top = "shirt" .. k, legs = "legs" .. k, feet = "wraps", belt = "belt", arms = "armwrap1", band = "band_head" .. k })
		look("scout", "Scout", "Plain", { top = { "shirt" .. k, "warm" }, legs = "legs_school", feet = { "wraps", "ash" }, belt = "belt_pouch", arms = "guard1" .. k, band = "band_larm" .. k })
	end
	look("school", "Student", "Plain", { top = "shirt_school", legs = "legs_school", over = "collar", feet = "wraps", belt = "belt", band = home and "band_head" .. k or nil })
	look("training", "Training", "Plain", { top = "shirt_train", legs = "legs_train", feet = { "wraps", "ash" }, belt = "sash", arms = "armwraps", band = home and "band_neck" .. k or nil })
	if village == "Sand" then
		look("desert", "Desert", "Plain", { top = "shirt_desert", legs = "legs_desert", over = "coat_desert", feet = "wraps", belt = "sash", band = "band_head" .. k })
	end
	if home then
		look("flak", "Flak", "Flak", { top = "shirt" .. k, legs = "legs" .. k, over = "flak" .. k, feet = "wraps", belt = "belt_pouch", arms = "guards" .. k, band = "band_head" .. k })
		look("flak_light", "Light Flak", "Flak", { top = "shirt" .. k, legs = "legs" .. k, over = "flak" .. k, feet = { "wraps", "ash" }, belt = "belt", arms = "armwraps", band = "band_neck" .. k })
		look("flak_dark", "Dark Flak", "Flak", { top = { "shirt" .. k, "dark" }, legs = "legs" .. k, over = { "flak" .. k, "dark" }, feet = { "wraps", "night" }, belt = "belt_pouch", arms = "guard1" .. k, band = "band_head" .. k })
		look("flak_sash", "Sash Flak", "Flak", { top = "shirt" .. k, legs = "legs_school", over = "flak" .. k, feet = "wraps", belt = "sash", arms = "armwrap1", band = "band_larm" .. k })
	end
	look("elite", "Elite Guard", "Anbu", { top = "shirt_guard", legs = "legs_guard", over = "armor_guard", feet = { "wraps", "night" }, belt = "belt", arms = "guards_dark", mask = "mask_fox" })
	look("medic", "Medic", "Medic", { top = "shirt_medic", legs = "legs_medic", over = "coat_medic", feet = "wraps", belt = "belt", band = home and "band_head" .. k or nil })
	look("road", "Road", "Rogue", { top = "shirt_road", legs = "legs_road", over = "cloak_road", feet = { "wraps", "night" } })
	look("road_light", "Light Road", "Rogue", { top = "shirt_road", legs = "legs_train", feet = { "wraps", "night" }, belt = "sash", arms = "armwrap1" })
	return list
end

return Catalog]=====], Wardrobe = [=====[
-- KuraiClothing 2026-12-22. Wardrobe: what a player owns, wears and has saved. Server only, no loops, nothing per frame.
-- worn = { [slot] = { Id = piece id, Colour = colour id } }. Pieces, looks and villages are in Catalog.
-- Saved in the StringValue "Wardrobe" of PlayerData (made by DataStore.Handler, see the note). Without it: kept until the player leaves.
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")
local Catalog = require(script.Parent.Catalog)
local Wear = require(script.Parent.Wear)

local Wardrobe = {}
local VALUE, SAVED = "Wardrobe", 3
local GAP = { List = 0.2, Wear = 0.4, SaveOutfit = 0.4 }
local slots, kept, last, live = {}, setmetatable({}, { __mode = "k" }), setmetatable({}, { __mode = "k" }), setmetatable({}, { __mode = "k" })
for _, s in Catalog.Slots do slots[s.Id] = s end

local function kit() return ReplicatedStorage.KuraiWardrobeNet.Kit end

---------------------------------------------------------------- who may wear what
-- the one place that decides who is a rogue
function Wardrobe.IsRogue(village, title)
	return title == "Rogue" or string.find(village or "", "Rogue", 1, true) ~= nil
end

function Wardrobe.Who(village, title, bandVillage)
	village, title = village or "", title or ""
	local rogue = Wardrobe.IsRogue(village, title)
	return {
		Village = not rogue and Catalog.Villages[village] and village or nil,
		Former = rogue and Catalog.Villages[bandVillage or ""] and bandVillage or nil,
		Rogue = rogue, Known = Catalog.Ranks[title] ~= nil,
		Rank = Catalog.Ranks[title] or (string.find(title, "kage", 1, true) and 6) or 0,
		Anbu = title == "Anbu", Medic = string.find(title, "Medic", 1, true) ~= nil,
	}
end

local function enough(piece, who)
	local need = piece.Need
	if need == "Chunin" then return who.Rank >= Catalog.FLAK end
	if need == "Genin" then return who.Rank >= Catalog.GENIN end
	if need == "Anbu" then return who.Anbu end
	if need == "Medic" then return who.Medic end
	if need == "Rogue" then return who.Rogue end
	return true
end

-- mine = set of piece ids already worn or saved: a new rogue keeps the clothes of the old village
function Wardrobe.Allowed(piece, who, mine)
	if piece.Village and piece.Village ~= who.Village then
		return who.Former == piece.Village and mine ~= nil and mine[piece.Id] == true
	end
	return enough(piece, who)
end

local function colourOf(piece, id)
	for _, c in piece.Colours do
		if c.Id == id then return c end
	end
	return nil
end

-- strict: for what a client sends. Returns a clean copy, or nil and the reason.
function Wardrobe.Check(worn, who, mine)
	if type(worn) ~= "table" then return nil, "Not possible" end
	local out, n = {}, 0
	for slot, v in worn do
		n += 1
		if n > #Catalog.Slots or type(slot) ~= "string" or not slots[slot] or type(v) ~= "table" then return nil, "Not possible" end
		local id = rawget(v, "Id")
		local piece = type(id) == "string" and Catalog.ById[id] or nil
		if not piece or piece.Slot ~= slot then return nil, "Not possible" end
		if not Wardrobe.Allowed(piece, who, mine) then return nil, "Not yours to wear" end
		local colour = rawget(v, "Colour")
		if colour == nil then colour = piece.Colours[1].Id end
		if type(colour) ~= "string" or not colourOf(piece, colour) then return nil, "Not possible" end
		out[slot] = { Id = id, Colour = colour }
	end
	return out
end

-- kind: for saved clothes. What is no longer allowed becomes the same piece of the own village, else shirt and trousers of the first look, else nothing.
function Wardrobe.Clean(worn, who, mine)
	local out, changed, first = {}, false, nil
	for slot, v in type(worn) == "table" and worn or {} do
		local piece = slots[slot] and type(v) == "table" and Catalog.ById[v.Id] or nil
		if piece and piece.Slot == slot and Wardrobe.Allowed(piece, who, mine) then
			local colour = colourOf(piece, v.Colour) and v.Colour or piece.Colours[1].Id
			out[slot] = { Id = piece.Id, Colour = colour }
			changed = changed or colour ~= v.Colour
		else
			changed = true
			local same = piece and piece.Village and who.Village and Catalog.ById[string.match(piece.Id, "^[^.]+") .. "." .. string.lower(who.Village)]
			if same and Wardrobe.Allowed(same, who, mine) then
				out[slot] = { Id = same.Id, Colour = colourOf(same, v.Colour) and v.Colour or "own" }
			elseif slot == "top" or slot == "legs" then
				first = first or Wardrobe.Looks(who)[1].Worn
				out[slot] = first[slot] and table.clone(first[slot]) or nil
			end
		end
	end
	return out, changed
end

local GROUP = { Plain = function() return true end, Flak = function(w) return w.Rank >= Catalog.FLAK end, Anbu = function(w) return w.Anbu end, Medic = function(w) return w.Medic end, Rogue = function(w) return w.Rogue end }
local WORD = { Flak = "Chunin" }

-- the looks this person may see. A headband that is not earned yet is left out of the look.
function Wardrobe.Looks(who)
	local list = {}
	for _, look in Catalog.Looks(who.Village) do
		local open = GROUP[look.Group](who)
		if open or look.Group == "Flak" then
			for slot, v in look.Worn do
				local piece = Catalog.ById[v.Id]
				if slot == "band" and not Wardrobe.Allowed(piece, who) then look.Worn[slot] = nil end
			end
			table.insert(list, { Id = look.Id, Name = look.Name, Group = look.Group, Rank = not open and WORD[look.Group] or nil, Open = open, Worn = look.Worn })
		end
	end
	return list
end

---------------------------------------------------------------- building
-- an outfit folder (Shirt, Pants, Accessories) as Wear.Dress and the NPC code expect it. allBands: every place of the band, for NPCs.
function Wardrobe.Build(worn, allBands)
	local folder, hidden, parts = Instance.new("Folder"), {}, {}
	for _, s in Catalog.Slots do
		local v = worn[s.Id]
		local piece = v and Catalog.ById[v.Id]
		if piece then
			local colour = colourOf(piece, v.Colour) or piece.Colours[1]
			for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
				if (piece.Shirt and class == "Shirt") or (piece.Pants and class == "Pants") then
					local cloth = Instance.new(class)
					cloth[prop], cloth.Color3, cloth.Parent = colour[class] or piece[class], colour.Tint, folder
				end
			end
			local names = piece.Kit
			if allBands and s.Id == "band" then names = { "HeadbandHead", "HeadbandNeck", "HeadbandArmL", "HeadbandArmR" } end
			for _, name in names do
				table.insert(parts, { name, colour.Tint })
				for _, h in Catalog.Hides[name] or {} do hidden[h] = true end
			end
		end
	end
	for _, p in parts do
		local src = kit():FindFirstChild(p[1])
		if src and not hidden[p[1]] then
			local acc = src:Clone()
			local surface = acc.Handle:FindFirstChildOfClass("SurfaceAppearance")
			if surface then surface.Color = p[2] end
			acc.Parent = folder
		end
	end
	return folder
end

local function bandOf(folder)
	for _, c in folder:GetChildren() do
		if c:GetAttribute("Part") == "Headband" then return c:GetAttribute("Band") end
	end
	return "None"
end

local function signature(character, worn)
	local out = {}
	for _, s in Catalog.Slots do
		local v = worn[s.Id]
		table.insert(out, v and v.Id .. ":" .. v.Colour or "-")
	end
	for _, limb in { "Torso", "Left Arm", "Left Leg" } do
		local p = character:FindFirstChild(limb)
		table.insert(out, p and tostring(p.Size) or "?")
	end
	return table.concat(out, "|")
end

-- puts clothes on any R6 character (player, NPC, test rig). A slot top or legs that is empty keeps the shirt or trousers it has.
function Wardrobe.Put(character, worn, village)
	local folder = Wardrobe.Build(worn)
	local want = {}
	for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
		local src = folder:FindFirstChildOfClass(class)
		if src then
			want[class] = src[prop]
			local cloth = character:FindFirstChildOfClass(class)
			if not cloth then
				cloth = Instance.new(class)
				cloth.Name = "Clothing"
			end
			cloth[prop], cloth.Color3, cloth.Parent = src[prop], src.Color3, character
		end
	end
	local made = Wear.Dress(character, folder, village, { band = bandOf(folder) })
	folder:Destroy()
	return made, want
end

-- first clothes of a new character, and NPC clothes. nil = leave this person alone (kage, rogue, elite guard, unknown title).
local built = {}
local function pick(village, title, seed)
	local home
	for name in Catalog.Villages do
		if string.find(village or "", name, 1, true) then home = name end
	end
	local who = Wardrobe.Who(home or village, title)
	if not home or not who.Known or who.Rogue or who.Anbu or who.Rank > 4 then return nil end
	local group, list = who.Medic and "Medic" or who.Rank >= Catalog.FLAK and "Flak" or "Plain", {}
	for _, look in Wardrobe.Looks(who) do
		if look.Group == group then table.insert(list, look) end
	end
	local n = 0
	for _, b in { string.byte(tostring(seed or 0), 1, -1) } do n = (n * 31 + b) % 100003 end
	return list[n % #list + 1], who
end

function Wardrobe.First(village, title, seed)
	local look = pick(village, title, seed)
	return look and look.Worn or nil
end

function Wardrobe.For(village, title, seed)
	local look, who = pick(village, title, seed)
	if not look then return nil end
	local key = who.Village .. "/" .. look.Id .. "/" .. (look.Worn.band and "band" or "")
	if not built[key] then
		built[key] = Wardrobe.Build(look.Worn, true)
		built[key].Name = look.Id .. "_" .. string.lower(who.Village)
		built[key]:SetAttribute("Village", who.Village)
	end
	return built[key]
end

---------------------------------------------------------------- the record of one player
local function folderOf(player)
	local all = ServerStorage:FindFirstChild("PlayerData")
	return all and all:FindFirstChild(player.Name)
end

local function read(folder, name)
	local v = folder and folder:FindFirstChild(name)
	return v and v.Value or nil
end

local function whoIs(player)
	local folder = folderOf(player)
	return Wardrobe.Who(read(folder, "Village"), read(folder, "Title"), read(folder, "HeadbandVillage"))
end

function Wardrobe.Encode(record)
	local function short(worn)
		local out = {}
		for slot, v in worn do out[slot] = { v.Id, v.Colour } end
		return next(out) and out or nil
	end
	local saved = {}
	for i = 1, SAVED do saved[tostring(i)] = record.Saved[i] and short(record.Saved[i]) end
	return HttpService:JSONEncode({ c = record.Id, w = short(record.Worn), s = next(saved) and saved or nil })
end

function Wardrobe.Decode(raw, id)
	local record = { Id = id, Worn = {}, Saved = {} }
	local ok, data = pcall(HttpService.JSONDecode, HttpService, raw)
	if not ok or type(data) ~= "table" or data.c ~= id then return record end
	local function long(t)
		local out = {}
		for slot, v in type(t) == "table" and t or {} do
			if slots[slot] and type(v) == "table" and type(v[1]) == "string" and type(v[2]) == "string" then out[slot] = { Id = v[1], Colour = v[2] } end
		end
		return out
	end
	record.Worn = long(data.w)
	for i = 1, SAVED do
		local worn = type(data.s) == "table" and long(data.s[tostring(i)]) or {}
		if next(worn) then record.Saved[i] = worn end
	end
	return record
end

-- nil while the save is still loading. The record belongs to one character (MadeAt): after a permadeath it starts empty.
local function recordOf(player)
	local folder = folderOf(player)
	local made = folder and folder:FindFirstChild("MadeAt")
	if not made then return nil end
	local id, saved, mine = tostring(made.Value), folder:FindFirstChild(VALUE), kept[player]
	if not mine or mine.Folder ~= folder then
		mine = { Folder = folder, Since = os.clock() }
		kept[player] = mine
	end
	if saved and saved.Value == "{}" and os.clock() - mine.Since < 5 then return nil end
	local raw = saved and saved.Value or mine.Raw or "{}"
	if mine.Raw ~= raw or not mine.Record or mine.Record.Id ~= id then
		mine.Raw, mine.Record = raw, Wardrobe.Decode(raw, id)
	end
	return mine.Record
end

local function store(player, record)
	local mine = kept[player]
	mine.Raw = Wardrobe.Encode(record)
	local saved = mine.Folder:FindFirstChild(VALUE)
	if saved then saved.Value = mine.Raw end
end

local function ownedBy(record)
	local set = {}
	for _, worn in { record.Worn, record.Saved[1] or {}, record.Saved[2] or {}, record.Saved[3] or {} } do
		for _, v in worn do set[v.Id] = true end
	end
	return set
end

local function fighting(player)
	if read(folderOf(player), "InCombat") == true then return true end
	local effects = player.Character and player.Character:FindFirstChild("Effects")
	return effects ~= nil and (effects:FindFirstChild("Combat") or effects:FindFirstChild("Combat2")) ~= nil
end

local function tooSoon(player, name)
	local times = last[player] or {}
	last[player] = times
	local now = os.clock()
	if times[name] and now - times[name] < GAP[name] then return true end
	times[name] = now
	return false
end

---------------------------------------------------------------- dressing a player
local function refresh(player)
	local character = player.Character
	local state = character and live[character]
	local record = state and recordOf(player)
	if not record or not next(record.Worn) then return end
	local folder = folderOf(player)
	if read(folder, "MorphEnabled") == true and (read(folder, "Morph") or "") ~= "" then
		Wear.Undress(character)
		state.Sig, state.Want = nil, {}
		return
	end
	local who = whoIs(player)
	local worn, changed = Wardrobe.Clean(record.Worn, who, ownedBy(record))
	if changed then
		record.Worn = worn
		store(player, record)
	end
	for _, c in character:GetChildren() do -- the old textured headband
		if c:IsA("Accessory") and c:FindFirstChild("IsHeadband") then c:Destroy() end
	end
	local sig, village = signature(character, worn), who.Village or who.Former
	if state.Sig == sig and state.Village == village then
		for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
			local cloth = character:FindFirstChildOfClass(class)
			if state.Want[class] and (not cloth or cloth[prop] ~= state.Want[class]) then sig = nil end
		end
		if sig then return end
	end
	state.Want = {}
	local _, want = Wardrobe.Put(character, worn, village)
	state.Sig, state.Village, state.Want = sig or signature(character, worn), village, want
end

-- AppearanceHandler and MiscHandler set the drawn clothes again now and then: answer once, shortly after
local function soon(player, character)
	local state = live[character]
	if not state or state.Waiting then return end
	state.Waiting = true
	task.delay(0.15, function()
		state.Waiting = false
		if player.Character == character and character.Parent then refresh(player) end
	end)
end

local function watch(player, character)
	if live[character] then return end
	local state = { Want = {} }
	live[character] = state
	local function cloth(c)
		local prop = c:IsA("Shirt") and "ShirtTemplate" or c:IsA("Pants") and "PantsTemplate"
		if prop then
			c:GetPropertyChangedSignal(prop):Connect(function()
				local want = state.Want[c.ClassName]
				if want and c[prop] ~= want then soon(player, character) end
			end)
			soon(player, character)
		elseif c:IsA("Accessory") and not c:GetAttribute("KuraiWear") then
			task.defer(function()
				if c:FindFirstChild("IsHeadband") then soon(player, character) end
			end)
		end
	end
	character.ChildAdded:Connect(cloth)
	for _, c in character:GetChildren() do cloth(c) end
	task.spawn(function()
		local torso = character:WaitForChild("Torso", 10)
		if torso then
			torso:GetPropertyChangedSignal("Size"):Connect(function() soon(player, character) end)
		end
		task.wait(5.2) -- by then the save is loaded for certain
		soon(player, character)
	end)
end

-- Genin to Chunin: the vest goes over what they wear. Student to Genin: only the headband. Nothing at any later rank.
function Wardrobe.Promote(worn, village, from, to)
	local key = "." .. string.lower(village or "")
	local out = table.clone(worn)
	if from < Catalog.GENIN and to >= Catalog.GENIN and not out.band and Catalog.ById["band_head" .. key] then
		out.band = { Id = "band_head" .. key, Colour = "own" }
	end
	if from < Catalog.FLAK and to >= Catalog.FLAK and Catalog.ById["flak" .. key] then
		out.over = { Id = "flak" .. key, Colour = "own" }
	end
	return out
end

local function follow(player)
	local folder = folderOf(player)
	local title, village = folder and folder:FindFirstChild("Title"), folder and folder:FindFirstChild("Village")
	if not title or not village then return end
	local before = Catalog.Ranks[title.Value]
	title.Changed:Connect(function()
		local now, old = Catalog.Ranks[title.Value], before
		before = now
		local character = player.Character
		local state = character and live[character]
		local record = state and state.Sig and recordOf(player) -- dressed already, so this is a real promotion and not the save loading
		if record and old and now and now > old and next(record.Worn) then
			record.Worn = Wardrobe.Promote(record.Worn, village.Value, old, now)
			store(player, record)
		end
		if character then soon(player, character) end
	end)
	village.Changed:Connect(function()
		if player.Character then soon(player, player.Character) end
	end)
end

---------------------------------------------------------------- the three functions of the clothing screen
function Wardrobe.List(player)
	local record = not tooSoon(player, "List") and recordOf(player)
	if not record then return nil end
	local who, mine = whoIs(player), ownedBy(record)
	local out, used = { Slots = {}, Pieces = {}, Looks = {}, Saved = {}, Worn = Wardrobe.Clean(record.Worn, who, mine) }, {}
	for _, p in Catalog.Pieces do
		local open = Wardrobe.Allowed(p, who, mine)
		-- closed pieces are shown only when the own village gives them later
		if open or (p.Village and p.Village == who.Village) then
			local parts = {}
			for _, name in p.Kit do table.insert(parts, kit():FindFirstChild(name)) end
			used[p.Slot] = true
			table.insert(out.Pieces, { Id = p.Id, Slot = p.Slot, Name = p.Name, Rank = not open and p.Need or nil, Open = open, Colours = p.Colours, Shirt = p.Shirt, Pants = p.Pants, Parts = parts })
		end
	end
	for _, s in Catalog.Slots do
		if used[s.Id] then table.insert(out.Slots, s) end
	end
	for _, look in Wardrobe.Looks(who) do
		table.insert(out.Looks, { Id = look.Id, Name = look.Name, Rank = look.Rank, Open = look.Open, Worn = look.Worn })
	end
	local top = 0
	for i = 1, SAVED do top = record.Saved[i] and i or top end
	for i = 1, top do -- a gap would cut the list on its way to the client: an empty place below a full one shows what is worn now
		out.Saved[i] = record.Saved[i] and Wardrobe.Clean(record.Saved[i], who, mine) or out.Worn
	end
	return out
end

function Wardrobe.Wear(player, worn)
	if tooSoon(player, "Wear") then return false, "Too quick" end
	local record = recordOf(player)
	if not record then return false, "Not ready yet" end
	if fighting(player) then return false, "Not in a fight" end
	local clean, why = Wardrobe.Check(worn, whoIs(player), ownedBy(record))
	if not clean then return false, why end
	record.Worn = clean
	store(player, record)
	if player.Character then
		watch(player, player.Character)
		if next(clean) then refresh(player) else Wear.Undress(player.Character) end
	end
	return true
end

function Wardrobe.SaveOutfit(player, index, worn)
	if tooSoon(player, "SaveOutfit") then return false, "Too quick" end
	if index ~= 1 and index ~= 2 and index ~= 3 then return false, "Not possible" end
	local record = recordOf(player)
	if not record then return false, "Not ready yet" end
	local clean, why = Wardrobe.Check(worn, whoIs(player), ownedBy(record))
	if not clean then return false, why end
	record.Saved[index] = next(clean) and clean or nil
	store(player, record)
	return true
end

function Wardrobe.Start(net)
	for _, name in { "List", "Wear", "SaveOutfit" } do
		net[name].OnServerInvoke = Wardrobe[name]
	end
	local function join(player)
		player.CharacterAdded:Connect(function(character) watch(player, character) end)
		if player.Character then watch(player, player.Character) end
		local all = ServerStorage:WaitForChild("PlayerData", 30)
		local folder = all and all:WaitForChild(player.Name, 60)
		if folder and folder:WaitForChild("Title", 30) and folder:WaitForChild("Village", 30) then follow(player) end
	end
	Players.PlayerAdded:Connect(join)
	for _, player in Players:GetPlayers() do task.spawn(join, player) end
end

return Wardrobe
]=====] }
-- run in Edit. SOURCES = { Catalog = "...", Wardrobe = "..." } is put in front by make_install.py
assert(game.PlaceId == 18519811112)
local RS, SES = game:GetService("ReplicatedStorage"), game:GetService("ScriptEditorService")
local K = game:GetService("ServerStorage").KuraiClothing
for name, src in SOURCES do assert(loadstring(src), name .. " does not compile") end
for name, src in SOURCES do
	local m = K:FindFirstChild(name) or Instance.new("ModuleScript")
	m.Name = name
	m.Parent = K
	SES:UpdateSourceAsync(m, function() return src end)
end
-- Wear: the neck band may be its own accessory; Wear.For
local s = K.Wear.Source
local function swap(a, b)
	if string.find(s, b, 1, true) then return end
	local i, j = string.find(s, a, 1, true)
	assert(i and not string.find(s, a, j + 1, true), "anchor: " .. a)
	s = string.sub(s, 1, i - 1) .. b .. string.sub(s, j + 1)
end
swap([[(kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and "Forehead" or band))]],
	[[(kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and not ownNeck and "Forehead" or band))]])
swap([[local neck = kind == "Headband" and band == "Neck"]], [[local neck = kind == "Headband" and band == "Neck" and not ownNeck]])
swap("\tvillage = village or outfit:GetAttribute(\"Village\")\n", [[
	village = village or outfit:GetAttribute("Village")
	local ownNeck = false
	for _, src in outfit:GetChildren() do
		ownNeck = ownNeck or src:GetAttribute("Band") == "Neck"
	end
]])
swap("\nreturn Wear\n", [[

-- clothes for an NPC or a new character: an outfit folder, or nil = leave this person alone. Same seed, same clothes.
function Wear.For(village, title, seed)
	return require(ROOT.Wardrobe).For(village, title, seed)
end

return Wear
]])
assert(loadstring(s), "Wear does not compile")
SES:UpdateSourceAsync(K.Wear, function() return s end)

-- the folder the clothing screen looks for, with one accessory per part
local net = RS:FindFirstChild("KuraiWardrobeNet") or Instance.new("Folder")
net.Name = "KuraiWardrobeNet"
for _, name in { "List", "Wear", "SaveOutfit" } do
	if not net:FindFirstChild(name) then
		local r = Instance.new("RemoteFunction")
		r.Name, r.Parent = name, net
	end
end
if net:FindFirstChild("Kit") then net.Kit:Destroy() end
local kit = Instance.new("Folder")
kit.Name = "Kit"
local O = K.Outfits
local function take(name, outfit, part, limb, band)
	for _, a in O[outfit]:GetChildren() do
		if a:IsA("Accessory") and a:GetAttribute("Part") == part and (not limb or a:GetAttribute("Limb") == limb) and (not band or a:GetAttribute("Band") == band) then
			local c = a:Clone()
			c.Name = name
			c:SetAttribute("Optional", nil)
			c.Parent = kit
			return c
		end
	end
	error("no " .. part .. " in " .. outfit)
end
take("Vest", "fighter_leaf", "Vest") take("Belt", "fighter_leaf", "Belt") take("ThighPouch", "fighter_leaf", "ThighPouch")
take("BootsR", "fighter_leaf", "Boots", "Right Leg") take("BootsL", "fighter_leaf", "Boots", "Left Leg")
take("ArmGuardR", "fighter_leaf", "ArmGuard", "Right Arm") take("ArmGuardL", "fighter_leaf", "ArmGuard", "Left Arm")
take("HeadbandHead", "fighter_leaf", "Headband", nil, "Forehead")
take("HeadbandArmL", "fighter_leaf", "Headband", nil, "Left Shoulder") take("HeadbandArmR", "fighter_leaf", "Headband", nil, "Right Shoulder")
local neck = take("HeadbandNeck", "fighter_leaf", "Headband", nil, "Forehead")
local off = CFrame.new(0, -0.73, 0) * CFrame.Angles(0, math.pi, 0)
neck:SetAttribute("Band", "Neck") neck:SetAttribute("Offset", off)
for _, a in neck.Handle:GetChildren() do
	if a:IsA("Attachment") and not string.find(a.Name, "^Symbol") then a.CFrame = off:Inverse() * CFrame.new(0, 0.6, 0) end
end
take("Collar", "student", "Collar") take("ChestArmor", "guard", "ChestArmor")
take("Coat", "desert", "Coat") take("CoatTailR", "desert", "CoatTailR") take("CoatTailL", "desert", "CoatTailL")
take("Scarf", "desert", "Scarf") take("Sash", "desert", "Sash") take("Cloak", "wanderer", "Cloak")
take("ArmWrapR", "training", "ArmWrap", "Right Arm") take("ArmWrapL", "training", "ArmWrap", "Left Arm")
for _, id in { "Fox", "Cat", "Hawk", "Wolf", "Bear", "Hare" } do
	local m = K.Masks["Mask" .. id]:Clone()
	m.Parent = kit
end
kit.Parent = net
-- a server script may run from ReplicatedStorage; the logic itself stays in ServerStorage
local run = net:FindFirstChild("Run") or Instance.new("Script")
run.Name = "Run"
run.RunContext = Enum.RunContext.Server
run.Parent = net
SES:UpdateSourceAsync(run, function()
	return "-- KuraiClothing 2026-12-22: answers the clothing screen\nrequire(game:GetService(\"ServerStorage\"):WaitForChild(\"KuraiClothing\"):WaitForChild(\"Wardrobe\")).Start(script.Parent)\n"
end)
net.Parent = RS
return "installed, kit " .. #kit:GetChildren()