-- KuraiSchool 2026-12-26: puts the academy into a place. Run in Edit, once per place, before patch_school:
--   loadstring(<source>)()({ School = <source>, Main = <source>, Village = <source>, Client = <source> }, { id1, id2, id3, id4 })   (ids of missions/art/chalk-1..4.png)
-- Undo: delete KuraiMissions.School, KuraiSchoolClient, ServerStorage.KuraiMissions.Juro and the remote School; put back Main and the village file (KuraiCombatOld.*_school_2026-12-26).
local RS, SSS, SS = game:GetService("ReplicatedStorage"), game:GetService("ServerScriptService"), game:GetService("ServerStorage")
local Editor = game:GetService("ScriptEditorService")
local TAG = "_school_2026-12-26"

local function write(parent, class, name, source)
	assert(loadstring(source), name .. " does not compile")
	local item = parent:FindFirstChild(name)
	if item then
		if not SS.KuraiCombatOld:FindFirstChild(name .. TAG) then
			local copy = item:Clone()
			copy.Name = name .. TAG
			if copy:IsA("BaseScript") then copy.Enabled = false end
			copy.Parent = SS.KuraiCombatOld
		end
	else
		item = Instance.new(class)
		item.Name = name
		item.Parent = parent
	end
	-- only once it is in the place: before that the new source does not stick
	Editor:UpdateSourceAsync(item, function() return source end)
	assert(item.Source == source, name .. " was not written")
end

-- a genin with a face, hair and clothes of his own on the body the combat system knows
local function juro()
	local Looks = require(SSS.KuraiNPC.Looks)
	local from = assert(Looks.Sources(), "faces or hair are not in this place")
	local person = { Id = "juro", Name = "Juro", Sex = "M", Age = 19, Role = "Townsman", Title = "Genin", Voice = "Warm", Look = { Skin = 4, Hair = 14, HairColor = { 58, 40, 30 }, Face = 8 } }
	Looks.Prepare(from, { person })
	local look = Looks.Make(from, person, require(SSS.KuraiNPCPeople:FindFirstChild(RS.KuraiFlags.PlaceRole.Value)))
	local body = SS.TestDummyMan:Clone()
	body.Name = "Juro"
	for _, name in { "OldAI", "AI", "DamageIndicator", "Grip" } do
		local old = body:FindFirstChild(name)
		if old then old:Destroy() end
	end
	for _, item in body:GetDescendants() do if item:IsA("HumanoidDescription") or item:IsA("Clothing") or item:IsA("Decal") then item:Destroy() end end
	return body, look
end

return function(sources, chalk)
	local shared = RS.KuraiMissions
	local remote = shared:FindFirstChild("School") or Instance.new("RemoteEvent")
	remote.Name = "School"
	for i, id in chalk do remote:SetAttribute("Chalk" .. i, id) end
	remote.Parent = shared
	local folder = SSS.KuraiMissions
	write(folder, "ModuleScript", "School", sources.School)
	write(folder, "Script", "Main", sources.Main)
	write(folder, "ModuleScript", RS.KuraiFlags.PlaceRole.Value, sources.Village)
	write(game:GetService("StarterPlayer").StarterPlayerScripts, "LocalScript", "KuraiSchoolClient", sources.Client)
	return "built", juro
end
