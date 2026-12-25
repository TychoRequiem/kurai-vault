-- Harvest and kitchen (2026-12-23). Paste into execute_luau, Edit mode. "check" writes nothing; "apply" writes; "undo" puts it back. Never saves.
-- Looks and tools for Carrot, Tomato, Pepper and Soup; Recipes.Soup = 2 Carrot + 1 Fish; MakeFood makes the dish before it takes anything.
local MODE = "check"
local PLACES = { 18519811112, 108793610032865, 98054327347819, 118521070278340 }
local TAG = "harvest_2026-12-23"

assert(MODE == "check" or MODE == "apply" or MODE == "undo", "MODE")
assert(table.find(PLACES, game.PlaceId), "place not in the list")
assert(not game:GetService("RunService"):IsRunning(), "stop the playtest first")

local AS, SES = game:GetService("AssetService"), game:GetService("ScriptEditorService")
local storage = game:GetService("ServerStorage")
local looks = game:GetService("ReplicatedStorage").KuraiItemLooks
local recipes = game:GetService("ReplicatedStorage").Recipes
local tools, food, old = storage.Tools, storage.Tools.Food, storage.KuraiCombatOld
local interaction = game:GetService("ServerScriptService").PlayerInteraction
local up = CFrame.Angles(-math.pi / 2, 0, 0)

-- from world-art/props/items_harvest_looks.luau; From = the tool it is built on, Mesh = the part of that tool that is swapped
local ITEMS = {
	{ Name = "Carrot", Hunger = 10, From = "Onigiri", Mesh = "Union", mesh = 116785074305545, color = 117165907668498, normal = 121946904708724, rough = 86767197076960, weld = CFrame.new(0, -0.05, -0.18) * up },
	{ Name = "Tomato", Hunger = 10, From = "Onigiri", Mesh = "Union", mesh = 105351392251231, color = 138230592595566, normal = 99590959436638, rough = 125498170992142, weld = CFrame.new(0, -0.14, -0.08) * up },
	{ Name = "Pepper", Hunger = 5, From = "Onigiri", Mesh = "Union", mesh = 106327589520088, color = 78986616783304, normal = 93937420305585, rough = 80097294010939, weld = CFrame.new(0, -0.02, -0.20) * up },
	{ Name = "Soup", Hunger = 60, From = "Ramen", Mesh = "Bowl", mesh = 106582460894111, color = 124537952967422, normal = 124002189391710, rough = 115556606291720, weld = CFrame.new(0, 0.10, 0) * CFrame.Angles(math.pi, 0, 0) },
}

local EDITS = {
	{
		Script = recipes.Soup,
		Old = [==[
	["Carrot"] = 1,
	["Soy Sauce"] = 1,
	["Fish"] = 1,
]==],
		New = [==[
	["Carrot"] = 2,
	["Fish"] = 1,
]==],
	},
	{
		Script = interaction.Apartments.ApartmentHandler,
		Old = [==[
	local hasIngredients = true
	for ingredientName,amtNeeded in pairs(requiredIngredients) do
		local has = 0
		local needed = amtNeeded
		for i,v in pairs(player.Backpack:GetChildren()) do
			if v.Name == ingredientName then
				has += 1
			end
		end
		if has < needed then
			hasIngredients = false
		end
		print(ingredientName,has,needed)
	end

	if not hasIngredients then return end

	for ingredientName,v in pairs(requiredIngredients) do
		for i=1,v do
			local toolToDelete = player.Backpack:FindFirstChild(ingredientName)
			if toolToDelete then
				toolToDelete:Destroy()
			else
				return
			end
		end
	end

	local toolClone = toolToGive:Clone()
	toolClone.Parent = player.Backpack
]==],
		New = [==[
	-- KuraiHarvest 2026-12-23: count everything first, then make the dish, and only then take exactly what was counted
	local used = {}
	for ingredientName, needed in pairs(requiredIngredients) do
		local has = 0
		for _, item in player.Backpack:GetChildren() do
			if has < needed and item.Name == ingredientName and item:IsA("Tool") then
				has += 1
				table.insert(used, item)
			end
		end
		if has < needed then return end
	end

	local made, dish = pcall(toolToGive.Clone, toolToGive)
	if not made or not dish then return end
	for _, item in used do item:Destroy() end
	dish.Parent = player.Backpack
]==],
	},
}

