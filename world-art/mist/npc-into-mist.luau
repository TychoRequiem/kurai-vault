-- KuraiNPC into the Mist (2026-12-23, npc3). NOT RUN YET. Run in Studio, Edit, never in a playtest. Nothing here publishes.
-- 1. MAIN (18519811112), WRITE = true: makes ServerStorage.KuraiNPCMove. Select it, Ctrl+C. (The same folder serves the Leaf, the Sand and the Mist.)
-- 2. MIST (118521070278340): select ServerStorage, Ctrl+Shift+V. Run with WRITE = false: lists what is missing and checks every spot and walk.
-- 3. MIST, WRITE = true: puts everything in its place (old copies go to KuraiCombatOld), makes ServerScriptService.KuraiNPCPeople (Mist, Ground).
--    KuraiFlags.NPCSystem stays false. Delete KuraiNPCMove in both places afterwards.
-- First bring the packages up to date in the Mist (PACKAGES below; the owner publishes them); this script does not touch what is inside a package.
-- By hand, before step 2: PATCHES (lines in the NPC note, vault-inbox/2026-12-22-agent-npc-system.md). Undo: remove the new items, put back the copies ending in TAG.
local WRITE = false

local MAIN, PLACE, VILLAGE, TAG = 18519811112, 118521070278340, "Mist", "_npcmove_2026-12-23"
local SES = game:GetService("ScriptEditorService")
local HttpService = game:GetService("HttpService")
local ServerStorage, ServerScriptService = game:GetService("ServerStorage"), game:GetService("ServerScriptService")

-- copied by hand: { parent, name }
local COPY = {
	{ "ReplicatedStorage", "KuraiInk" }, { "ReplicatedStorage", "KuraiItemLooks" }, { "ReplicatedStorage", "KuraiWardrobeNet" }, { "ReplicatedStorage", "KuraiNPC" },
	{ "ServerStorage", "KuraiClothing" }, { "ServerScriptService", "KuraiNPC" },
	{ "StarterPlayer.StarterPlayerScripts", "KuraiNPCClient" }, { "StarterPlayer.StarterPlayerScripts", "KuraiClothFar" },
}
-- come with a new package version: { what must be there, package, needed for }
local PACKAGES = {
	{ "ServerStorage.Assets.Faces.Families", "Assets", "faces; without it the system stays off" },
	{ "ServerScriptService.PlayerInteraction.KuraiCreator", "PlayerInteraction", "body and hair; without it the system stays off" },
	{ "ServerScriptService.PlayerInteraction.KuraiCounters", "PlayerInteraction", "shop and board screens" },
}
-- lines of code other scripts need: { script, word, needed for }
local PATCHES = {
	{ "ServerScriptService.DataStore.Handler", "NpcMemory", "people remember a player" },
	{ "ServerScriptService.Kurai.IntroService", "NameSpoken", "a name said out loud is learnt" },
}

local function find(path)
	local at = game
	for word in path:gmatch("[^.]+") do at = at and at:FindFirstChild(word) end
	return at
end

local function write(module, source)
	assert(loadstring(source))
	SES:UpdateSourceAsync(module, function() return source end)
	assert(module.Source == source, module.Name .. " was not written")
end

local out = {}
local function say(...) table.insert(out, string.format(...)) end

