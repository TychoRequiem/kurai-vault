-- KuraiLoadNear 2026-12-26 (owner: "the game doesnt take so long to load"). The screen only waits for what is near you; the rest
-- (far away, sounds, animations, effects of moves) comes in behind it while you play. Limit 25 s instead of 90.
-- Run in Edit, once per place: loadstring(<source>)()("check" or "run"). Undo: KuraiCombatOld.Loading_near_2026-12-26.
-- Measure before and after: attribute WorldSeconds on the loading screen (see notes/cleanup-old-systems.md).
local L = game:GetService("ReplicatedFirst").KuraiLoading.Loading

local EDITS = {
	{ 'local WORLD_TIMEOUT = 90 -- never lock anyone in for good\nlocal QUIET = 1.5 -- nothing new for this long = finished\n',
		'-- KuraiLoadNear 2026-12-26: shorter limits, and only what is near counts\nlocal WORLD_TIMEOUT = 25 -- never lock anyone in for good\nlocal QUIET = 0.8 -- calm for this long = finished\nlocal STUCK = 3 -- no download finished for this long = waiting on does not help\nlocal NEAR = 350 -- studs around the player that have to be there before the screen goes\n' },
	{ 'local WAITING = 0 -- downloads that may still be open when we call it finished\n', 'local WAITING = 8 -- downloads that may still be open when we call it finished\n' },
	-- everything() gives two lists: what the screen waits for, and what comes later
	{ 'local function everything()\n	local list, seen = {}, {}\n	local function add(root)\n		for _, item in root:GetDescendants() do\n',
		'local function everything()\n	local list, seen, later = {}, {}, {}\n	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")\n	local centre = root and root.Position or workspace.CurrentCamera.CFrame.Position\n	local function soon(item, where)\n		if where == "later" or item:IsA("Sound") or item:IsA("Animation") then return false end\n		if where ~= "world" then return true end\n		local part = item:IsA("BasePart") and item or item:FindFirstAncestorWhichIsA("BasePart")\n		return part == nil or (part.Position - centre).Magnitude < NEAR + part.Size.Magnitude / 2\n	end\n	local function add(root, where)\n		for _, item in root:GetDescendants() do\n' },
	{ '				if key ~= "" and not seen[key] then\n					seen[key] = true\n					table.insert(list, item)\n				end\n',
		'				if key ~= "" and seen[key] ~= 2 then\n					-- the same picture can be far away first and near after that: near wins\n					if soon(item, where) then\n						seen[key] = 2\n						table.insert(list, item)\n					elseif not seen[key] then\n						seen[key] = 1\n						table.insert(later, item)\n					end\n				end\n' },
	{ '	add(workspace)\n	add(playerGui)\n', '	add(workspace, "world")\n	add(playerGui)\n' },
	{ '		if folder then add(folder) end\n	end\n	return list\nend\n', '		if folder then add(folder, "later") end\n	end\n	return list, later\nend\n' },
	{ '	while calm < seconds and left() > 0 do\n		fresh = 0\n		local step = task.wait(0.25)\n		if fresh > 12 or ContentProvider.RequestQueueSize > WAITING then calm = 0 else calm += step end\n	end\n',
		'	local open, stuck = math.huge, 0\n	while calm < seconds and stuck < STUCK and left() > 0 do\n		fresh = 0\n		local step = task.wait(0.25)\n		local queue = ContentProvider.RequestQueueSize\n		if fresh > 12 or queue > WAITING then calm = 0 else calm += step end\n		if fresh > 12 or queue ~= open then stuck = 0 else stuck += step end\n		open = queue\n	end\n' },
	{ '	settle(QUIET, left)\n	preload(everything(), math.max(left(), 0))\n	settle(QUIET, left)\n	cover:SetAttribute("WorldSeconds", os.clock() - start)\n',
		'	settle(QUIET, left)\n	local near, later = everything()\n	preload(near, math.max(left(), 0))\n	cover:SetAttribute("WorldSeconds", os.clock() - start)\n	cover:SetAttribute("WorldNear", #near)\n	cover:SetAttribute("WorldLater", #later)\n	-- the rest behind the game, a few at a time, so that what you look at goes first\n	task.spawn(function()\n		for i = 1, #later, 30 do\n			pcall(ContentProvider.PreloadAsync, ContentProvider, table.move(later, i, math.min(i + 29, #later), 1, {}))\n			task.wait(0.1)\n		end\n	end)\n' },
}

return function(mode)
	local text, bad = L.Source, {}
	if text:find("KuraiLoadNear", 1, true) then return "already done" end
	for i, edit in EDITS do
		local a, b = text:find(edit[1], 1, true)
		if not a or text:find(edit[1], b + 1, true) then table.insert(bad, "anchor " .. i .. (a and " twice" or " missing")) continue end
		text = text:sub(1, a - 1) .. edit[2] .. text:sub(b + 1)
	end
	local fine, problem = loadstring(text)
	if not fine then table.insert(bad, tostring(problem)) end
	if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
	if mode == "check" then return "all anchors fit" end
	local copy = L:Clone()
	copy.Name, copy.Enabled, copy.Parent = "Loading_near_2026-12-26", false, game:GetService("ServerStorage").KuraiCombatOld
	game:GetService("ScriptEditorService"):UpdateSourceAsync(L, function() return text end)
	return "written"
end
