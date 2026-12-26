-- KuraiGrowth 2026-12-26: the small edits in scripts that already existed. Run in Edit, once per place (Leaf, main):
--   loadstring(<this source>)()("check") says whether every anchor fits; ("run") backs up and writes.
-- Undo: ServerStorage.KuraiCombatOld.<Name>_growth_2026-12-26.
local SSS, SP, SS = game:GetService("ServerScriptService"), game:GetService("StarterPlayer"), game:GetService("ServerStorage")
local Editor = game:GetService("ScriptEditorService")
local TAG = "_growth_2026-12-26"

local EDITS = {
	{ SSS.DataStore.Handler, {
		{ '	["JutsuPoints"] = "KC_JutsuPoints",', '	["JutsuPoints"] = "KC_JutsuPoints",\n	["StatProgress"] = "KC_StatProgress", -- KuraiGrowth 2026-12-26: parts of a point not yet earned' },
		{ '		key = keys["JutsuPoints"],\n	})', '		key = keys["JutsuPoints"],\n	})\n	addValue({\n		valueType = "StringValue",\n		valueName = "StatProgress",\n		defaultValue = "{}",\n		key = keys["StatProgress"],\n	})' },
	} },
	{ SSS.Kurai.StatsService, {
		-- the rank comes from the title; without one from the level, never from the old number rank
		{ '	if rank >= 20 then return "Top"\n	elseif rank >= 14 then return "Jonin"\n	elseif rank >= 8 then return "Chunin"\n	elseif rank >= 3 then return "Genin"\n	end',
			'	-- KuraiGrowth 2026-12-26: levels only (owner); a pupil stays a pupil, somebody without a rank counts by level\n	if string.find(t, "academy") then return "Academy" end\n	rank = tonumber(readValue(player, "Level", 1)) or 1\n	if rank > 90 then return "Top"\n	elseif rank > 60 then return "Jonin"\n	elseif rank > 30 then return "Chunin"\n	elseif rank > 10 then return "Genin"\n	end' },
		{ 'function StatsService.cap(player, stat)', '-- real = true: the cap of the rank, also while testing is open (growing always stops there)\nfunction StatsService.cap(player, stat, real)' },
		{ '		if v and v.Value == true then return 100 end', '		if v and v.Value == true and not real then return 100 end' },
		{ 'local progress = {} -- [player] = {[stat] = fractional points not yet stored}', 'local HttpService = game:GetService("HttpService")\nlocal progress = {} -- [player] = {[stat] = fractional points not yet stored}\n-- KuraiGrowth 2026-12-26: parts of a point are saved too (every trip to another village is a new server)\nlocal used, wrote = {}, {} -- [player][stat] = { Since, Sum } of growing by use; when the parts were last written\nlocal USE_PER_HOUR = 5\nlocal function parts(player)\n	if not progress[player] then\n		local ok, saved = pcall(HttpService.JSONDecode, HttpService, readValue(player, "StatProgress", "{}"))\n		progress[player] = {}\n		for stat, n in ok and type(saved) == "table" and saved or {} do\n			if VALUE_NAME[stat] and type(n) == "number" and n > 0 and n < 1 then progress[player][stat] = n end\n		end\n	end\n	return progress[player]\nend\nlocal function keepParts(player, now)\n	if not now and wrote[player] and os.clock() - wrote[player] < 5 then return end\n	wrote[player] = os.clock()\n	local v = dataFolder(player) and dataFolder(player):FindFirstChild("StatProgress")\n	if not v then return end\n	local out = {}\n	for stat, n in parts(player) do out[stat] = math.floor(n * 1000) / 1000 end\n	v.Value = HttpService:JSONEncode(out)\nend' },
		{ 'Players.PlayerRemoving:Connect(function(p) progress[p] = nil end)', 'Players.PlayerRemoving:Connect(function(p) progress[p], used[p], wrote[p] = nil, nil, nil end)' },
		{ '	if source == "use" then amount = math.min(amount, USE_GAIN_MAX) end', '	if source == "use" then\n		-- at most so much per hour by use, so standing there hitting each other is no training\n		used[player] = used[player] or {}\n		local mine = used[player][stat]\n		if not mine or os.clock() - mine.Since > 3600 then\n			mine = { Since = os.clock(), Sum = 0 }\n			used[player][stat] = mine\n		end\n		amount = math.min(amount, USE_GAIN_MAX, USE_PER_HOUR - mine.Sum)\n		if amount <= 0 then return 0, v.Value end\n		mine.Sum += amount\n	end\n	-- the higher it is, the slower it grows\n	if source ~= "admin" then amount /= 1 + v.Value / 40 end' },
		{ '	local cap = StatsService.cap(player, stat)\n	if v.Value >= cap then return 0, v.Value end\n	progress[player] = progress[player] or {}\n	local acc = (progress[player][stat] or 0) + amount', '	local cap = StatsService.cap(player, stat, source ~= "admin")\n	if v.Value >= cap then return 0, v.Value end\n	local acc = (parts(player)[stat] or 0) + amount' },
		{ '		v.Value = new\n		changed:Fire(player, stat, new)\n	end', '		v.Value = new\n		changed:Fire(player, stat, new)\n	end\n	keepParts(player, gained > 0)' },
	} },
	{ SSS.Services.CombatCore, {
		{ '"Medical", "Fuinjutsu" } do', '"Medical", "Fuinjutsu", "_Growth" } do -- KuraiGrowth 2026-12-26' },
	} },
	{ SSS.Kurai.CastingService, {
		{ 'local function cleanAim(char, aim)', '-- KuraiGrowth 2026-12-26: casting makes the hands faster and the chakra deeper\nlocal function grow(player, cost, signs, practising)\n	task.spawn(function()\n		local ok, err = pcall(function() require(script.Parent.Abilities._Growth).Cast(player, cost, signs, practising) end)\n		if not ok then warn("[Kurai CastingService] growth: " .. tostring(err)) end\n	end)\nend\n\nlocal function cleanAim(char, aim)' },
		{ '	CastingService.startCooldown(player, cdKey, cd)\n', '	CastingService.startCooldown(player, cdKey, cd)\n	grow(player, cost, #st.raw, practising)\n' },
		{ '	CastingService.startCooldown(player, slot, cd)\n', '	CastingService.startCooldown(player, slot, cd)\n	grow(player, cost, 0, false)\n' },
	} },
	{ SSS.Kurai.JutsuService, {
		{ 'function Service.natures(player)', '-- KuraiGrowth 2026-12-26: every level gives one point; a jutsu costs this many, the very first ones nothing\nlocal COST = { E = 0, D = 2, C = 4, B = 6, A = 8 }\nlocal function points(player)\n	local data = game:GetService("ServerStorage"):FindFirstChild("PlayerData")\n	data = data and data:FindFirstChild(player.Name)\n	return data and data:FindFirstChild("JutsuPoints")\nend\nfunction Service.cost(player, jutsu)\n	if player:GetAttribute("KuraiDevAllNatures") then return 0 end -- TESTING\n	return COST[jutsu.Rank] or 1\nend\nfunction Service.canPay(player, jutsu)\n	local mine = points(player)\n	return mine == nil or mine.Value >= Service.cost(player, jutsu)\nend\n\nfunction Service.natures(player)' },
		{ '	write(player, id, 0)\n	source = type(source)', '	if not Service.canPay(player, jutsu) then return false, "points" end\n	local mine = points(player)\n	if mine then mine.Value -= Service.cost(player, jutsu) end\n	write(player, id, 0)\n	source = type(source)' },
		{ '	local ok = Service.study(player, id, { kind = "teacher", who = who })\n	if not ok then return "Not today." end', '	local ok, why = Service.study(player, id, { kind = "teacher", who = who })\n	if why == "points" then return "Not this one. Not yet. Go out, do some work, get knocked down twice. Then come back." end\n	if not ok then return "Not today." end' },
	} },
	{ SP.StarterCharacterScripts.MiscHandler, {
		{ '	if rank >= 3 and Stats.Title.Value == "Academy Student" then', '	if rank >= 3 and Stats.Title.Value == "Academy Student" and not kuraiStatsFor(LocalPlayer) then -- KuraiGrowth 2026-12-26: the levels decide' },
		{ '	if Stats.Rank.Value >= 3 and Stats.Title.Value == "Academy Student"  then', '	if Stats.Rank.Value >= 3 and Stats.Title.Value == "Academy Student" and not kuraiStatsFor(LocalPlayer) then -- KuraiGrowth' },
		{ '		if newExp >= rankExp and isready then', '		if newExp >= rankExp and isready and not kuraiStatsFor(LocalPlayer) then -- KuraiGrowth: no old number ranks any more' },
		{ '	taiboost.Value = (Stats.Experience.Value / 937.5) * 0.75', '	taiboost.Value = kuraiStatsFor(LocalPlayer) and 0 or (Stats.Experience.Value / 937.5) * 0.75 -- KuraiGrowth: Strength and Dexterity took over' },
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
	local ready, report = {}, {}
	for _, job in EDITS do
		local script_, text = job[1], job[1].Source
		if text:find("KuraiGrowth", 1, true) then
			table.insert(report, script_.Name .. ": already done")
			continue
		end
		local good = true
		for i, edit in job[2] do
			local n = count(text, edit[1])
			if n ~= 1 then
				good = false
				table.insert(report, ("%s: anchor %d found %d times"):format(script_.Name, i, n))
			else
				local a, b = text:find(edit[1], 1, true)
				text = text:sub(1, a - 1) .. edit[2] .. text:sub(b + 1)
			end
		end
		if good then
			local fine, problem = loadstring(text)
			if not fine then
				good = false
				table.insert(report, script_.Name .. ": " .. tostring(problem))
			end
		end
		if good then table.insert(ready, { script_, text }) end
	end
	if #report > 0 and mode ~= "force" then
		local bad = false
		for _, line in report do bad = bad or not line:find("already done", 1, true) end
		if bad then return "NOTHING WRITTEN\n" .. table.concat(report, "\n") end
	end
	if mode == "check" then return "all anchors fit: " .. #ready .. "\n" .. table.concat(report, "\n") end
	for _, job in ready do
		local copy = job[1]:Clone()
		copy.Name = job[1].Name .. TAG
		if copy:IsA("BaseScript") then copy.Enabled = false end
		copy.Parent = SS.KuraiCombatOld
		Editor:UpdateSourceAsync(job[1], function() return job[2] end)
		table.insert(report, job[1].Name .. ": written")
	end
	return table.concat(report, "\n")
end