-- already right, so only looked at: the harvest hands over the tool with the plant's name, the kitchen list shows only what can be made
local PRESENT = {
	{ interaction.FarmHandler, "local tool = game.ServerStorage.Tools:FindFirstChild(plantType.Value)" },
	{ interaction.FarmHandler, "tool:Clone().Parent = plr.Backpack" },
	{ interaction.Apartments.ApartmentHandler, "if not recipe or not table.find(cookable(), foodname) then return end" },
	{ interaction.Apartments.ApartmentHandler, "gui:SetAttribute(\"Dishes\", table.concat(cookable(), \"|\"))" },
	{ interaction.Apartments.ApartmentHandler.KitchenGui.LocalScript, "if not table.find(dishes, recipeModule.Name) then continue end" },
}

local out, faults = { MODE .. " in " .. game.PlaceId }, 0
local function say(text) table.insert(out, text) end
local function fault(text) faults += 1 say("FAULT " .. text) end
local function count(source, text)
	local n, from = 0, 1
	while true do
		local a, b = string.find(source, text, from, true)
		if not a then return n end
		n, from = n + 1, b + 1
	end
end
local function swap(source, was, now)
	local a, b = string.find(source, was, 1, true)
	return string.sub(source, 1, a - 1) .. now .. string.sub(source, b + 1)
end

-- 1. sources
local writes = {}
for _, edit in EDITS do
	local source = edit.Script.Source
	local hasOld, hasNew = count(source, edit.Old), count(source, edit.New)
	local from, to = edit.Old, edit.New
	if MODE == "undo" then from, to = edit.New, edit.Old end
	local todo, done = count(source, from), count(source, to)
	say(string.format("%s: old %d, new %d", edit.Script.Name, hasOld, hasNew))
	if todo == 1 and done == 0 then
		local new = swap(source, from, to)
		local fine, why = loadstring(new)
		if not fine then fault(edit.Script.Name .. " does not compile: " .. tostring(why)) end
		table.insert(writes, { Script = edit.Script, Source = new })
	elseif not (todo == 0 and done == 1) then
		fault(edit.Script.Name .. " looks different from what this script knows; nothing is replaced there")
	end
end
for _, look in PRESENT do
	local n = count(look[1].Source, look[2])
	if n ~= 1 then fault(look[1].Name .. " x" .. n .. ": " .. look[2]) end
end

-- 2. looks and tools, built outside the place first
local built = {}
local function buildLook(item)
	local like = looks.Onigiri
	local part = AS:CreateMeshPartAsync(Content.fromUri("rbxassetid://" .. item.mesh), { CollisionFidelity = like.CollisionFidelity, RenderFidelity = like.RenderFidelity })
	for _, key in { "Anchored", "CanCollide", "CanQuery", "CanTouch", "Massless", "Material", "Color", "CastShadow" } do part[key] = like[key] end
	part.Name = item.Name
	part.Size = part.MeshSize
	part.CFrame = like.CFrame
	part:SetAttribute("Items", item.Name)
	part:SetAttribute("Made", TAG)
	local skin = Instance.new("SurfaceAppearance")
	skin.ColorMap = "rbxassetid://" .. item.color
	skin.NormalMap = "rbxassetid://" .. item.normal
	skin.RoughnessMap = "rbxassetid://" .. item.rough
	skin.AlphaMode = Enum.AlphaMode.Overlay
	skin.Parent = part
	return part
