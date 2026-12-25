-- Kurai: bring a village (Leaf, Sand, Mist) up to date with main (2026-12-23). Edit only. Publishes nothing.
-- WHY IT WORKS: the Studio tool insert_asset with assetType "Package" brings a package in WITH its PackageLink on the newest version.
-- (game:GetObjects and InsertService:LoadAsset lose the link.) So: insert next to the old one, swap, keep the old one if it was changed here.
--
-- 1. MAIN: publish the packages. Main is fingerprinted with FINGER (below) to know which ones a village needs.
-- 2. VILLAGE, STEP = "list": which packages differ from the newest published version, and what the village changed itself
--    (compared with the version it was on). Read that list: anything not in the new version has to be kept by hand.
-- 3. For every id on the list: insert_asset(assetId, assetName = name, assetType = "Package", parentPath = "game.ServerStorage.KuraiVillageIn").
-- 4. STEP = "swap": puts them in place. Then tools/package_check.luau: DIFF 0.
-- 5. Everything outside packages: tools/village_move.luau and world-art/<village>/npc-into-<village>.luau with the bundle in ServerStorage.
local STEP = "list"
local ONLY = nil -- { ["id"] = true } to look at a few
local TAG = "_village_2026-12-23"
local places = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local place = assert(places[game.PlaceId], "not a village")
local SS = game:GetService("ServerStorage")
local store = SS:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
store.Name, store.Parent = "KuraiCombatOld", SS
local staging = SS:FindFirstChild("KuraiVillageIn") or Instance.new("Folder")
staging.Name, staging.Parent = "KuraiVillageIn", SS
local BIG = { Jutsus = true, JutsuTools = true, Assets = true } -- no copy: the older published version is the backup
local PROPS = { "MeshId", "TextureID", "SoundId", "AnimationId", "Value", "Text", "Image", "ShirtTemplate", "PantsTemplate", "Color", "Material", "Transparency", "Enabled", "Disabled", "Texture", "Visible", "BackgroundColor3", "TextColor3", "ImageColor3" }
local out = {}

