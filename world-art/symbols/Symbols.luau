-- KuraiSymbols 2026-12-23: ONE picture per village. The Decals beside this module (Leaf, Sand, Mist, Cloud, Stone, Whirlpool) are the source.
-- Change the Texture of one Decal, then run tools/symbols_apply.luau (or: require(game.ReplicatedStorage.KuraiSymbols.Symbols).applyAll()).
-- A place that shows a symbol: a Decal or image with the tag VillageSymbol and the attribute Village ("Home" = the village of this place).
-- The pictures are white on transparent; Color3 / ImageColor3 of each place gives the tint.
local CollectionService = game:GetService("CollectionService")
local Symbols = {}
local ROOT = script.Parent
local TAG = "VillageSymbol"
local HOME = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local ENGRAVED = Color3.fromRGB(8, 8, 12)

function Symbols.home()
	return HOME[game.PlaceId] or "Leaf"
end

-- "" = this village has no symbol of its own (Waterfall, Snow, Sound)
function Symbols.image(village)
	local source = village and ROOT:FindFirstChild(village == "Home" and Symbols.home() or village)
	return source and source:IsA("Decal") and source.Texture or ""
end

-- how much larger the picture can be on a headband, so the drawing fills the plate (attribute Fit, measured by applyAll)
local function fit(village)
	local source = ROOT:FindFirstChild(village == "Home" and Symbols.home() or village)
	return source and source:GetAttribute("Fit") or 1
end

function Symbols.paint(item)
	local village = item:GetAttribute("Village")
	if not village then return end
	local image = Symbols.image(village)
	if item:IsA("Decal") then
		if item.Texture ~= image then item.Texture = image end
		local side = item.Parent and item.Parent:GetAttribute("SymbolSide")
		if side then
			side *= fit(village)
			if math.abs(item.Parent.Size.X - side) > 0.001 then item.Parent.Size = Vector3.new(side, side, 0.02) end
		end
	elseif item:IsA("ImageLabel") or item:IsA("ImageButton") then
		if item.Image ~= image then item.Image = image end
	end
end

-- makes a Decal or image show the symbol of a village from now on
function Symbols.bind(item, village)
	item:SetAttribute("Village", village or "")
	item:AddTag(TAG)
	Symbols.paint(item)
end

-- the scratch of somebody who left the village, over an image of the screen
function Symbols.show(label, village, rogue)
	if Symbols.image(village) == "" then
		label:RemoveTag(TAG)
		if label:FindFirstChild("Scratch") then label.Scratch.Visible = false end
		return false
	end
	Symbols.bind(label, village)
	local scratch = label:FindFirstChild("Scratch")
	if rogue and not scratch then
		scratch = Instance.new("ImageLabel")
		scratch.Name, scratch.BackgroundTransparency, scratch.Size = "Scratch", 1, UDim2.fromScale(1.3, 1.3)
		scratch.AnchorPoint, scratch.Position, scratch.ZIndex = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5), label.ZIndex + 1
		scratch.Image, scratch.ImageColor3, scratch.Parent = ROOT:GetAttribute("Scratch"), Color3.fromRGB(196, 74, 60), label
	end
	if scratch then scratch.Visible = rogue == true end
	return true
end

-- the clear square that carries the picture. size: side in studs
function Symbols.square(village, size, tint, rogue)
	local part = Instance.new("Part")
	part.Name, part.Size, part.Transparency, part.Color = "Symbol", Vector3.new(size, size, 0.02), 1, Color3.fromRGB(204, 200, 188)
	part.CanCollide, part.CanQuery, part.CanTouch, part.Massless, part.CastShadow = false, false, false, true, false
	part:SetAttribute("SymbolSide", size)
	local decal = Instance.new("Decal")
	decal.Face, decal.Color3, decal.Parent = Enum.NormalId.Front, tint or ENGRAVED, part
	Symbols.bind(decal, village)
	if rogue then
		local scratch = Instance.new("Decal")
		scratch.Name, scratch.Face, scratch.Color3, scratch.Texture, scratch.ZIndex = "Scratch", Enum.NormalId.Front, ENGRAVED, ROOT:GetAttribute("Scratch"), 2
		scratch.Parent = part
	end
	return part
end

