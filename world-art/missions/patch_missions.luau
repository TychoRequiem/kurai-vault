-- Patches the mission modules to ServerStorage.Missions.KuraiMissionSpots. Ran in main, Sand, Mist and Leaf.
-- Needs the module KuraiMissionSpots to be there already.
local SES = game:GetService("ScriptEditorService")
local M = game.ServerStorage.Missions
local old = game.ServerStorage:FindFirstChild("KuraiCombatOld")
local out = {}
local pending = {}
local function save(s, src)
	local fn, err = loadstring(src)
	assert(fn, s.Name .. ": " .. tostring(err))
	table.insert(pending, { s, src })
end
local function write()
	for _, one in pending do
		local s, src = one[1], one[2]
		local name = s.Name .. "_missions_2026-12-23"
		if not old:FindFirstChild(name) then
			local b = Instance.new(s.ClassName)
			b.Name = name
			if b:IsA("Script") then b.Disabled = true end
			b.Source = s.Source
			b.Parent = old
		end
		SES:UpdateSourceAsync(s, function() return src end)
	end
end
local function esc(t) return (t:gsub("%p", "%%%0")) end
local function rep(src, a, b, n, who)
	local r, c = src:gsub(esc(a), function() return b end)
	assert(n == nil and c > 0 or c == n, who .. " anchor " .. a:sub(1, 50) .. " x" .. c)
	return r
