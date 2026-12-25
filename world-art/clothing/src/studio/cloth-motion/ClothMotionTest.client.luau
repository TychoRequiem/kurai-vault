-- TESTING. KuraiCloth 2026-12-25: test run of the moving cloth. Place for the test only: StarterPlayerScripts.KuraiClothMotionTest (LocalScript). REMOVE it afterwards.
-- Needs: a dressed figure ReplicatedStorage.ClothTestFigure (made on the server during the run, with KuraiClothing.Wardrobe.Put) or your own character in Sand 7. Copies are made on this client only; nothing is saved.
-- Result: the output, and workspace attribute ClothTestResult (client). Stop anywhere: workspace attribute ClothTestHold = name of a movement keeps the figure in it, for pictures.
-- Part 1: one figure goes through all movements in front of you; the output names each one. Part 2: counts the cost with 1, 10 and 30 figures.
if not game:GetService("RunService"):IsStudio() then return end
local Players, RunService = game:GetService("Players"), game:GetService("RunService")
local Net = game:GetService("ReplicatedStorage"):WaitForChild("KuraiWardrobeNet")
local Anims = game:GetService("ReplicatedStorage"):WaitForChild("DefaultAnims")
local Cloth = require(Net:WaitForChild("ClothMotion"))
Cloth.Start()
local me = Players.LocalPlayer
local character = game:GetService("ReplicatedStorage"):WaitForChild("ClothTestFigure", 900)
if not character then return end
character:WaitForChild("Torso")
task.wait(3)
local lines = {}
local function print(...) -- also readable from outside
	local t = table.pack(...)
	for i = 1, t.n do t[i] = tostring(t[i]) end
	table.insert(lines, table.concat(t, " "))
	workspace:SetAttribute("ClothTestResult", table.concat(lines, "\n"))
	warn(table.concat(t, " "))
end

local FORWARD = Vector3.new(0, 0, -1)
-- name, animation (id or name in DefaultAnims), speed in the body's own space, seconds, loop
local MOVES = {
	{ "standing", 139911171538678, Vector3.zero, 3, true },
	{ "walk", 127345164058879, FORWARD * 14, 4, true },
	{ "sprint", "Run", FORWARD * 32, 4, true },
	{ "stop", 139911171538678, Vector3.zero, 2, true },
	{ "slide", 18522310024, FORWARD * 36, 2 },
	{ "high kick", "KLaunchKick", Vector3.zero, 2 },
	{ "sweep kick", "KSweep", Vector3.zero, 2 },
	{ "jump", 70369139763525, Vector3.new(0, 30, -14), 1.5 },
	{ "thrown back", 132547909214472, Vector3.new(0, 10, 50), 2 },
	{ "standing", 139911171538678, Vector3.zero, 2, true },
}
local folder = Instance.new("Folder")
folder.Name = "ClothMotionTest"
folder.Parent = workspace

local function copy(place)
	local was = character.Archivable
	character.Archivable = true
	local body = character:Clone()
	character.Archivable = was
	for _, item in body:GetDescendants() do
		if item:IsA("LuaSourceContainer") or item:IsA("Sound") or item:IsA("BillboardGui") then item:Destroy() end
	end
	local root = body:FindFirstChild("HumanoidRootPart")
	for _, item in body:GetDescendants() do
		if item:IsA("BasePart") then item.CanCollide, item.CanQuery, item.CanTouch = false, false, false end
	end
	root.Anchored = true
	body:PivotTo(place)
	body.Name = "ClothTest"
	body.Parent = folder
	return body
end

local function play(body, move)
	local humanoid = body:FindFirstChildOfClass("Humanoid")
	local animator = humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = humanoid
	end
	for _, track in animator:GetPlayingAnimationTracks() do track:Stop(0.1) end
	local animation = Instance.new("Animation")
	animation.AnimationId = type(move[2]) == "number" and "rbxassetid://" .. move[2] or Anims[move[2]].AnimationId
	local track = animator:LoadAnimation(animation)
	track.Looped = move[5] == true
	track:Play(0.1)
	local state = Cloth.Bodies[body]
	if state then state.Speed = body.HumanoidRootPart.CFrame:VectorToWorldSpace(move[3]) end
	return track
end

-- do the limbs that the cloth reads stand where the animation puts them in this same frame? 0.000 = no delay
local function delay(body)
	local worst = 0
	for _ = 1, 60 do
		RunService.PreRender:Wait()
		for _, name in { "Right Hip", "Left Hip" } do
			local joint = body.Torso:FindFirstChild(name)
			if joint and joint:IsA("Motor6D") then
				local wanted = joint.Part0.CFrame * joint.C0 * joint.Transform * joint.C1:Inverse()
				worst = math.max(worst, (wanted.Position - joint.Part1.CFrame.Position).Magnitude)
			end
		end
	end
	return worst
end

