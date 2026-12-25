-- Run once in Edit. Backs up and patches the five spawn/menu scripts for travel between places.
-- Every anchor must occur exactly once, and every result must compile, before anything is written.
local SSS, SS = game:GetService("ServerScriptService"), game:GetService("ServerStorage")
local SES = game:GetService("ScriptEditorService")
local menu = SSS:FindFirstChild("LoadMenu", true)
local REQ = 'require(game:GetService("ServerScriptService"):WaitForChild("KuraiTravel"):WaitForChild("Travel"))'

local jobs = {
	{ SSS:FindFirstChild("SpawnResolver", true), "SpawnResolver", {
		{ '	local newLeaf = flags and flags:FindFirstChild("NewLeafSpawn")\n', [[
	-- KuraiTravel 2026-12-22: in a village's own place, only spots inside that village count
	local role = flags and flags:FindFirstChild("PlaceRole")
	if role and role.Value ~= "All" then
		local Travel = ]] .. REQ .. [[

		return Travel.KeyForPosition(p) == role.Value and v.Value or nil
	end
	local newLeaf = flags and flags:FindFirstChild("NewLeafSpawn")
]] },
	} },
	{ menu, "LoadMenu", {
		{ "	load:Clone().Parent = Player:WaitForChild(\"PlayerGui\")\n", [[
	-- KuraiTravel 2026-12-22: the menu place only sends you on; arriving from another place skips the menu
	local menuOnly = Travel.Role() == "Menu"
	local gui = load:Clone()
	gui:SetAttribute("MenuOnly", menuOnly)
	gui:SetAttribute("AutoPlay", not menuOnly and (Travel.Arrival(Player)))
	gui.Parent = Player:WaitForChild("PlayerGui")
	if menuOnly then return end
]] },
		{ "local load = script.Load\n", "local load = script.Load\nlocal Travel = " .. REQ .. "\n" },
	} },
	{ menu.Load.Script, "LoadMenuScript", {
		{ 'local SpawnResolver = require(game:GetService("ServerScriptService").SpawnResolver)\n',
			'local SpawnResolver = require(game:GetService("ServerScriptService").SpawnResolver)\nlocal Travel = ' .. REQ .. "\n" },
		{ "	local savedCF = SpawnResolver.SavedCFrame(stats)\n", [[
	-- KuraiTravel: someone who walked here from another village arrives at that road
	local savedCF = Travel.ArrivalCFrame(player) or SpawnResolver.SavedCFrame(stats)
]] },
		{ "remote.OnServerEvent:Connect(function(player, action)\n", [[
-- KuraiTravel: in the menu place Play sends the player to the village they belong in
local function missing(value)
	return not value or value.Value == "" or value.Value == "Not Chosen"
end

local function leaveMenu(player)
	local stats = ServerStorage:WaitForChild("PlayerData"):FindFirstChild(player.Name)
	if not stats or missing(stats:FindFirstChild("Name")) or missing(stats:FindFirstChild("Gender")) then
		remote:FireClient(player, "Retry")
		return
	end
	used = true
	local watch
	local function giveBack()
		if watch then watch:Disconnect() watch = nil end
		used = false
		remote:FireClient(player, "Retry")
	end
	if not Travel.Go(player, Travel.HomeOf(stats)) then
		giveBack()
		return
	end
	if not player:GetAttribute("KuraiTravelling") then
		giveBack()
		return
	end
	watch = player:GetAttributeChangedSignal("KuraiTravelling"):Connect(function()
		if not player:GetAttribute("KuraiTravelling") then giveBack() end
	end)
end

remote.OnServerEvent:Connect(function(player, action)
]] },
		{ "	if used then return end\n	local character = player.Character\n", [[
	if used then return end
	if Travel.Role() == "Menu" then
		leaveMenu(player)
		return
	end
	local character = player.Character
]] },
	} },
	{ menu.Load.LocalScript, "LoadMenuLocal", {
		{ "	if action == \"Ready\" and pressed then\n", [[
	if action == "Retry" and pressed and not finished then
		-- KuraiTravel: the journey didn't start, show the menu again
		pressed = false
		if fadeGui then
			local old = fadeGui
			fadeGui = nil
			local tween = TweenService:Create(fade, TweenInfo.new(0.4), { BackgroundTransparency = 1 })
			tween:Play()
			tween.Completed:Wait()
			old:Destroy()
		end
		return
	end
	if action == "Ready" and pressed then
]] },
		{ "menu.Frame.TextButton.MouseButton1Click:Connect(function()\n	if pressed then return end\n", [[
local function play()
	if pressed then return end
	if player.PlayerGui:FindFirstChild("NamePicker") then return end -- KuraiTravel: choose a name first
]] },
		{ "	task.delay(READY_TIMEOUT, function()\n		if not finished then finish(nil) end\n	end)\nend)", [[
	if menu:GetAttribute("MenuOnly") then return end
	task.delay(READY_TIMEOUT, function()
		if not finished then finish(nil) end
	end)
end

menu.Frame.TextButton.MouseButton1Click:Connect(play)

-- KuraiTravel: coming from another place, go straight in behind a black screen
if menu:GetAttribute("AutoPlay") then
	menu.Frame.Visible = false
	play()
	fade.BackgroundTransparency = 0
end]] },
	} },
	{ SSS.PlayerInteraction.ChooseName, "ChooseName", {
		{ "game.Players.CharacterAutoLoads = false\n", "game.Players.CharacterAutoLoads = false\n-- KuraiTravel 2026-12-22: the menu place never loads a character, it only lets you choose a name\nlocal menuOnly = " .. REQ .. '.Role() == "Menu"\n' },
		{ "				if player.Parent == game.Players then\n", "				if player.Parent == game.Players and not menuOnly then\n" },
		{ '			if joining and player:GetAttribute("KuraiMenuSpawn") then return end\n', '			if menuOnly then return end\n			if joining and player:GetAttribute("KuraiMenuSpawn") then return end\n' },
	} },
}

local ready = {}
for _, job in jobs do
	local scr, tag, edits = job[1], job[2], job[3]
	assert(scr, "missing " .. tag)
	local s = scr.Source:gsub("\r\n", "\n")
	assert(not s:find("KuraiTravel", 1, true), tag .. " already patched")
	for i, e in edits do
		local a, b = s:find(e[1], 1, true)
		assert(a, tag .. " anchor " .. i .. " not found")
		assert(not s:find(e[1], b + 1, true), tag .. " anchor " .. i .. " not unique")
		s = s:sub(1, a - 1) .. e[2] .. s:sub(b + 1)
	end
	local fn, err = loadstring(s)
	assert(fn, tag .. ": " .. tostring(err))
	table.insert(ready, { scr, tag, s })
end
if DRY then return "dry run ok " .. #ready end
for _, r in ready do
	local copy = r[1]:Clone()
	for _, c in copy:GetChildren() do c:Destroy() end
	copy.Name = r[2] .. "_travel_2026-12-22"
	if copy:IsA("BaseScript") then copy.Disabled = true end
	copy.Parent = SS.KuraiCombatOld
	SES:UpdateSourceAsync(r[1], function() return r[3] end)
	assert(r[1].Source == r[3], r[2] .. " not written")
end
return "patched " .. #ready