end
local function buildTool(item, look)
	local tool = food[item.From]:Clone()
	tool.Name = item.Name
	tool.Hunger.Value = item.Hunger
	tool:SetAttribute("Made", TAG)
	local before = tool.Handle[item.Mesh]
	local part = look:Clone()
	part.Name = item.Mesh
	part:SetAttribute("Items", nil)
	part:SetAttribute("Made", nil)
	for _, key in { "Anchored", "CanCollide", "CanQuery", "CanTouch", "Massless", "CastShadow" } do part[key] = before[key] end
	for _, child in before:GetChildren() do
		if not child:IsA("SurfaceAppearance") then child.Parent = part end
	end
	local weld = part.Weld
	assert(weld.Part0 == tool.Handle, item.From .. " is welded the other way round")
	weld.Part1 = part
	weld.C0, weld.C1 = item.weld, CFrame.identity
	before:Destroy()
	part.Parent = tool.Handle
	return tool
end
if MODE ~= "undo" then
	for _, item in ITEMS do
		local look, tool = looks:FindFirstChild(item.Name), tools:FindFirstChild(item.Name, true)
		local fine, why = pcall(function()
			local newLook = not look and buildLook(item) or nil
			local newTool = not tool and buildTool(item, look or newLook) or nil
			table.insert(built, { Look = newLook, Tool = newTool })
			local seen = newTool or tool
			local mesh = seen.Handle:FindFirstChildOfClass("MeshPart")
			say(string.format("%s: look %s, tool %s, hunger %s, size %.2f x %.2f x %.2f", item.Name, look and "there" or "new", tool and "there" or "new", tostring(seen.Hunger.Value), mesh.Size.X, mesh.Size.Y, mesh.Size.Z))
		end)
		if not fine then fault(item.Name .. ": " .. tostring(why)) end
	end
	if not tools:FindFirstChild("Fish", true) then fault("no Fish tool") end
end

-- 3. what the kitchen will show
if MODE ~= "undo" then
	local have = {}
	for _, item in ITEMS do have[item.Name] = true end
	for _, recipe in recipes:GetChildren() do
		local source = recipe.Source
		for _, write in writes do
			if write.Script == recipe then source = write.Source end
		end
		local missing = {}
		if not have[recipe.Name] and not tools:FindFirstChild(recipe.Name, true) then table.insert(missing, "the dish itself") end
		for name in string.gmatch(string.match(source, "Ingredients%s*=%s*(%b{})") or "", "%[\"(.-)\"%]") do
			if not have[name] and not tools:FindFirstChild(name, true) then table.insert(missing, name) end
		end
		say((#missing == 0 and "SHOWN " or "hidden ") .. recipe.Name .. (#missing > 0 and ": no " .. table.concat(missing, ", ") or ""))
	end
end

if MODE == "check" or faults > 0 then
	for _, one in built do
		if one.Look then one.Look:Destroy() end
		if one.Tool then one.Tool:Destroy() end
	end
	say(faults .. " faults, nothing written")
	return table.concat(out, "\n")
end

-- 4. write
for _, write in writes do
	local name = write.Script.Name .. "_" .. TAG
	if MODE == "apply" and not old:FindFirstChild(name) then
		local copy = Instance.new("ModuleScript")
		copy.Name, copy.Source = name, write.Script.Source
		copy.Parent = old
	end
end
if MODE == "apply" then
	for _, one in built do
		if one.Look then one.Look.Parent = looks end
		if one.Tool then one.Tool.Parent = food end
	end
end
for _, write in writes do
	SES:UpdateSourceAsync(write.Script, function() return write.Source end)
	say(write.Script.Name .. (write.Script.Source == write.Source and " written" or " NOT WRITTEN"))
end
if MODE == "undo" then
	local store = old:FindFirstChild("Undone_" .. TAG) or Instance.new("Folder")
	store.Name, store.Parent = "Undone_" .. TAG, old
	for _, place in { looks, food } do
		for _, thing in place:GetChildren() do
			if thing:GetAttribute("Made") == TAG then
				say("stored " .. thing:GetFullName())
				thing.Parent = store
			end
		end
	end
end
say("not saved")
return table.concat(out, "\n")
