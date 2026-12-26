-- KuraiPaper 2026-12-26: the chakra paper. Click = the seal takes your chakra, then the paper shows your element.
-- The paper is a sheet of 4x4 drawn frames per element (vfx-textures/chakra-paper/paper.py); this script only turns the pages.
local Debris = game:GetService("Debris")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local tool = script.Parent
local handle = tool:WaitForChild("Handle")
local pages = { handle:WaitForChild("Front"):WaitForChild("Page"), handle:WaitForChild("Back"):WaitForChild("Page") }
local spot = handle:WaitForChild("Spot")
local light = spot:WaitForChild("Light")

local LOOK = {
	Fire = { Step = 0.17, Sound = "FlameSound2", Emit = { "Embers", "Smoke" }, Light = Color3.fromRGB(255, 130, 50), Words = "It burns before you even squeeze. Fire." },
	Water = { Step = 0.19, Sound = "WaterSound", Emit = { "Drops" }, Words = "It goes soft and damp in your hand. Water." },
	Wind = { Step = 0.14, Sound = "Tear", Words = "Split, clean down the middle. Wind." },
	Earth = { Step = 0.17, Sound = "Earth", Late = "Crumble", Emit = { "Crumbs" }, Words = "It turns to dirt and falls apart. Earth." },
	Lightning = { Step = 0.12, Sound = "LightningSound", Emit = { "Sparks" }, Light = Color3.fromRGB(110, 185, 255), Words = "It cracks and creases by itself. Lightning." },
}

local function page(n)
	local at = Vector2.new(n % 4 * 256, n // 4 * 256)
	for _, image in pages do image.ImageRectOffset = at end
end
local function play(name)
	local sound = name and handle:FindFirstChild(name)
	if sound then sound:Play() end
end

local used = false
tool.Activated:Connect(function()
	local character = tool.Parent
	local player = Players:GetPlayerFromCharacter(character)
	local data = player and ServerStorage.PlayerData:FindFirstChild(player.Name)
	if used or not data or not character:FindFirstChild("Effects") then return end
	used = true

	local busy = Instance.new("BoolValue")
	busy.Name, busy.Parent = "Attacking", character.Effects
	Debris:AddItem(busy, 6)

	-- the first paper shows the first element, the second one the other; after that either of them
	local element
	if not data.Element1Known.Value then
		element, data.Element1Known.Value = data.Element1.Value, true
	elseif not data.Element2Known.Value then
		element, data.Element2Known.Value = data.Element2.Value, true
	else
		element = math.random(2) == 1 and data.Element1.Value or data.Element2.Value
	end
	local look = LOOK[element]
	local sheet = look and tool:GetAttribute(element)
	if sheet then
		for _, image in pages do image.Image = sheet end
	end

	-- the seal
	light.Color, light.Brightness, light.Enabled = Color3.fromRGB(90, 180, 255), 0.6, true
	for n = 1, 3 do
		page(n)
		light.Brightness = 0.6 + n * 0.5
		task.wait(0.18)
	end
	task.wait(0.35)

	if look then
		light.Enabled = look.Light ~= nil
		if look.Light then light.Color = look.Light end
		play(look.Sound)
		for _, name in look.Emit or {} do spot[name].Enabled = true end
		task.delay(look.Step * 5, function()
			local remotes = ReplicatedStorage:FindFirstChild("Kurai") and ReplicatedStorage.Kurai:FindFirstChild("Remotes")
			if remotes and player.Parent then remotes.Learned:FireClient(player, "paper", { line = look.Words }) end
		end)
		for n = 4, 15 do
			page(n)
			if look.Light then light.Brightness = element == "Lightning" and math.random() * 3 or 1.6 - (n - 4) * 0.11 end
			if n == 8 then play(look.Late) end
			if n == 13 then for _, name in look.Emit or {} do spot[name].Enabled = false end end
			task.wait(look.Step)
		end
	else
		page(0) -- no element yet: the paper stays blank
	end
	light.Enabled = false
	busy:Destroy()
	task.wait(0.5)
	for k = 1, 6 do
		for _, image in pages do image.ImageTransparency = k / 6 end
		task.wait(0.06)
	end
	task.wait(0.6) -- the last crumbs and embers
	tool:Destroy()
end)
