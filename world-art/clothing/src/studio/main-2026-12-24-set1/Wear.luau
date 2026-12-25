-- KuraiClothing 2026-12-22. Puts the slim 3D parts on a character that wears one of our shirts.
-- Outfit = child of KuraiClothing.Outfits (Shirt, Pants, Accessories). No loops, no remotes, server only.
local Wear = {}
local ROOT = script.Parent
local Symbols = require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiSymbols"):WaitForChild("Symbols")) -- KuraiSymbols 2026-12-23
local Fit = require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiWardrobeNet"):WaitForChild("Fit")) -- KuraiAccessories 2026-12-23
local BASE = {
	Torso = Vector3.new(2, 2, 1), Head = Vector3.new(2, 1, 1),
	["Left Arm"] = Vector3.new(1, 2, 1), ["Right Arm"] = Vector3.new(1, 2, 1),
	["Left Leg"] = Vector3.new(1, 2, 1), ["Right Leg"] = Vector3.new(1, 2, 1),
}
-- the forehead band worn loose around the neck
local NECK = CFrame.new(-0.0054, -0.8897, 0.1003) * CFrame.Angles(0, math.pi, 0)
local TAG = "KuraiWear"
-- one vest at a time (KuraiFlak 2026-12-23): the bought flak (IS_FLAK) gives way to a worn vest or armour and takes the place of any other over-piece
local VEST = { Vest = true, ChestArmor = true }
local OVER = { Chest = true, Neck = true, Strap = true }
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

local function symbol(limb, village, spot, cf, size, scale, rogue)
	local v = ROOT.Symbols:FindFirstChild(village or "Any") or ROOT.Symbols:FindFirstChild("Any")
	local id = v and v:FindFirstChild(spot) and v[spot].Value or ""
	local p
	if id == "" then -- KuraiSymbols: the plate of a headband shows the central picture of the village
		if spot ~= "Plate" or Symbols.image(village) == "" then return nil end
		p = Symbols.square(village, size.Y * 1.3 * math.min(scale.X, scale.Y), nil, rogue)
	else
		p = Instance.new("Part")
		p.Size = Vector3.new(size.X, size.Y, 0.02) * Vector3.new(scale.X, scale.Y, 1)
		p.Transparency, p.CanCollide, p.CanQuery, p.CanTouch, p.Massless, p.CastShadow = 1, false, false, false, true, false
		local d = Instance.new("Decal")
		d.Face, d.Texture, d.Parent = Enum.NormalId.Front, id, p
	end
	p.Name = "Symbol_" .. spot
	local w = Instance.new("Weld")
	w.Part0, w.Part1, w.C0, w.Parent = limb, p, CFrame.new(cf.Position * scale) * cf.Rotation, p
	return p
end

local function bought(character, hidden)
	local f = character:FindFirstChild("IS_FLAK")
	for _, d in f and f:GetDescendants() or {} do
		if d:IsA("BasePart") then d.Transparency = hidden and 1 or 0 end
	end
	return f
end

