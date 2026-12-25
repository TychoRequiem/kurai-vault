-- KuraiBoards 2026-12-23, main only: one wooden board instead of loose white names over craft plates, the ore buyer and shop plates.
-- Everything is in the package PlayerInteraction (113682680489328): KuraiCounters.Plate signs a plate up, KuraiCounters.Boards runs on the client.
-- Also Sell Ore: without ore it says "No ore, no ryo." (same change as in the villages). _G.BoardWrite = true writes, else only checks.
local BOARDS = [==[
-- KuraiBoards 2026-12-23: one small wooden board, for the plate you point at, else for the nearest one. The server puts this script in ReplicatedStorage.KuraiCounters.
-- Plates carry the tag KuraiPlate and attributes (KuraiCounters.Plate): Good, and Price + Left (a shop) or Recipe "Iron=2,Coal=1" (0 = no number).
-- Plain = the name of the plate at rest; any other name is something it says for a second.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")
local Ink = require(ReplicatedStorage:WaitForChild("KuraiInk"))
local player = Players.LocalPlayer
local NEAR, FAR, EVERY = 7, 14, 0.15 -- studs from the character; seconds between two looks
local LIGHT = Color3.fromRGB(240, 228, 204)

local gui = Ink.make("BillboardGui", { Name = "KuraiBoard", ResetOnSpawn = false, Enabled = false, Active = false, AlwaysOnTop = false, LightInfluence = 0.35, MaxDistance = 60,
	Size = UDim2.new(2.4, 130, 1.2, 65), StudsOffsetWorldSpace = Vector3.new(0, 2.2, 0), StudsOffset = Vector3.new(0, 0, 1) }, player:WaitForChild("PlayerGui"))
local wood = Ink.make("ImageLabel", { Name = "Wood", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Image = "rbxassetid://122997494391132", ImageColor3 = Color3.fromRGB(112, 112, 114) }, gui)
local function words(name, y, tall, most, font)
	local label = Ink.make("TextLabel", { Name = name, BackgroundTransparency = 1, Position = UDim2.fromScale(0.1, y), Size = UDim2.fromScale(0.8, tall), Text = "", TextScaled = true,
		FontFace = Ink.Font[font], TextColor3 = LIGHT, TextStrokeColor3 = Ink.Color.Night, TextStrokeTransparency = 0.55 }, wood)
	Ink.make("UITextSizeConstraint", { MaxTextSize = most }, label)
	return label
end
local title, facts, said = words("Good", 0.17, 0.35, 44, "Title"), words("Facts", 0.53, 0.28, 30, "Small"), words("Said", 0.2, 0.6, 27, "Title")

local recipes = {} -- recipe -> its row of pictures, made once
local function row(recipe)
	if recipes[recipe] then return recipes[recipe] end
	local frame = Ink.make("Frame", { Name = "Recipe", BackgroundTransparency = 1, Position = UDim2.fromScale(0.08, 0.5), Size = UDim2.fromScale(0.84, 0.34) }, wood)
	Ink.make("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Center, VerticalAlignment = Enum.VerticalAlignment.Center,
		Padding = UDim.new(0.03, 0), SortOrder = Enum.SortOrder.LayoutOrder }, frame)
	local looks = ReplicatedStorage:FindFirstChild("KuraiItemLooks")
	for i, one in string.split(recipe, ",") do
		local item, count = string.match(one, "^(.-)=(%d+)$")
		if not item then continue end
		local look = looks and looks:FindFirstChild((string.gsub(item, " ", "")))
		local view = look and Ink.icon(look)
		local number = count ~= "0"
		local chip = Ink.make("Frame", { Name = item, BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), LayoutOrder = i }, frame)
		Ink.make("UIAspectRatioConstraint", { AspectRatio = view and (number and 1.45 or 1.2) or 3, DominantAxis = Enum.DominantAxis.Height }, chip)
		if view then
			view.AnchorPoint, view.Position, view.Size = Vector2.new(1, 0.5), UDim2.fromScale(1, 0.5), UDim2.fromScale(number and 0.72 or 1, 1.1)
			view.Parent = chip
		end
		if number or not view then
			local label = Ink.make("TextLabel", { Name = "Count", BackgroundTransparency = 1, Size = UDim2.fromScale(view and 0.3 or 1, 1), Text = view and count or number and count .. " " .. item or item,
				TextScaled = true, FontFace = Ink.Font.Title, TextColor3 = LIGHT, TextStrokeColor3 = Ink.Color.Night, TextStrokeTransparency = 0.55 }, chip)
			Ink.make("UITextSizeConstraint", { MaxTextSize = 40 }, label)
		end
	end
	recipes[recipe] = frame
	return frame
