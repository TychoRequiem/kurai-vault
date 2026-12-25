-- Edit mode, main. Dash facing + sidestep clips + shift lock script + full loading screen. Expects _G.SIDE = {left, right} asset ids.
assert(game.PlaceId == 18519811112 and not game:GetService("RunService"):IsRunning())
local SES = game:GetService("ScriptEditorService")
local KEEP = game.ServerStorage.KuraiCombatOld
local function patch(target, tag, edits)
	local s = target.Source
	for _, e in edits do
		local i, j = s:find(e[1], 1, true)
		assert(i and not s:find(e[1], j + 1, true), target.Name .. " anchor: " .. e[1]:sub(1, 60))
		s = s:sub(1, i - 1) .. e[2] .. s:sub(j + 1)
	end
	assert(loadstring(s), target.Name .. " does not compile")
	local name = target.Name .. "_" .. tag .. "_2026-12-24"
	if not KEEP:FindFirstChild(name) then
		local copy = target:Clone()
		copy:ClearAllChildren()
		if copy:IsA("BaseScript") then copy.Enabled = false end
		copy.Name = name
		copy.Parent = KEEP
	end
	SES:UpdateSourceAsync(target, function() return s end)
	assert(target.Source == s)
end

local input = game.StarterPlayer.StarterCharacterScripts.Input
patch(input, "dashface", {
	{ "function KSm.endDash()", [[
-- KuraiDashFace 2026-12-24 (owner: the backwards dash sent you forward): without shift lock the character has turned towards the walking
-- direction, so "back" and "sideways" were measured from there. Those dashes now face the camera first and keep facing it until they end.
function KSm.faceCamera(seconds)
	local look = workspace.CurrentCamera.CFrame.LookVector * Vector3.new(1, 0, 1)
	if look.Magnitude < 0.05 or _G.WallWalking then return end
	Root.CFrame = CFrame.lookAlong(Root.Position, look.Unit)
	KSm.faceUntil = os.clock() + seconds
	if KSm.faceBound then return end
	KSm.faceBound = true
	local gameSettings = UserSettings():GetService("UserGameSettings")
	game:GetService("RunService"):BindToRenderStep("KuraiDashFace", Enum.RenderPriority.Camera.Value + 1, function()
		if os.clock() < KSm.faceUntil and character.Parent and not effects:FindFirstChild("Stunned") then
			gameSettings.RotationType = Enum.RotationType.CameraRelative
			return
		end
		KSm.faceBound = false
		game:GetService("RunService"):UnbindFromRenderStep("KuraiDashFace")
		if UserInputService.MouseBehavior ~= Enum.MouseBehavior.LockCenter and not character:GetAttribute("KuraiFacing") then
			gameSettings.RotationType = Enum.RotationType.MovementRelative
		end
	end)
end
function KSm.endDash()]] },
	{ [[if Root:FindFirstChildOfClass("BodyVelocity") then return end
		dashCD = true]], [[if Root:FindFirstChildOfClass("BodyVelocity") then return end
		dashCD = true
		if not w and (a or s or d) then KSm.faceCamera(0.42) end]] },
})

if _G.SIDE then
	patch(game.StarterPlayer.StarterCharacterScripts.Animate.R6, "sidestep", {
		{ "http://www.roblox.com/asset/?id=137860154601232", "http://www.roblox.com/asset/?id=" .. _G.SIDE[1] },
		{ "http://www.roblox.com/asset/?id=83359569812596", "http://www.roblox.com/asset/?id=" .. _G.SIDE[2] },
	})
end

