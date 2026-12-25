-- Kurai: everything outside the packages, from main to a village (2026-12-23). NOT RUN IN A VILLAGE YET. Edit only. Publishes nothing.
-- 1. MAIN: run. Makes ServerStorage.KuraiMove. (Townspeople have their own folder KuraiNPCMove: npc-into-<village>.luau.) Copy both together.
-- 2. VILLAGE: select ServerStorage, Ctrl+Shift+V. Run with WRITE = false (lists), then WRITE = true. Old copies go to KuraiCombatOld with TAG.
-- 3. Delete KuraiMove in both places.
local WRITE = false
local TAG = "_move_2026-12-23"
local MAIN = 18519811112
local VILLAGES = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local ITEMS = {
	{ "StarterGui", "KuraiWardrobe" }, { "StarterGui", "MessageFrames" }, { "ReplicatedStorage", "Location" },
	{ "ServerStorage", "ConquestRewards" }, { "ServerStorage", "Contract" }, { "ServerStorage", "Ramen" },
	{ "ServerStorage", "Scroll" }, { "ServerStorage", "Trainings" }, { "ServerScriptService", "CMD" }, { "ServerScriptService", "DevStuff" },
}
-- One Sell Ore stand is neutral and serves everybody: it has no village check and keeps its own version.
-- The White Scarf stand outside Workspace.Shops is old and unused: left alone.
local STANDS = {
	{ key = "Sell Ore, village", name = "Sell Ore", is = function(_, src) return src:find("You can't sell to this village", 1, true) ~= nil end },
	{ key = "Sell Ore, neutral", name = "Sell Ore", is = function(_, src) return src:find("You can't sell to this village", 1, true) == nil end },
	{ key = "White Scarf", name = "White Scarf | $1500", is = function(x) return workspace:FindFirstChild("Shops") ~= nil and x:IsDescendantOf(workspace.Shops) end },
}
local SES, SS = game:GetService("ScriptEditorService"), game:GetService("ServerStorage")
local out = {}
local function say(s) table.insert(out, s) end
local function scripts(root)
	local list = {}
	for _, d in root:GetDescendants() do if d:IsA("LuaSourceContainer") then table.insert(list, d) end end
	return list
end
-- every stand of one kind, as its single script
local function stands(kind)
	local list, odd = {}, 0
	for _, x in workspace:GetDescendants() do
		if x.Name == kind.name and x:IsA("Model") then
			local s = scripts(x)
			if #s ~= 1 then odd += 1 elseif kind.is(x, s[1].Source) then table.insert(list, s[1]) end
		end
	end
	return list, odd
end
local function unpackaged(parent, name)
	local hit
	for _, x in parent:GetChildren() do
		if x.Name == name and not x:FindFirstChildOfClass("PackageLink") then
			assert(not hit, name .. " is there twice")
			hit = x
		end
	end
	return hit
end

if game.PlaceId == MAIN then
	assert(not SS:FindFirstChild("KuraiMove"), "KuraiMove is already there")
	local move = Instance.new("Folder")
	move.Name = "KuraiMove"
	for _, it in ITEMS do
		local x = assert(unpackaged(game:GetService(it[1]), it[2]), it[2] .. " is missing in main")
		local box = Instance.new("Folder")
		box.Name = it[1] .. "|" .. it[2]
		x:Clone().Parent = box
		box.Parent = move
		say(`{it[1]}.{it[2]} {x.ClassName} {#x:GetDescendants()}`)
	end
	for _, kind in STANDS do
		local list = stands(kind)
		assert(#list > 0, "no stand: " .. kind.key)
		for _, s in list do assert(s.Source == list[1].Source, "the stands differ: " .. kind.key) end
		local box = Instance.new("Folder")
		box.Name = "Stand|" .. kind.key
		local c = list[1]:Clone()
		if c:IsA("BaseScript") then c.Enabled = false end
		c.Parent = box
		box.Parent = move
		say(`stand {kind.key}: {#list} in main, {#c.Source} characters`)
	end
	move.Parent = SS
	return table.concat(out, "\n")
end

local village = assert(VILLAGES[game.PlaceId], "wrong place")
local move = assert(SS:FindFirstChild("KuraiMove"), "paste KuraiMove into ServerStorage first")
local store = SS:FindFirstChild("KuraiCombatOld")
if WRITE and not store then store = Instance.new("Folder") store.Name = "KuraiCombatOld" store.Parent = SS end
for _, it in ITEMS do
	local parent = game:GetService(it[1])
	local new = assert(move:FindFirstChild(it[1] .. "|" .. it[2]), it[2] .. " is not in KuraiMove"):GetChildren()[1]
	local have = unpackaged(parent, it[2])
	say(`{it[1]}.{it[2]} here {have and #have:GetDescendants() or "missing"} new {#new:GetDescendants()}`)
	if WRITE then
		if have then
			for _, s in scripts(have) do if s:IsA("BaseScript") then s.Enabled = false end end
			if have:IsA("BaseScript") then have.Enabled = false end
			have.Name = it[2] .. TAG
			have.Parent = store
		end
		new:Clone().Parent = parent
	end
end
-- first sort, then write: a new version may no longer match the test
local work = {}
for _, kind in STANDS do
	local list, odd = stands(kind)
	table.insert(work, { kind = kind, list = list, odd = odd })
end
for _, w in work do
	local box = assert(move:FindFirstChild("Stand|" .. w.kind.key), w.kind.key .. " is not in KuraiMove")
	local from = box:GetChildren()[1]
	say(`stand {w.kind.key}: {#w.list} here, {w.odd} without exactly one script`)
	if WRITE then
		for i, s in w.list do
			if s.Source ~= from.Source then
				local b = s:Clone()
				b.Name = `{w.kind.key} {i}{TAG}`
				if b:IsA("BaseScript") then b.Enabled = false end
				b.Parent = store
				SES:UpdateSourceAsync(s, function() return from.Source end)
			end
		end
	end
end
return `{village} {WRITE and "written" or "only listed"}\n` .. table.concat(out, "\n")