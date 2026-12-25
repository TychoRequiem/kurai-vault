-- Farm, bounty board, apartments, barber, white scarf and headband stands also react with a drawn sword (KuraiCounters.Hear);
-- the ropes of the rock training get the round strand picture. Run after fixes_2026-12-23.luau, in Edit, once per place.
local PLACE, WRITE = _G.StandsPlace, _G.StandsWrite
assert(game.PlaceId == PLACE, "wrong place")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local TAG, TOP = "KuraiStands 2026-12-23", "-- KuraiStands 2026-12-23: Hear = the stand also reacts with a drawn sword (see KuraiCounters)\n"
local SES, SS, out = game:GetService("ScriptEditorService"), game.ServerStorage, {}
local PI = game.ServerScriptService.PlayerInteraction
local HEAR = "require(game.ServerScriptService.PlayerInteraction.KuraiCounters).Hear("
local jobs = {}

local function source(s) return (s.Source:gsub("\r\n", "\n")) end
local function plan(s, label, edits, top)
	local src = source(s)
	if src:find(TAG, 1, true) then table.insert(out, "had it: " .. label) return end
	local new = src
	for _, e in edits do
		local parts, from = {}, 1
		for _ = 1, e[3] or 1 do
			local a, b = new:find(e[1], from, true)
			assert(a, label .. " anchor " .. e[1]:sub(1, 40))
			table.insert(parts, new:sub(from, a - 1) .. e[2])
			from = b + 1
		end
		assert(not new:find(e[1], from, true), label .. " anchor too often " .. e[1]:sub(1, 40))
		new = table.concat(parts) .. new:sub(from)
	end
	if top then new = TOP .. new end
	assert(loadstring(new), label .. " does not compile")
	table.insert(jobs, { s, src, new, label })
end

plan(PI.KuraiCounters, "KuraiCounters", {
	{ "function Counters.Held(player, part)\n", "-- KuraiStands 2026-12-23: the detector can also hang on the model around the part (a grown plant)\nlocal function detectorOf(part)\n\tlocal at = part\n\tfor _ = 1, 4 do\n\t\tif not at or at == workspace then return nil end\n\t\tlocal found = at:FindFirstChildOfClass(\"ClickDetector\")\n\t\tif found then return found end\n\t\tat = at.Parent\n\tend\n\treturn nil\nend\nfunction Counters.Held(player, part)\n" },
	{ "local detector = part:FindFirstChildOfClass(\"ClickDetector\")", "local detector = detectorOf(part)" },
})
plan(game.ReplicatedStorage.KuraiInk.Counter, "Counter", {
	{ "\t\tlocal detector = hit and hit.Instance:FindFirstChildOfClass(\"ClickDetector\")\n", "\t\tlocal at, detector = hit and hit.Instance, nil -- KuraiStands 2026-12-23: or on the model around it\n\t\tfor _ = 1, 4 do\n\t\t\tif not at or at == workspace then break end\n\t\t\tdetector = at:FindFirstChildOfClass(\"ClickDetector\")\n\t\t\tif detector then break end\n\t\t\tat = at.Parent\n\t\tend\n" },
})
local CLICK, HEARD = "clickDetector.MouseClick:Connect(", HEAR .. "clickDetector, "
plan(PI.FarmHandler, "FarmHandler", { { CLICK, HEARD } }, true)
plan(PI.BingoBook.BingoDataHandler, "BingoDataHandler", { { CLICK, HEARD } }, true)
plan(PI.Apartments.ApartmentHandler, "ApartmentHandler", { { CLICK, HEARD, 4 } }, true)
plan(PI.MineHandler, "MineHandler", { { "buyPlate.Head.ClickDetector.MouseClick:Connect(", HEAR .. "buyPlate.Head.ClickDetector, " } }, true)
plan(SS.Trainings.Rock, "Rock", {
	{ "beamToUse.FaceCamera, beamToUse.Width0, beamToUse.Width1, beamToUse.TextureLength = true, 0.4, 0.4, 0.75", "beamToUse.FaceCamera, beamToUse.Width0, beamToUse.Width1, beamToUse.TextureLength = true, 0.3, 0.3, 0.6 -- KuraiStands 2026-12-23: round strand, as the rope on the rock\n\t\tbeamToUse.Texture, beamToUse.TextureMode, beamToUse.TextureSpeed, beamToUse.Segments = \"rbxassetid://128293991801542\", Enum.TextureMode.Wrap, 0, 1" },
	{ "Color3.fromRGB(124, 96, 62)", "Color3.fromRGB(168, 142, 98)" },
})
local kinds = {}
for i, s in workspace:GetDescendants() do
	if i % 20000 == 0 then task.wait() end
	if s.ClassName ~= "Script" or not s.Enabled then continue end
	local stand = s.Parent
	local kind = stand.Name:match("^Headband: .+") or stand.Name:match("^White Scarf") or stand.Name:match("^HAIRCUT$") or stand.Name:match("^Sell Ore$")
	local head = kind and stand:FindFirstChild("Head")
	if not head or not head:FindFirstChildOfClass("ClickDetector") then continue end
	local own = source(s):find("\nhead.ClickDetector.MouseClick:Connect(", 1, true) and "head.ClickDetector" or "script.Parent.Head.ClickDetector"
	plan(s, kind, { { "\n" .. own .. ".MouseClick:Connect(", "\n" .. HEAR .. own .. ", " } }, true)
	kinds[kind] = (kinds[kind] or 0) + 1
end
for kind, n in kinds do table.insert(out, "stand: " .. kind .. " x" .. n) end

if WRITE then
	local store = SS.KuraiCombatOld
	for i, j in jobs do
		local name, kept = j[4]:gsub("[^%w]", "") .. "_stands_2026-12-23", false
		for _, c in store:GetChildren() do if c.Name == name and c.Source == j[2] then kept = true end end
		if not kept then
			local c = Instance.new("ModuleScript")
			c.Name, c.Parent = name, store
			SES:UpdateSourceAsync(c, function() return j[2] end)
		end
		SES:UpdateSourceAsync(j[1], function() return j[3] end)
		assert(j[1].Source == j[3], j[4])
	end
end
table.insert(out, (WRITE and "written: " or "would write: ") .. #jobs)
return table.concat(out, "\n")