end

local current, drawn, shownRow
local function hide()
	if not current then return end
	current, drawn = nil, nil
	gui.Enabled, gui.Adornee = false, nil
end
local function show(plate, head)
	local good, plain, price, left, recipe = plate:GetAttribute("Good"), plate:GetAttribute("Plain"), plate:GetAttribute("Price"), plate:GetAttribute("Left"), plate:GetAttribute("Recipe")
	local line = plain and plate.Name ~= plain and plate.Name or nil
	local key = table.concat({ tostring(good), tostring(line), tostring(price), tostring(left), tostring(recipe) }, "|")
	local fresh = current == nil
	if current ~= plate then
		current, gui.Adornee = plate, head
	end
	if drawn ~= key then
		drawn = key
		said.Text, title.Text = line or "", line and "" or good or ""
		facts.Text = (line or not price) and "" or left == 0 and "sold out" or Ink.commas(price) .. " ryo, " .. Ink.commas(left) .. " left"
		if shownRow then shownRow.Visible = false end
		shownRow = not line and recipe and row(recipe) or nil
		if shownRow then shownRow.Visible = true end
	end
	if fresh then
		gui.Enabled = true
		for _, label in { title, facts, said } do
			label.TextTransparency = 1
			Ink.tween(label, 0.15, { TextTransparency = 0 })
		end
		wood.ImageTransparency = 1
		Ink.tween(wood, 0.15, { ImageTransparency = 0 })
	end
end

local plates = {}
CollectionService:GetInstanceAddedSignal("KuraiPlate"):Connect(function(plate) plates[plate] = true end)
CollectionService:GetInstanceRemovedSignal("KuraiPlate"):Connect(function(plate) plates[plate] = nil end)
for _, plate in CollectionService:GetTagged("KuraiPlate") do plates[plate] = true end

local params = RaycastParams.new()
local solid = RaycastParams.new()
solid.RespectCanCollide = true
local function clear(from, at) -- a wall between you and the plate; the counter it lies on does not count
	local hit = workspace:Raycast(from, at + Vector3.new(0, 0.6, 0) - from, solid)
	return not hit or (hit.Position - at).Magnitude < 1.2
end
local function choose()
	local character = player.Character
	local root, eyes = character and character:FindFirstChild("HumanoidRootPart"), character and character:FindFirstChild("Head")
	if not root or not eyes or Ink.isOpen() then return nil end
	local list = {}
	for plate in plates do
		local head = plate:FindFirstChild("Head")
		local far = head and (head.Position - root.Position).Magnitude
		if far and far <= FAR then table.insert(list, { Plate = plate, Head = head, Far = far - (plate == current and 0.5 or 0) }) end
	end
	if #list == 0 then return nil end
	params.FilterDescendantsInstances, solid.FilterDescendantsInstances = { character }, { character }
	local mouse = UserInputService:GetMouseLocation()
	local ray = workspace.CurrentCamera:ViewportPointToRay(mouse.X, mouse.Y)
	local hit = workspace:Raycast(ray.Origin, ray.Direction * 60, params)
	if hit then -- the goods lie on the plate, so the plate under the point counts
		local best, least = nil, 0.5
		for _, one in list do
			local at, half = one.Head.CFrame:PointToObjectSpace(hit.Position), one.Head.Size / 2
			local off = math.max(math.abs(at.X) - half.X, math.abs(at.Z) - half.Z)
			if off < least and at.Y > -0.5 and at.Y < 2.5 then best, least = one, off end
		end
		if best and clear(eyes.Position, best.Head.Position) then return best end
	end
	table.sort(list, function(a, b) return a.Far < b.Far end)
	for i = 1, math.min(3, #list) do
		if list[i].Far > NEAR then break end
		if clear(eyes.Position, list[i].Head.Position) then return list[i] end
	end
	return nil
end
while true do
	task.wait(EVERY)
	if next(plates) then
		local one = choose()
		if one then show(one.Plate, one.Head) else hide() end
	end
end
]==]

