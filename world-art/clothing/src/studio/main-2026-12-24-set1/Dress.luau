-- KuraiInk 2026-12-22: puts clothing pieces on a copy of a character for the wardrobe screen. Look only: the real character is dressed by the server.
-- A piece: { Id, Slot, Name, Shirt, Pants, Kit = { part name... }, Parts = { Accessory... } }. Names are looked up in KuraiWardrobeNet.Kit; Parts is used when there is no Kit.
-- Parts carry Limb and Offset, as in ServerStorage.KuraiClothing. Colour.Over tints the cloth layer over a drawn shirt or trousers.
-- KuraiMenuFix 2026-12-23: the old headband is taken off the copy too; View puts it on as a piece while it is worn.
local Dress = { Hides = {} }
local Symbols = require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiSymbols"):WaitForChild("Symbols")) -- KuraiSymbols 2026-12-23

local Fit = require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiWardrobeNet"):WaitForChild("Fit")) -- KuraiAccessories 2026-12-23

local function partsOf(piece)
	if not piece.Kit then return piece.Parts or {} end
	local net = game:GetService("ReplicatedStorage"):FindFirstChild("KuraiWardrobeNet")
	local kit, found = net and net:FindFirstChild("Kit"), {}
	for _, name in piece.Kit do table.insert(found, kit and kit:FindFirstChild(name) or nil) end
	return found
end

local BASE = {
	Head = Vector3.new(2, 1, 1), Torso = Vector3.new(2, 2, 1),
	["Left Arm"] = Vector3.new(1, 2, 1), ["Right Arm"] = Vector3.new(1, 2, 1),
	["Left Leg"] = Vector3.new(1, 2, 1), ["Right Leg"] = Vector3.new(1, 2, 1),
}
local SWING = {
	["Right Shoulder"] = CFrame.Angles(math.rad(-4), 0, math.rad(5)),
	["Left Shoulder"] = CFrame.Angles(math.rad(-4), 0, math.rad(-5)),
}
local ORDER = { "RootJoint", "Neck", "Right Shoulder", "Left Shoulder", "Right Hip", "Left Hip" }
local GONE = { "LuaSourceContainer", "Sound", "ParticleEmitter", "Trail", "BillboardGui", "Clothing", "ShirtGraphic", "Light", "Highlight" }

-- what a part hangs from, through any weld
local function links(model)
	local found = {}
	for _, item in model:GetDescendants() do
		if (item:IsA("JointInstance") or item:IsA("WeldConstraint")) and item.Part0 and item.Part1 then
			for _, pair in { { item.Part0, item.Part1 }, { item.Part1, item.Part0 } } do
				found[pair[1]] = found[pair[1]] or {}
				table.insert(found[pair[1]], pair[2])
			end
		end
	end
	return found
end

