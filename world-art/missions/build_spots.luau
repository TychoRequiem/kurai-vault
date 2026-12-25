-- Builds Workspace.KuraiMissionSpots from a small table and checks every point: ground, free space, a path from the board.
-- Edit only. KuraiMissionSpots 2026-12-23. Usage: loadstring(source)()(table).
return function(B)
	local out = {}
	local before = workspace:FindFirstChild("KuraiMissionSpots")
	if before then before:Destroy() end
	local parts = game.ServerStorage.KuraiCombatOld:FindFirstChild("MissionParts_missions_2026-12-23") or workspace.Missions
	local root = Instance.new("Folder")
	root.Name = "KuraiMissionSpots"
	local cast = RaycastParams.new()
	cast.FilterDescendantsInstances = { root, workspace:FindFirstChild("Alive"), workspace.Missions }
	local over = OverlapParams.new()
	over.FilterDescendantsInstances = { workspace.Terrain, root, workspace.Missions }
	local V3 = Vector3.new
	local function ground(p)
		local hit = workspace:Raycast(V3(p[1], (p[3] or B.Y) + 6, p[2]), V3(0, -22, 0), cast)
		return hit and hit.Position.Y
	end
	local from = V3(B.Board[1], ground(B.Board) + 3, B.Board[2])
	local PFS = game:GetService("PathfindingService")
	local function check(name, p, free)
		local y = ground(p)
		if not y then table.insert(out, name .. " NO GROUND") return p[3] or B.Y end
		if free then
			local body = Instance.new("Part")
			body.Size, body.Position, body.Anchored, body.CanCollide = V3(3, 4.4, 3), V3(p[1], y + 3.2, p[2]), true, false
			body.Parent = workspace
			for _, q in workspace:GetPartsInPart(body, over) do
				if q.CanCollide then table.insert(out, name .. " in " .. q:GetFullName():sub(-40)) break end
			end
			body:Destroy()
		end
		local path = PFS:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true })
		path:ComputeAsync(from, V3(p[1], y + 2.5, p[2]))
		if path.Status ~= Enum.PathStatus.Success then table.insert(out, name .. " no path") end
		return y
	end
	local function folder(parent, name)
		local f = parent:FindFirstChild(name) or Instance.new("Folder")
		f.Name = name
		f.Parent = parent
		return f
	end
	local function part(parent, name, p, size, up, touch, look, free)
		local y = check(parent.Parent.Name .. "." .. parent.Name .. "." .. name, p, free)
		local at = V3(p[1], y + up, p[2])
		local o = Instance.new("Part")
		o.Name, o.Size, o.Transparency, o.Anchored = name, size, 1, true
		o.CanCollide, o.CanTouch, o.CanQuery, o.CastShadow = false, touch or false, false, false
		o.CFrame = look and CFrame.lookAt(at, V3(look[1], at.Y, look[2])) or CFrame.new(at)
		o.Parent = parent
		return o
	end
	local wood, dark = Color3.fromRGB(96, 70, 48), Color3.fromRGB(66, 48, 34)
	local function solid(parent, name, size, cf, color, material, shape)
		local o = Instance.new("Part")
		o.Name, o.Size, o.CFrame, o.Color, o.Material, o.Anchored = name, size, cf, color, material or Enum.Material.Wood, true
		if shape then o.Shape = shape end
		o.TopSurface, o.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
		o.Parent = parent
		return o
	end
	local up = CFrame.Angles(0, 0, math.rad(90))
	-- the signal mast that breaks
	local function mast(f, p)
		local y = check("Antenna", p)
		local base = CFrame.new(p[1], y, p[2])
		local m = Instance.new("Model")
		m.Name = "Mast"
		m.PrimaryPart = solid(m, "Pole", V3(25, 1.1, 1.1), base * CFrame.new(0, 12.5, 0) * up, wood, nil, Enum.PartType.Cylinder)
		for i = 0, 3 do
			local turn = base * CFrame.Angles(0, math.rad(45 + 90 * i), 0)
			local a, b = (turn * CFrame.new(0, 0.2, 3.4)).Position, (turn * CFrame.new(0, 6.5, 0.4)).Position
			solid(m, "Strut", V3(0.55, 0.55, (a - b).Magnitude), CFrame.lookAt((a + b) / 2, b), dark)
		end
		solid(m, "Yard", V3(9, 0.6, 0.6), base * CFrame.new(0, 21.5, 0), dark)
		solid(m, "Yard", V3(7, 0.55, 0.55), base * CFrame.new(-0.9, 16.4, 0) * CFrame.Angles(0, 0, math.rad(-17)), dark)
		for i, x in { -3.6, -1.6, 1.6, 3.6 } do
			solid(m, "Flag", V3(1.2, 3 + i % 2, 0.08), base * CFrame.new(x, 21.2 - (3 + i % 2) / 2, 0) * CFrame.Angles(math.rad(4 * (i - 2)), 0, 0), B.Cloth[i % #B.Cloth + 1], Enum.Material.Fabric).CanCollide = false
		end
		local bell, bronze = base * CFrame.new(2, 14.2, 0), Color3.fromRGB(128, 98, 52)
		solid(m, "BellArm", V3(3, 0.4, 0.4), base * CFrame.new(1.4, 15.3, 0), dark)
		solid(m, "Bell", V3(1.5, 1.4, 1.4), bell * up, bronze, Enum.Material.Metal, Enum.PartType.Cylinder)
		solid(m, "Bell", V3(0.35, 1.75, 1.75), bell * CFrame.new(0, -0.8, 0) * up, bronze, Enum.Material.Metal, Enum.PartType.Cylinder)
		solid(m, "Rope", V3(7.5, 0.12, 0.12), base * CFrame.new(0.9, 11, 0.62) * up, Color3.fromRGB(150, 128, 92), Enum.Material.Fabric).CanCollide = false
		m.Parent = f
		local foot = solid(f, "Antenna", V3(2.6, 1, 2.6), base * CFrame.new(0, 0.5, 0), dark)
		local hold = Instance.new("Attachment")
		hold.Name, hold.Position, hold.Parent = "A", V3(0, 14, 0), foot
		local dust = parts.Antenna.Spawns.Spawn1.Antenna.A.Spark:Clone()
		dust.Color, dust.LightEmission, dust.Parent = ColorSequence.new(Color3.fromRGB(170, 140, 100)), 0, hold
		local clank = game.ServerStorage.Missions.Antenna.CLANG:Clone()
		clank.Name, clank.Volume, clank.PlaybackSpeed, clank.RollOffMaxDistance, clank.Parent = "ShockS", 0.35, 0.55, 90, foot
	end
	local function felled(f, p)
		local y = check("Tree", p)
		local tree = B.Tree(CFrame.new(p[1], y, p[2]))
		tree.Name = "Tree"
		for _, o in tree:GetDescendants() do
			if o:IsA("BasePart") then o.Anchored = true end
		end
		if not tree:FindFirstChild("Chop") then
			local chop = solid(tree, "Chop", V3(2, 4, 2), CFrame.new(p[1], y + 2.5, p[2]), wood)
			chop.Transparency, chop.CanCollide, chop.CastShadow = 1, false, false
		end
		tree.PrimaryPart = tree.Chop
		tree.Parent = f
	end
	local box = V3(4, 4, 4)
	root.Parent = workspace
	root:SetAttribute("Village", B.Village)
	for key, words in B.Words or {} do root:SetAttribute(key, words) end
	for mission, sets in B.Teams do
		for i, set in sets.Team1 and { sets } or sets do
			local f = folder(folder(root, mission), string.char(64 + i))
			local aim = set.Antenna or set.Tree or set.Area or set.Spawn or set.Team2
			for name, p in set do
				if name == "Words" then
					for key, words in p do f.Parent:SetAttribute(key, words) end
				elseif name == "Drop" then
					part(f, name, p, V3(10, 8, 10), 4, true)
				elseif name == "Letter" or name == "Pizza" then
					part(f, name, p, V3(0.5, 0.5, 0.5), 0.4)
				elseif name == "Cart" then
					part(f, name, p, V3(1, 1, 1), 0.5, false, set.Along)
				elseif name == "Road" then
					for n, q in p do part(f, tostring(n), q, box, 3) end
				elseif name == "Antenna" then
					mast(f, p)
				elseif name == "Tree" then
					felled(f, p)
				elseif name ~= "Along" then
					part(f, name, p, box, 3, false, name == "Team2" and set.Team1 or p ~= aim and aim or nil, true)
				end
			end
		end
	end
	local V = B.Village
	for _, p in B.Bags do part(folder(folder(folder(root, "Trash"), V), "Bags"), "Spawn", p, V3(4, 3.6, 4), 1.8) end
	for _, p in B.Bins do part(folder(folder(folder(root, "Trash"), V), "Dumpsters"), "Bin", p, V3(7, 5, 7), 2.5, true) end
	for _, p in B.Plants do part(folder(folder(folder(root, "Water"), V), "Plants"), "Plant", p, V3(6, 4, 6), 2) end
	for i, p in B.Crates do part(folder(folder(root, "CrateEvent"), "Spawn"), "Spawn" .. i, p, V3(4, 1, 2), 0.5) end
	part(folder(folder(root, "CrateEvent"), "DropOff"), "Part", B.CrateDrop, V3(6, 4, 6), 2, true)
	local litter = folder(folder(folder(root, "Litter"), V), "Litter")
	for i, old in parts.Litter[V].Litter:GetChildren() do
		local c = old:Clone()
		c.CanCollide = false
		check("Litter" .. i, { c.Position.X, c.Position.Z, c.Position.Y })
		c.Parent = litter
	end
	-- a board outside the gate for squads from other villages
	for _, old in workspace.MissionBoard:GetChildren() do
		if old:GetAttribute("KuraiMissionSpots") then old:Destroy() end
	end
	if B.Wild then
		local home = workspace.MissionBoard[V]
		local cf = home:GetBoundingBox()
		local gy = check("Wilderness Board", B.Wild)
		local at = V3(B.Wild[1], gy + cf.Y - ground({ cf.X + 3 * B.Front[1], cf.Z + 3 * B.Front[2] }), B.Wild[2])
		local turn = CFrame.lookAt(at, V3(B.WildLook[1], at.Y, B.WildLook[2])) * CFrame.lookAt(cf.Position, cf.Position + V3(B.Front[1], 0, B.Front[2])):Inverse()
		local board = home:Clone()
		board.Name = "Wilderness Board"
		board:SetAttribute("KuraiMissionSpots", true)
		board.F:Destroy()
		for _, word in board.TitleName:GetDescendants() do
			if word:IsA("TextLabel") and word.Text:find("Academy") then word:FindFirstAncestorWhichIsA("BasePart"):Destroy() break end
		end
		board:PivotTo(turn * home:GetPivot())
		if B.BoardLook then
			local look = B.BoardLook:Clone()
			look.Name = "Look"
			look:PivotTo(turn * B.BoardLook:GetPivot())
			look.Parent = board
		end
		board.Parent = workspace.MissionBoard
	end
	return #out == 0 and "all points fine" or table.concat(out, "\n")
end