local WRITE = _G.BoardWrite
_G.BoardWrite = nil
assert(game.PlaceId == 18519811112, "main only")
assert(not game:GetService("RunService"):IsRunning(), "stop playing first")
local SES, PI, store = game:GetService("ScriptEditorService"), game.ServerScriptService.PlayerInteraction, game.ServerStorage.KuraiCombatOld
local out = {}
local function norm(s) return (s:gsub("\r\n", "\n")) end
local function edit(s, tag, changes)
	local src = norm(s.Source)
	if src:find(tag, 1, true) then table.insert(out, "had it: " .. s:GetFullName()) return end
	local new = src
	for _, c in changes do
		local i, j = new:find(c[1], 1, true)
		assert(i and not new:find(c[1], j + 1, true), "anchor not exactly once: " .. c[1])
		new = new:sub(1, i - 1) .. c[2] .. new:sub(j + 1)
	end
	assert(loadstring(new), "does not compile: " .. s.Name)
	return new, src
end
local function backup(name, src)
	if store:FindFirstChild(name) then return end
	local c = Instance.new("ModuleScript")
	c.Name, c.Parent = name, store
	SES:UpdateSourceAsync(c, function() return src end)
	assert(norm(c.Source) == src, "backup " .. name)
end
local function put(s, name, new, src)
	if not new then return end
	table.insert(out, (WRITE and "written: " or "to write: ") .. s:GetFullName())
	if not WRITE then return end
	backup(name, src)
	SES:UpdateSourceAsync(s, function() return new end)
	assert(norm(s.Source) == new, "write " .. s.Name)
end

local jobs = {}
local function job(s, name, tag, changes)
	local new, src = edit(s, tag, changes)
	table.insert(jobs, { s, name, new, src })
