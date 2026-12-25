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

-- a medic is a player whose class is Medical; the title is the fallback (NPCs)
function Wardrobe.Who(village, title, bandVillage, class)
	village, title = village or "", title or ""
	local rogue = Wardrobe.IsRogue(village, title)
	return {
		Village = not rogue and Catalog.Villages[village] and village or nil,
		Former = rogue and Catalog.Villages[bandVillage or ""] and bandVillage or nil,
		Rogue = rogue, Known = Catalog.Ranks[title] ~= nil,
		Rank = Catalog.Ranks[title] or (string.find(title, "kage", 1, true) and 6) or 0,
		Anbu = title == "Anbu", Medic = class == "Medical" or string.find(title, "Medic", 1, true) ~= nil,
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
			if allBands and s.Id == "band" then names = { "HeadbandHead", "HeadbandNeck", "HeadbandArmL", "HeadbandArmR", "HeadbandWaist" } end
			for _, name in names do
				table.insert(parts, { name, piece.Fixed and piece.Fixed[name] or colour.Over or colour.Tint })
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
	return Wardrobe.Who(read(folder, "Village"), read(folder, "Title"), read(folder, "HeadbandVillage"), read(folder, "Class"))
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
	local out, used = { Slots = {}, Pieces = {}, Looks = {}, Saved = {}, Hides = Catalog.Hides, Worn = Wardrobe.Clean(record.Worn, who, mine) }, {}
	for _, p in Catalog.Pieces do
		local open = Wardrobe.Allowed(p, who, mine)
		-- closed pieces are shown only when the own village gives them later
		if open or (p.Village and p.Village == who.Village) then
			local parts = {}
			for _, name in (p.Shirt or p.Pants) and {} or p.Kit do table.insert(parts, kit():FindFirstChild(name)) end
			used[p.Slot] = true
			table.insert(out.Pieces, { Id = p.Id, Slot = p.Slot, Name = p.Name, Rank = not open and p.Need or nil, Open = open, Colours = p.Colours, Shirt = p.Shirt, Pants = p.Pants, Kit = p.Kit, Fixed = p.Fixed, Parts = parts })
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