-- where the plate of a headband is, in the space of its mesh: the attachment Symbol_Plate, or the attributes SymbolAt and SymbolSize on older bands
function Symbols.spot(handle)
	local at = handle:FindFirstChild("Symbol_Plate")
	if at then
		local size = at:GetAttribute("Size")
		return at.CFrame, (size and size.Y or 0.17) * 1.75
	end
	return handle:GetAttribute("SymbolAt"), handle:GetAttribute("SymbolSize") or 0.25
end

-- puts the symbol on the plate of a headband. weld: false = stands still (shop goods)
function Symbols.plate(handle, village, rogue, weld)
	local at, size = Symbols.spot(handle)
	if not at or Symbols.image(village) == "" then return nil end
	local base = handle:GetAttribute("SymbolBase")
	local grown = base and handle.Size / base or Vector3.one
	local offset = CFrame.new(at.Position * grown) * at.Rotation
	local part = Symbols.square(village, size * math.min(grown.X, grown.Y), nil, rogue)
	part.CFrame = handle.CFrame * offset
	if weld == false then
		part.Anchored = true
	else
		local join = Instance.new("Weld")
		join.Part0, join.Part1, join.C0, join.Parent = handle, part, offset, part
	end
	return part
end

-- the older headbands: plain steel and cloth, the cloth in the colour of the village, the symbol on top
local BLACK = Color3.fromRGB(26, 26, 28)
local CLOTH = { Mist = Color3.fromRGB(20, 24, 78), Whirlpool = Color3.fromRGB(52, 128, 126) }
local BRIGHT = { Stone = Color3.fromRGB(150, 68, 78), Leaf = Color3.fromRGB(58, 62, 96), Cloud = Color3.fromRGB(208, 206, 208), Whirlpool = CLOTH.Whirlpool }
function Symbols.oldBand(handle, village, rogue, bright)
	handle.Color = (bright and BRIGHT or CLOTH)[village] or BLACK
	local part = Symbols.plate(handle, village, rogue)
	if part then part.Parent = handle.Parent end
end

-- Studio: reads a new picture once and notes how much of it is drawn on
local function measure(source)
	if source:GetAttribute("FitOf") == source.Texture then return end
	local ok, value = pcall(function()
		local image = game:GetService("AssetService"):CreateEditableImageAsync(Content.fromUri(source.Texture))
		local w, h = image.Size.X, image.Size.Y
		local pixels = image:ReadPixelsBuffer(Vector2.zero, image.Size)
		image:Destroy()
		local x0, x1, y0, y1 = w, 0, h, 0
		for y = 0, h - 1, 4 do
			for x = 0, w - 1, 4 do
				if buffer.readu8(pixels, (y * w + x) * 4 + 3) > 60 then
					x0, x1, y0, y1 = math.min(x0, x), math.max(x1, x), math.min(y0, y), math.max(y1, y)
				end
			end
		end
		return math.clamp(math.min(0.86 * h / (y1 - y0), 1.9 * w / (x1 - x0)), 0.8, 1.7)
	end)
	source:SetAttribute("Fit", ok and value or nil)
	source:SetAttribute("FitOf", ok and source.Texture or nil)
end

-- Studio: writes the central pictures into every place that shows one, so Edit looks like the game. Returns how many, per village
function Symbols.applyAll()
	local count = {}
	for _, source in ROOT:GetChildren() do
		if source:IsA("Decal") then measure(source) end
	end
	for _, item in CollectionService:GetTagged(TAG) do
		Symbols.paint(item)
		local village = item:GetAttribute("Village") or "?"
		count[village] = (count[village] or 0) + 1
	end
	local loading = game:GetService("ReplicatedFirst"):FindFirstChild("KuraiLoading")
	for _, source in ROOT:GetChildren() do
		if loading and source:IsA("Decal") then loading:SetAttribute("Mark_" .. source.Name, source.Texture) end
	end
	return count
end

-- in the game (one small client script starts this): set at start, when something new appears and when a central picture changes. Nothing runs per frame
function Symbols.follow()
	CollectionService:GetInstanceAddedSignal(TAG):Connect(Symbols.paint)
	for _, item in CollectionService:GetTagged(TAG) do Symbols.paint(item) end
	local function watch(source)
		if not source:IsA("Decal") then return end
		source:GetPropertyChangedSignal("Texture"):Connect(function()
			for _, item in CollectionService:GetTagged(TAG) do Symbols.paint(item) end
		end)
	end
	ROOT.ChildAdded:Connect(watch)
	for _, source in ROOT:GetChildren() do watch(source) end
end

return Symbols