end
local SITE = 'mission.Spawns["Spawn"..rng]'
for _, n in { "Antenna", "Forest", "Dojo", "Subdue", "Cart", "Escort", "Letter", "Pizza", "Pig", "Scroll", "Headband", "Bomb", "Litter", "Trash", "Water" } do
	local s = M[n]
	local src = s.Source
	assert(not src:find("KuraiMissionSpots"), n .. " done already")
	src = rep(src, "local module = {}", "local module = {}\nlocal Spots = require(script.Parent:WaitForChild(\"KuraiMissionSpots\")) -- KuraiMissionSpots 2026-12-23", 1, n)
	if n == "Litter" or n == "Trash" or n == "Water" then
		src = rep(src, "game.Workspace.Missions." .. n .. "[leaderStats.Village.Value]", 'Spots.Pick("' .. n .. '", leaderStats.Village.Value)', 1, n)
	else
		src = rep(src, "local mission = game.Workspace.Missions." .. n, 'local site = Spots.Pick("' .. n .. '")', 1, n)
		src = src:gsub("local rng = math%.random%(1,2%)", ""):gsub("local rng = 1 %-%-math%.random%(1,2%)", "")
		src = src:gsub(esc(SITE .. '["Spawn"..rng]'), "site.Letter"):gsub(esc(SITE .. ".TurnIns"), "site")
		src = src:gsub(esc(SITE), "site"):gsub("mission%.Spawns%.Spawn1", "site")
		assert(not src:find("%f[%w]mission%.") and not src:find("%f[%w]rng%f[%W]"), n .. " still uses old spots")
	end
	src = src:gsub("(party%d)%.Members:GetChildren%(%)", "Spots.Members(%1)")
	src = src:gsub("(local plr = game%.Players:FindFirstChild%(v%.Name%))", '%1 if not (plr and plr.Character and plr.Character:FindFirstChild("Effects")) then continue end')
	src = src:gsub("_G%.MissionWon%((party%d)", "Spots.Settle(%1) _G.MissionWon(%1")
	src = src:gsub("tool%.Parent = plr%.Backpack", 'tool:SetAttribute("KuraiMission", true) tool.Parent = plr.Backpack')
	src = src:gsub("workspace%.Missions:WaitForChild%((%l+)%)", "%1"):gsub("cha?r:WaitForChild%(pizza%)", "pizza")
	src = src:gsub("RequestStreamAroundAsync%(pig%)", "RequestStreamAroundAsync(pig.HumanoidRootPart.Position)"):gsub("RequestStreamAroundAsync%((%l+)%)", "RequestStreamAroundAsync(%1.Position)")
	if n == "Pizza" then
		src = src:gsub("Effects%.Effects", "Effects"):gsub("([%s])v%.Effects", "%1plr.Character.Effects")
	end
	if n == "Dojo" or n == "Subdue" then
		src = rep(src, 'char.Effects:FindFirstChild("Ragdolled") and char.Effects:FindFirstChild("Executable")', "Spots.Down(plr, char)", 2, n)
		local c1, c2
		src, c1 = src:gsub("if %((%w+)%.Position %- char%.HumanoidRootPart%.Position%)", "if not Spots.Down(plr, char) and (%1.Position - char.HumanoidRootPart.Position)")
		src, c2 = src:gsub("local num = 0%s+local knum = 0%s+for a, b in pairs%(Spots%.Members%(party(%d)%)%) do.-winner = (%d)%s+(%a+) = true%s+end%s+end%s+end",
			"if not (complete or failed) and Spots.AllDown(party%1, team%1kod) then winner = %2 %3 = true end")
		assert(c1 == (n == "Dojo" and 1 or 2) and c2 == 2, n .. " ko " .. c1 .. " " .. c2)
	end
	if n == "Subdue" then
		local c
		src, c = src:gsub("plr:LoadCharacter%(%)", "task.delay(1, function() if plr.Parent then plr:LoadCharacter() end end)")
		assert(c >= 3, "respawns " .. c)
	end
	if n == "Antenna" then
		src = rep(src, "OUR VILLAGERS CAN'T WATCH THE NEWS BECAUSE THE ANTENNA IS BROKEN. FIX IT!", "THE SIGNAL MAST IS BROKEN AND NO WORD LEAVES THE VILLAGE. REPAIR IT!", 1, n)
		src = rep(src, "THE ANTENNA IS BLOCKING OUR SIGNAL AND THE KIDS CAN'T WATCH CARTOONS. MAKE SURE IT DOESN'T GET REPAIRED!", "THAT SIGNAL MAST GIVES US AWAY EVERY TIME. MAKE SURE IT DOESN'T GET REPAIRED!", 1, n)
	end
	if n == "Forest" then
		for key, words in {
			Start1 = "THE TREE IS BLOCKING AN AMAZING VIEW, CUT IT DOWN!",
			Start2 = "THESE HOOLIGANS ARE TRYING TO CUT DOWN THE TREE, WE'LL RUN OUT OF OXYGEN WITHOUT IT. STOP THEM!",
			Won1 = "Finally we can wake up to this great view.", Lost2 = "I CANT BREATHE.",
			Lost1 = "We will have to look at this tree for the rest of our lives.", Won2 = "The oxygen is secure.",
		} do
			src = rep(src, '"' .. words .. '"', 'Spots.Words("Forest", "' .. key .. '", "' .. words .. '")', nil, n)
		end
	end
	if n == "Bomb" then
		src = rep(src, "C4.PlaybackSpeed = ", "C4.beep.PlaybackSpeed = ", 1, n)
		src = src:gsub("(\n[ \t]*repeat wait%(%) until complete)(%s*\n)", "%1 if repaired then game.Debris:AddItem(C4, 3) end%2")
	end
	if n == "Escort" then src = src:gsub("(while not complete do%s+wait%(1%))", "%1 if complete then break end") end
	if n == "Water" then
		src = rep(src, '"WATER THE PLANTS."', 'Spots.Words("Water", "Start1", "WATER THE PLANTS.")', nil, n)
	end
	save(s, src)
	table.insert(out, n)
end
do
	local s = M.Supplies
	local src = rep(s.Source, "local mission = game.Workspace.Missions.Supplies", 'local mission = require(script.Parent:WaitForChild("KuraiMissionSpots")).Pick("Supplies") -- KuraiMissionSpots 2026-12-23', 1, "Supplies")
	save(s, src)
end
local P = game.ServerScriptService.PlayerInteraction
do
	local s = P.ServerEvents.Events
	local src = rep(s.Source, "local DropSpawn = game.Workspace.Missions.CrateEvent.Spawn", 'local Spots = require(game.ServerStorage:WaitForChild("Missions"):WaitForChild("KuraiMissionSpots")) -- KuraiMissionSpots 2026-12-23', 1, "Events")
	src = rep(src, "local DropOff = game.Workspace.Missions.CrateEvent.DropOff", "local DropSpawn, DropOff", 1, "Events")
	src = rep(src, "local function CrateEvent()", 'local function CrateEvent()\n\tlocal crateSpots = Spots.Pick("CrateEvent")\n\tif not crateSpots then return end\n\tDropSpawn, DropOff = crateSpots.Spawn, crateSpots.DropOff', 1, "Events")
	src = rep(src, 'DropSpawn["Spawn"..rng]', "DropSpawn:GetChildren()[(rng - 1) % #DropSpawn:GetChildren() + 1]", nil, "Events")
	save(s, src)
