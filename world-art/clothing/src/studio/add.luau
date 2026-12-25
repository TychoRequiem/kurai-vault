-- KuraiCloth 2026-12-24: build tool of the clothing helpers. In Studio: KuraiCombatOld.KuraiClothTool_Add. May be deleted.
-- A.Images(tag, { "l4", "t:leaf4_shirt" }) uploads pictures of content/n2r/tex, returns { l4 = {c, n, r, m}, leaf4_shirt = id }
-- A.Add{ Set, Model = id, Maps = {4 ids}, Parts = { {name, limb, slot, x, y, z} }, Backup = folder name, Vest = { [name] = "Vest" } } puts the parts in the Kit; an old part goes to the backup, its attributes stay
local A = {}
local Kit = game.ReplicatedStorage.KuraiWardrobeNet.Kit
local Old = game.ServerStorage.KuraiCombatOld
local SAMPLE = { Torso = "FitVest", Head = "HeadbandHead", ["Right Arm"] = "SleeveR", ["Left Arm"] = "SleeveL", ["Right Leg"] = "BootsR", ["Left Leg"] = "BootsL" }
local TURN = CFrame.Angles(0, math.pi, 0)
function A.Images(tag, list)
	local S, out = game:GetService("AssetService"), {}
	local function up(file, name)
		local img = S:CreateEditableImageAsync(Content.fromUri("rbxasset://n2r/tex/" .. file .. ".png"))
		for i = 1, 4 do
			local ok, res, id = pcall(function() return S:CreateAssetAsync(img, Enum.AssetType.Image, { Name = name, Description = "clothing", CreatorId = 10611047, CreatorType = Enum.AssetCreatorType.Group }) end)
			if ok and res == Enum.CreateAssetResult.Success then return id end
			task.wait(3 * i)
		end
		error("upload " .. file)
	end
	for _, s in list do
		if string.sub(s, 1, 2) == "t:" then
			s = string.sub(s, 3)
			out[s] = up(tag .. "_" .. s, "cloth " .. s)
		else
			out[s] = {}
			for i, k in { "c", "n", "r", "m" } do out[s][i] = up(tag .. "_" .. s .. "_" .. k, "cloth " .. s .. k) end
		end
	end
	return out
end
function A.Add(q)
	local model = game:GetObjects("rbxassetid://" .. q.Model)[1]
	local box, out = nil, {}
	for _, p in q.Parts do
		local name, limb, slot = p[1], p[2], p[3]
		local mesh
		for _, d in model:GetDescendants() do if d:IsA("MeshPart") and d.Name == name then mesh = d end end
		assert(mesh, "no mesh " .. name)
		local old = Kit:FindFirstChild(name)
		local sample = Kit[SAMPLE[limb]]
		local acc = Instance.new("Accessory")
		acc.Name = name
		local h = mesh:Clone()
		h:ClearAllChildren()
		h.Name, h.Anchored, h.CanCollide, h.CanTouch, h.CanQuery, h.Massless = "Handle", false, false, false, false, true
		h.Material, h.Color, h.CastShadow, h.DoubleSided = Enum.Material.SmoothPlastic, Color3.new(1, 1, 1), false, q.Double ~= false and not string.find(name, "Toes")
		h.CFrame, h.PivotOffset = CFrame.identity, CFrame.identity
		local offset, from = CFrame.new(p[4], p[5], p[6]) * TURN, nil
		for _, a in sample.Handle:GetChildren() do if a:IsA("Attachment") and not string.find(a.Name, "^Symbol") then from = a end end
		local at = Instance.new("Attachment")
		at.Name = from.Name
		at.CFrame = offset:ToObjectSpace(sample:GetAttribute("Offset") * from.CFrame)
		at.Parent = h
		local sa = Instance.new("SurfaceAppearance")
		sa.AlphaMode = Enum.AlphaMode.TintMask
		sa.ColorMap, sa.NormalMap, sa.RoughnessMap, sa.MetalnessMap = "rbxassetid://" .. q.Maps[1], "rbxassetid://" .. q.Maps[2], "rbxassetid://" .. q.Maps[3], "rbxassetid://" .. q.Maps[4]
		sa.Parent = h
		h.Parent = acc
		if old then for k, v in old:GetAttributes() do acc:SetAttribute(k, v) end end
		acc:SetAttribute("Limb", limb)
		acc:SetAttribute("Offset", offset)
		if not old then acc:SetAttribute("Part", (q.Vest and q.Vest[name]) or (#limb > 5 and string.gsub(name, "[RL]$", "") or name)) end
		acc:SetAttribute("Slot", slot)
		acc:SetAttribute("Set", q.Set)
		if string.find(name, "Toes") then acc:SetAttribute("Skin", true) h:SetAttribute("Skin", true) end
		acc:AddTag("KuraiCloth")
		if old then
			if not box then
				box = Old:FindFirstChild(q.Backup) or Instance.new("Folder")
				box.Name, box.Parent = q.Backup, Old
			end
			if box:FindFirstChild(name) then old:Destroy() else old:RemoveTag("KuraiCloth") old.Parent = box end
		end
		acc.Parent = Kit
		table.insert(out, name .. (old and "*" or ""))
	end
	model:Destroy()
	return table.concat(out, " ")
end
return A
