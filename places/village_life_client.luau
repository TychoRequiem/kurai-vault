-- KuraiVillageLife (2026-12-22): small movement close to the player, nothing on the server.
-- Cloth tagged KuraiSway swings from its top edge; birds tagged KuraiBird fly off when somebody comes near.
local CollectionService = game:GetService("CollectionService")
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local NEAR = 90
local MAX_CLOTH = 24
local STEP = 1 / 24
local SCARE = 11
local BACK_AFTER = 35

local player = Players.LocalPlayer
local cloth = {}
local birds = {}
local active = {}

local function addCloth(part)
	if part:IsA("BasePart") then
		cloth[part] = { rest = part.CFrame, phase = math.random() * 6.28, amp = part:GetAttribute("Sway") or 4 }
	end
end

local function addBird(model)
	if model:IsA("Model") then
		birds[model] = { rest = model:GetPivot(), away = false }
	end
end

for _, p in CollectionService:GetTagged("KuraiSway") do addCloth(p) end
for _, m in CollectionService:GetTagged("KuraiBird") do addBird(m) end
CollectionService:GetInstanceAddedSignal("KuraiSway"):Connect(addCloth)
CollectionService:GetInstanceAddedSignal("KuraiBird"):Connect(addBird)
CollectionService:GetInstanceRemovedSignal("KuraiSway"):Connect(function(p) cloth[p] = nil end)
CollectionService:GetInstanceRemovedSignal("KuraiBird"):Connect(function(m) birds[m] = nil end)

local function fly(model, info, from)
	info.away = true
	local value = Instance.new("NumberValue")
	local start = info.rest
	local dir = (start.Position - from) * Vector3.new(1, 0, 1)
	dir = dir.Magnitude > 0.1 and dir.Unit or Vector3.xAxis
	dir = (CFrame.Angles(0, math.rad(math.random(-40, 40)), 0) * dir)
	local goal = start.Position + dir * math.random(45, 70) + Vector3.new(0, math.random(28, 42), 0)
	local conn = value.Changed:Connect(function(t)
		if not model.Parent then return end
		local pos = start.Position:Lerp(goal, t) + Vector3.new(0, math.sin(t * 40) * 0.35, 0)
		model:PivotTo(CFrame.lookAt(pos, pos - dir) * CFrame.Angles(math.rad(-18), 0, math.sin(t * 60) * 0.5))
	end)
	local tween = TweenService:Create(value, TweenInfo.new(2.6, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Value = 1 })
	tween:Play()
	tween.Completed:Once(function()
		conn:Disconnect()
		value:Destroy()
		if model.Parent then model:PivotTo(CFrame.new(start.Position - Vector3.new(0, 400, 0))) end
		task.delay(BACK_AFTER, function()
			if model.Parent then
				model:PivotTo(start)
				info.away = false
			end
		end)
	end)
end

-- twice a second: which cloth is near, which birds get scared
task.spawn(function()
	while true do
		task.wait(0.5)
		local cam = workspace.CurrentCamera
		local eye = cam and cam.CFrame.Position
		if eye then
			local list = {}
			for part, info in cloth do
				local d = (info.rest.Position - eye).Magnitude
				if d < NEAR then table.insert(list, { part, info, d }) end
			end
			table.sort(list, function(a, b) return a[3] < b[3] end)
			for i = #list, MAX_CLOTH + 1, -1 do list[i] = nil end
			active = list
		end
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if root then
			for model, info in birds do
				if not info.away and (info.rest.Position - root.Position).Magnitude < SCARE then
					fly(model, info, root.Position)
				end
			end
		end
	end
end)

while true do
	task.wait(STEP)
	if #active > 0 then
		local t = os.clock()
		local parts, frames = table.create(#active), table.create(#active)
		for _, e in active do
			local part, info = e[1], e[2]
			if part.Parent then
				local h = part.Size.Y / 2
				local gust = 0.6 + 0.4 * math.sin(t * 0.37 + info.rest.X * 0.02)
				local a = math.rad(info.amp) * gust * math.sin(t * 1.5 + info.phase)
				local b = math.rad(info.amp * 0.4) * gust * math.sin(t * 2.3 + info.phase * 2)
				table.insert(parts, part)
				table.insert(frames, info.rest * CFrame.new(0, h, 0) * CFrame.Angles(a, 0, b) * CFrame.new(0, -h, 0))
			end
		end
		workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end
end
