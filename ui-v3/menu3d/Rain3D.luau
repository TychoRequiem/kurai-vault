-- KuraiRain3D 2026-12-23: rain with real depth on the title screen. Look only.
-- Every drop is a 3D piece that falls through the space of the picture (same camera as ui-v3/menu3d/menu_scene.py) and lands on
-- the painted water, stones or plate. One view lies behind the character, one in front. The engine moves everything: no work per frame.
-- Not particles in the world: Lighting's blur, bloom and colour correction would change the picture there; inside the menu nothing touches it.
local TweenService = game:GetService("TweenService")
local SoundService = game:GetService("SoundService")
local Lighting = game:GetService("Lighting")
local Debris = game:GetService("Debris")

local Rain = {}

local WIDE, HIGH, FOCAL, MID = 2580, 1080, 2293.3, 960 -- picture, lens in pixels, and where the lens points on the picture
local LOOK = CFrame.lookAt(Vector3.new(4.2, 2.7, 15.2), Vector3.new(0.25, 1.55, 0))
local WATER = 0.045 -- height of the water
local PLATE, PERSON = 15.3, 12.75 -- distance of the plate and of the character
local PLATE_LEFT, PLATE_RIGHT = 440, 1488
local SHOULDERS, FACE = { { 1655, 1765, 393 }, { 1955, 2065, 385 } }, { 1780, 1950 } -- on the picture, once the character is there
local LAMP_LEFT, LAMP_RIGHT, LAMP_TOP, LAMP_FAR = 1520, 1690, 508, 17
local IMAGE = { Streak = "rbxassetid://73527322491250", Soft = "rbxassetid://85042570171538", Ring = "rbxassetid://129182754937279", Splash = "rbxassetid://125962736144351", Mist = "rbxassetid://110212735107608" }
local COOL, WARM = Color3.fromRGB(182, 202, 228), Color3.fromRGB(255, 178, 112)
local SOUND = 0.11

-- how many, distance, fall speed, length and width of the streak, how clear, longest pause between two falls
local LAYERS = {
	{ Count = 64, Near = 22, Far = 43, Speed = 10, Long = 0.8, Wide = 0.03, Clear = 0.25, Rest = 0 },
	{ Count = 56, Near = 13.1, Far = 22, Speed = 10.5, Long = 0.8, Wide = 0.03, Clear = 0.44, Rest = 0 },
	{ Count = 40, Near = 8.2, Far = 12.4, Speed = 11, Long = 0.85, Wide = 0.034, Clear = 0.52, Rest = 0.2 },
	{ Count = 9, Near = 5.2, Far = 8.2, Speed = 11, Long = 0.95, Wide = 0.042, Clear = 0.4, Rest = 0.6 },
	{ Count = 13, Near = 3, Far = 5.2, Speed = 11.5, Long = 1.4, Wide = 0.06, Clear = 0.21, Rest = 0.9, Soft = true },
}
local RINGS, CROWNS, BITS = 34, 22, 26

-- what a drop lands on, in blocks of 60 x 30 of the picture from y = 510 down: . water  # stone  x cloth, plate or lantern
local GROUND = {
	".....xxxxxxxxxxxxxxxxxxxxxxx...............",
	".....xxxxxxxxxxxxxxxxxxxxxxx...............",
	".....xxxxxxxxxxxxxxxxxxxxxxx...............",
	"..###xxxxxxxxxxxxxxxxxxxxxxx...............",
	"..###xxxxxxxxxxxxxxxxxxxxxxx###............",
	"####.xxxxxxxxxxxxxxxxxxxxxxx............###",
	"xx##..##xxxxxxxxxxxxxxxxxxx.######.........",
	"xxxxx..####xxxxxxxxxxxxxxxxx############...",
	"....########xxxxxxxxxxxxx.xxxxxxxxxxxxx....",
	"...##########.............xxxxxxxxxxxxx####",
	"############..............#################",
	"############...............#########..#####",
	"###########..................#######..#...#",
	"###########...................####....###..",
	"##########....................#####....###.",
	"#########.....................######....##.",
	"########.......................######....##",
	"#######........................#######.....",
	"######.........................#######.....",
}

local UP = LOOK:VectorToObjectSpace(Vector3.yAxis)
local LAMPS = { LOOK:PointToObjectSpace(Vector3.new(4.6, 1.5, -1.2)), LOOK:PointToObjectSpace(Vector3.new(-5.35, 1.4, -0.9)) }
local HIDDEN = CFrame.new(0, 0, 60)

