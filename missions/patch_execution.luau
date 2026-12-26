-- KuraiExecution 2026-12-26: rules of the owner. Run after patch_growth, once per place: loadstring(<source>)()("check" or "run").
--   "executing a player any time is a wipe"; leaving a fight while hunted or in PD "for any reason is an instant wipe".
-- Switch: ReplicatedStorage.KuraiFlags.ExecutionWipes (made here, true). False = only in PD, as before.
-- Undo: ServerStorage.KuraiCombatOld.<Name>_execution_2026-12-26.
local SSS, SP, SS, RS = game:GetService("ServerScriptService"), game:GetService("StarterPlayer"), game:GetService("ServerStorage"), game:GetService("ReplicatedStorage")
local Editor = game:GetService("ScriptEditorService")
local TAG = "_execution_2026-12-26"

local EDITS = {
	{ game:GetService("StarterPack").Grip.Grip.Script, "GripScript", {
		{ '								if game.ServerStorage.PermaDeath.Value == true then\n',
			'								-- KuraiExecution 2026-12-26 (owner): every execution of a player is a wipe\n								local always = game.ReplicatedStorage.KuraiFlags:FindFirstChild("ExecutionWipes")\n								local wiped = game.ServerStorage.PermaDeath.Value == true or always ~= nil and always.Value\n								if wiped then\n									data.Currency.Value += math.floor(edata.Currency.Value / 4) -- what they had on them, before everything is gone\n' },
		{ '								if data.Skills:FindFirstChild("Wallet Swipe") then\n', '								if wiped then\n									-- nothing left to take: from here on it is somebody new\n								elseif data.Skills:FindFirstChild("Wallet Swipe") then\n' },
	} },
	{ SP.StarterCharacterScripts.MiscHandler, "MiscHandler", {
		{ '		if Character.Effects:FindFirstChild("Combat") or Character.Effects:FindFirstChild("Kamui") or game.CollectionService:HasTag(LocalPlayer, "BeingHunted") then\n			if Stats:FindFirstChild("InCombat") then',
			'		-- KuraiExecution 2026-12-26: a trip to another village and a server that stops are not leaving a fight\n		local excused = workspace:GetAttribute("KuraiClosing") or LocalPlayer:GetAttribute("KuraiTravelling")\n		if not excused and (Character.Effects:FindFirstChild("Combat") or Character.Effects:FindFirstChild("Kamui") or game.CollectionService:HasTag(LocalPlayer, "BeingHunted")) then\n			if Stats:FindFirstChild("InCombat") then' },
		{ '			if game.CollectionService:HasTag(LocalPlayer, "BeingHunted") and Stats:FindFirstChild("Hunted") then',
			'			-- Hunted = whoever leaves now has lost this character (DataStore.Handler wipes before they can play again)\n			local inPD = game.ServerStorage.PermaDeath.Value or Stats:FindFirstChild("InPD") and Stats.InPD.Value\n			if (inPD or game.CollectionService:HasTag(LocalPlayer, "BeingHunted")) and Stats:FindFirstChild("Hunted") then' },
	} },
	{ SSS.Kurai.StatsService, "StatsService", {
		-- the last parts of a point are written as well, a few seconds later
		{ '	if not now and wrote[player] and os.clock() - wrote[player] < 5 then return end\n	wrote[player] = os.clock()',
			'	if not now and wrote[player] and os.clock() - wrote[player] < 5 then\n		if not queued[player] then\n			queued[player] = true\n			task.delay(5, function()\n				queued[player] = nil\n				if player.Parent then keepParts(player, true) end\n			end)\n		end\n		return\n	end\n	wrote[player] = os.clock()' },
		{ 'local function keepParts(player, now)', 'local queued, keepParts = {}, nil\nfunction keepParts(player, now)' },
	} },
	{ SSS.Kurai.Abilities._Growth, "_Growth", {
		{ 'game:BindToClose(function() closing = true end)', 'game:BindToClose(function()\n	closing = true\n	-- KuraiExecution 2026-12-26: a restart never costs anybody their character\n	workspace:SetAttribute("KuraiClosing", true)\n	for _, player in Players:GetPlayers() do\n		local folder = StatsService.dataFolder(player)\n		for _, name in { "InCombat", "Hunted" } do\n			local mark = folder and folder:FindFirstChild(name)\n			if mark then mark.Value = false end\n		end\n	end\nend)' },
	} },
}

local function count(text, part)
	local n, from = 0, 1
	while true do
		local a, b = text:find(part, from, true)
		if not a then return n end
		n, from = n + 1, b + 1
	end
end

return function(mode)
	local ready, bad, done = {}, {}, {}
	for _, job in EDITS do
		local text = job[1].Source
		if text:find("KuraiExecution", 1, true) or job[2] == "StatsService" and text:find("queued[player]", 1, true) then table.insert(done, job[2]) continue end
		for i, edit in job[3] do
			local n = count(text, edit[1])
			if n ~= 1 then table.insert(bad, ("%s: anchor %d found %d times"):format(job[2], i, n)) continue end
			local a, b = text:find(edit[1], 1, true)
			text = text:sub(1, a - 1) .. edit[2] .. text:sub(b + 1)
		end
		local fine, problem = loadstring(text)
		if not fine then table.insert(bad, job[2] .. ": " .. tostring(problem)) end
		table.insert(ready, { job[1], text, job[2] })
	end
	if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
	if mode == "check" then return ("all anchors fit: %d, already done: %s"):format(#ready, table.concat(done, ", ")) end
	for _, job in ready do
		local copy = job[1]:Clone()
		copy.Name = job[3] .. TAG
		if copy:IsA("BaseScript") then copy.Enabled = false end
		copy.Parent = SS.KuraiCombatOld
		Editor:UpdateSourceAsync(job[1], function() return job[2] end)
	end
	local flags = RS.KuraiFlags
	if not flags:FindFirstChild("ExecutionWipes") then
		local flag = Instance.new("BoolValue")
		flag.Name, flag.Value, flag.Parent = "ExecutionWipes", true, flags
	end
	return "written: " .. #ready
end
