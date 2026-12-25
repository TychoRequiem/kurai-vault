-- KuraiSlide 2026-12-24 (owner: "refine the slide function on ctrl"). Left Ctrl while sprinting: drop into a slide.
-- It starts from the speed you run at, bleeds off smoothly, follows slopes, can be steered a little and flows into a jump, a dash or a hit.
-- Before: a push of 100 studs/s in eight steps, also standing still, in the air and in water. Undo: KuraiCombatOld.Sliding_refine_2026-12-24
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UIS = game:GetService("UserInputService")

local char = script.Parent
local hum = char:WaitForChild("Humanoid")
local root = char:WaitForChild("HumanoidRootPart")
local effects = char:WaitForChild("Effects")
if Players:GetPlayerFromCharacter(char) ~= Players.LocalPlayer then return end

local KEY = Enum.KeyCode.LeftControl
local NEED = 26 -- walking speed from which it counts as sprinting
local BOOST, SLOWEST, FASTEST, TOP = 1.35, 50, 60, 64 -- speed at the start (times your own, between 50 and 60), and the most a slope can give
local DRAG, LOW = 38, 25 -- loses 38 studs/s every second, over at 25: about 0.8 s and 32 studs on flat ground, as far as before
local SLOPE = 118 -- how hard a slope pulls or brakes
local TAP, LONGEST = 0.9, 2.2 -- a tap lasts this long at most; holding the key lets you ride a slope longer
local TURN = math.rad(75) -- steering, per second
local REST = 2 -- seconds before the next one
local EARLY = 0.3 -- pressed this long before landing still counts
local HOLD_AT = 0.45 -- the clip lies still in its low pose here

local clip = Instance.new("Animation")
clip.AnimationId = script:WaitForChild("SlideAnim").AnimationId
local track = (hum:FindFirstChildOfClass("Animator") or hum):LoadAnimation(clip)
local sound = script:WaitForChild("Slide")
local LOUD, PITCH = sound.Volume, sound.PlaybackSpeed

local BLOCKED = { "Stunned", "Attacking", "Block", "Ragdolled", "Carried", "Carrying", "NoSprint", "SteelProc", "HellSwamp", "FreezeInput" }
local function busy()
	if char:FindFirstChild("UsingSkill") or char:FindFirstChild("DoingCombat") or char:FindFirstChild("Heavy") then return true end
	for _, n in BLOCKED do
		if effects:FindFirstChild(n) then return true end
	end
	return hum.Health <= 0 or hum.Sit or hum.PlatformStand or root.Anchored
end

local look = RaycastParams.new()
look.FilterType, look.RespectCanCollide = Enum.RaycastFilterType.Exclude, true
local wet = RaycastParams.new()
wet.FilterType, wet.IgnoreWater = Enum.RaycastFilterType.Exclude, false
local function filter()
	local skip = { char, workspace:FindFirstChild("Projectiles"), workspace:FindFirstChild("KuraiJutsu") }
	look.FilterDescendantsInstances, wet.FilterDescendantsInstances = skip, skip
end
local function onWater()
	local hit = workspace:Raycast(root.Position, Vector3.new(0, -7, 0), wet)
	return hit ~= nil and hit.Material == Enum.Material.Water
end
local function flat(v)
	v = Vector3.new(v.X, 0, v.Z)
	return v.Magnitude > 0.05 and v.Unit or nil
end

-- painted dust under the feet, in the colour of the ground
local FX
task.spawn(function() -- fetched beforehand: loading it in the first slide made that one stutter
	local m = game:GetService("ReplicatedStorage"):WaitForChild("Kurai", 30)
	m = m and m:WaitForChild("InkFX", 30)
	local ok, r = pcall(function() return m and require(m) end)
	FX = ok and r or nil
end)
local function dust(at)
	if not FX then return nil end
	local ok, e = pcall(function()
		local _, _, rock = FX.ground(root.Position, 1)
		return FX.dust(at, "dustA", { life = { 0.35, 0.6 }, speed = { 2, 6 }, size = { 1.3, 2.3 }, drag = 3, pull = Vector3.new(0, 4, 0), spread = Vector2.new(35, 35), color = rock.Color:Lerp(Color3.new(1, 1, 1), 0.4) })
	end)
	return ok and e or nil
end

local stop -- set while sliding: ends it
local nextAt, pressedAt = 0, -1