local function make(class, props, parent)
	local object = Instance.new(class)
	for key, value in props do object[key] = value end
	object.Parent = parent
	return object
end

-- a point of the picture at a distance, seen from the camera
local function at(x, y, far)
	return Vector3.new((x - MID) / FOCAL * far, (HIGH / 2 - y) / FOCAL * far, -far)
end

local function warmth(point)
	local sum = 0
	for _, lamp in LAMPS do
		local d = (point - lamp).Magnitude / 2.4
		sum += 1 / (1 + d * d * d)
	end
	return math.min(sum, 1)
end

local function facing(point, up)
	local right = up:Cross(-point).Unit
	return CFrame.fromMatrix(point, right, up, right:Cross(up))
end

function Rain.new(menu, frame, scene)
	local rng = Random.new()
	local alive, covered = true, false
	local fine = 1 / FOCAL -- one pixel of the screen at distance 1
	local squeeze = 1 -- squarer screens show the picture a touch narrower
	local seenLeft, seenRight = 0, WIDE
	local views = {}

	for i, z in { 2, 4 } do
		local view = make("ViewportFrame", { Name = i == 1 and "RainBehind" or "RainFront", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(MID / WIDE, 0.5), BackgroundTransparency = 1,
			ZIndex = z, Active = false, Ambient = Color3.new(1, 1, 1), LightColor = Color3.new(0, 0, 0) }, scene)
		view.CurrentCamera = make("Camera", { CFrame = CFrame.identity, FieldOfView = math.deg(math.atan(HIGH / 2 / FOCAL)) * 2 }, view)
		views[i] = view
	end
	local function viewOf(far) return views[far > PERSON and 1 or 2] end

	local function piece(image, face)
		local part = make("Part", { Anchored = true, CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false, Transparency = 1, Size = Vector3.one * 0.05, CFrame = HIDDEN })
		return { Part = part, Skin = make("Decal", { Texture = image, Face = face, Color3 = COOL }, part) }
	end
	local function pool(count, image, face)
		local list = {}
		for i = 1, count do list[i] = piece(image, face) end
		return list
	end
	local rings, crowns, bits = pool(RINGS, IMAGE.Ring, Enum.NormalId.Top), pool(CROWNS, IMAGE.Splash, Enum.NormalId.Back), pool(BITS, IMAGE.Streak, Enum.NormalId.Back)

	local function squeezed(point) return Vector3.new(point.X * squeeze, point.Y, point.Z) end
	local function tween(object, time, goal, style, direction)
		TweenService:Create(object, TweenInfo.new(time, style or Enum.EasingStyle.Linear, direction or Enum.EasingDirection.Out), goal):Play()
	end
	-- take a loose piece, give it back after a while
	local function borrow(list, time, far)
		local one = table.remove(list)
		if not one then return nil end
		one.Part.Parent = viewOf(far)
		task.delay(time, function()
			one.Part.CFrame = HIDDEN
			table.insert(list, one)
		end)
		return one
	end

	local function ring(point, far, warm)
		local one = borrow(rings, 1.5, far)
		if not one then return end
		local wide = rng:NextNumber(0.5, 1.1)
		local flat = CFrame.fromMatrix(squeezed(point), Vector3.xAxis, UP)
		one.Part.CFrame, one.Part.Size = flat, Vector3.new(0.05, 0.002, 0.05)
		one.Skin.Color3, one.Skin.Transparency = COOL:Lerp(WARM, warm), 0.3
		tween(one.Part, 1.45, { Size = Vector3.new(wide, 0.002, wide) }, Enum.EasingStyle.Quad)
		tween(one.Skin, 1.45, { Transparency = 1 }, Enum.EasingStyle.Sine)
	end

	local function splash(point, far, warm, size, clear)
		local one = borrow(crowns, 0.3, far)
		if one then
			point = squeezed(point)
			local wide, high = size * rng:NextNumber(0.8, 1.2), size * rng:NextNumber(0.35, 0.65)
			local face = facing(point, UP)
			one.Part.Size, one.Part.CFrame = Vector3.new(wide * 0.45, high * 0.25, 0.002), face + UP * (high * 0.125)
			one.Skin.Color3, one.Skin.Transparency = COOL:Lerp(WARM, warm), 1 - clear
			tween(one.Part, 0.28, { Size = Vector3.new(wide, high, 0.002), CFrame = face + UP * (high * 0.5) }, Enum.EasingStyle.Quart)
			tween(one.Skin, 0.28, { Transparency = 1 }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
		end
	end

	-- a small drop that jumps up and falls back
	local function bounce(point, far, warm, high)
		local time = math.sqrt(high) * rng:NextNumber(0.3, 0.38)
		local one = borrow(bits, time * 2.1, far)
		if not one then return end
		local side = Vector3.new(rng:NextNumber(-0.5, 0.5) * high, 0, 0)
		local from, top = squeezed(point), squeezed(point + side) + UP * high * rng:NextNumber(0.6, 1)
		one.Part.Size = Vector3.new(math.max(0.03, 5 * fine * far), 0.08, 0.002)
		one.Part.CFrame = facing(from, UP)
		one.Skin.Color3, one.Skin.Transparency = COOL:Lerp(WARM, warm), 0.35
		tween(one.Part, time, { CFrame = facing(top, UP) }, Enum.EasingStyle.Quad)
		task.delay(time, function()
			tween(one.Part, time * 1.05, { CFrame = facing(top + squeezed(side) - UP * high, UP) }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
			tween(one.Skin, time * 1.05, { Transparency = 1 }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
		end)
	end

	-- one drop, falling again and again, each time somewhere else
	local function fall(layer, one)
		local far = rng:NextNumber(layer.Near ^ 2, layer.Far ^ 2) ^ 0.5
		local x = rng:NextNumber(seenLeft - 60, seenRight + 120)
		local person = scene:FindFirstChild("Character")
		local middle = at(x, HIGH / 2, far)
		local rise = (WATER - LOOK:PointToWorldSpace(middle).Y) / UP.Y
		local floor = HIGH / 2 - FOCAL * rise / far
		local stop, lands = floor, "off"
		if floor < HIGH + 10 then
			local row = GROUND[math.clamp((floor - 510) // 30 + 1, 1, #GROUND)]
			local block = math.clamp(x // 60 + 1, 1, #row)
			lands = string.sub(row, block, block)
		else
			stop = HIGH + 10
		end
		if x > PLATE_LEFT and x < PLATE_RIGHT and far > PLATE - 0.7 then
			stop, lands = 421 + (x - 500) * 0.067, far < PLATE + 5 and "plate" or "gone"
			if lands == "plate" then far = PLATE end
		elseif person and math.abs(far - PERSON) < 1.4 then
			for _, side in SHOULDERS do
				if x > side[1] and x < side[2] then stop, lands, far = side[3], "body", PERSON - 0.3 end
			end
		elseif x > LAMP_LEFT and x < LAMP_RIGHT and far > LAMP_FAR then
			stop, lands = LAMP_TOP, "gone"
		end

		local now = os.clock()
		local speed = layer.Speed * rng:NextNumber(0.9, 1.1)
		local gust = math.noise(now * 0.16, 3.7) -- calm wind that comes and goes
		local wind = LOOK:VectorToObjectSpace(Vector3.new(-0.9 + gust * 1.9 + rng:NextNumber(-0.12, 0.12), -speed, 0.25 + math.noise(now * 0.12, 9.2) * 0.8))
		local long, up = layer.Long * rng:NextNumber(0.65, 1.35), -wind.Unit
		local finish = at(x, stop, far)
		local time = ((stop + 20) / FOCAL * far + (lands == "off" and long or 0)) / speed
		local start = finish - wind * time
		local shift = up * long / 2
		if lands == "off" then finish -= up * long end

		local warmStart, warmEnd = warmth(start:Lerp(finish, 0.45)), warmth(finish)
		local clear = layer.Clear * rng:NextNumber(0.6, 1.25)
		if person and far < PERSON and x > FACE[1] and x < FACE[2] then clear *= 0.55 end -- the face stays clear
		local part, skin = one.Part, one.Skin
		part.Parent = viewOf(far)
		part.Size = Vector3.new(math.max(layer.Wide, 6.5 * fine * far), long, 0.002) -- never thinner than the screen can draw smoothly
		part.CFrame = facing(squeezed(start + shift), up)
		skin.Color3, skin.Transparency = COOL:Lerp(WARM, warmStart), 1 - math.min(clear * (1 + warmStart * 1.2), 0.9)
		tween(part, time, { CFrame = facing(squeezed(finish + shift), up) })
		if math.abs(warmEnd - warmStart) > 0.05 then
			tween(skin, time, { Color3 = COOL:Lerp(WARM, warmEnd), Transparency = 1 - math.min(clear * (1 + warmEnd * 1.2), 0.9) }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
		end
		task.wait(time)
		part.CFrame = HIDDEN
		if not alive or covered then return end

		if lands == "." then
			if far < 26 or rng:NextNumber() < 0.4 then ring(finish, far, warmEnd) end
			if far < 24 then splash(finish, far, warmEnd, 0.27, 0.8) end
			if far < 14 then bounce(finish, far, warmEnd, rng:NextNumber(0.12, 0.3)) end
		elseif lands == "#" then
			if far < 24 then splash(finish, far, warmEnd, 0.2, 0.7) end
			if far < 16 then bounce(finish, far, warmEnd, rng:NextNumber(0.08, 0.2)) end
		elseif lands == "body" then
			splash(finish, far, warmEnd, 0.15, 0.6)
			bounce(finish, far, warmEnd, rng:NextNumber(0.06, 0.18))
		elseif lands == "plate" then
			splash(finish, far, warmEnd, 0.3, 0.95)
			bounce(finish, far, warmEnd, rng:NextNumber(0.12, 0.34))
			bounce(finish, far, warmEnd, rng:NextNumber(0.08, 0.22))
		end
		if layer.Rest > 0 then task.wait(rng:NextNumber(0, layer.Rest)) end
	end

	-- the views cover what the screen can show of the picture (see Title:Place)
	local function place()
		local size, whole = frame.AbsoluteSize, scene.AbsoluteSize
		if size.X < 1 or whole.X < 1 then return end
		local k = whole.Y / HIGH
		squeeze = whole.X / WIDE / k
		fine = 1 / (FOCAL * k)
		local seen = size.X / (squeeze * k)
		local last = math.clamp(1186 - seen / 2, 0, math.max(WIDE - seen, 0))
		local first = math.clamp(960 - seen / 2, 0, math.max(WIDE - seen, 0))
		seenLeft, seenRight = first, math.min(last + seen, WIDE)
		local half = math.max(MID - first, seenRight - MID) + 8
		for _, view in views do view.Size = UDim2.fromOffset(math.ceil(half * 2 * squeeze * k), math.ceil(HIGH * k)) end
	end
	local resized = { frame:GetPropertyChangedSignal("AbsoluteSize"):Connect(place), scene:GetPropertyChangedSignal("AbsoluteSize"):Connect(place) }
	place()

	for _, layer in LAYERS do
		for _ = 1, layer.Count do
			local one = piece(layer.Soft and IMAGE.Soft or IMAGE.Streak, Enum.NormalId.Back)
			task.delay(rng:NextNumber(0, 1.6), function()
				while alive do
					if covered then task.wait(0.3) else fall(layer, one) end
				end
			end)
		end
	end

	-- a thin veil low over the water, one far away and one near
	for _, veil in { { 2, 0.5, 1.15, 0.17, 0.72, 31 }, { 4, 0.8, 1.3, 0.26, 0.84, 23 } } do
		local mist = make("ImageLabel", { Name = "Mist", BackgroundTransparency = 1, Image = IMAGE.Mist, ImageColor3 = Color3.fromRGB(132, 156, 190), ImageTransparency = veil[5], AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.42, veil[2] + 0.02), Size = UDim2.fromScale(veil[3], veil[4]), ZIndex = veil[1] }, scene)
		TweenService:Create(mist, TweenInfo.new(veil[6], Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true), { Position = UDim2.fromScale(0.58, veil[2]) }):Play()
	end

	-- the sound of it, far softer than in the game
	local sound
	local source = Lighting:FindFirstChild("Heavy Rain SFX")
	if source then
		sound = source:Clone()
		sound.Name, sound.Looped, sound.Volume = "KuraiMenuRain", true, 0
		make("EqualizerSoundEffect", { HighGain = -13, MidGain = -5, LowGain = 0 }, sound)
		sound.Parent = SoundService
		sound:Play()
		tween(sound, 2.5, { Volume = SOUND })
	end

	-- behind the black of Play nothing needs to fall
	local gui = menu.Parent
	local function cover(on)
		covered = on
		if sound then tween(sound, 0.8, { Volume = on and 0 or SOUND }) end
	end
	local come = gui.ChildAdded:Connect(function(child) if child.Name == "SpawnFade" then cover(true) end end)
	local go = gui.ChildRemoved:Connect(function(child) if child.Name == "SpawnFade" then cover(false) end end)

	return function()
		if not alive then return end
		alive = false
		come:Disconnect()
		go:Disconnect()
		for _, link in resized do link:Disconnect() end
		if sound then
			tween(sound, 0.8, { Volume = 0 })
			Debris:AddItem(sound, 1)
		end
		for _, list in { rings, crowns, bits } do
			for _, one in list do one.Part:Destroy() end
		end
	end
end

return Rain
