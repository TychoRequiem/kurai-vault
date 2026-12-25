-- KuraiSandKit.Dress2: street-level details for Workspace.KuraiRegions.Sand (2026-12-22). require(m:Clone())() places everything in folder "Details"; run again to redo it.
local kit = game.ServerStorage.KuraiSandKit
local R = workspace.KuraiRegions.Sand
local B = require(kit.BuildSand:Clone())
local C = Vector3.new(2600, 300, 24000)
local rng = Random.new(77)
local RAD = { drum_big = 24.9, jar = 19.8, tower_a = 17.5, tower_b = 15.5, sshop = 19.5 }

return function()
	for _, n in { "Details", "DetailCollision" } do local f = R:FindFirstChild(n) if f then f:Destroy() end end
	local D = Instance.new("Folder") D.Name = "Details" D.Parent = R
	local K = Instance.new("Folder") K.Name = "DetailCollision" K.Parent = R
	local count = {}
	local function put(kind, cf, s) local m = kit.Masters[kind]:Clone() if s and s ~= 1 then m:ScaleTo(s) end m:PivotTo(cf) m.Parent = D count[kind] = (count[kind] or 0) + 1 return m end
	local function solid(cf, size, class) local p = Instance.new(class == "w" and "WedgePart" or "Part") p.Name = "col" p.Anchored = true p.Transparency = 1 p.CastShadow = false p.CanTouch = false p.Size = size if class == "c" then p.Shape = Enum.PartType.Cylinder end p.CFrame = cf p.Parent = K return p end
	local function cyl(pos, r, h) solid(CFrame.new(pos + Vector3.new(0, h / 2, 0)) * CFrame.Angles(0, 0, math.pi / 2), Vector3.new(h, r * 2, r * 2), "c") end
	local ov = OverlapParams.new() ov.FilterType = Enum.RaycastFilterType.Include ov.FilterDescendantsInstances = { R.Collision, K }
	local function free(cf, size) return #workspace:GetPartBoundsInBox(cf * CFrame.new(0, size.Y / 2 + 1, 0), size, ov) == 0 end
	local function onPath(p) local d = p - C return B.path(d.X, d.Z) end
	local function dirOf(m, deg) local l = m:GetPivot().LookVector local a = math.rad(deg) return Vector3.new(l.X * math.cos(a) - l.Z * math.sin(a), 0, l.X * math.sin(a) + l.Z * math.cos(a)) end

	-- paving on the avenue and the sundial in front of the hall
	for i = 0, 9 do put(i % 2 == 0 and "paving_a" or "paving_b", CFrame.new(C + Vector3.new(113 + 26 * i, 0, 0)) * CFrame.Angles(0, math.rad(i % 3 == 1 and -90 or 90), 0)) end
	put("dais", CFrame.lookAt(C + Vector3.new(84, 0, 0), C + Vector3.new(200, 0, 0))) cyl(C + Vector3.new(84, -.05, 0), 7, 1) cyl(C + Vector3.new(84, .9, 0), 1.9, 13)

	local blds = {}
	for _, m in R.Buildings:GetChildren() do if m:IsA("Model") and m.Name ~= "sshopin" then blds[#blds + 1] = m end end
	-- small domed rooms against the bigger round houses
	for _, m in blds do local r = RAD[m.Name] if (m.Name == "drum_big" or m.Name == "jar" or m.Name == "tower_a") and (count.annex or 0) < 11 then
		for _, a in { 110, -110, 135, -135, 90, -90, 160 } do local d = dirOf(m, a) local p = m:GetPivot().Position + d * (r + 4.6) local cf = CFrame.lookAt(p, p + d)
			if free(CFrame.lookAt(p + d * 5.5, p + d * 6.5), Vector3.new(16, 8, 9)) and not onPath(p + d * 6) and not onPath(p) then put("annex", cf, rng:NextNumber(.95, 1.12)) cyl(p, 7.6, 15) break end end end end
	-- outside stairs on the square houses
	for _, m in blds do if m.Name == "terrace" then for _, q in { { 90, 20 }, { -90, 20 }, { 180, 17 } } do
		local d = dirOf(m, q[1]) local p = m:GetPivot().Position + d * (q[2] + 1.9) local cf = CFrame.lookAt(p, p + d)
		if free(cf * CFrame.new(0, 0, -1.6), Vector3.new(26, 8, 5)) and not onPath(p) then
			put("stairs", cf) solid(cf * CFrame.new(-9.175, 5.2, 0), Vector3.new(6.4, 10.5, 4.6)) solid(cf * CFrame.new(2, 5.2, 0) * CFrame.Angles(0, math.rad(-90), 0), Vector3.new(4.6, 10.5, 15.95), "w") break end end end end
	-- ladders on round walls
	for _, m in blds do local r = RAD[m.Name] if r and m.Name ~= "drum_big" and (count.ladder or 0) < 9 and rng:NextNumber() < .6 then
		for _, a in { 60, -60, 100, -100, 150 } do local d = dirOf(m, a) local p = m:GetPivot().Position + d * (r - .5) if free(CFrame.lookAt(p + d * 4, p + d * 5), Vector3.new(5, 6, 4)) then put("ladder", CFrame.lookAt(p, p + d)) break end end end end
	-- cloth shades over the lower windows of the big round houses
	for _, m in blds do if m.Name == "drum_big" then for i, a in { -150, -30 } do local t = math.rad(a) local cf = m:GetPivot() local p = cf * Vector3.new(-math.cos(t) * 24.2, 11.7, math.sin(t) * 24.2) local o = cf:VectorToWorldSpace(Vector3.new(-math.cos(t), 0, math.sin(t))) put("winshade", CFrame.lookAt(p, p + o)) end end end
	-- banners along the avenue, at the gate and beside the hall door
	for _, q in { { 133, -17 }, { 195, -17 }, { 257, -17 }, { 319, -17 }, { 142, 17 }, { 173, 17 }, { 235, 17 }, { 297, 17 }, { 360, 17 }, { 352, -17 }, { 70, -21 }, { 70, 21 } } do local p = C + Vector3.new(q[1], 0, q[2]) if free(CFrame.new(p), Vector3.new(3, 8, 3)) then put("nobori", CFrame.new(p)) cyl(p, .8, 13) end end
	-- goods next to the doors
	for i, m in blds do local r = RAD[m.Name] or (m.Name == "terrace" and 17) or 21 local cf = m:GetPivot() local l, rt = cf.LookVector, cf.RightVector for _, s in (i % 2 == 0 and { 8, -8 } or { -8, 8 }) do local p = cf.Position + l * (r + 2.4) + rt * s if free(CFrame.new(p), Vector3.new(5, 5, 5)) then local k = ({ "baskets", "jars", "baskets" })[i % 3 + 1] put(k, CFrame.new(p) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0), rng:NextNumber(.8, 1)) cyl(p, 2.2, 3) break end end end
	-- rug sellers
	for _, q in { { 176, 23, 0 }, { 345, -27, 180 }, { 60, 52, 200 }, { 62, -54, -20 }, { 256, 27, 0 }, { 160, -27, 180 }, { -64, 62, 150 }, { -66, -60, 30 } } do if (count.rugrack or 0) < 5 then local p = C + Vector3.new(q[1], 0, q[2]) local cf = CFrame.new(p) * CFrame.Angles(0, math.rad(q[3]), 0) if free(cf, Vector3.new(20, 7, 9)) then put("rugrack", cf) solid(cf * CFrame.new(0, 4, 0), Vector3.new(17, 8, 1)) end end end
	-- pennant ropes from the hall to the ring wall
	for _, a in { 38, 72, 108, 142, -38, -72, -108, -142 } do local t = math.rad(a) local d = Vector3.new(math.cos(t), 0, math.sin(t)) local p0, p1 = C + d * 46.5 + Vector3.new(0, 32, 0), C + d * 104 + Vector3.new(0, 20.5, 0) local x = (p0 - p1).Unit local z = x:Cross(Vector3.yAxis).Unit put("pennants", CFrame.fromMatrix((p0 + p1) / 2, x, z:Cross(x), z), (p0 - p1).Magnitude / 40) end
	-- jars and baskets where the potted plants stood
	for i, p in kit["RemovedPlants_2026-12-22"].PottedPlants:GetChildren() do put(i % 2 == 0 and "jars" or "baskets", CFrame.new(p.Position - Vector3.new(0, p.Size.Y / 2, 0)) * CFrame.Angles(0, i, 0), .55) end
	local o = {} for k, v in count do o[#o + 1] = k .. " " .. v end return table.concat(o, ", ")
end
