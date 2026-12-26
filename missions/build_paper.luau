-- KuraiPaper 2026-12-26: builds the drawn chakra paper in ServerStorage.Tools and JutsuTools. Run in Edit, once per place:
--   loadstring(<this source>)()(<source of ChakraPaper.server.luau>). The old tools go to KuraiCombatOld.ChakraPaper<Folder>_look_2026-12-26.
local SS = game:GetService("ServerStorage")
local SHEETS = { Fire = 133650211112917, Water = 134447638607833, Wind = 101967531410204, Earth = 113688609621986, Lightning = 90179276309008 }
local SOUNDS = { "FlameSound2", "WaterSound", "Tear", "Earth", "Crumble", "LightningSound" }
local seq, key = NumberSequence.new, NumberSequenceKeypoint.new
local rgb = Color3.fromRGB

local function emitter(name, parent, props)
	local e = Instance.new("ParticleEmitter")
	e.Name, e.Enabled, e.LockedToPart = name, false, false
	e.FlipbookLayout, e.FlipbookMode = Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
	for k, v in props do e[k] = v end
	e.Parent = parent
end

return function(source)
	assert(loadstring(source), "ChakraPaper.server.luau does not compile")
	for _, folder in { "Tools", "JutsuTools" } do
		local old = SS[folder]["Chakra Paper"]
		local tool = old:Clone()
		local sounds = {}
		for _, name in SOUNDS do sounds[name] = tool.Handle:FindFirstChild(name) end
		for _, sound in sounds do sound.Parent = nil end
		tool.Handle:Destroy()

		local handle = Instance.new("Part")
		handle.Name, handle.Size, handle.Transparency = "Handle", Vector3.new(1.9, 1.9, 0.03), 1
		handle.CanCollide, handle.CanTouch, handle.CanQuery, handle.Massless, handle.CastShadow = false, false, false, true, false
		for side, face in { Front = Enum.NormalId.Front, Back = Enum.NormalId.Back } do
			local gui = Instance.new("SurfaceGui")
			gui.Name, gui.Face, gui.SizingMode, gui.CanvasSize = side, face, Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(256, 256)
			gui.LightInfluence, gui.Brightness, gui.MaxDistance = 0.35, 1, 90
			local page = Instance.new("ImageLabel")
			page.Name, page.BackgroundTransparency, page.Size = "Page", 1, UDim2.fromScale(1, 1)
			page.Image, page.ImageRectSize = "rbxassetid://" .. SHEETS.Fire, Vector2.new(256, 256)
			page.Parent = gui
			if side == "Front" then
				-- loads every sheet while the paper is only held, so that nothing blinks later
				for element, id in SHEETS do
					local cache = Instance.new("ImageLabel")
					cache.Name, cache.BackgroundTransparency, cache.Size, cache.ImageTransparency, cache.Image = "Cache", 1, UDim2.fromOffset(1, 1), 0.98, "rbxassetid://" .. id
					cache.Parent = gui
				end
			end
			gui.Parent = handle
		end
		local spot = Instance.new("Attachment")
		spot.Name, spot.Parent = "Spot", handle
		local light = Instance.new("PointLight")
		light.Name, light.Enabled, light.Range, light.Shadows, light.Parent = "Light", false, 7, false, spot
		emitter("Embers", spot, { Texture = "rbxassetid://16879603071", Rate = 14, Lifetime = NumberRange.new(0.5, 0.9), Speed = NumberRange.new(1, 2.4), SpreadAngle = Vector2.new(35, 35), Acceleration = Vector3.new(0, 2, 0),
			Size = seq(0.3), Color = ColorSequence.new(rgb(255, 170, 70), rgb(255, 80, 20)), LightEmission = 1, LightInfluence = 0, Transparency = seq({ key(0, 0), key(0.7, 0.2), key(1, 1) }) })
		emitter("Smoke", spot, { Texture = "rbxassetid://16509877465", Rate = 5, Lifetime = NumberRange.new(0.9, 1.4), Speed = NumberRange.new(0.8, 1.4), SpreadAngle = Vector2.new(12, 12),
			Size = seq({ key(0, 0.3), key(1, 1.1) }), Color = ColorSequence.new(rgb(92, 84, 80)), Rotation = NumberRange.new(0, 360), Transparency = seq({ key(0, 1), key(0.2, 0.62), key(1, 1) }) })
		emitter("Drops", spot, { Texture = "rbxassetid://16866015361", Rate = 7, Lifetime = NumberRange.new(0.45, 0.6), Speed = NumberRange.new(0.2, 0.8), SpreadAngle = Vector2.new(180, 180), Acceleration = Vector3.new(0, -14, 0),
			Size = seq(0.42), Color = ColorSequence.new(rgb(176, 222, 240)), Transparency = seq({ key(0, 0.15), key(0.8, 0.3), key(1, 1) }) })
		emitter("Crumbs", spot, { Texture = "rbxassetid://14305019062", Rate = 16, Lifetime = NumberRange.new(0.5, 0.75), Speed = NumberRange.new(0.3, 1.2), SpreadAngle = Vector2.new(180, 180), Acceleration = Vector3.new(0, -16, 0),
			Size = seq(0.26), Color = ColorSequence.new(rgb(150, 100, 60)), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-200, 200), Transparency = seq({ key(0, 0), key(0.8, 0), key(1, 1) }) })
		emitter("Sparks", spot, { Texture = "rbxassetid://16879603071", Rate = 16, Lifetime = NumberRange.new(0.2, 0.35), Speed = NumberRange.new(2, 4), SpreadAngle = Vector2.new(180, 180),
			Size = seq(0.36), Color = ColorSequence.new(rgb(190, 230, 255), rgb(90, 160, 255)), LightEmission = 1, LightInfluence = 0, Transparency = seq({ key(0, 0), key(1, 1) }) })
		for _, sound in sounds do sound.Parent = handle end
		handle.Parent = tool
		for element, id in SHEETS do tool:SetAttribute(element, "rbxassetid://" .. id) end
		tool.Grip = CFrame.new(-0.35, -0.85, 0.05) -- high and a little to the right: visible over the arm from behind

		local run = tool.Script
		for _, child in run:GetChildren() do child:Destroy() end
		old.Name = "ChakraPaper" .. folder .. "_look_2026-12-26"
		old.Parent = SS.KuraiCombatOld
		tool.Parent = SS[folder]
		-- only once it is in the place: before that the new source does not stick
		game:GetService("ScriptEditorService"):UpdateSourceAsync(run, function() return source end)
		assert(run.Source == source, "the script was not written")
	end
	return "built"
end