-- a still copy of a character: body, face and hair, without clothes, tools and scripts
function Dress.Body(character, world)
	local was = character.Archivable
	character.Archivable = true
	local body = character:Clone()
	character.Archivable = was
	local limbs, hangs = {}, {}
	for name in BASE do limbs[name] = body:FindFirstChild(name) end
	local root = body:FindFirstChild("HumanoidRootPart")
	if not (root and limbs.Torso and limbs.Head) then
		body:Destroy()
		return nil
	end
	local near = links(body)
	-- what hangs on the head stays (hair, face); what hangs anywhere else is clothing or gear
	local seen, queue = { [root] = true }, { limbs.Head }
	for _, limb in limbs do seen[limb] = true end
	while #queue > 0 do
		local part = table.remove(queue)
		for _, other in near[part] or {} do
			if not seen[other] then
				seen[other] = true
				hangs[other] = limbs.Head.CFrame:ToObjectSpace(other.CFrame)
				table.insert(queue, other)
			end
		end
	end
	for _, item in body:GetDescendants() do
		if item:IsA("BasePart") then
			local cloth = item:FindFirstAncestorWhichIsA("Accessory")
			if not seen[item] or item:GetAttribute("KuraiWear") or cloth and (cloth:GetAttribute("KuraiWear") or cloth.Name == "Headband" or cloth:FindFirstChild("IsHeadband")) then
				hangs[item] = nil
				item:Destroy()
			else
				item.Anchored = true
				item.LocalTransparencyModifier = 0
			end
		else
			for _, class in GONE do
				if item:IsA(class) then
					item:Destroy()
					break
				end
			end
		end
	end
	root.CFrame = CFrame.Angles(0, math.pi, 0)
	local joints = {}
	for _, item in body:GetDescendants() do
		if item:IsA("Motor6D") then joints[item.Name] = item end
	end
	for _, name in ORDER do
		local joint = joints[name]
		if joint and joint.Part0 and joint.Part1 then
			joint.Part1.CFrame = joint.Part0.CFrame * joint.C0 * (SWING[name] or CFrame.identity) * joint.C1:Inverse()
		end
	end
	for part, offset in hangs do part.CFrame = limbs.Head.CFrame * offset end
	Instance.new("Shirt").Parent = body
	Instance.new("Pants").Parent = body
	local humanoid = body:FindFirstChildOfClass("Humanoid")
	if humanoid then humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None end
	body.Name = "Body"
	body.Parent = world
	-- the drawn face stands beside the body: inside a model with a Humanoid a viewport shows only one of its layers
	for _, item in body:GetChildren() do
		if item:IsA("Model") and item:FindFirstChild("Head", true) then item.Parent = world end
	end
	return body
end

local function colourOf(piece, id)
	for _, colour in piece.Colours or {} do
		if colour.Id == id then return colour end
	end
	return piece.Colours and piece.Colours[1] or nil
end

local function place(limb, source, tint, parent, chest, hip)
	local handle = source:IsA("BasePart") and source or source:FindFirstChild("Handle")
	if not limb or not handle then return end
	local scale = limb.Size / BASE[limb.Name]
	local offset = source:GetAttribute("Offset") or CFrame.identity
	local part = handle:Clone()
	for _, child in part:GetChildren() do
		if child:IsA("SurfaceAppearance") then
			if tint then child.Color = tint end
		elseif not (child:IsA("DataModelMesh") or child:IsA("Decal")) then
			child:Destroy()
		end
	end
	if tint and not part:FindFirstChildOfClass("SurfaceAppearance") then part.Color = tint end
	Fit.skin(part, limb) -- KuraiCloth1: toes
	part.Anchored = true
	part.Transparency = 0
	local grow, shift = Fit.at(source, chest or 1, hip or 1)
	if grow then
		offset = Fit.offset(offset, grow, shift)
		part.Size *= grow
	end
	part.Size *= scale
	part.CFrame = limb.CFrame * CFrame.new(offset.Position * scale) * offset.Rotation
	part.Parent = parent
	local at, side = Symbols.spot(handle)
	if at and Dress.Symbol then
		local symbol = Symbols.square(Dress.Symbol.Village, side * math.min(scale.X, scale.Y), nil, Dress.Symbol.Rogue)
		symbol.Anchored = true
		symbol.CFrame = part.CFrame * CFrame.new(at.Position * scale) * at.Rotation
		symbol.Parent = parent
	end
end