local function hash(h, s)
	h = (h * 31 + #s) % 2147483647
	for i = 1, #s do h = (h * 31 + s:byte(i)) % 2147483647 end
	return h
end
-- FINGER: total of a package, and every object as path#hash. TouchInterest is made by the engine and says nothing.
local seen = 0
local function finger(root)
	local bag, total, base = {}, 0, #root:GetFullName() + 2
	local all = root:GetDescendants()
	table.insert(all, root)
	for _, d in all do
		if d:IsA("PackageLink") or d:IsA("TouchTransmitter") then continue end
		seen += 1
		if seen % 1500 == 0 then task.wait() end
		local x = hash(7, (d == root and "" or d.Name) .. d.ClassName)
		if d:IsA("LuaSourceContainer") then x = hash(x, d.Source) end
		for _, k in PROPS do
			local ok, v = pcall(function() return d[k] end)
			if ok and typeof(v) ~= "Instance" then x = hash(x, k .. tostring(v)) end
		end
		total = (total + x) % 2147483647
		local key = (d == root and "(root)" or d:GetFullName():sub(base)) .. "#" .. x
		bag[key] = (bag[key] or 0) + 1
	end
	return total, bag
end
local function links()
	local list = {}
	for _, l in game:GetDescendants() do
		if l:IsA("PackageLink") and not l:IsDescendantOf(store) and not l:IsDescendantOf(staging) and not l:IsDescendantOf(workspace) and not l:GetFullName():find("Kit") then
			table.insert(list, l)
		end
	end
	return list
end

if STEP == "list" then
	for _, l in links() do
		local id, root = l.PackageId:match("%d+"), l.Parent
		if ONLY and not ONLY[id] then continue end
		local new = game:GetObjects("rbxassetid://" .. id)[1]
		local want = finger(new)
		new:Destroy()
		local have, bag = finger(root)
		if have == want then continue end
		local ok, old = pcall(function() return game:GetObjects("https://assetdelivery.roblox.com/v1/asset/?id=" .. id .. "&version=" .. l.VersionNumber)[1] end)
		local own = {}
		if ok and old then
			local _, was = finger(old)
			old:Destroy()
			for k, c in bag do if was[k] ~= c then table.insert(own, (k:match("^(.*)#"))) end end
		end
		table.insert(out, `{id} {root.Name} ({root:GetFullName()}) changed here: {ok and #own or "unknown"} {table.concat(own, ", ", 1, math.min(12, #own))}`)
	end
elseif STEP == "swap" then
	local at, wanted = {}, {}
	for _, new in staging:GetChildren() do
		local l = new:FindFirstChildOfClass("PackageLink")
		if l then wanted[l.PackageId:match("%d+")] = true end
	end
	for _, l in links() do
		local id = l.PackageId:match("%d+")
		if not wanted[id] then continue end
		assert(not at[id], id .. " is there twice")
		at[id] = l.Parent
	end
	for _, new in staging:GetChildren() do
		local l = new:FindFirstChildOfClass("PackageLink")
		if not l then continue end
		local id = l.PackageId:match("%d+")
		local old = at[id]
		if not old then table.insert(out, "NO PLACE FOR " .. new.Name) continue end
		for _, t in new:GetTags() do if t:find("^Assistant:") then new:RemoveTag(t) end end
		local parent, name, from = old.Parent, old.Name, old:FindFirstChildOfClass("PackageLink").VersionNumber
		assert(new.ClassName == old.ClassName, name .. " is another class")
		if BIG[name] and parent == SS then
			old:Destroy()
		else
			old:FindFirstChildOfClass("PackageLink"):Destroy()
			for _, s in old:GetDescendants() do if s:IsA("BaseScript") then s.Enabled = false end end
			if old:IsA("BaseScript") then old.Enabled = false end
			old.Name = name .. TAG
			old:SetAttribute("Was", parent:GetFullName() .. "|" .. id .. "|v" .. from)
			old.Parent = store
		end
		new.Name = name
		new.Parent = parent
		table.insert(out, `{new:GetFullName()} v{from} > v{l.VersionNumber}`)
		task.wait()
	end
elseif STEP == "rest" then
	-- everything outside packages, from the bundle (asset 129829691239886, KuraiVillageBundle) in the staging folder. Used in Sand and Mist, 2026-12-23.
	local SES, REST = game:GetService("ScriptEditorService"), "_move_2026-12-23"
	local bundle = staging.KuraiVillageBundle
	local move = bundle.KuraiMove
	local function find(path)
		local at = game
		for w in path:gmatch("[^.]+") do at = at and at:FindFirstChild(w) end
		return at
	end
	local function bin(x)
		for _, s in x:GetDescendants() do if s:IsA("BaseScript") then s.Enabled = false end end
		if x:IsA("BaseScript") then x.Enabled = false end
		local l = x:FindFirstChildOfClass("PackageLink")
		if l then l:Destroy() end
		x.Name, x.Parent = x.Name .. REST, store
	end
	for _, n in { "StarterGui|KuraiWardrobe", "StarterGui|MessageFrames", "ServerStorage|ConquestRewards", "ServerStorage|Contract", "ServerStorage|Ramen", "ServerStorage|Scroll", "ServerScriptService|CMD", "ServerScriptService|DevStuff" } do
		local service, name = n:match("^(.-)|(.*)$")
		local parent, new = game:GetService(service), move[n]:GetChildren()[1]:Clone()
		if parent:FindFirstChild(name) then bin(parent[name]) end
		new.Parent = parent
	end
	-- Trainings: only the ink pictures; the village keeps its own Rock.Rock
	local T = move["ServerStorage|Trainings"].Trainings
	for _, p in { { SS.Trainings.Rock.RockTraining, T.Rock.RockTraining.InkLook }, { SS.Trainings["Chakra Control"].ChakraControl, T["Chakra Control"].ChakraControl.InkLook } } do
		if not p[1]:FindFirstChild("InkLook") then p[2]:Clone().Parent = p[1] end
	end
	for _, x in workspace:GetDescendants() do
		local scarf = x.Name == "White Scarf | $1500" and x:IsDescendantOf(workspace.Shops)
		local s = x:IsA("Model") and (x.Name == "Sell Ore" or scarf) and x:FindFirstChildWhichIsA("Script", true)
		if not s then continue end
		local kind = scarf and "White Scarf" or s.Source:find("You can't sell to this village", 1, true) and "Sell Ore, village" or "Sell Ore, neutral"
		local src = move["Stand|" .. kind]:GetChildren()[1].Source
		if s.Source == src then continue end
		local b = s:Clone()
		b.Enabled, b.Name, b.Parent = false, kind .. REST, store
		SES:UpdateSourceAsync(s, function() return src end)
	end
	for _, n in { "NpcDialogue", "DialogueSetup", "DialogueService" } do
		local x = game.StarterGui:FindFirstChild(n)
		if x then bin(x) end
	end
	local SC = game.StarterPlayer.StarterCharacterScripts
	if not SC:FindFirstChild("KuraiUnstick") then bundle.Extra.KuraiUnstick:Clone().Parent = SC end
	local flags = game.ReplicatedStorage.KuraiFlags
	for n, v in { CharacterCreator = true, NPCSystem = false } do
		if flags:FindFirstChild(n) then continue end
		local f = Instance.new("BoolValue")
		f.Name, f.Value, f.Parent = n, v, flags
	end
	flags.PlaceRole.Value = place
	for _, box in bundle.KuraiNPCMove:GetChildren() do
		for _, thing in box:GetChildren() do
			if not find(box:GetAttribute("To") .. "." .. thing.Name) then thing:Clone().Parent = find(box:GetAttribute("To")) end
		end
	end
	table.insert(out, "By hand: HAIRCUT stands (copy the lines from main), ReplicatedStorage.Location, KuraiNPCPeople + Ground (world-art/<village>/npc-into-<village>.luau), packages main has and the village does not (Mist missed KuraiLoading). Then destroy KuraiVillageIn.")
end
return place .. " " .. STEP .. "\n" .. table.concat(out, "\n")
