-- KuraiClothMotion 2026-12-25: film of moving cloth in the editor, frame by frame: figure, camera and cloth on one clock of our own. Hold tools/studio-lock.ps1.
-- Use:  local F = loadstring(source)() ; F.Setup(rig, at) ; F.Go(plan, hold) in the background ; F.Log = { "frame ms", ... } for tofilm.py ; F.Stop()
-- plan: list of { clip or nil, seconds, Speed = studs/s forwards, Up = start speed upwards, Once = true, Rate = 1, Slow = 1, Yaw = { from, to }, Fade = .15 }
-- Yaw: the camera round the figure: 0 = in front, 90 = its right side, 180 = behind.
local F = {}
local Old = game.ServerStorage.KuraiCombatOld
local Motion = loadstring(Old.KuraiClothTool_Motion.Source)()
local base = game.ServerScriptService.PlayerInteraction.KuraiCreator.Rig
local FPS, GRAVITY = 30, 120
F.Face = 0 -- the way the figure runs, degrees
local Cloth, rig, joints, root, stage, was

local function sample(list, time)
	local last = list[1]
	for _, k in list do
		if k[1] >= time then
			local span = k[1] - last[1]
			return span > 0 and last[2]:Lerp(k[2], (time - last[1]) / span) or k[2]
		end
		last = k
	end
	return last[2]
end

function F.Setup(figure, at)
	rig = figure
	root = rig.HumanoidRootPart
	stage = Instance.new("Part")
	stage.Name, stage.Anchored, stage.Size, stage.Material, stage.Color = "KuraiClothFilmFloor", true, Vector3.new(2000, 2, 2000), Enum.Material.Sand, Color3.fromRGB(146, 132, 112)
	stage.Position, stage.Parent = at - Vector3.new(0, 4, 0), rig.Parent
	Motion.Pose(rig)
	joints = {}
	for _, j in rig:GetDescendants() do
		local from = j:IsA("Motor6D") and j.Part1 and base:FindFirstChild(j.Parent.Name) and base[j.Parent.Name]:FindFirstChild(j.Name)
		if from then table.insert(joints, { Joint = j, C0 = from.C0, Name = j.Part1.Name, Now = CFrame.identity, From = CFrame.identity }) end
	end
	for _, limb in { "Torso", "Right Arm", "Left Arm", "Right Leg", "Left Leg" } do rig[limb].CastShadow = true end
	rig.Fake.Head.CastShadow = true
	root.CFrame = CFrame.new(at)
	F.At = at
	Cloth = loadstring(game.ReplicatedStorage.KuraiWardrobeNet.ClothMotion.Source)()
	Cloth.Edit, Cloth.Config.Budget = true, 1000
	for _, piece in rig:GetChildren() do
		if piece:IsA("Accessory") and Cloth.Garments[piece:GetAttribute("Part")] then Cloth.Attach(piece) end
	end
	local c = workspace.CurrentCamera
	was = { c.CFrame, c.FieldOfView, game.Lighting.ClockTime, game.StarterGui.ShowDevelopmentGui }
	c.FieldOfView, game.StarterGui.ShowDevelopmentGui = 40, false
	game.Lighting.ClockTime = 9.25
	F.Cloth = Cloth
end

local function pose()
	for _, j in joints do j.Joint.C0 = j.C0 * j.Now end
	local face, hair, head = rig.Fake.Head, rig:FindFirstChild("TestHair"), rig.Head
	face.CFrame = head.CFrame
	if hair then hair.CFrame = head.CFrame * hair:GetAttribute("On") end
end

-- calls each(frame number, seconds) for every picture; stops when F.Halt
function F.Play(plan, each)
	local cam = workspace.CurrentCamera
	local place, speed, up, height, number = F.At, 0, 0, 0, 0
	local eye
	for _, part in plan do
		local clip = part[1] and Motion.Load(part[1])
		local length, slow, rate = clip and math.max(clip.Length, 0.05) or 1, part.Slow or 1, part.Rate or 1
		local fade, time = part.Fade or 0.15, 0
		for _, j in joints do j.From = j.Now end
		if part.Up then up = part.Up end
		for i = 1, math.floor(part[2] * FPS * slow + 0.5) do
			if F.Halt then return number end
			local steps = slow > 1 and 1 or 2
			local dt = 1 / FPS / slow / steps
			for _ = 1, steps do
				time += dt
				local want = part.Speed or 0
				speed += math.clamp(want - speed, -(part.Brake or 160) * dt, 90 * dt)
				if height > 0 or up > 0 then
					height += up * dt
					up -= GRAVITY * dt
					if height <= 0 then height, up = 0, 0 end
				end
				local face = CFrame.Angles(0, math.rad(F.Face), 0)
				place += face:VectorToWorldSpace(Vector3.new(0, 0, -speed * dt))
				root.CFrame = CFrame.new(place + Vector3.new(0, height, 0)) * face
				local at = part.Once and math.min(time * rate, length) or time * rate % length
				local share = math.min(time / fade, 1)
				share = share * share * (3 - 2 * share)
				for _, j in joints do
					local list = clip and clip.Joints[j.Name]
					j.Now = j.From:Lerp(list and sample(list, at) or CFrame.identity, share)
				end
				pose()
				local body = Cloth.Bodies[rig]
				body.Speed = face:VectorToWorldSpace(Vector3.new(0, up, -speed))
				Cloth.Pump(dt, true)
			end
			local yaw = part.Yaw and part.Yaw[1] + (part.Yaw[2] - part.Yaw[1]) * (i / (part[2] * FPS * slow)) or 90
			local focus = place + Vector3.new(0, height * 0.85 - 0.5 + (part.Look or 0), 0)
			eye = Vector3.new(focus.X, eye and eye.Y + (focus.Y - eye.Y) * (slow > 1 and 0.1 or 0.6) or focus.Y, focus.Z)
			local a = math.rad(yaw - F.Face)
			local to = Vector3.new(math.sin(a), 0, -math.cos(a)) * (part.Far or 9.8) + Vector3.new(0, part.High or 1.3, 0)
			cam.CFrame = CFrame.lookAt(eye + to, eye)
			number += 1
			each(number, time)
		end
	end
	return number
end

-- hold: seconds that every picture stands still for the recorder
function F.Go(plan, hold)
	F.Log, F.Halt, F.Done = {}, false, false
	task.spawn(function()
		local ok, err = pcall(F.Play, plan, function(n)
			table.insert(F.Log, n .. " " .. DateTime.now().UnixTimestampMillis)
			local s = os.clock()
			repeat task.wait() until os.clock() - s >= hold
		end)
		table.insert(F.Log, "end " .. DateTime.now().UnixTimestampMillis .. (ok and "" or " " .. tostring(err)))
		F.Done = true
	end)
end

function F.Stop()
	F.Halt = true
	if Cloth then Cloth.Stop() end
	if stage then stage:Destroy() end
	if was then
		local c = workspace.CurrentCamera
		c.CFrame, c.FieldOfView, game.Lighting.ClockTime, game.StarterGui.ShowDevelopmentGui = was[1], was[2], was[3], was[4]
		was = nil
	end
end

return F