-- worn: { [slot] = { Id, Colour } }, pieces: { [id] = piece }
function Dress.Apply(body, worn, pieces)
	local old = body.Parent:FindFirstChild("Clothes")
	if old then old:Destroy() end
	local clothes = Instance.new("Model")
	clothes.Name = "Clothes"
	local shirt, pants = body:FindFirstChildOfClass("Shirt"), body:FindFirstChildOfClass("Pants")
	local top, bottom, hidden = "", "", {}
	for _, choice in worn do -- a coat hides the sleeves under it, as the server does
		local piece = pieces[choice.Id]
		for _, name in piece and piece.Kit or {} do
			for _, gone in Dress.Hides[name] or {} do hidden[gone] = true end
		end
	end
	local seen = {}
	for _, choice in worn do
		local piece = pieces[choice.Id]
		for _, source in piece and partsOf(piece) or {} do
			if not hidden[source.Name] then table.insert(seen, source) end
		end
	end
	local chest, hip = Fit.level(seen, false)
	Fit.hair(body, Fit.hides(seen))
	for _, choice in worn do
		local piece = pieces[choice.Id]
		if piece then
			local colour = colourOf(piece, choice.Colour)
			local tint = colour and colour.Tint
			if piece.Shirt then
				top = colour and colour.Shirt or piece.Shirt
				shirt.Color3 = tint or Color3.new(1, 1, 1)
			end
			if piece.Pants then
				bottom = colour and colour.Pants or piece.Pants
				pants.Color3 = tint or Color3.new(1, 1, 1)
			end
			for _, source in partsOf(piece) do
				if not hidden[source.Name] then
					place(body:FindFirstChild(source:GetAttribute("Limb") or "Torso"), source, colour and colour.Over or tint, clothes, chest, hip)
				end
			end
		end
	end
	shirt.ShirtTemplate, pants.PantsTemplate = top, bottom
	clothes.Parent = body.Parent
	return clothes
end

-- a small picture of one piece: the real models, or the shirt or trousers on a bare shape. Built once per piece and colour, then still.
function Dress.Picture(piece, colourId, shape)
	local view = Instance.new("ViewportFrame")
	view.Name = "Model3D"
	view.BackgroundTransparency = 1
	view.Active = false
	view.Ambient = Color3.fromRGB(206, 208, 216)
	view.LightColor = Color3.fromRGB(255, 240, 216)
	view.LightDirection = Vector3.new(0.5, -0.8, -0.8)
	local world = Instance.new("WorldModel")
	world.Parent = view
	local body = shape:Clone()
	body.Parent = world
	local clothes = Dress.Apply(body, { { Id = piece.Id, Colour = colourId } }, { [piece.Id] = piece })
	local low, high
	local function reach(part)
		local half = part.Size / 2
		for x = -1, 1, 2 do
			for y = -1, 1, 2 do
				for z = -1, 1, 2 do
					local corner = part.CFrame * (half * Vector3.new(x, y, z))
					low = low and low:Min(corner) or corner
					high = high and high:Max(corner) or corner
				end
			end
		end
	end
	local shown = piece.Shirt and { Torso = true, ["Left Arm"] = true, ["Right Arm"] = true }
		or piece.Pants and { ["Left Leg"] = true, ["Right Leg"] = true } or nil
	if shown then
		for _, part in body:GetChildren() do
			if part:IsA("BasePart") then
				if shown[part.Name] then reach(part) else part.Transparency = 1 end
			end
		end
	else
		body:Destroy()
	end
	for _, part in clothes:GetChildren() do reach(part) end
	if not low then
		view:Destroy()
		return nil
	end
	local middle, size = (low + high) / 2, high - low
	local camera = Instance.new("Camera")
	camera.FieldOfView = 20
	local away = (math.max(size.X, size.Y) * 0.56 + 0.05) / math.tan(math.rad(10)) + size.Z / 2
	camera.CFrame = CFrame.lookAt(middle + CFrame.Angles(math.rad(-8), math.rad(24 + (piece.Turn or 0)), 0):VectorToWorldSpace(Vector3.new(0, 0, away)), middle)
	camera.Parent = view
	view.CurrentCamera = camera
	return view
end

-- the bare shape the pictures use, made from any body
function Dress.Shape(body)
	local shape = body:Clone()
	for _, item in shape:GetDescendants() do
		if item:IsA("Accessory") or item:IsA("Decal") or item:IsA("JointInstance") or item:IsA("WeldConstraint") or item:IsA("BodyColors") or item:IsA("CharacterMesh") then item:Destroy() end
	end
	for _, item in shape:GetChildren() do
		if item:IsA("BasePart") then
			item.Color = Color3.fromRGB(58, 60, 66)
			if not BASE[item.Name] then item.Transparency = 1 end
		end
	end
	return shape
end

return Dress

