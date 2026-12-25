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

-- KuraiMenuFix 2026-12-23: what somebody already had before the wardrobe. An empty slot top, legs or band means: the old piece stays.
-- NOBAND in the slot band = the old headband was taken off by the player. PLACE = the part of the kit that sits where the old headband sits.
local NOBAND = "none"
local PLACE = { Forehead = "HeadbandHead", Durag = "HeadbandHead", Neck = "HeadbandNeck", ["Left Shoulder"] = "HeadbandArmL", ["Right Shoulder"] = "HeadbandArmR", Waist = "HeadbandWaist" }

---------------------------------------------------------------- who may wear what
-- the one place that decides who is a rogue
function Wardrobe.IsRogue(village, title)
	return title == "Rogue" or string.find(village or "", "Rogue", 1, true) ~= nil
end

-- a medic is a player whose class is Medical; the title is the fallback (NPCs)
-- sex: "Female" / "Male" or nil, only for which looks and pieces come first (KuraiWomen 2026-12-23)
function Wardrobe.Who(village, title, bandVillage, class, sex)
	village, title = village or "", title or ""
	local rogue = Wardrobe.IsRogue(village, title)
	return {
		Village = not rogue and Catalog.Villages[village] and village or nil,
		Former = rogue and Catalog.Villages[bandVillage or ""] and bandVillage or nil,
		Rogue = rogue, Known = Catalog.Ranks[title] ~= nil,
		Rank = Catalog.Ranks[title] or (string.find(title, "kage", 1, true) and 6) or 0,
		Anbu = title == "Anbu", Sex = sex, Medic = class == "Medical" or string.find(title, "Medic", 1, true) ~= nil,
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
		if slot == "band" and id == NOBAND then
			out.band = { Id = NOBAND, Colour = NOBAND }
			continue
		end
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
		if slot == "band" and type(v) == "table" and v.Id == NOBAND then
			out.band = { Id = NOBAND, Colour = NOBAND }
			continue
		end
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
-- all: also the looks cut for the other gender (the wardrobe shows them last; nobody is kept from wearing them)
function Wardrobe.Looks(who, all)
	local list = {}
	for _, look in Catalog.Looks(who.Village) do
		local open = GROUP[look.Group](who)
		if (open or look.Group == "Flak") and (all or not look.Gender or look.Gender == who.Sex) then
			for slot, v in look.Worn do
				local piece = Catalog.ById[v.Id]
				if slot == "band" and not Wardrobe.Allowed(piece, who) then look.Worn[slot] = nil end
			end
			table.insert(list, { Id = look.Id, Name = look.Name, Group = look.Group, Gender = look.Gender, Start = look.Start, Rank = not open and WORD[look.Group] or nil, Open = open, Worn = look.Worn })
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
			if allBands and s.Id == "band" then names = { "HeadbandHead", "HeadbandNeck", "HeadbandArmL", "HeadbandArmR", "HeadbandWaist" } end
			for _, name in names do
				table.insert(parts, { name, piece.Fixed and piece.Fixed[name] or colour.Over or colour.Tint })
				for _, h in Catalog.Hides[name] or {} do hidden[h] = true end
			end
		end
	end
	local done = {} -- a skirt can come with the coat and with the belt: once is enough
	for _, p in parts do
		local src = not done[p[1]] and kit():FindFirstChild(p[1])
		done[p[1]] = true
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
function Wardrobe.Put(character, worn, village, rogue)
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
	local made = Wear.Dress(character, folder, village, { band = bandOf(folder), rogue = rogue })
	folder:Destroy()
	return made, want
end

-- first clothes of a new character, and NPC clothes. nil = leave this person alone (kage, rogue, elite guard, unknown title).
local built = {}
local function pick(village, title, seed, sex)
	local home
	for name in Catalog.Villages do
		if string.find(village or "", name, 1, true) then home = name end
	end
	local who = Wardrobe.Who(home or village, title, nil, nil, sex)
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

function Wardrobe.For(village, title, seed, sex)
	local look, who = pick(village, title, seed, sex)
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
	return Wardrobe.Who(read(folder, "Village"), read(folder, "Title"), read(folder, "HeadbandVillage"), read(folder, "Class"), read(folder, "Gender"))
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
-- KuraiMenuFix 2026-12-23: the old textured headband stays on until another one, or none, is chosen; a mask or cloak over it hides it.
-- It is kept aside instead of destroyed, so it can come back in the same life.
local function oldBand(character, state, worn)
	local now
	for _, c in character:GetChildren() do
		if c:IsA("Accessory") and c:FindFirstChild("IsHeadband") then now = c end
	end
	local band = now or state.Band
	if not band then return end
	local keep = worn.band == nil
	for _, v in worn do
		local piece = Catalog.ById[v.Id]
		for _, name in piece and piece.Kit or {} do
			for _, h in Catalog.Hides[name] or {} do keep = keep and h ~= PLACE[band.Name] end
		end
	end
	if now and not keep then
		if state.Band and state.Band ~= now then state.Band:Destroy() end
		state.Band = now
		now.Parent = nil
	elseif keep and not now then
		state.Band = nil
		pcall(function() band.Parent = character end) -- fails when AppearanceHandler has replaced it: a new one is on its way then
	end
end

-- the shirt or trousers from before, for a slot that is empty again
local function oldCloth(character, folder, class, prop)
	local cloth, template = character:FindFirstChildOfClass(class), read(folder, class) or ""
	if cloth and template ~= "" then cloth[prop], cloth.Color3 = template, Color3.new(1, 1, 1) end
end

-- for the clothing screen: { [slot] = piece }. Read only, nothing of this is saved.
-- a drawn shirt that is in the catalogue too, on someone who wears catalogue clothes there: not an old one, it would be in the list twice
local listed
local function inCatalog(template)
	if not listed then
		listed = {}
		for _, p in Catalog.Pieces do
			for _, one in { p, table.unpack(p.Colours) } do
				for _, class in { "Shirt", "Pants" } do
					if type(one[class]) == "string" then listed[string.match(one[class], "%d+") or ""] = true end
				end
			end
		end
	end
	return listed[string.match(template, "%d+") or "-"] == true
end

local function oldPieces(player, folder, worn)
	local character, out = player.Character, {}
	local state = character and live[character]
	for slot, info in { top = { "Shirt", "ShirtTemplate", "Old shirt" }, legs = { "Pants", "PantsTemplate", "Old trousers" } } do
		local class, prop = info[1], info[2]
		local template = read(folder, class) or ""
		local cloth = character and character:FindFirstChildOfClass(class)
		if template == "" and cloth and not (state and state.Want[class]) then template = cloth[prop] end
		if template ~= "" and not (worn[slot] and inCatalog(template)) then out[slot] = { Id = "old_" .. slot, Slot = slot, Name = info[3], [class] = template, Colours = {} } end
	end
	local band = state and state.Band
	for _, c in character and character:GetChildren() or {} do
		if c:IsA("Accessory") and c:FindFirstChild("IsHeadband") then band = c end
	end
	if band and PLACE[band.Name] and band:FindFirstChild("Handle") then
		out.band = { Id = "old_band", Slot = "band", Name = "Old headband", Place = band.Name, Cloth = band.Handle.Color, Colours = {} }
	end
	return out
end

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
	oldBand(character, state, worn)
	local gone = who.Rogue and "|rogue" or "" -- KuraiSymbols: a rogue's plate is scratched
	local sig, village = signature(character, worn) .. gone, who.Village or who.Former
	if state.Sig == sig and state.Village == village then
		for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
			local cloth = character:FindFirstChildOfClass(class)
			if state.Want[class] and (not cloth or cloth[prop] ~= state.Want[class]) then sig = nil end
		end
		if sig then return end
	end
	local before = state.Want
	state.Want = {}
	local _, want = Wardrobe.Put(character, worn, village, who.Rogue)
	for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
		if before[class] and not want[class] then oldCloth(character, folder, class, prop) end
	end
	state.Sig, state.Village, state.Want = sig or signature(character, worn) .. gone, village, want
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
function Wardrobe.Promote(worn, village, from, to, sex)
	local key = "." .. string.lower(village or "")
	local out = table.clone(worn)
	if from < Catalog.GENIN and to >= Catalog.GENIN and (not out.band or out.band.Id == NOBAND) and Catalog.ById["band_head" .. key] then
		out.band = { Id = "band_head" .. key, Colour = "own" }
	end
	if from < Catalog.FLAK and to >= Catalog.FLAK and Catalog.ById["flak" .. key] then
		out.over = { Id = (sex == "Female" and "fit" or "flak") .. key, Colour = "own" }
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
			record.Worn = Wardrobe.Promote(record.Worn, village.Value, old, now, read(folder, "Gender"))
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
	local who, mine, old = whoIs(player), ownedBy(record), oldPieces(player, folderOf(player), record.Worn)
	local out, used = { Slots = {}, Pieces = {}, Looks = {}, Saved = {}, Hides = Catalog.Hides, Old = old, Symbol = { Village = who.Village or who.Former, Rogue = who.Rogue }, Worn = Wardrobe.Clean(record.Worn, who, mine) }, {}
	-- KuraiWomen 2026-12-23: first what is made for them, then what is for everybody, then the rest
	local function near(list)
		local out = {}
		for turn = 1, 3 do
			for _, one in list do
				if (one.Gender == nil and 2 or one.Gender == who.Sex and 1 or 3) == turn then table.insert(out, one) end
			end
		end
		return out
	end
	for _, p in near(Catalog.Pieces) do
		local open = Wardrobe.Allowed(p, who, mine)
		-- closed pieces are shown only when the own village gives them later
		if open or (p.Village and p.Village == who.Village) then
			local parts = {}
			for _, name in (p.Shirt or p.Pants) and {} or p.Kit do table.insert(parts, kit():FindFirstChild(name)) end
			used[p.Slot] = true
			table.insert(out.Pieces, { Id = p.Id, Slot = p.Slot, Name = p.Name, Rank = not open and p.Need or nil, Open = open, Colours = p.Colours, Shirt = p.Shirt, Pants = p.Pants, Kit = p.Kit, Fixed = p.Fixed, Turn = p.Turn, Parts = parts })
		end
	end
	for _, s in Catalog.Slots do
		if used[s.Id] or old[s.Id] then table.insert(out.Slots, s) end
	end
	for _, look in near(Wardrobe.Looks(who, true)) do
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
		if next(clean) then
			refresh(player)
		else -- everything as it was before the wardrobe
			local character, state = player.Character, live[player.Character]
			Wear.Undress(character)
			for class, prop in { Shirt = "ShirtTemplate", Pants = "PantsTemplate" } do
				if state.Want[class] then oldCloth(character, folderOf(player), class, prop) end
			end
			state.Sig, state.Want = nil, {}
			oldBand(character, state, clean)
		end
	end
	return true
end

-- KuraiMenuFix 2026-12-23: the first clothes of a character that was only just created (KuraiCreator). Never over clothes that are there.
function Wardrobe.Begin(player, worn)
	local folder = folderOf(player)
	local made, saved = folder and folder:FindFirstChild("MadeAt"), folder and folder:FindFirstChild(VALUE)
	if not made then return false, "Not ready yet" end
	local record = Wardrobe.Decode(saved and saved.Value or "{}", tostring(made.Value))
	if next(record.Worn) or next(record.Saved) then return false, "Has clothes" end
	local clean, why = Wardrobe.Check(worn, whoIs(player))
	if not clean then return false, why end
	record.Worn = clean
	kept[player] = { Folder = folder, Since = os.clock(), Record = record }
	store(player, record)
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

-- KuraiMenuFix 2026-12-23: the old headband models for the preview, made at start: Limb and Offset say where they sit, as on the pieces of the kit
local function oldModels(net)
	local source, body = ServerStorage.Assets:FindFirstChild("Headbands"), game:GetService("StarterPlayer"):FindFirstChild("StarterCharacter")
	if not source or not body then return end
	local folder = Instance.new("Folder")
	folder.Name = "OldBands"
	for _, band in source:GetChildren() do
		local handle = band:FindFirstChild("Handle")
		local point, limb, offset = handle and handle:FindFirstChildOfClass("Attachment"), "Head", nil
		if point then
			for _, part in body:GetChildren() do
				local at = part:IsA("BasePart") and part:FindFirstChild(point.Name)
				if at then limb, offset = part.Name, at.CFrame * point.CFrame:Inverse() end
			end
		elseif handle then
			offset = CFrame.new(0, 0.5, 0) * band.AttachmentPoint:Inverse()
		end
		if offset then
			local copy = band:Clone()
			for _, item in copy:GetDescendants() do
				if item:IsA("LuaSourceContainer") or item:IsA("TouchTransmitter") then item:Destroy() end
			end
			copy:SetAttribute("Limb", limb)
			copy:SetAttribute("Offset", offset)
			copy:SetAttribute("As", PLACE[band.Name])
			copy.Parent = folder
		end
	end
	folder.Parent = net
end

function Wardrobe.Start(net)
	oldModels(net)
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

