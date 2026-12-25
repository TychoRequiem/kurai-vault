-- TESTING only: two dummies on a floor of their own, high up; no player leaves the menu. Run on the Server in a play session, with SaveInStudio false and TravelServer off.
-- _G.T.cast(jutsu id, aim or nil, place of the foe or nil) ; _G.T.log = what he lost, blow by blow
assert(game.PlaceId == 18519811112 and game.ServerStorage:FindFirstChild("SaveInStudio", true).Value == false)
local p, O = game.Players:GetPlayers()[1], Vector3.new(0, 3000, 0)
local f = Instance.new("Part")
f.Name, f.Anchored, f.Size, f.Position, f.Material, f.Color, f.Parent = "TESTING_Floor", true, Vector3.new(300, 4, 300), O - Vector3.new(0, 2, 0), Enum.Material.Ground, Color3.fromRGB(104, 80, 62), workspace
p.ReplicationFocus = f
local function dummy(n, at, look)
	local m = game.Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R6)
	m.Name = n
	local e, h = Instance.new("Folder"), Instance.new("Folder")
	e.Name, e.Parent, h.Name, h.Parent = "Effects", m, "HitBy", e
	m.Humanoid.MaxHealth, m.Humanoid.Health = 4000, 4000
	m:PivotTo(CFrame.lookAt(at, look))
	m.Parent = workspace.Alive
	for _, d in m:GetChildren() do if d:IsA("BodyColors") then d:Destroy() end end
	for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Color = d.Name == "Head" and Color3.fromRGB(214, 172, 124) or d.Name:find("Leg") and Color3.fromRGB(50, 52, 60) or n:find("Foe") and Color3.fromRGB(120, 70, 62) or Color3.fromRGB(88, 98, 84) end end
	return m
end
local a, b = dummy("TESTING_Caster", O + Vector3.new(0, 3, 0), O + Vector3.new(0, 3, -20)), dummy("TESTING_Foe", O + Vector3.new(0, 3, -20), O + Vector3.new(0, 3, 0))
local J, B, CD, D = require(game.ServerScriptService.Kurai.Abilities.Jutsu), require(game.ReplicatedStorage.Kurai.JutsuBook), require(game.ReplicatedStorage.Kurai.ClassData), require(game.ServerScriptService.Services.DamageService)
local T = { a = a, b = b, O = O, log = {}, J = J }
_G.T = T
local was = 4000
b.Humanoid.HealthChanged:Connect(function(v) if was - v > 0.4 then table.insert(T.log, math.floor((was - v) * 10 + 0.5) / 10) end was = v end)
local proxy = { damage = function(_, t, pk) return D.damage(a, t, pk) end }
T.cast = function(id, aim, foeAt)
	for _, m in { a, b } do
		for _, c in m.Effects:GetChildren() do if c.Name ~= "HitBy" then c:Destroy() end end
		m.Effects.HitBy:ClearAllChildren()
		m.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero
	end
	a:PivotTo(CFrame.lookAt(O + Vector3.new(0, 3, 0), O + Vector3.new(0, 3, -20)))
	b:PivotTo(CFrame.lookAt(foeAt or O + Vector3.new(0, 3, -20), O + Vector3.new(0, 3, 0)))
	task.wait(0.1)
	table.clear(T.log)
	local j = B.ById[id]
	local n, form, part, mods = B.resolve(j, CD)
	local ok, e = pcall(J.execute, { player = p, character = a, aim = aim or b.HumanoidRootPart.Position, damage = proxy, classId = "Ninjutsu", damageMult = 1, jutsu = { nature = n, form = form, formPart = part, mods = mods, learned = true, ink = j } })
	return ok and "" or " ERROR " .. tostring(e)
end
-- list: { id, seconds to wait, foe's place, aim }
T.run = function(list)
	local out = {}
	for _, x in list do
		local e = T.cast(x[1], x[4], x[3])
		task.wait(x[2])
		table.insert(out, x[1] .. " [" .. table.concat(T.log, ", ") .. "]" .. e)
	end
	return table.concat(out, "\n")
end
return "ready"
