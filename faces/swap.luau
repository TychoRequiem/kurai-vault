-- Kurai faces 2026-12-22. Run in the EDIT datamodel. MODE: "check" (default, changes nothing) | "ids" | "script" | "undo"
-- "ids":    new textures in place (same names, order, keys) + ServerStorage.Assets.Faces.Sets (12 faces). Works alone.
-- "script": 5 anchored edits in AppearanceHandler.LoadFace so every character gets one of the 12 faces.
--           The pick comes from the saved FacialMarking number (1-250): nothing new is saved, same player = same face.
-- "undo":   old ids back from ServerStorage["KuraiFacesReplaced_2026-12-22"], Sets removed (script: use the KuraiCombatOld copy).
local MODE = "check"

local A = game.ServerStorage.Assets.Faces
local BK = game.ServerStorage:FindFirstChild("KuraiFacesReplaced_2026-12-22")
local id = function(n) return "rbxassetid://" .. n end

-- path below Faces = { old id, new id, ZIndex }
local SWAP = {
	["Brows.Brows1"] = { "4936525985", "137096666455398", 3 },
	["Mouths.1"] = { "5012466976", "72461971448291", 3 },
	["Mouths.2"] = { "5012467437", "90556126977719", 3 },
	["Mouths.3"] = { "5012467695", "72502696396241", 3 },
	["Mouths.4"] = { "5012468055", "90108865643513", 3 },
	["Eyes.Male.Normal.Left.Color"] = { "4936525635", "115258671916470", 1 },
	["Eyes.Male.Normal.Right.Color"] = { "4936525558", "127352044351032", 1 },
	["Eyes.Male.Normal.Left.EyeWhites"] = { "6092101233", "95071259023251", 2 },
	["Eyes.Male.Normal.Right.EyeWhites"] = { "6092101341", "121938499716891", 2 },
	["Eyes.Male.Normal.Left.Blink"] = { "4974314628", "117311682673451", 2 },
	["Eyes.Male.Normal.Right.Blink"] = { "4974314900", "119643029998564", 2 },
	["Eyes.Female.Normal.Left.Color"] = { "4936525635", "115258671916470", 1 },
	["Eyes.Female.Normal.Right.Color"] = { "4936525558", "127352044351032", 1 },
	["Eyes.Female.Normal.Left.EyeWhites"] = { "4994004537", "72276855760745", 2 },
	["Eyes.Female.Normal.Right.EyeWhites"] = { "4994004389", "100488639214929", 2 },
	["Eyes.Female.Normal.Left.Blink"] = { "4936525461", "70760008081693", 2 },
	["Eyes.Female.Normal.Right.Blink"] = { "4974314900", "97260332103027", 2 },
	["Eyes.Male.Rinnegan.Left.Blink"] = { "4936525461", "117311682673451", 2 },
	["Eyes.Male.Rinnegan.Right.Blink"] = { "4974314900", "119643029998564", 2 },
	["Eyes.Female.Rinnegan.Left.Blink"] = { "4936525461", "70760008081693", 2 },
	["Eyes.Female.Rinnegan.Right.Blink"] = { "4974314900", "97260332103027", 2 },
	["Patterns.1"] = { "7204180148", "91317132673483", 1 },
	["Patterns.2"] = { "4971738331", "119295635608197", 1 },
	["Patterns.3"] = { "4974052926", "81278016000279", 1 },
	["Patterns.4"] = { "4974065722", "124196477213080", 1 },
	["Patterns.5"] = { "4985084817", "138963783919670", 1 },
	["Patterns.6"] = { "7204163081", "87624647470899", 1 },
	["Patterns.7"] = { "7204172705", "106567284516045", 1 },
	["Patterns.8"] = { "7204177259", "86567000469747", 1 },
	["Patterns.9"] = { "7204177956", "96163457543216", 1 },
	["Patterns.10"] = { "7204183167", "139391412637885", 1 },
	["Patterns.11"] = { "7204184366", "137138052432390", 1 },
	["Patterns.12"] = { "7204188523", "138506706241398", 1 },
	["Patterns.13"] = { "7204189745", "108780731108737", 1 },
	["Patterns.14"] = { "7204190925", "91125110167866", 1 },
	["Patterns.16"] = { "7204192895", "79714738710892", 1 },
	["Patterns.17"] = { "7204193905", "126765023664859", 1 },
	["Patterns.18"] = { "7204194821", "120207141571301", 1 },
	["Patterns.19"] = { "7204196287", "139874236857399", 1 },
	["Patterns.20"] = { "7204197411", "102557469865363", 1 },
	["Patterns.21"] = { "7204198923", "119593935432296", 1 },
	["Patterns.22"] = { "7204199888", "84525417576726", 1 },
	["Patterns.23"] = { "7204201324", "120516994842138", 1 },
	["Patterns.24"] = { "7204202241", "103788717137060", 1 },
}
-- scars, cloth and beards keep their own colour (needs the script step)
local KEEP = { "11", "12", "13", "14", "16", "17", "18", "22", "23" }