local client = game.StarterPlayer.StarterPlayerScripts.KuraiClient
local lock = client:FindFirstChild("KuraiShiftLock") or Instance.new("LocalScript")
lock.Name = "KuraiShiftLock"
lock.Parent = client
SES:UpdateSourceAsync(lock, function() return _G.LOCKSRC end)
assert(loadstring(lock.Source) and #lock.Source > 1000)

local loading = game.ReplicatedFirst.KuraiLoading
patch(loading.LoadingScreen, "full", {
	{ '	Sand = { Symbol = "Sand"', '	Mist = { Symbol = "Mist", Size = 0.32, Id = 118521070278340, Name = "Mist Village", Mark = "rbxassetid://95940193611100", Tint = PARCHMENT, Glow = Color3.fromRGB(130, 170, 185) },\n	Sand = { Symbol = "Sand"' },
})
patch(loading.Loading, "full", {
	{ 'local ART_TIMEOUT = 12 -- slow connection: show the title screen anyway', 'local ART_TIMEOUT = 60 -- KuraiLoadFull 2026-12-24: was 12; only a broken connection still gets here' },
	{ 'local MINIMUM = 1.6 -- never just a flash', [[local MINIMUM = 1.6 -- never just a flash
-- KuraiLoadFull 2026-12-24 (owner: stay in the loading screen until loading is fully finished)
local WORLD_TIMEOUT = 90 -- never lock anyone in for good
local QUIET = 1.5 -- nothing new for this long = finished
local AROUND = 260 -- studs around the player whose models and pictures must be in]] },
	{ 'local menu = playerGui:WaitForChild("Load", MENU_TIMEOUT)', [[-- everything around the player: parts, models, pictures, the look and the screen itself
local function nearby()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then return {} end
	local list, seen = { character, playerGui }, {}
	for _, part in workspace:GetPartBoundsInRadius(root.Position, AROUND) do
		if part:IsA("MeshPart") then
			local key = part.MeshId .. "|" .. part.TextureID
			if not seen[key] then
				seen[key] = true
				table.insert(list, part)
			end
			local surface = part:FindFirstChildOfClass("SurfaceAppearance")
			if surface and not seen[surface.ColorMap] then
				seen[surface.ColorMap] = true
				table.insert(list, surface)
			end
		end
	end
	return list
end

local function waitForWorld()
	local start = os.clock()
	local function left() return WORLD_TIMEOUT - (os.clock() - start) end
	while not game:IsLoaded() and left() > 0 do task.wait(0.1) end
	-- the map has stopped coming in and nothing is waiting to be downloaded
	local fresh = 0
	local coming = workspace.DescendantAdded:Connect(function(object)
		if object:IsA("BasePart") then fresh += 1 end
	end)
	local function quiet()
		local calm = 0
		while calm < QUIET and left() > 0 do
			fresh = 0
			local step = task.wait(0.25)
			if fresh > 12 or ContentProvider.RequestQueueSize > 4 then calm = 0 else calm += step end
		end
	end
	quiet()
	preload(nearby(), math.max(left(), 0))
	quiet()
	coming:Disconnect()
	screen:SetAttribute("WorldSeconds", os.clock() - start)
end

-- no walking around behind the screen
local ContextActionService = game:GetService("ContextActionService")
local function hold(on)
	if on then
		ContextActionService:BindActionAtPriority("KuraiLoadHold", function() return Enum.ContextActionResult.Sink end, false, 10000,
			Enum.PlayerActions.CharacterForward, Enum.PlayerActions.CharacterBackward, Enum.PlayerActions.CharacterLeft,
			Enum.PlayerActions.CharacterRight, Enum.PlayerActions.CharacterJump)
	else
		ContextActionService:UnbindAction("KuraiLoadHold")
	end
end

local menu = playerGui:WaitForChild("Load", MENU_TIMEOUT)]] },
	{ '	waitForSpawn()\nelseif', '	hold(true)\n	waitForSpawn()\n	local ok, problem = pcall(waitForWorld)\n	if not ok then warn("[KuraiLoading]", problem) end\n	hold(false)\nelseif' },
	{ '	if frame then preload(frame:GetDescendants(), ART_TIMEOUT) end\n', '	if frame then preload(frame:GetDescendants(), ART_TIMEOUT) end\n	while not game:IsLoaded() and os.clock() - started < ART_TIMEOUT do task.wait(0.1) end\n' },
})

return "done"