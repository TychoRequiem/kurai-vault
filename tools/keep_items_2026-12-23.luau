-- Run in Edit, once per place, then playtest and save. _G.KeepWrite = false only checks.
-- 1) Villages: price plate, craft board and MineHandler from the published PlayerInteraction package. 2) Sell Ore stands react with a drawn sword.
-- 3) MiscHandler keeps a saved item this place has no tool for. 4) Fish is saved like Dango.
local WRITE = _G.KeepWrite
local places = { [18519811112] = "main", [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local place = assert(places[game.PlaceId], "not a Kurai place")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local SES, SS = game:GetService("ScriptEditorService"), game.ServerStorage
local PI, store, out, jobs = game.ServerScriptService.PlayerInteraction, SS.KuraiCombatOld, { place }, {}
local function norm(s) return (s:gsub("\r\n", "\n")) end
local function once(src, a, b, label)
	local i, j = src:find(a, 1, true)
	assert(i and not src:find(a, j + 1, true), label .. ": anchor not exactly once")
	return src:sub(1, i - 1) .. b .. src:sub(j + 1)
end
local function job(s, new, label)
	if norm(s.Source) == new then table.insert(out, "had it: " .. label) return end
	assert(loadstring(new), label .. " does not compile")
	table.insert(jobs, { s, new, label })
end

local got = place ~= "main" and game:GetObjects("rbxassetid://113682680489328")[1]
local heads = {}
if got then
	job(PI.MineHandler, norm(got.MineHandler.Source), "MineHandler")
	for label, pair in { Economy = { PI.Economy.EconomyManager.ShopTemplate, got.Economy.EconomyManager.ShopTemplate }, MineHandler = { PI.MineHandler.ShopTemplate, got.MineHandler.ShopTemplate } } do
		local old, new = pair[1].Head, pair[2].Head
		if old.ClassName == new.ClassName and old.Size == new.Size then table.insert(out, "had it: plate " .. label) else table.insert(heads, { pair[1], old, new, label }) end
	end
end

local TOP = "-- KuraiStands 2026-12-23: Hear = the stand also reacts with a drawn sword (see KuraiCounters)\n"
local stands = 0
for i, s in workspace:GetDescendants() do
	if i % 20000 == 0 then task.wait() end
	if s.ClassName ~= "Script" or not s.Enabled or not s.Parent.Name:match("^Sell Ore$") then continue end
	local src = norm(s.Source)
	stands += 1
	if src:find("KuraiStands 2026-12-23", 1, true) then table.insert(out, "had it: Sell Ore") continue end
	local own = src:find("\nhead.ClickDetector.MouseClick:Connect(", 1, true) and "head.ClickDetector" or "script.Parent.Head.ClickDetector"
	job(s, TOP .. once(src, "\n" .. own .. ".MouseClick:Connect(", "\nrequire(game.ServerScriptService.PlayerInteraction.KuraiCounters).Hear(" .. own .. ", ", "Sell Ore"), "SellOre")
end
table.insert(out, "Sell Ore stands: " .. stands)

local misc = game.StarterPlayer.StarterCharacterScripts.MiscHandler
local src = norm(misc.Source)
if src:find("KuraiKeep 2026-12-23", 1, true) then table.insert(out, "had it: MiscHandler") else
	job(misc, once(src, "\t\tif not game.ServerStorage.Tools:FindFirstChild(statVal.Name) then\n\t\t\tstatVal:Destroy()\n\t\t\treturn\n", "\t\tif not game.ServerStorage.Tools:FindFirstChild(statVal.Name) then\n\t\t\treturn -- KuraiKeep 2026-12-23: this place has no such tool; the saved entry stays for the places that do (was statVal:Destroy())\n", "MiscHandler"), "MiscHandler")
end

local fish = SS.Tools:FindFirstChild("Fish", true)
assert(fish and fish:IsA("Tool"), "no Fish")
local needFish = not fish:FindFirstChild("CanSave")
table.insert(out, needFish and "Fish: gets CanSave" or "had it: Fish")

if WRITE then
	for _, j in jobs do
		local c = Instance.new("ModuleScript")
		c.Name, c.Parent = j[3] .. "_keep_2026-12-23", store
		local before = j[1].Source
		SES:UpdateSourceAsync(c, function() return before end)
		assert(c.Source == before, "backup " .. j[3])
		SES:UpdateSourceAsync(j[1], function() return j[2] end)
		assert(norm(j[1].Source) == j[2], j[3])
	end
	for _, h in heads do
		local new = h[3]:Clone()
		h[2].Name = "Head_" .. h[4] .. "_keep_2026-12-23"
		h[2].Parent = store
		new.Parent = h[1]
	end
	if needFish then
		local f = Instance.new("Folder")
		f.Name, f.Parent = "CanSave", fish
	end
end
if got then got:Destroy() end
local names = {}
for _, j in jobs do table.insert(names, j[3]) end
for _, h in heads do table.insert(names, "plate " .. h[4]) end
table.insert(out, (WRITE and "written: " or "would write: ") .. table.concat(names, ", "))
return table.concat(out, "\n")