-- { Brows, Mouth, EyeLeft, EyeRight }
local SETS = {
	Male = {
		{ "137096666455398", "72461971448291", "95071259023251", "121938499716891" }, -- M1 stoic
		{ "108645881872832", "107426207008125", "95071259023251", "121938499716891" }, -- M2 veteran
		{ "95209124169830", "72461971448291", "128984885000397", "125142923583870" }, -- M3 weary
		{ "97155698149971", "107426207008125", "131128453420144", "78764082973054" }, -- M4 fierce
		{ "131417381205422", "107426207008125", "128984885000397", "125142923583870" }, -- M5 elder
		{ "71081139819077", "84714326650535", "135730619397614", "103994037537238" }, -- M6 cold
	},
	Female = {
		{ "92598494450345", "98000305286832", "72276855760745", "100488639214929" }, -- F1 calm
		{ "131164423144304", "84390579571651", "114388160290580", "85978463403733" }, -- F2 huntress
		{ "104306259306303", "98000305286832", "117092049185074", "78671710192008" }, -- F3 weary
		{ "130248295068072", "118191296238223", "112806996849133", "75817911671414" }, -- F4 fierce
		{ "71669593751330", "84390579571651", "117092049185074", "78671710192008" }, -- F5 matriarch
		{ "90244448763379", "118191296238223", "72276855760745", "100488639214929" }, -- F6 quiet
	},
}

local EDITS = {
	{ '\tlocal mouthDecal = faceAssets.Mouths:FindFirstChild("1")\n', [[
	-- KuraiFaces 2026-12-22: one of the drawn faces, picked from the saved FacialMarking number
	local faceSet = faceAssets:FindFirstChild("Sets") and faceAssets.Sets:FindFirstChild(gender)
	local faceMark = Stats:FindFirstChild("FacialMarking")
	local faceVariant = faceSet and faceMark and faceSet:FindFirstChild(tostring(math.floor(faceMark.Value) % #faceSet:GetChildren() + 1))
	local mouthDecal = faceAssets.Mouths:FindFirstChild("1")
]] },
	{ "\t\ttable.insert(faceStuff,mouthDecal:Clone())\n", [[
		local mouthDecalClone = mouthDecal:Clone() -- KuraiFaces
		if faceVariant then mouthDecalClone.Texture = faceVariant.Mouth.Texture end
		table.insert(faceStuff,mouthDecalClone)
]] },
	{ "\t\tlocal eyebrowDecalClone = eyebrowDecal:Clone()\n", [[
		local eyebrowDecalClone = eyebrowDecal:Clone()
		if faceVariant then eyebrowDecalClone.Texture = faceVariant.Brows.Texture end -- KuraiFaces
]] },
	{ '\t\t\t\t\twhitesDecalClone.Name = side.. "EyeWhites"\n', [[
					whitesDecalClone.Name = side.. "EyeWhites"
					if faceVariant and eyesAssets.Name == "Normal" and Stats.Clan.Value ~= "Kaguya" then -- KuraiFaces
						whitesDecalClone.Texture = faceVariant["Eye" .. side].Texture
					end
]] },
	{ "\t\tfacialMarkingClone.Color3 = markingColor\n", [[
		facialMarkingClone.Color3 = facialMarking:GetAttribute("KeepColor") and Color3.new(1, 1, 1) or markingColor -- KuraiFaces
]] },
}

local function at(root, path)
	for part in path:gmatch("[^.]+") do
		root = root and root:FindFirstChild(part)
	end
	return root
end

local function applyIds(root)
	for path, s in SWAP do
		local d = at(root, path)
		assert(d and d:IsA("Decal") and d.Texture:match("%d+$") == s[1], "unexpected live value at " .. path)
	end
	for path, s in SWAP do
		local d = at(root, path)
		d.Texture, d.ZIndex = id(s[2]), s[3]
	end
	for _, k in KEEP do
		root.Patterns[k]:SetAttribute("KeepColor", true)
	end
	local sets = Instance.new("Folder")
	sets.Name = "Sets"
	for g, list in SETS do
		local gf = Instance.new("Folder")
		gf.Name = g
		for i, v in list do
			local f = Instance.new("Folder")
			f.Name = tostring(i)
			for j, n in { "Brows", "Mouth", "EyeLeft", "EyeRight" } do
				local d = Instance.new("Decal")
				d.Name, d.Texture = n, id(v[j])
				d.Parent = f
			end
			f.Parent = gf
		end
		gf.Parent = sets
	end
	sets.Parent = root
end

local AH = game.StarterPlayer.StarterCharacterScripts.AppearanceHandler
local function patched()
	local src = AH.Source:gsub("\r\n", "\n")
	assert(not src:find("KuraiFaces", 1, true), "already patched")
	for i, e in EDITS do
		local a, b = src:find(e[1], 1, true)
		assert(a and not src:find(e[1], b + 1, true), "anchor not unique: " .. i)
		src = src:sub(1, a - 1) .. e[2] .. src:sub(b + 1)
	end
	assert(loadstring(src), "patched source does not compile")
	return src
end

if MODE == "check" then
	local c = A:Clone()
	applyIds(c)
	local n = 0
	for _, d in c.Sets:GetDescendants() do if d:IsA("Decal") then n += 1 end end
	c:Destroy()
	return "ids ok, set decals " .. n .. ", patched length " .. #patched() .. " (was " .. #AH.Source .. ")"
elseif MODE == "ids" then
	assert(BK, "backup folder missing")
	applyIds(A)
	return "ids swapped"
elseif MODE == "script" then
	local new = patched()
	local copy = AH:Clone()
	copy.Name = "AppearanceHandler_faces_2026-12-22"
	copy.Disabled = true
	copy.Parent = game.ServerStorage.KuraiCombatOld
	game:GetService("ScriptEditorService"):UpdateSourceAsync(AH, function() return new end)
	return "script patched"
elseif MODE == "undo" then
	for path, s in SWAP do
		local d, o = at(A, path), at(BK, path)
		d.Texture, d.ZIndex = o.Texture, o.ZIndex
	end
	for _, k in KEEP do A.Patterns[k]:SetAttribute("KeepColor", nil) end
	if A:FindFirstChild("Sets") then A.Sets:Destroy() end
	return "old ids back"
end