end
job(PI.KuraiCounters, "KuraiCounters_boards_2026-12-23", "KuraiBoards 2026-12-23", {
	{ "\task.Parent = net\n\tnet.Parent = ReplicatedStorage\n", "\task.Parent = net\n\tscript:WaitForChild(\"Boards\"):Clone().Parent = net -- KuraiBoards 2026-12-23: runs on the clients\n\tnet.Parent = ReplicatedStorage\n" },
	{ "---------------------------------------------------------------- pictures\n", [[
-- KuraiBoards 2026-12-23: a plate shows the wooden board (script Boards) instead of a loose name. facts: Good, Price, Left, Recipe, Plain
function Counters.Plate(plate, facts)
	local human = plate:FindFirstChildOfClass("Humanoid")
	if human then human.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None end
	for name, value in facts do plate:SetAttribute(name, value) end
	plate:AddTag("KuraiPlate")
end

---------------------------------------------------------------- pictures
]] },
})
job(PI.MineHandler, "MineHandler_boards_2026-12-23", "KuraiBoards 2026-12-23", {
	{ "\tif village:FindFirstChild(\"Craft\") then\n\t\tfor i,v in pairs(village.Craft:GetChildren()) do\n", "\tif village:FindFirstChild(\"Craft\") then\n\t\tfor i,v in pairs(village.Craft:GetChildren()) do\n\t\t\tif v.Name == \"Sell Ore\" then oreBoard(v) end\n" },
	{ "\t\t\t\tbuyPlate.Name = defaultName\n\n\t\t\t\tbuyPlate.Parent = v.Parent\n", "\t\t\t\tbuyPlate.Name = defaultName\n\t\t\t\tCounters.Plate(buyPlate, { Good = itemName, Plain = defaultName, Recipe = recipeLine(recipeInfo) })\n\n\t\t\t\tbuyPlate.Parent = v.Parent\n" },
	{ "for i,village in pairs(workspace.MineStuff:GetChildren()) do\n", [[
-- KuraiBoards 2026-12-23: what the wooden boards say, most first
local Counters = require(game.ServerScriptService.PlayerInteraction.KuraiCounters)
local function recipeLine(recipe)
	local list = {}
	for item, count in recipe do table.insert(list, { item, count }) end
	table.sort(list, function(a, b) return a[2] == b[2] and a[1] < b[1] or a[2] > b[2] end)
	for i, one in list do list[i] = one[1] .. "=" .. one[2] end
	return table.concat(list, ",")
end
local function oreBoard(stand)
	if stand:FindFirstChild("Head") then Counters.Plate(stand, { Good = "Sell Ore", Plain = "Sell Ore", Recipe = "Raw Iron=0,Raw Steel=0,Sulfur=0" }) end
end
for _, stand in workspace:GetChildren() do
	if stand.Name == "Sell Ore" then oreBoard(stand) end
end

for i,village in pairs(workspace.MineStuff:GetChildren()) do
]] },
})
job(PI.Economy.EconomyManager, "EconomyManager_boards_2026-12-23", "KuraiBoards 2026-12-23", {
	{ "\t\t\t\t\t\t\tlocal function updateName()\n", "\t\t\t\t\t\t\tlocal function updateName()\n\t\t\t\t\t\t\t\t-- KuraiBoards 2026-12-23: the price as the shop screen asks it, without what a keeper takes off for a friend\n\t\t\t\t\t\t\t\tlocal whole = math.floor(cost)\n\t\t\t\t\t\t\t\tCounters.Plate(shopClone, { Good = itemModule.Name, Left = itemVal.Value, Price = math.max(0, math.ceil(whole + math.max(0, whole * (villageShopTax.Value/100)) - 1e-6)) })\n" },
})
assert(loadstring(BOARDS), "Boards does not compile")
local eco = norm(PI.Economy.EconomyManager.Source)
local a, b = eco:find("local Counters", 1, true), eco:find("local function updateName", 1, true)
assert(a and a < b, "Counters is not known before updateName")

for i, s in workspace:GetDescendants() do
	if i % 20000 == 0 then task.wait() end
	if s.ClassName == "Script" and s.Parent.Name == "Sell Ore" then
		job(s, #s.Source < 4000 and "SellOreShort_ore_2026-12-23" or "SellOre_ore_2026-12-23", "KuraiOre 2026-12-23", {
			{ "\t\thasore = true\n\tend\nend\n", "\t\thasore = true\n\tend\n\treturn hasore -- KuraiOre 2026-12-23\nend\n" },
			{ "\tlocal hasore = nil\n\thasdaore(player)\n", "\tlocal hasore = hasdaore(player)\n" },
			{ "\"Go get ore!\"", "\"No ore, no ryo.\"" },
		})
	end
end
if WRITE and not PI.KuraiCounters:FindFirstChild("Boards") then
	local s = Instance.new("Script")
	s.Name, s.RunContext, s.Parent = "Boards", Enum.RunContext.Client, PI.KuraiCounters
end
if WRITE then
	SES:UpdateSourceAsync(PI.KuraiCounters.Boards, function() return BOARDS end)
	assert(norm(PI.KuraiCounters.Boards.Source) == norm(BOARDS), "Boards")
end
for _, j in jobs do put(j[1], j[2], j[3], j[4]) end
return table.concat(out, "\n")
