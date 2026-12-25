-- Slow-motion preview in Edit (no playtest). _G.InkP.src = { InkFire = source } tries a version that is not installed. _G.InkP.load() after every install, then _G.InkP.play(slow, function(V) V.fly({...}) end); _G.InkP.clear() at the end
local P = { slow = 1 }
local K = game.ReplicatedStorage.Kurai
local real, t0, v0 = os.clock, os.clock(), 0
function P.clock() return v0 + (real() - t0) / P.slow end
function P.setSlow(s) v0 = P.clock() t0 = real() P.slow = s end
function P.wait(t) return task.wait((t or 0) * P.slow) end
function P.delay(t, f, ...) return task.delay((t or 0) * P.slow, f, ...) end
P.debris = { AddItem = function(_, i, t) task.delay((t or 1) * P.slow, function() i:Destroy() end) end }
function P.info(t, ...) return TweenInfo.new(t * P.slow, ...) end
local function patch(s)
	s = s:gsub("os%.clock%(%)", "_G.InkP.clock()"):gsub("task%.wait%(", "_G.InkP.wait("):gsub("task%.delay%(", "_G.InkP.delay(")
	s = s:gsub('game:GetService%("Debris"%)', "_G.InkP.debris"):gsub("TweenInfo%.new%(", "_G.InkP.info(")
	s = s:gsub("local function step%(dt%)", "local function step(dt)\n\tdt /= _G.InkP.slow")
	s = s:gsub("cam%.CFrame %*=", "local _ = cam.CFrame *")
	return s
end
function P.load()
	P.clear()
	local box = Instance.new("Folder")
	box.Name = "TESTING_InkPreview"
	for _, n in { "InkFX", "InkView", "InkGround", "InkFire", "InkWater", "InkLightning", "InkWind", "InkRock", "InkFlame", "InkThorns" } do
		if K:FindFirstChild(n) then
			local m = Instance.new("ModuleScript")
			m.Name, m.Source, m.Parent = n, patch(P.src and P.src[n] or K[n].Source), box
		end
	end
	K.InkParts:Clone().Parent = box
	box.Parent = workspace
	P.V = require(box.InkView)
	P.V.FX.load()
	workspace.KuraiInkFX.DescendantAdded:Connect(function(d) if d:IsA("ParticleEmitter") then d.TimeScale = 1 / P.slow end end)
	return P.V
end
function P.play(slow, fn)
	P.setSlow(slow)
	task.spawn(fn, P.V)
end
function P.clear()
	for _, n in { "TESTING_InkPreview", "KuraiInkFX", "TESTING_Floor", "TESTING_Man" } do
		local o = workspace:FindFirstChild(n)
		if o then o:Destroy() end
	end
end
function P.floor(mat, color, at)
	local f = Instance.new("Part")
	f.Name, f.Anchored, f.Size, f.CFrame, f.Material, f.Color = "TESTING_Floor", true, Vector3.new(200, 2, 200), CFrame.new(at - Vector3.new(0, 1, 0)), mat, color
	f.Parent = workspace
	local m = game.Players:CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R6)
	m.Name = "TESTING_Man"
	for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true p.Color = Color3.fromRGB(120, 125, 140) end end
	m:PivotTo(CFrame.new(at + Vector3.new(0, 3, 0)))
	m.Parent = workspace
	return m
end
_G.InkP = P
return P
