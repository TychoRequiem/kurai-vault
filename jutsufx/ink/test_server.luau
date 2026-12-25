-- TESTING only (never in the place): server half of the jutsu check. Run in a play session on the Server, then test_client.luau on the Client.
assert(game.PlaceId == 18519811112)
assert(game.ServerStorage:FindFirstChild("SaveInStudio", true).Value == false)
local X0, Z0, Y0 = -50, 24156, 293.1
local oldRF, oldD = game.ReplicatedStorage:FindFirstChild("TESTING_RF"), workspace.Alive:FindFirstChild("TESTING_DummyA")
if oldRF then oldRF:Destroy() end if oldD then oldD:Destroy() end
task.wait(oldRF and 0 or 4)
local p = game.Players:GetPlayers()[1]
p:LoadCharacter()
task.wait(9)
require(game.ServerScriptService.Kurai.JutsuService)._command(p, "/jutsu all")
local m = game.Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R6)
m.Name = "TESTING_DummyA"
local e = Instance.new("Folder") e.Name = "Effects" e.Parent = m
local hb = Instance.new("Folder") hb.Name = "HitBy" hb.Parent = e
m.Humanoid.MaxHealth, m.Humanoid.Health = 4000, 4000
m:PivotTo(CFrame.new(X0 + 20, Y0, Z0))
m.Parent = workspace.Alive
for _, d in m:GetChildren() do if d:IsA("BodyColors") then d:Destroy() end end
for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Color = Color3.fromRGB(214, 172, 124) end end
local m2 = m:Clone()
m2.Name = "TESTING_DummyB"
local hits2, was2, two = {}, 4000, false
local m3 = m:Clone()
m3.Name = "TESTING_DummyC"
local three, hit3, was3 = false, 0, 4000
m3.Humanoid.HealthChanged:Connect(function(v) if was3 - v > 4 then hit3 += was3 - v end was3 = v end)
m2.Humanoid.HealthChanged:Connect(function(v)
	if was2 - v > 4 then table.insert(hits2, math.floor((was2 - v) * 10 + 0.5) / 10) end
	was2 = v
end)
local hits, was, low, t0 = {}, 4000, math.huge, os.clock()
m.Humanoid.HealthChanged:Connect(function(v)
	if was - v > 4 then table.insert(hits, math.floor((was - v) * 10 + 0.5) / 10) end
	was = v
end)
local spot = CFrame.lookAt(Vector3.new(X0, Y0, Z0), Vector3.new(X0 + 10, Y0, Z0))
local home = CFrame.new(X0 + 20, Y0, Z0) * CFrame.Angles(0, math.pi / 2, 0)
local hold = true
game:GetService("RunService").Heartbeat:Connect(function()
	local c = p.Character
	local q = c and c:FindFirstChild("HumanoidRootPart")
	if q and hold and ((q.Position - spot.Position) * Vector3.new(1, 0, 1)).Magnitude > 2 then c:PivotTo(spot) q.AssemblyLinearVelocity = Vector3.zero end
	if c and c:FindFirstChild("Humanoid") then low = math.min(low, c.Humanoid.Health - c.Humanoid.MaxHealth) end
end)
local rf = Instance.new("RemoteFunction")
rf.Name = "TESTING_RF"
rf.Parent = game.ReplicatedStorage
local wall
local function counts()
	local n, by = 0, {}
	for _, d in workspace:GetDescendants() do
		if d:IsDescendantOf(m) or d:IsDescendantOf(m2) or p.Character and d:IsDescendantOf(p.Character) then continue end
		n += 1
		if d.Name:find("^KuraiInk") or d.Name == "KuraiWall" then by[d.Name] = (by[d.Name] or 0) + 1 end
	end
	local s = "" for k, v in by do s ..= " " .. k .. v end
	return n, s
end
rf.OnServerInvoke = function(_, what, a, b)
	local char = p.Character
	if what == "set" then
		if wall then wall:Destroy() wall = nil end
		for _, c in e:GetChildren() do if c ~= hb then c:Destroy() end end
		hb:ClearAllChildren()
		for _, c in char.Effects:GetChildren() do if c.Name == "Stunned" or c.Name == "Ragdolled" then c:Destroy() end end
		home = CFrame.new(X0 + a, Y0, Z0) * CFrame.Angles(0, math.pi / 2, 0)
		m:PivotTo(home) m.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero
		char:PivotTo(spot) char.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero
		char.Humanoid.Health = char.Humanoid.MaxHealth
		p:SetAttribute("KuraiNoCD", true)
		p:SetAttribute("KuraiInfinite", nil)
		if b then
			wall = Instance.new("Part")
			wall.Name, wall.Anchored, wall.Size, wall.CFrame = "TESTING_Wall", true, Vector3.new(1, 14, 24), CFrame.new(X0 + b, 296, Z0)
			wall.Parent = workspace
		end
		m.Humanoid.Health = 4000
		m2.Parent = two and workspace.Alive or nil
		m3.Parent = three and workspace.Alive or nil
		if three then m3:PivotTo(home + Vector3.new(3, 0, -7)) m3.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero m3.Humanoid.Health = 4000 end
		if two then
			for _, c in m2.Effects:GetChildren() do if c.Name ~= "HitBy" then c:Destroy() end end
			m2.Effects.HitBy:ClearAllChildren()
			m2:PivotTo(home + Vector3.new(0, 0, 7)) m2.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero
			m2.Humanoid.Health = 4000
		end
		task.wait(0.2)
		was2 = m2.Humanoid.Health
		table.clear(hits2)
		was = m.Humanoid.Health
		table.clear(hits)
		return m.HumanoidRootPart.Position
	elseif what == "hits" then return hits, two and hits2 or nil
	elseif what == "low" then low = 0 return
	elseif what == "two" then two, three = a, b == true return
	elseif what == "third" then local x = hit3 hit3 = 0 return x
	elseif what == "nocd" then p:SetAttribute("KuraiNoCD", a) for k in p:GetAttributes() do if k:find("^KuraiCD_") then p:SetAttribute(k, nil) end end return
	elseif what == "chakra" then local c = char.Effects.Chakra if a then c.Value = a end return c.Value
	elseif what == "fx" then local f = Instance.new("Folder") f.Name = a f.Parent = char.Effects task.delay(b, function() f:Destroy() end) return
	elseif what == "end" then
		local ink = {} for _, l in game:GetService("LogService"):GetLogHistory() do if l.message:find("Ink") or l.message:find("CastingService") then table.insert(ink, l.message:sub(1, 160)) end end
		local n, s = counts()
		return { low = low, log = ink, n = n, s = s }
	end
end
_G.counts = counts
return "ready " .. counts()
