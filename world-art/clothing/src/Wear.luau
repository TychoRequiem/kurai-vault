-- KuraiClothing 2026-12-22. Puts the slim 3D parts on a character that wears one of our shirts.
-- Outfit = child of KuraiClothing.Outfits (Shirt, Pants, Accessories). No loops, no remotes, server only.
local Wear = {}
local ROOT = script.Parent
local BASE = {
	Torso = Vector3.new(2, 2, 1), Head = Vector3.new(2, 1, 1),
	["Left Arm"] = Vector3.new(1, 2, 1), ["Right Arm"] = Vector3.new(1, 2, 1),
	["Left Leg"] = Vector3.new(1, 2, 1), ["Right Leg"] = Vector3.new(1, 2, 1),
}
-- the forehead band worn loose around the neck
local NECK = CFrame.new(0, -0.73, 0) * CFrame.Angles(0, math.pi, 0)
local TAG = "KuraiWear"
local byShirt, links = nil, setmetatable({}, { __mode = "k" })

local function idOf(template)
	return string.match(tostring(template), "%d+")
end

function Wear.Find(shirtTemplate)
	if not byShirt then
		byShirt = {}
		for _, o in ROOT.Outfits:GetChildren() do
			local s = o:FindFirstChildOfClass("Shirt")
			if s then
				byShirt[idOf(s.ShirtTemplate) or o.Name] = o
			end
		end
	end
	return byShirt[idOf(shirtTemplate) or ""]
end

local function symbol(limb, village, spot, cf, size, scale)
	local v = ROOT.Symbols:FindFirstChild(village) or ROOT.Symbols:FindFirstChild("Any")
	local id = v and v:FindFirstChild(spot) and v[spot].Value or ""
	if id == "" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = "Symbol_" .. spot
	p.Size = Vector3.new(size.X, size.Y, 0.02) * Vector3.new(scale.X, scale.Y, 1)
	p.Transparency, p.CanCollide, p.CanQuery, p.CanTouch, p.Massless, p.CastShadow = 1, false, false, false, true, false
	local d = Instance.new("Decal")
	d.Face, d.Texture, d.Parent = Enum.NormalId.Front, id, p
	local w = Instance.new("Weld")
	w.Part0, w.Part1, w.C0, w.Parent = limb, p, CFrame.new(cf.Position * scale) * cf.Rotation, p
	return p
end

function Wear.Undress(character)
	for _, c in character:GetChildren() do
		if c:GetAttribute(TAG) then
			c:Destroy()
		end
	end
	for _, l in links[character] or {} do
		l:Disconnect()
	end
	links[character] = nil
end

-- opts.skip: parts to leave out, e.g. {Belt = true}. opts.extra: optional parts to add, e.g. {Mask = true}
-- opts.band: "Forehead" (default), "Neck", "Left Shoulder", "Right Shoulder" or "None"
-- returns the new instances, so AppearanceHandler can put them in AppearanceThings
function Wear.Dress(character, outfit, village, opts)
	Wear.Undress(character)
	local made, vests = {}, {}
	opts = opts or {}
	local skip, extra, band = opts.skip, opts.extra, opts.band or "Forehead"
	if typeof(outfit) == "string" then
		outfit = ROOT.Outfits:FindFirstChild(outfit)
	end
	if not outfit then
		return made
	end
	village = village or outfit:GetAttribute("Village")
	for _, src in outfit:GetChildren() do
		local kind = src:GetAttribute("Part")
		if src:IsA("Accessory") and not (skip and skip[kind]) and (kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and "Forehead" or band)) and (not src:GetAttribute("Optional") or (extra and extra[kind])) then
			local limb = character:FindFirstChild(src:GetAttribute("Limb"))
			local neck = kind == "Headband" and band == "Neck"
			local offset = neck and NECK or src:GetAttribute("Offset")
			if limb then
				local acc = src:Clone()
				local h = acc.Handle
				local scale = limb.Size / BASE[limb.Name]
				h.Size *= scale
				for _, a in h:GetChildren() do
					if a:IsA("Attachment") and not string.find(a.Name, "^Symbol") then
						if neck then
							a.CFrame = offset:Inverse() * CFrame.new(0, 0.6, 0)
						end
						a.Position *= scale
					end
				end
				acc:SetAttribute(TAG, true)
				acc.Parent = character
				table.insert(made, acc)
				if src:GetAttribute("Slot") == "Chest" then
					table.insert(vests, h)
				end
				for _, a in h:GetChildren() do
					local spot = string.match(a.Name, "^Symbol_(.+)")
					if spot then
						local p = symbol(limb, village, spot, offset * src.Handle[a.Name].CFrame, a:GetAttribute("Size"), scale)
						if p then
							p:SetAttribute(TAG, true)
							p.Parent = character
							table.insert(made, p)
						end
					end
				end
			end
		end
	end
	local arm = character:FindFirstChild("Left Arm")
	local s = arm and band ~= "Left Shoulder" and symbol(arm, village, "LeftShoulder", CFrame.new(-0.512, 0.55, 0) * CFrame.Angles(0, math.pi / 2, 0), Vector2.new(0.55, 0.55), arm.Size / BASE["Left Arm"])
	if s then
		s:SetAttribute(TAG, true)
		s.Parent = character
		table.insert(made, s)
	end
	-- the Flak tool puts its own vest on top: hide ours meanwhile
	if #vests > 0 then
		local function flak()
			local on = character:FindFirstChild("IS_FLAK") ~= nil
			for _, h in vests do
				h.Transparency = on and 1 or 0
			end
		end
		links[character] = {
			character.ChildAdded:Connect(function(c) if c.Name == "IS_FLAK" then flak() end end),
			character.ChildRemoved:Connect(function(c) if c.Name == "IS_FLAK" then flak() end end),
		}
		flak()
	end
	return made
end

return Wear