function Wear.Undress(character)
	bought(character, false)
	Fit.hair(character, false)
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
	local made, over, arms, own = {}, {}, {}, false
	opts = opts or {}
	local skip, extra, band = opts.skip, opts.extra, opts.band or "Forehead"
	if typeof(outfit) == "string" then
		outfit = ROOT.Outfits:FindFirstChild(outfit)
	end
	if not outfit then
		return made
	end
	village = village or outfit:GetAttribute("Village")
	local ownNeck = false
	-- KuraiAccessories 2026-12-23: accessories move in when there is no vest or belt under them
	local thin, chest, hip = {}, Fit.level(outfit:GetChildren(), character:FindFirstChild("IS_FLAK") ~= nil)
	local covered, bare = Fit.hides(outfit:GetChildren()), { Fit.level(outfit:GetChildren(), false) } -- the folder may be gone later
	local function seat(one)
		local grow, shift = Fit.at(one.Src, chest, hip)
		local from = one.Src:GetAttribute("Offset")
		local to, h = Fit.offset(from, grow, shift), one.Acc.Handle
		h.Size = one.Src.Handle.Size * grow * one.Scale
		for _, a in one.Src.Handle:GetChildren() do
			local mine = a:IsA("Attachment") and h:FindFirstChild(a.Name)
			if mine then
				local cf = to:ToObjectSpace(from * a.CFrame)
				mine.CFrame = CFrame.new(cf.Position * one.Scale) * cf.Rotation
			end
		end
	end
	for _, src in outfit:GetChildren() do
		ownNeck = ownNeck or src:GetAttribute("Band") == "Neck"
	end
	for _, src in outfit:GetChildren() do
		local kind = src:GetAttribute("Part")
		if src:IsA("Accessory") and not (skip and skip[kind]) and (kind ~= "Headband" or src:GetAttribute("Band") == (band == "Neck" and not ownNeck and "Forehead" or band)) and (not src:GetAttribute("Optional") or (extra and extra[kind])) then
			local limb = character:FindFirstChild(src:GetAttribute("Limb"))
			local neck = kind == "Headband" and band == "Neck" and not ownNeck
			local offset = neck and NECK or src:GetAttribute("Offset")
			if limb then
				local acc = src:Clone()
				local h = acc.Handle
				local scale = limb.Size / BASE[limb.Name]
				h.Size *= scale
				if h:GetAttribute("Skin") and Fit.skin(h, limb) then -- KuraiCloth1
					local follow = limb:GetPropertyChangedSignal("Color"):Connect(function() Fit.skin(h, limb) end)
					acc.Destroying:Once(function() follow:Disconnect() end)
				end
				for _, a in h:GetChildren() do
					if a:IsA("Attachment") and not string.find(a.Name, "^Symbol") then
						if neck then
							a.CFrame = offset:Inverse() * CFrame.new(0, 0.6, 0)
						end
						a.Position *= scale
					end
				end
				if Fit.at(src, chest, hip) then
					local one = { Src = src:Clone(), Acc = acc, Scale = scale }
					table.insert(thin, one)
					seat(one)
				end
				acc:SetAttribute(TAG, true)
				acc.Parent = character
				table.insert(made, acc)
				if VEST[kind] then
					own = true
				elseif OVER[src:GetAttribute("Slot")] or kind == "CoatTailR" or kind == "CoatTailL" then
					table.insert(over, h)
				elseif src:GetAttribute("Slot") == "Arms" then
					table.insert(arms, h)
				end
				for _, a in h:GetChildren() do
					local spot = string.match(a.Name, "^Symbol_(.+)")
					if spot then
						local p = symbol(limb, village, spot, offset * src.Handle[a.Name].CFrame, a:GetAttribute("Size"), scale, opts.rogue)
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
	local function flak()
		local f = bought(character, own)
		local on = f ~= nil and not own
		local newChest, newHip = f and 0 or bare[1], f and 0 or bare[2]
		if newChest ~= chest or newHip ~= hip then
			chest, hip = newChest, newHip
			for _, one in thin do
				if one.Acc.Parent == character then
					one.Acc.Parent = nil
					seat(one)
					one.Acc.Parent = character
				end
			end
		end
		for _, h in over do
			h.Transparency = on and 1 or 0
		end
		local guards = on and f:FindFirstChild("Left Arm") ~= nil
		for _, h in arms do
			h.Transparency = guards and 1 or 0
		end
	end
	if #made > 0 then
		links[character] = {
			character.ChildAdded:Connect(function(c)
				if c.Name == "IS_FLAK" then flak() end
				if covered and c:IsA("Accessory") and not c:GetAttribute(TAG) then
					task.defer(function() if covered and links[character] and c.Parent == character then Fit.hair(character, true) end end)
				end
			end),
			character.ChildRemoved:Connect(function(c) if c.Name == "IS_FLAK" then flak() end end),
		}
		flak()
		if covered then Fit.hair(character, true) end
	end
	return made
end

-- clothes for an NPC or a new character: an outfit folder, or nil = leave this person alone. Same seed, same clothes.
-- sex ("Female" / "Male", may be left out) adds the cuts made for them.
function Wear.For(village, title, seed, sex)
	return require(ROOT.Wardrobe).For(village, title, seed, sex)
end

-- clothes for somebody who is not a shinobi. person = { Id, Sex = "M" / "F", Age }. The folder is shared: clone from it, never destroy it.
function Wear.Citizen(person)
	return require(ROOT.Citizens).For(person.Id, person.Sex, person.Age)
end

return Wear

