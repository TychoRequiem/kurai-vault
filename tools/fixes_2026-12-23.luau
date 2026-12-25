-- Kurai fixes 2026-12-23: shop plates, mission text, rock training, rope, Grip, clicks with a drawn sword. Edit only, publishes nothing. May be run again.
-- Set PLACE to the place you mean. WRITE = false only checks. Everything is checked before anything is written.
local PLACE, WRITE = 0, false
assert(game.PlaceId == PLACE, "wrong place")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local SES, SS, RS = game:GetService("ScriptEditorService"), game.ServerStorage, game.ReplicatedStorage
local PI = game.ServerScriptService.PlayerInteraction
local TAG, MARK, out = "_fixes_2026-12-23", "KuraiFixes 2026-12-23", {}

local P = {
{ PI.Economy.EconomyManager, "EconomyManager", {
	{ "shopClone.Head.CFrame = v.CFrame\n", [[shopClone.Head.CFrame = v.CFrame
							-- KuraiFixes 2026-12-23: the marker decides how large the plate is, so neighbours never overlap; a small one shows its name only from close by
							shopClone.Head.Size = v.Size
							if v.Size.X < 2 then
								shopClone.Head.CanCollide, shopClone.Head.CastShadow = false, false
								shopClone.Humanoid.NameDisplayDistance = 14
								shopClone.Humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
							end
]] },
	{ "head.ClickDetector.MouseClick:Connect(Counters.Good({", "Counters.Hear(head.ClickDetector, Counters.Good({" },
} },
{ PI.MissionQueueSystem, "MissionQueueSystem", {
	{ "x.MouseClick:Connect(function(b) click(b, rank, part.Position) end)", "Counters.Hear(x, function(b) click(b, rank, part.Position) end) -- KuraiFixes 2026-12-23" },
	{ "x.MouseClick:Connect(function(b) click(b, one[1], part.Position) end)", "Counters.Hear(x, function(b) click(b, one[1], part.Position) end)" },
} },
{ PI.KuraiCounters, "KuraiCounters", {
	{ "if net then\n\tlocal ask = Instance.new(\"RemoteFunction\")\n", [[-- KuraiFixes 2026-12-23: Roblox gives no click to a ClickDetector while a tool is in the hand. The client then names the part it clicked;
-- only a detector signed up here, in reach, of somebody who really holds a tool counts. Counters.Open keeps a double click apart (OPEN_EVERY).
local heard, lastHeld = {}, setmetatable({}, { __mode = "k" })
function Counters.Hear(detector, handler)
	heard[detector] = handler
	detector.Destroying:Once(function() heard[detector] = nil end)
	return detector.MouseClick:Connect(handler)
end
function Counters.Held(player, part)
	local now = os.clock()
	if lastHeld[player] and now - lastHeld[player] < 0.3 then return end
	lastHeld[player] = now
	if typeof(part) ~= "Instance" or not part:IsA("BasePart") or not part:IsDescendantOf(workspace) then return end
	local detector = part:FindFirstChildOfClass("ClickDetector")
	local handler = detector and heard[detector]
	local character = player.Character
	if not handler or not character or not character:FindFirstChildOfClass("Tool") then return end
	if near(player, part.Position, detector.MaxActivationDistance + 4) then handler(player) end
end

if net then
	local held = Instance.new("RemoteEvent")
	held.Name = "Held"
	held.OnServerEvent:Connect(Counters.Held)
	held.Parent = net
	local ask = Instance.new("RemoteFunction")
]] },
} },
{ RS.KuraiInk.Counter, "KuraiInk_Counter", {
	{ "\tnet:WaitForChild(\"Open\").OnClientEvent:Connect(function(...) Counter.receive(call, items, ...) end)\n", [[	net:WaitForChild("Open").OnClientEvent:Connect(function(...) Counter.receive(call, items, ...) end)
	-- KuraiFixes 2026-12-23: plates and boards also react with a drawn sword (see KuraiCounters.Hear). The swing itself is left alone
	local held, player = net:WaitForChild("Held"), Players.LocalPlayer
	game:GetService("UserInputService").InputBegan:Connect(function(input)
		if input.UserInputType ~= Enum.UserInputType.MouseButton1 or Ink.isOpen() then return end
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not root or not character:FindFirstChildOfClass("Tool") then return end
		local params = RaycastParams.new()
		params.FilterDescendantsInstances = { character }
		local x, y = input.Position.X, input.Position.Y
		local ray = workspace.CurrentCamera:ScreenPointToRay(x, y)
		local hit = workspace:Raycast(ray.Origin, ray.Direction * 200, params)
		local detector = hit and hit.Instance:FindFirstChildOfClass("ClickDetector")
		if not detector or (hit.Position - root.Position).Magnitude > detector.MaxActivationDistance then return end
		for _, item in player.PlayerGui:GetGuiObjectsAtPosition(x, y) do
			if item:IsA("GuiButton") and item.Active then return end
		end
		held:FireServer(hit.Instance)
	end)
]] },
} },
{ RS.KuraiInk, "KuraiInk", {
	{ "function Ink.fit(gui)\n", [[function Ink.fit(gui)
	-- KuraiFixes 2026-12-23: the Fit script inside a template (PlayerScripts) runs too. Menus then hid the template itself, and every text copied from it was born hidden
	if RunService:IsRunning() and not gui:FindFirstAncestorOfClass("PlayerGui") then return end
]] },
	{ "\tfor _, p in parts do Ink.hudPart(p[1]) end\n", "\tfor _, p in parts do Ink.waitForMenu(Ink.hudPart(p[1])) end\n" },
	{ "function Ink.unhush(key)\n", [[-- KuraiFixes 2026-12-23: a part that arrives while a full menu is open waits until it closes; unhush shows it
function Ink.waitForMenu(item)
	for _, o in holds do
		if not o.KeepHud and item.Visible then
			hidden[item] = true
			item.Visible = false
		end
	end
end

function Ink.unhush(key)
]] },
} },
{ game.StarterPlayer.StarterPlayerScripts.StarterPlayerScripts.LocalF, "LocalF", {
	{ "\tif not update then\n\t\tlocal gui = script.MissionText:Clone()\n", [[	if not update then
		-- KuraiFixes 2026-12-23: one line at a time; later updates went to the oldest one
		for _, old in player.PlayerGui:GetChildren() do
			if old.Name == "MissionText" then old:Destroy() end
		end
		local gui = script.MissionText:Clone()
]] },
} },
{ SS.Trainings.Rock, "Trainings_Rock", {
	{ "math.clamp(multi * expMax, expBase, expMax)\n", "math.clamp(multi * expMax, math.min(expBase, expMax), expMax) -- KuraiFixes 2026-12-23: a repeat has expMax 1, below expBase\n" },
	{ "\t\t\t\tbeamToUse.Attachment0 = ropeAttachClone\n", [[				beamToUse.Attachment0 = ropeAttachClone
				-- KuraiFixes 2026-12-23: thin, brown and turned to the camera, so the strand picture reads as a rope
				beamToUse.FaceCamera, beamToUse.Width0, beamToUse.Width1, beamToUse.TextureLength = true, 0.4, 0.4, 0.75
				beamToUse.Color, beamToUse.LightInfluence = ColorSequence.new(Color3.fromRGB(124, 96, 62)), 1
]] },
} },
{ game.StarterPack.Grip.Grip.Script.StateSetter, "Grip_StateSetter", {
	{ "local Player = game.Players.LocalPlayer\nlocal Character = Player.Character or Player.CharacterAdded:Wait()\nlocal Humanoid = Character:WaitForChild(\"Humanoid\")\n",
		"-- KuraiFixes 2026-12-23: this is a template; Grip puts a copy into the character. In the backpack it has nothing to do\nlocal Character = script.Parent\nlocal Humanoid = Character:IsA(\"Model\") and Character:WaitForChild(\"Humanoid\", 10)\nif not Humanoid then return end\n" },
} },
}