end
do
	local s = P.Economy.EconomyGui
	local src = rep(s.Source, "supplies = game.ServerStorage.Missions.Supplies", 'supplies = game.ServerStorage.Missions.Supplies\nsupplySpots = require(game.ServerStorage.Missions:WaitForChild("KuraiMissionSpots")) -- KuraiMissionSpots 2026-12-23', 1, "Gui")
	src = rep(src, "membs >= membsReq and not supplies.Active.Value", 'membs >= membsReq and supplySpots.Ready("Supplies") and not supplies.Active.Value', 1, "Gui")
	src = rep(src, "elseif supplies.Active.Value then", 'elseif not supplySpots.Ready("Supplies") then\n\t\t\t\t\t\terMes.Text = "Their stores are out of reach from here"\n\t\t\t\t\telseif supplies.Active.Value then', 1, "Gui")
	save(s, src)
end
-- the queue: main has the ink boards (KuraiCounters), the villages still the old ones until the package update
do
	local s = P.MissionQueueSystem
	local src = s.Source
	src = rep(src, "local queue = {}", 'local Spots = require(game.ServerStorage:WaitForChild("Missions"):WaitForChild("KuraiMissionSpots")) -- KuraiMissionSpots 2026-12-23\nlocal queue = {}', 1, "Queue")
	src = rep(src, "if tab[mission] and (", "if tab and tab[mission] and Spots.Ready(mission) and (", 1, "Queue")
	local c
	src, c = src:gsub("local (mission1?) = require%(game%.ServerStorage%.Missions%[mission%]%)%s+%1%.Mission%((squad%d),(squad%d)%)", "Spots.Run(mission, %2, %3)")
	assert(c == 3, "queue runs " .. c)
	src = rep(src, "while wait(1) do\n\tqueueChanged()\nend", 'while wait(1) do\n\tlocal ok, why = pcall(queueChanged) -- one missing character must not stop the desk for good\n\tif not ok then warn("[MissionQueue] " .. tostring(why)) end\nend', 1, "Queue")
	src = rep(src, "\nfunction removeNil(tbl)", [[

-- which ranks have work in this place
local BY_RANK = { E = EMissions, D = DMissions, C = CMissions }
local function offered(rank, village)
	if rank == "F" then return Spots.Ready("Litter", village) end
	for name in BY_RANK[rank] or {} do
		if Spots.Ready(name) then return true end
	end
	return false
end

function removeNil(tbl)]], 1, "Queue")
	if src:find("KuraiCounters") then
		src = rep(src, "require(game.ServerStorage.Missions.Litter).Mission(playerParty)", 'Spots.Run("Litter", playerParty)', 1, "Queue")
		src = rep(src, "\tlocal data = game.ServerStorage.PlayerData\n\tif not playerParty then", '\tlocal data = game.ServerStorage.PlayerData\n\tif not offered(c, data[player.Name].Village.Value) then return "No such work here." end\n\tif not playerParty then', 1, "Queue")
		src = rep(src, "\t\t\t\tlocal slip = SLIPS[rank]\n", "\t\t\t\tif not offered(rank, own) then continue end\n\t\t\t\tlocal slip = SLIPS[rank]\n", 1, "Queue")
		src = rep(src, "Name = slip[1], Words = slip[2], Place", 'Name = Spots.Words(nil, "Slip" .. rank, slip[1]), Words = slip[2], Place', 1, "Queue")
		src = rep(src, '"The antenna, or the old tree"', '"The signal mast, or the old tree"', 1, "Queue")
	else
		src, c = src:gsub("local mission1 = require%(game%.ServerStorage%.Missions%[supermisions%[rng%]%]%)%s+mission1%.Mission%(playerParty%)", "Spots.Run(supermisions[rng], playerParty)")
		assert(c == 1, "old litter " .. c)
		src = rep(src, "local function a(player,c)\n", "local function a(player,c)\n\tif not offered(c, game.ServerStorage.PlayerData[player.Name].Village.Value) then return end\n", 1, "Queue")
	end
	save(s, src)
end
write()
return #pending .. " patched " .. table.concat(out, " ")