---------------------------------------------------------------- main: pack
if game.PlaceId == MAIN then
	for _, item in COPY do
		local thing = find(item[1] .. "." .. item[2])
		say("%s.%s: %s", item[1], item[2], thing and #thing:GetDescendants() + 1 .. " objects" or "MISSING IN MAIN")
	end
	if WRITE then
		assert(not ServerStorage:FindFirstChild("KuraiNPCMove"), "KuraiNPCMove is already there")
		local move = Instance.new("Folder")
		move.Name = "KuraiNPCMove"
		for n, item in COPY do
			local box = Instance.new("Folder")
			box.Name = "Item" .. n
			box:SetAttribute("To", item[1])
			assert(find(item[1] .. "." .. item[2]), item[2] .. " is missing"):Clone().Parent = box
			box.Parent = move
		end
		move.Parent = ServerStorage
		say("KuraiNPCMove is ready to copy")
	end
	return table.concat(out, "\n")
end

---------------------------------------------------------------- village: what is missing
assert(game.PlaceId == PLACE, "wrong place")
local flag = find("ReplicatedStorage.KuraiFlags.NPCSystem")
assert(find("ReplicatedStorage.KuraiFlags"), "KuraiFlags is missing")
assert(not flag or flag.Value == false, "NPCSystem has to be false")
if not flag then say("flag  NPCSystem is not here yet: step 3 makes it, false") end
local move, ready = ServerStorage:FindFirstChild("KuraiNPCMove"), true
local carried = {}
for _, box in move and move:GetChildren() or {} do
	for _, thing in box:GetChildren() do carried[box:GetAttribute("To") .. "." .. thing.Name] = thing end
end
for _, item in COPY do
	local path = item[1] .. "." .. item[2]
	local here = find(path)
	if not here and not carried[path] then ready = false end
	say("copy  %s: %s", path, carried[path] and (here and "replaces the copy here" or "new") or here and "already here" or "MISSING")
end
for _, item in PACKAGES do
	if not find(item[1]) then say("PACKAGE %s needs its new version (%s)", item[2], item[3]) end
end
for _, item in PATCHES do
	local target = find(item[1])
	if not (target and target.Source:find(item[2], 1, true)) then say("PATCH %s has no %s yet (%s); the lines are in the NPC note", item[1], item[2], item[3]) end
end
-- hair by number: an older creator has six styles and gives everybody the wrong one
local options = find("ServerScriptService.PlayerInteraction.KuraiCreator.Options")
if options then
	local ok, list = pcall(function() return loadstring(options.Source)().Hair end)
	if not ok or #list < 20 then say("PACKAGE PlayerInteraction is too old: %s hair styles, 20 needed", ok and #list or "no") ready = false end
end
if not ready then return table.concat(out, "\n") end

---------------------------------------------------------------- village: its people on today's ground (reads only, apart from the probe of Streets.Bake, which it removes)
local function part(path) return carried[path] or find(path) end
local npc, shared_ = part("ServerScriptService.KuraiNPC"), part("ReplicatedStorage.KuraiNPC")
-- always from the source: require in Edit keeps the first version it saw
local function load(module) return assert(loadstring(module.Source))() end
local Streets, Build, Routine, Config = load(npc.Streets), load(npc.Build), load(shared_.Routine), load(shared_.Config)
assert(npc:FindFirstChild("Extras"), "KuraiNPC.Extras (head cloth, straw hat) is missing: pack again in main")
local village = load(npc[VILLAGE .. "Plan"])
assert(village.Name == VILLAGE)
local ground = Streets.Bake(table.unpack(village.Area))
local json = HttpService:JSONEncode(Build.Public(village, ground, Streets, Routine, Config)) -- stops with a clear message when a spot has no ground or no way
local data = Routine.Load(json)
say("%d people, %d spots, %d walks, %d kB for a client", #data.People, #data.Places, #data.Paths, #json // 1024)

local skip = {}
for _, item in workspace:GetDescendants() do
	if item:IsA("BasePart") and item.Transparency >= 0.9 and not item.CanCollide then table.insert(skip, item) end
end
local ray = RaycastParams.new()
ray.FilterType = Enum.RaycastFilterType.Exclude
ray.FilterDescendantsInstances = skip

-- spots: floor under the feet, nothing solid within an arm's width
local wrong = 0
for name, p in village.Places do
	if p.Room or p.Seat then continue end
	local y = p.Y or village.Area[5]
	if not p.Y then
		for _, place in data.Places do
			if math.abs(place.X - p[1]) < 0.01 and math.abs(place.Z - p[2]) < 0.01 then y = place.Y break end
		end
	end
	local floor = workspace:Raycast(Vector3.new(p[1], y + 2.5, p[2]), Vector3.new(0, -5, 0), ray)
	local block
	for _, up in { 1.6, 2.6, 3.6, 4.4 } do
		for n = 0, 7 do
			local side = Vector3.new(math.cos(n * math.pi / 4), 0, math.sin(n * math.pi / 4)) * 0.6
			local hit = floor and workspace:Raycast(floor.Position + Vector3.new(0, up, 0) - side, side * 2, ray)
			block = block or hit and hit.Instance
		end
	end
	if not floor or math.abs(floor.Position.Y - y) > 0.9 or block then
		wrong += 1
		say("SPOT %s (%.1f, %.1f): %s", name, p[1], p[2], not floor and "no floor" or block and "in " .. block:GetFullName() or "floor is off by " .. math.floor((floor.Position.Y - y) * 10) / 10)
	end
end

-- walks: a body half as wide as a person, along every straight piece. Seats are left out: people climb onto those.
local seat, seen, blocked, pieces = {}, {}, 0, 0
for _, place in data.Places do
	if place.Seat then seat[place.X .. "," .. place.Z] = true end
end
for n, path in data.Paths do
	for i = 1, #path.Points - 1 do
		local a, b = path.Points[i], path.Points[i + 1]
		local key = tostring(a) .. tostring(b)
		if seen[key] or seat[path[i * 3 - 2] .. "," .. path[i * 3]] or seat[path[i * 3 + 1] .. "," .. path[i * 3 + 3]] or (b - a).Magnitude < 0.3 then continue end
		seen[key] = true
		pieces += 1
		local up = Vector3.new(0, 2.6, 0)
		local hit = workspace:Blockcast(CFrame.lookAt(a + up, b + up), Vector3.new(1, 2.2, 0.4), b - a, ray)
		if hit then
			blocked += 1
			if blocked <= 25 then say("WALK %d touches %s at %.0f, %.0f", n, hit.Instance:GetFullName(), hit.Position.X, hit.Position.Z) end
		end
	end
	if n % 25 == 0 then task.wait() end
end

-- the day: nobody stands inside somebody else
local pairs_ = {}
for t = 0, Routine.Day - 1, 10 do
	local at = {}
	for _, person in data.People do
		local s = Routine.At(data, person, t, {})
		if not s.Inside and not s.Walking then table.insert(at, { person.Id, s.Pos }) end
	end
	for i, one in at do
		for j = i + 1, #at do
			if (one[2] - at[j][2]).Magnitude < 1.6 then
				local key = one[1] .. " and " .. at[j][1]
				pairs_[key] = (pairs_[key] or 0) + 1
			end
		end
	end
end
for key, times in pairs_ do
	if times > 2 then say("CLOSE %s, %d times a day", key, times) end
end
say("check: %d wrong spots, %d of %d walking pieces touch something (a corner brushed is fine, a wall is not: move the spot in the plan)", wrong, blocked, pieces)

if not WRITE then return table.concat(out, "\n") end

---------------------------------------------------------------- village: put it in
local old = ServerStorage:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
old.Name, old.Parent = "KuraiCombatOld", ServerStorage
local function backup(thing)
	if old:FindFirstChild(thing.Name .. TAG) then return end
	local copy = thing:Clone()
	copy.Name = thing.Name .. TAG
	for _, item in copy:GetDescendants() do
		if item:IsA("BaseScript") then item.Enabled = false end
	end
	if copy:IsA("BaseScript") then copy.Enabled = false end
	copy.Parent = old
end
for path, thing in carried do
	local here = find(path)
	if here then
		backup(here)
		here.Parent = nil
	end
	thing:Clone().Parent = find(path:match("^(.*)%.[^.]+$"))
end

-- the people of this place: one line that points at the plan, and the baked map
local people = ServerScriptService:FindFirstChild("KuraiNPCPeople")
if not people then
	people = Instance.new("Folder")
	people.Name, people.Parent = "KuraiNPCPeople", ServerScriptService
end
local function module(name)
	local here = people:FindFirstChild(name)
	if here then backup(here) return here end
	here = Instance.new("ModuleScript")
	here.Name, here.Parent = name, people
	return here
end
write(module(VILLAGE), 'return require(game:GetService("ServerScriptService").KuraiNPC.' .. VILLAGE .. "Plan) -- npc3 2026-12-23\n")
local map = module("Ground")
write(map, Streets.Write(ground))
if not flag then
	flag = Instance.new("BoolValue")
	flag.Name, flag.Value, flag.Parent = "NPCSystem", false, find("ReplicatedStorage.KuraiFlags")
end
assert(flag.Value == false)
say("done. NPCSystem is still false; save the place, then the playtest from the NPC note")
return table.concat(out, "\n")