local plan, bad = {}, {}
for _, e in P do
	local s, src = e[1], e[1].Source:gsub("\r\n", "\n")
	if src:find("KuraiFixes", 1, true) then table.insert(out, "had it: " .. e[2]) continue end
	for i, r in e[3] do
		local a, b = src:find(r[1], 1, true)
		if not a or src:find(r[1], b + 1, true) then table.insert(bad, e[2] .. " #" .. i .. (a and " twice" or " missing")) continue end
		src = src:sub(1, a - 1) .. r[2] .. src:sub(b + 1)
	end
	local f, err = loadstring(src)
	if not f then table.insert(bad, e[2] .. " " .. tostring(err)) end
	table.insert(plan, { s, src, e[2] })
end
if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
if not WRITE then return "CHECK ONLY. Fits: " .. #plan .. "\n" .. table.concat(out, "\n") end
local store = SS:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
store.Name, store.Parent = "KuraiCombatOld", SS
for _, p in plan do
	if not store:FindFirstChild(p[3] .. TAG) then
		local c = Instance.new(p[1].ClassName)
		c.Name = p[3] .. TAG
		if c:IsA("BaseScript") then c.Enabled = false end
		c.Parent = store
		local old = p[1].Source
		SES:UpdateSourceAsync(c, function() return old end)
		assert(c.Source == old, "backup " .. p[3])
	end
	SES:UpdateSourceAsync(p[1], function() return p[2] end)
	assert(p[1].Source == p[2], p[3])
	table.insert(out, "changed: " .. p[3] .. " (" .. #p[2] .. ")")
end
return table.concat(out, "\n")