local start = CFrame.new(6000, 1000, 6000)
local floor = Instance.new("Part")
floor.Anchored, floor.Size, floor.CFrame, floor.Parent = true, Vector3.new(120, 1, 120), start * CFrame.new(0, -3.5, 0), folder
local camera = workspace.CurrentCamera
local function eye() camera.CameraType = Enum.CameraType.Scriptable camera.CFrame = CFrame.lookAt((start * CFrame.new(0, 1, 0)).Position, (start * CFrame.new(0, 0, -9)).Position) end
eye()
local keep = RunService.Heartbeat:Connect(eye)
local one = copy(start * CFrame.new(0, 0, -9) * CFrame.Angles(0, math.rad(60), 0))
task.wait(1)
print("[ClothMotion] panels found on the copy:", Cloth.Bodies[one] and #Cloth.Bodies[one].Panels or "NONE, does your character wear Sand 7?")
for _, move in MOVES do
	print("[ClothMotion]", move[1])
	play(one, move)
	if move[1] == "sprint" or move[1] == "high kick" then print(("[ClothMotion] limbs behind the animation: %.3f studs"):format(delay(one))) end
	task.wait(move[4])
	while workspace:GetAttribute("ClothTestHold") == move[1] do task.wait(0.1) end
end
one:Destroy()

for _, count in { 1, 10, 30 } do
	local made = {}
	for i = 1, count do
		local body = copy(start * CFrame.new(((i - 1) % 6 - 2.5) * 5, 0, -12 - math.floor((i - 1) / 6) * 6))
		table.insert(made, body)
	end
	task.wait(1)
	for i, body in made do
		play(body, MOVES[i % 2 == 0 and 2 or 3])
	end
	task.wait(2)
	Cloth.Reset()
	local times, frames = {}, {}
	local began = os.clock()
	while os.clock() - began < 6 do
		local dt = RunService.Heartbeat:Wait()
		table.insert(times, Cloth.Stats.Last)
		table.insert(frames, dt * 1000)
	end
	-- the work of one frame at 60 frames a second, however slow this window runs now
	local normal, sixty = Cloth.Config.Budget, {}
	Cloth.Config.Budget = 1000
	for _ = 1, 20 do
		for _ = 1, 10 do Cloth.Pump(1 / 60) table.insert(sixty, Cloth.Stats.Last) end
		RunService.Heartbeat:Wait()
	end
	Cloth.Config.Budget = normal
	table.sort(sixty)
	print(("[ClothMotion] %d figures at 60 frames a second: script ms a frame: middle %.3f, 95%% %.3f, most %.3f (full %d, cheap %d)"):format(count, sixty[100], sixty[190], sixty[200], Cloth.Stats.Full, Cloth.Stats.Cheap))
	local engine = game:GetService("Stats")
	local function drawing() local list = {} for _ = 1, 40 do RunService.Heartbeat:Wait() table.insert(list, engine.RenderCPUFrameTime) end table.sort(list) return list[20] end
	local drawn = drawing()
	Cloth.Config.On = false -- the same scene without our work: the difference is what the engine and we cost together
	task.wait(1)
	local still = {}
	began = os.clock()
	while os.clock() - began < 3 do table.insert(still, RunService.Heartbeat:Wait() * 1000) end
	print(("[ClothMotion] %d figures: engine, drawing on the processor: %.2f ms, with the cloth still %.2f"):format(count, drawn, drawing()))
	Cloth.Config.On = true
	table.sort(times) table.sort(frames) table.sort(still)
	local function at(list, part) return list[math.max(1, math.ceil(#list * part))] end
	print(("[ClothMotion] %d figures: full %d, cheap %d | script ms a frame: middle %.3f, 95%% %.3f, most %.3f | per figure %.3f | waited %d | whole frame %.2f ms, with the cloth off %.2f"):format(
		count, Cloth.Stats.Full, Cloth.Stats.Cheap, at(times, 0.5), at(times, 0.95), times[#times], Cloth.Stats.PerBody, Cloth.Stats.Late, at(frames, 0.5), at(still, 0.5)))
	for _, body in made do body:Destroy() end
	task.wait(1)
end
local left = 0
for body in Cloth.Bodies do if not body:IsDescendantOf(workspace) then left += 1 end end
print("[ClothMotion] done. Characters left behind in the list:", left, "| panels that had to be put back:", Cloth.Stats.Broken, "(both must be 0)")
keep:Disconnect()
folder:Destroy()
workspace:SetAttribute("ClothTestDone", true)
while task.wait(0.5) do -- who is known now: for the test with a real player character
	local who = {}
	for body, data in Cloth.Bodies do table.insert(who, ("%s: %d panels, level %d, %s"):format(body.Name, #data.Panels, data.Level, body:IsDescendantOf(workspace) and "in the world" or "put away")) end
	workspace:SetAttribute("ClothTestKnown", #who .. " known. " .. table.concat(who, "; ") .. (" | last %.3f ms"):format(Cloth.Stats.Last))
end
