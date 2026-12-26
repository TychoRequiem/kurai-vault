-- KuraiMissions 2026-12-26: shows what lies there for your mission and lets you do it with E. Asleep without a mission.
-- The server sends the list of places (only yours) and checks every one of them again.
local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local Shared = ReplicatedStorage:WaitForChild("KuraiMissions")
local Points, Act, Props = Shared:WaitForChild("Points"), Shared:WaitForChild("Act"), Shared:WaitForChild("Props")
local View = require(player:WaitForChild("PlayerScripts"):WaitForChild("KuraiNPCClient"):WaitForChild("View"))

local FLAT = Vector3.new(1, 0, 1)
local places, grounds, folder, running = {}, {}, nil, false
local target, showing, doing

local function rootOf()
	local character = player.Character
	local human = character and character:FindFirstChildOfClass("Humanoid")
	return human and human.Health > 0 and character:FindFirstChild("HumanoidRootPart") or nil, human
end

-- a lamp that has gone out: only on this screen
local function lampAt(floor)
	local regions = workspace:FindFirstChild("KuraiRegions")
	for _, region in regions and regions:GetChildren() or {} do
		local lamps = region:FindFirstChild("Lamps")
		for _, lamp in lamps and lamps:GetChildren() or {} do
			if lamp.Name == "waylamp" and ((lamp:GetPivot().Position - floor) * FLAT).Magnitude < 9 then return lamp end
		end
	end
	return nil
end
local function dim(place, out)
	if out and not (place.Lamp and place.Lamp.Parent) then place.Lamp, place.Was = lampAt(place.Floor), nil end
	local lamp = place.Lamp
	local light, paper = lamp and lamp:FindFirstChildWhichIsA("Light", true), lamp and lamp:FindFirstChild("paper", true)
	local skin = paper and paper:FindFirstChildOfClass("SurfaceAppearance")
	if not light or not skin then return end
	if out then
		if not place.Was then place.Was = { light.Brightness, skin.Color } end
		light.Brightness, skin.Color = 0, Color3.fromRGB(92, 84, 78)
	elseif place.Was then
		light.Brightness, skin.Color = place.Was[1], place.Was[2]
	end
end

local function put(place)
	local source = place.Prop and Props:FindFirstChild(place.Prop)
	if not source then return end
	local thing = source:Clone()
	thing:PivotTo(CFrame.new(place.Floor + Vector3.new(0, thing:GetExtentsSize().Y / 2 - 0.05, 0)) * CFrame.Angles(0, (place.Floor.X * 7 + place.Floor.Z) % 6.28, 0))
	for _, part in thing:GetDescendants() do
		if part:IsA("BasePart") then part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery = true, false, false, false end
	end
	thing.Parent = folder
	place.Thing = thing
end

local function away(place)
	if place.Thing then place.Thing:Destroy() end
	if place.Dark then dim(place, false) end
end

local function hint(words)
	if words == showing then return end
	showing = words
	View.hint(words, "E")
end

local function letGo()
	target = nil
	hint(nil)
	ContextActionService:UnbindAction("KuraiMission")
end

local function work(place)
	local root, human = rootOf()
	if doing or not root then return end
	doing = place
	local from, health, untilThen = root.Position, human.Health, os.clock() + place.Hold
	if place.Face then root.CFrame = CFrame.lookAt(root.Position, Vector3.new(place.Face.X, root.Position.Y, place.Face.Z)) end
	Act:FireServer("begin", place.N)
	hint(nil)
	-- one animation, or a list played in turn until the time is over
	local anims, turn, track, nextAt = type(place.Anim) == "table" and place.Anim or { place.Anim }, 0, nil, 0
	local function play()
		if #anims == 0 or os.clock() < nextAt or type(place.Anim) ~= "table" and track then return end
		turn = turn % #anims + 1
		local clip = ReplicatedStorage.DefaultAnims:FindFirstChild(anims[turn])
		if not clip then nextAt = math.huge return end
		if track then track:Stop(0.1) end
		track = human:FindFirstChildOfClass("Animator"):LoadAnimation(clip)
		track.Looped = false
		track:Play(0.12)
		nextAt = os.clock() + math.clamp(track.Length > 0 and track.Length or 0.6, 0.35, 1.6)
	end
	while os.clock() < untilThen + 0.1 do
		play()
		task.wait()
		local now, h = rootOf()
		-- walking off or being hit ends it; nothing is lost
		if places[place.N] ~= place and grounds[place.N] ~= place or not now or (now.Position - from).Magnitude > 2.5 or h.Health < health - 0.5 then
			doing = nil
			if track then track:Stop(0.15) end
			letGo()
			return
		end
	end
	Act:FireServer("done", place.N)
	if track then track:Stop(0.25) end
	task.wait(place.Quiet or 0.4) -- first the thought, then the hint again
	doing = nil
	letGo()
end

-- the hint for speaking to somebody goes first
local function talking()
	local crowd = workspace:FindFirstChild("KuraiPeople")
	local prompt = crowd and crowd:FindFirstChildWhichIsA("ProximityPrompt", true)
	return View.busy() or prompt ~= nil and prompt.Enabled
end

local function look()
	if running then return end
	running = true
	local pause = 0.15
	while next(places) or next(grounds) do
		task.wait(pause)
		local root = rootOf()
		local best, bestD
		-- in a fight E belongs to the fight
		local effects = root and root.Parent:FindFirstChild("Effects")
		local fighting = effects ~= nil and effects:FindFirstChild("Combat") ~= nil
		local near = false
		for _, place in grounds do
			local d = root and ((root.Position - place.Floor) * FLAT).Magnitude or math.huge
			near = near or d < 90
			if not fighting and d < place.Range and math.abs(root.Position.Y - place.Floor.Y) < 9 and (not bestD or d < bestD) then best, bestD = place, d end
		end
		-- nowhere near anything: one look a second is enough
		pause = (near or next(places)) and 0.15 or 1
		for _, place in places do
			local d = root and ((root.Position - place.Floor) * FLAT).Magnitude or math.huge
			if place.Dark and d < 260 then dim(place, true) end
			if not fighting and d < place.Range and math.abs(root.Position.Y - place.Floor.Y) < 9 and (not bestD or d < bestD) then best, bestD = place, d end
		end
		if doing then continue end
		if best and talking() then
			if target then
				-- the other hint is already on screen: only forget ours
				target, showing = nil, nil
				ContextActionService:UnbindAction("KuraiMission")
			end
		elseif best ~= target then
			letGo()
			target = best
			if best then
				hint(best.Do)
				ContextActionService:BindActionAtPriority("KuraiMission", function(_, state)
					if state == Enum.UserInputState.Begin and target then task.spawn(work, target) end
					return Enum.ContextActionResult.Sink
				end, false, 2400, Enum.KeyCode.E)
			end
		end
	end
	if target then letGo() end
	running = false
end

Points.OnClientEvent:Connect(function(list, always)
	if always then
		grounds = {}
		for _, place in always do grounds[place.N] = place end
	end
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "KuraiMissionThings"
		folder.Parent = workspace
	end
	local fresh = {}
	for _, place in list do
		local old = places[place.N]
		if old and old.Floor == place.Floor and old.Do == place.Do then
			fresh[place.N], places[place.N] = old, nil
		else
			fresh[place.N] = place
			put(place)
		end
	end
	for _, place in places do away(place) end
	places = fresh
	if next(places) or next(grounds) then task.spawn(look) end
end)