local function slide()
	if stop or os.clock() < nextAt or busy() then return false end
	if hum.FloorMaterial == Enum.Material.Air or hum.WalkSpeed < NEED or hum.MoveDirection.Magnitude < 0.1 then return false end
	if root:FindFirstChildOfClass("BodyVelocity") then return false end
	filter()
	if onWater() then return false end
	local dir = flat(hum.MoveDirection) or flat(root.CFrame.LookVector)
	if not dir then return false end

	local v = root.AssemblyLinearVelocity
	local speed = math.clamp(math.max(Vector3.new(v.X, 0, v.Z).Magnitude, hum.WalkSpeed) * BOOST, SLOWEST, FASTEST)
	local t, air, puff, holding = 0, 0, 0, false
	local pace = Instance.new("IntValue") -- Input makes this the walking speed, so walking goes along with the slide instead of pulling against it
	pace.Name, pace.Value, pace.Parent = "SpeedSet", math.round(speed), effects
	local function move()
		pace.Value = math.round(speed)
		return Vector2.new(dir.X, dir.Z) * speed
	end

	local at = Instance.new("Attachment")
	at.Name, at.Position = "SlideMove", Vector3.new(0, -2.8, 0.8)
	at.Parent = root
	local push = Instance.new("LinearVelocity")
	push.Name, push.Attachment0, push.RelativeTo = "SlideVelocity", at, Enum.ActuatorRelativeTo.World
	push.VelocityConstraintMode = Enum.VelocityConstraintMode.Plane
	push.PrimaryTangentAxis, push.SecondaryTangentAxis = Vector3.xAxis, Vector3.zAxis
	push.ForceLimitsEnabled, push.MaxForce = true, root.AssemblyMass * 1500
	push.PlaneVelocity = move()
	push.Parent = root

	track:Play(0.08)
	sound.Volume, sound.PlaybackSpeed, sound.TimePosition = LOUD, PITCH * (0.94 + math.random() * 0.12), 0
	sound:Play()
	local smoke = dust(at)
	if smoke then smoke:Emit(3) end

	local links = {}
	function stop(fade)
		stop = nil
		nextAt = os.clock() + REST
		for _, c in links do c:Disconnect() end
		push:Destroy()
		pace:Destroy()
		game:GetService("Debris"):AddItem(at, 1)
		track:AdjustSpeed(1)
		track:Stop(fade or 0.22)
		TweenService:Create(sound, TweenInfo.new(0.15), { Volume = 0 }):Play()
	end
	local function finish(fade)
		if stop then stop(fade) end
	end

	table.insert(links, root.ChildAdded:Connect(function(c) -- a dash, a throw or a knockback takes over
		if c:IsA("BodyVelocity") or c:IsA("BodyPosition") then finish(0.1) end
	end))
	table.insert(links, hum.StateChanged:Connect(function(_, state)
		if state == Enum.HumanoidStateType.Jumping then finish(0.12) end
	end))
	table.insert(links, hum.Died:Connect(function() finish(0) end))
	table.insert(links, char.AncestryChanged:Connect(function() if not char:IsDescendantOf(workspace) then finish(0) end end))
	table.insert(links, RunService.PreSimulation:Connect(function(dt)
		t += dt
		if busy() then return finish(0.1) end
		if t > LONGEST or t > TAP and not UIS:IsKeyDown(KEY) then return finish() end

		if hum.FloorMaterial == Enum.Material.Air then
			air += dt
			if air > 0.14 then return finish(0.15) end
		else
			air = 0
		end

		local want = flat(hum.MoveDirection)
		if want then
			local a = math.atan2(dir:Cross(want).Y, dir:Dot(want))
			if math.abs(a) < math.rad(110) then dir = CFrame.Angles(0, math.clamp(a, -TURN * dt, TURN * dt), 0):VectorToWorldSpace(dir) end
		end

		local under = workspace:Raycast(root.Position, Vector3.new(0, -6, 0), look)
		local down = under and flat(under.Normal) and dir:Dot(Vector3.new(under.Normal.X, 0, under.Normal.Z)) or 0 -- above 0: downhill
		speed = math.min(speed + (down * SLOPE - DRAG) * dt, TOP)
		if speed < LOW then return finish() end

		local wall = workspace:Blockcast(CFrame.lookAlong(root.Position, dir), Vector3.new(1.8, 1.6, 0.4), dir * (1.6 + speed * dt * 2), look)
		if wall and wall.Normal.Y < 0.5 then return finish(0.15) end

		push.PlaneVelocity = move()
		if not holding and track.TimePosition >= HOLD_AT then holding = true track:AdjustSpeed(0) end
		puff += speed * dt
		if smoke and puff > 4 and air == 0 then puff = 0 smoke:Emit(1) end
	end))
	return true
end

UIS.InputBegan:Connect(function(input, used)
	if used or input.KeyCode ~= KEY then return end
	pressedAt = os.clock()
	slide()
end)
hum:GetPropertyChangedSignal("FloorMaterial"):Connect(function() -- pressed just before landing: slides out of the landing
	if hum.FloorMaterial == Enum.Material.Air or stop then return end
	if os.clock() - pressedAt < EARLY and UIS:IsKeyDown(KEY) then
		pressedAt = -1
		task.defer(slide)
	end
end)
