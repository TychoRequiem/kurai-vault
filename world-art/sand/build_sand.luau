-- KuraiSandKit.BuildSand: rebuilds Workspace.KuraiRegions.Sand from the masters. ground() -> Terrain, place() -> everything else.
local B = {}
local O = Vector3.new(2600, 300, 24000)
local kit = game.ServerStorage.KuraiSandKit
local function V(x, y, z) return O + Vector3.new(x, y, z) end
local function sm(a, b, x) local t = math.clamp((x - a) / (b - a), 0, 1) return t * t * (3 - 2 * t) end
B.LIST = "tower_a,52,171,0,0,1.18,0;tower_a,76,266,0,0,1.18,1;tower_a,-319,-17,0,0,1.18,2;tower_a,194,-224,0,0,1.18,0;tower_a,-137,241,0,0,1.18,1;tower_a,-299,110,0,0,1.18,2;tower_a,177,-133,247,-186,1.18,0;tower_a,286,142,0,0,1.18,1;jar,152,39,152,0,1.12,2;jar,-68,-121,0,0,1.12,0;jar,176,128,247,180,1.12,1;jar,144,-95,0,0,1.12,2;jar,72,-143,0,0,1.12,0;jar,223,-181,0,0,1.12,1;jar,-315,28,0,0,1.12,2;tower_b,-278,150,0,0,1.12,0;tower_b,-278,-36,0,0,1.12,1;tower_b,-117,-282,0,0,1.12,2;tower_b,-89,199,-124,279,1.12,0;tower_b,269,-166,0,0,1.12,1;tower_b,173,-39,173,0,1.12,2;drum_big,-73,120,0,0,1,0;drum_big,-229,211,0,0,1,1;drum_big,66,124,0,0,1,2;drum_big,170,228,0,0,1,0;drum_big,87,-280,0,0,1,1;drum_big,-130,68,0,0,1,2;drum_big,125,264,0,0,1,0;drum_big,195,-86,273,-121,1,1;drum_big,239,158,0,0,1,2;drum_big,39,-206,55,-289,1,0;terrace,-186,249,0,0,1,1;terrace,95,-191,132,-267,1,2;terrace,-277,66,0,0,1,0;terrace,261,-114,0,0,1,1;terrace,-34,283,0,0,1,2;terrace,269,95,0,0,1,0;terrace,-102,277,0,0,1,1;terrace,225,214,0,0,1,2;terrace,189,77,265,108,1,0;terrace,-112,-180,-157,-252,1,1;twin,13,-148,0,0,1,2;twin,110,174,153,244,1,0;twin,7,206,10,288,1,1;twin,-37,-293,0,0,1,2;twin,-211,36,-296,50,1,0;sshop,312,69,0,0,1,1;sshop,218,36,218,0,1,2;sshop,303,-36,303,0,1,0;sshop,301,-78,0,0,1,1;sshop,218,-36,218,0,1,2;sshop,285,36,285,0,1,0;sshop,128,-37,128,0,1,1;sshop,-186,-63,-260,-88,1,2;sshop,-117,-88,0,0,1,0"
B.TINT = { Color3.fromRGB(255, 238, 212), Color3.fromRGB(255, 218, 176), Color3.fromRGB(250, 240, 224) }
-- collision per kind: cyl {x,y,r,z0,z1}, box {x,y,z,sx,sy,sz,deg}; Blender frame (front = -y)
B.COL = {
	hall = { cyl = { { 0, 0, 47.5, 19, 22.2 }, { 0, 0, 45.7, 25.4, 67 }, { 0, 0, 34, 77, 80 }, { 0, 0, 28.4, 82, 97.7 }, { 0, 0, 17.3, 99.9, 112 }, { 38, -20.2, 16.2, -1.5, 27.5 }, { 38, -20.2, 12.6, 29, 53 }, { -38, 20.2, 18.2, -1.5, 32 }, { -38, 20.2, 14.6, 33.5, 61 }, { 17.5, 39.3, 14.2, -1.5, 23 }, { 17.5, 39.3, 10.6, 24.7, 45 }, { -13.4, -54.5, 1.9, -1, 18.4 }, { 13.4, -54.5, 1.9, -1, 18.4 }, { -7.2, -61, 1.9, -1, 18.4 }, { 7.2, -61, 1.9, -1, 18.4 }, { 0, -48, 17, 18.4, 21.6 }, { 0, 0, 12.2, -1, 1.5 } }, bx = { { 0, 31.5, .9, 22, 9, 1.8, 0 }, { 0, 33, 2.2, 15, 6, 1.2, 0 } }, ringN = 34, ringR = 43.3, ringA = -78.5, ringB = 258.5, ringT = 7.1, ringH = 20 },
	sshop = { cyl = { { -3.5, 8, 8.2, 17, 30 }, { 0, 4.6, 15.6, 14.6, 17.7 } }, bx = { { 2.88, -9.23, 6.8, 2.75, 1.46, 15.6, -78 }, { 4.19, -8.89, 6.8, 2.75, 1.46, 15.6, -73 }, { 11.89, -3.02, 6.8, 2.75, 7.85, 15.6, -32.7 }, { 14.12, 4.11, 6.8, 2.75, 7.85, 15.6, -2 }, { 12.39, 11.38, 6.8, 2.75, 7.85, 15.6, 28.7 }, { 7.2, 16.75, 6.8, 2.75, 7.85, 15.6, 59.3 }, { 0, 18.73, 6.8, 2.75, 7.85, 15.6, 90 }, { -7.2, 16.75, 6.8, 2.75, 7.85, 15.6, 120.7 }, { -12.39, 11.38, 6.8, 2.75, 7.85, 15.6, 151.3 }, { -14.12, 4.11, 6.8, 2.75, 7.85, 15.6, 182 }, { -11.89, -3.02, 6.8, 2.75, 7.85, 15.6, 212.7 }, { -3.6, -9, 2.1, 14.6, 3.6, 4.2, 0 } } },
	drum_big = { cyl = { { 0, 0, 25.2, -1.5, 16.2 }, { 0, 0, 22.9, 16.2, 41.7 }, { -3, 3, 9.9, 41, 50 } } },
	jar = { cyl = { { 0, 0, 17.7, -1.5, 13.2 }, { 0, 0, 18.6, 14, 42 }, { 0, 0, 13.5, 42, 51 }, { 0, 0, 15.4, 56.6, 59 } } },
	tower_a = { cyl = { { 0, 0, 14.8, -1.5, 18.2 }, { 0, 0, 13, 18, 38.2 }, { 0, 0, 11, 38, 52 }, { 0, 0, 12.4, 57.4, 60 } } },
	tower_b = { cyl = { { 0, 0, 13.8, -1.5, 24.2 }, { 0, 0, 10.8, 24, 45.1 }, { 0, 0, 7.5, 45, 57 }, { 10.5, 6, 7.8, -1.5, 33 } } },
	terrace = { cyl = { { 12.5, 8, 8.3, 18, 37 }, { 12.5, 8, 5.7, 37, 46 } }, bx = { { 0, 0, 8, 40, 34, 20, 0 }, { -7, 5, 24, 22, 20, 13, 0 }, { 0, -16.3, 19.4, 32, 1.3, 2.8, 0 }, { 0, 16.3, 19.4, 32, 1.3, 2.8, 0 }, { -19.3, 0, 19.4, 1.3, 26, 2.8, 0 }, { 19.3, 0, 19.4, 1.3, 26, 2.8, 0 } } },
	twin = { cyl = { { -13, 0, 21, -1.5, 19.2 }, { 15, 3, 15.4, -1.5, 20.2 }, { 15, 3, 13.3, 20, 37.3 }, { 15, 3, 8.5, 37, 47 } } },
	ringwall = { bx = { { 0, 0, 17.4, 53.6, 13.2, 3.2, 0 }, { 0, -6.8, 20.4, 53.6, 1.6, 2.8, 0 }, { 0, 6.8, 20.4, 53.6, 1.6, 2.8, 0 }, { -23.7, 0, 8, 6.2, 13.2, 18, 0 }, { 0, 0, 8, 12.4, 13.2, 18, 0 }, { 23.7, 0, 8, 6.2, 13.2, 18, 0 }, { -19.6, 0, 15.2, 3.4, 13.2, 5, 0 }, { -7.2, 0, 15.2, 3.4, 13.2, 5, 0 }, { 7.2, 0, 15.2, 3.4, 13.2, 5, 0 }, { 19.6, 0, 15.2, 3.4, 13.2, 5, 0 } } },
	wallpost = { cyl = { { 0, 0, 9.2, -1.5, 19 } } },
	rock_a = { bx = { { 0, 0, 84, 164, 78, 176, 0, "NoClimb" } } }, rock_b = { bx = { { 0, 0, 64, 132, 71, 136, 0, "NoClimb" } } }, rock_c = { bx = { { 0, 0, 42, 78, 68, 92, 0 } } }, spire = { bx = { { 1.2, 0, 28, 25, 21, 64, 0 } } },
	rockarch = { bx = { { -43, 0, 26, 22, 28, 74, 0 }, { 43, 0, 26, 22, 28, 74, 0 } } }, rock_s = { cyl = { { 0, 0, 4, -1, 5 } } },
	palm = { cyl = { { 0, 0, 1.1, -1, 11 }, { 2.5, 0, 1, 11, 24 } } }, palm_b = { cyl = { { 0, 0, 1.1, -1, 8 }, { -2, 0, 1, 8, 17 } } }, drytree = { cyl = { { 1, 0, 1.4, -1, 15 } } }, jars = { cyl = { { 0, 0, 1.5, -1, 4 }, { 2.7, .5, 1.2, -1, 3.3 } } },
	shade = { cyl = { { -9, -6, .4, -1, 10 }, { 9, -6, .4, -1, 10 }, { 9, 6, .4, -1, 10 }, { -9, 6, .4, -1, 10 } } }, lampost = { cyl = { { 0, 0, .9, -1, 11 } } }, basin = { cyl = { { 0, 0, 7.2, -1, 3 } } },
}
function B.height(x, z)
	local R = math.sqrt(x * x + z * z)
	local out = sm(350, 430, R) if x > 0 then out *= sm(34, 80, math.abs(z)) end
	local n = math.noise(x * .012, z * .02, 3) + .5 * math.noise(x * .03, z * .045, 8)
	local ridge = 1 - math.abs(math.noise(x * .008 + z * .004, z * .011, 21)) * 2
	local edge = math.min(x + 560, 900 - x, z + 560, 560 - z)
	return out * (5 + 7 * n + 9 * ridge) + (1 - sm(0, 130, edge)) * 38 * (x > 560 and sm(16, 70, math.abs(z)) or 1)
end
function B.path(x, z)
	local R = math.sqrt(x * x + z * z) local w = math.noise(x * .06, z * .06, 5) * 3
	return (math.abs(z) < 12.5 + w and x > 90) or (R < 95 + w) or math.abs(R - 249) < 7.5 + w or ((x + 150) ^ 2 + (z + 5) ^ 2) ^ .5 < 38 + w * 2
end
function B.ground()
	local T, S, P, A = workspace.Terrain, Enum.Material.Sand, Enum.Material.Sandstone, Enum.Material.Air
	for cx = -560, 899, 128 do for cz = -560, 559, 128 do
		local nx, nz, ny = math.min(128, 900 - cx) / 4, math.min(128, 560 - cz) / 4, 22 local M, Q = {}, {}
		for i = 1, nx do M[i], Q[i] = {}, {} for j = 1, ny do M[i][j], Q[i][j] = {}, {} end
			for k = 1, nz do local x, z = cx + i * 4 - 2, cz + k * 4 - 2 local h, p = B.height(x, z), B.path(x, z)
				for j = 1, ny do local o = math.clamp((h - (j * 4 - 28)) / 4, 0, 1) M[i][j][k] = o > 0 and (p and P or S) or A Q[i][j][k] = o end end end
		local a = V(cx, -24, cz) T:WriteVoxels(Region3.new(a, a + Vector3.new(nx * 4, ny * 4, nz * 4)), 4, M, Q) task.wait()
	end end
end
local R, F
local function folder(n) local f = R:FindFirstChild(n) if not f then f = Instance.new("Folder") f.Name = n f.Parent = R end return f end
local function solid(cf, size, shape, name) local p = Instance.new(shape == "w" and "WedgePart" or "Part") p.Name = name or "col" p.Anchored = true p.Transparency = 1 p.CastShadow = false p.CanTouch = false p.Size = size if shape == "c" then p.Shape = Enum.PartType.Cylinder end p.CFrame = cf p.Parent = folder("Collision") return p end
function B.collide(kind, cf, s)
	local c = B.COL[kind] if not c then return end
	for _, q in c.cyl or {} do solid(cf * CFrame.new(-q[1] * s, (q[4] + q[5]) / 2 * s, q[2] * s) * CFrame.Angles(0, 0, math.pi / 2), Vector3.new(q[5] - q[4], q[3] * 2, q[3] * 2) * s, "c") end
	for _, q in c.bx or {} do solid(cf * CFrame.new(-q[1] * s, q[3] * s, q[2] * s) * CFrame.Angles(0, math.rad(q[7]), 0), Vector3.new(q[4], q[6], q[5]) * s, nil, q[8]) end
	if c.ringN then local st = (c.ringB - c.ringA) / c.ringN for i = 0, c.ringN - 1 do local g = math.rad(c.ringA + st * (i + .5)) solid(cf * CFrame.new(-c.ringR * math.cos(g), c.ringH / 2 - 1, c.ringR * math.sin(g)) * CFrame.Angles(0, g, 0), Vector3.new(c.ringT, c.ringH, 7.6)) end end
end
function B.put(kind, cf, s, to, tint)
	s = s or 1 local m = kit.Masters[kind]:Clone() if s ~= 1 then m:ScaleTo(s) end m:PivotTo(cf)
	if tint then for _, p in m:GetChildren() do if p.Name:find("^adobe") then p.SurfaceAppearance.Color = B.TINT[tint + 1] end end end
	m.Parent = folder(to) B.collide(kind, cf, s) return m
end
local function at(x, z, fx, fz, y) if x == fx and z == fz then fx = x + 1 end return CFrame.lookAt(V(x, y or 0, z), V(fx, y or 0, fz)) end
B.at = at
function B.begin(clear) R = workspace.KuraiRegions:FindFirstChild("Sand") if R and clear then R:Destroy() R = nil end if not R then R = Instance.new("Folder") R.Name = "Sand" R.Parent = workspace.KuraiRegions end return R end
function B.buildings()
	B.begin() local hallAt = at(0, 0, 1, 0) B.put("hall", hallAt, 1, "Landmarks") B.put("hallin", hallAt, 1, "Landmarks") local g = 0
	for e in B.LIST:gmatch("[^;]+") do
		local k, x, z, fx, fz, s, t = table.unpack(e:split(",")) x, z, fx, fz, s, t = tonumber(x), tonumber(z), tonumber(fx), tonumber(fz), tonumber(s), tonumber(t)
		local cf = at(x, z, fx, fz) B.put(k, cf, s, "Buildings", t)
		if k == "sshop" then B.put("sshopin", cf, s, "Buildings") g += 1 B.goods(("abcd"):sub((g - 1) % 4 + 1, (g - 1) % 4 + 1), cf) end
		if g % 6 == 0 then task.wait() end
	end
end
function B.goods(l, cf)
	local src = game.ServerStorage.KuraiLeafKit.KuraiShops3 local M = game.ServerStorage.KuraiLeafKit.Masters local m = Instance.new("Model") m.Name = "goods_" .. l
	local look = {} for _, d in M:GetDescendants() do if d:IsA("MeshPart") then local k = d.Name:match("__(.+)$") or d.Name if not look[k] then look[k] = d end end end
	for _, d in src:GetDescendants() do if d:IsA("MeshPart") and d.Name:find("^goods_" .. l .. "__") then local q = d:Clone() local k = d.Name:match("__(.+)$") local r = look[k] q.Name = k q.Anchored = true q.CanCollide = false q.CanTouch = false q.CanQuery = false q.CastShadow = false if r then q.Material = r.Material q.Color = r.Color local a = r:FindFirstChildWhichIsA("SurfaceAppearance") if a and not q:FindFirstChildWhichIsA("SurfaceAppearance") then a:Clone().Parent = q end end q.Parent = m end end
	local bb, sz = m:GetBoundingBox() m.WorldPivot = CFrame.new(bb.Position - Vector3.new(0, sz.Y / 2, 0)) m:PivotTo(cf * CFrame.new(3.6, 4.24, -9.1)) m.Parent = folder("Props") return sz
end
function B.walls()
	B.begin() local q = 100 / math.cos(math.rad(15)) local function P(r, a) return r * math.cos(math.rad(a)), r * math.sin(math.rad(a)) end
	for a = 30, 330, 30 do local x, z = P(100, a) B.put("ringwall", at(x, z, 0, 0), 1, "Walls") end
	for a = 15, 345, 30 do local x, z = P(q, a) B.put("wallpost", at(x, z, 0, 0), 1, "Walls") end
	for _, s in { 45, 105, 255, 315 } do local c, v = P(1, s) for i = 0, 1 do local r = q + 33.8 + 67.6 * i B.put("ringwall", at(r * c, r * v, r * c - v, r * v + c), 1, "Walls") B.put("wallpost", at((r + 33.8) * c, (r + 33.8) * v, 0, 0), 1, "Walls") end end
	for _, a in { 165, 195 } do local c, v = P(1, a) local r = q + 23.4 local cf = CFrame.fromMatrix(V(r * c, 0, r * v), Vector3.new(-c, 0, -v), Vector3.yAxis) B.put("wallstair", cf, 1, "Walls")
		-- the mesh climbs towards +X of its frame, which points at the hall
		solid(CFrame.fromMatrix(V(r * c, 9.5, r * v), Vector3.new(-v, 0, c), Vector3.yAxis, Vector3.new(-c, 0, -v)), Vector3.new(6.6, 19, 30), "w") end
	task.wait()
end
function B.cliffs()
	B.begin() local rng = Random.new(4)
	for i = 1, 14 do local a = 2 * math.pi * i / 15 local k, r = i % 2 == 0 and "rock_a" or "rock_b", i % 2 == 0 and 396 or 388 local x, z = r * math.cos(a), r * math.sin(a) B.put(k, at(x, z, 0, 0), rng:NextNumber(1, 1.14), "Cliffs") end
	for i = 1, 11 do local a = 2 * math.pi * i / 12 B.put("rock_b", at(486 * math.cos(a), 486 * math.sin(a), 0, 0), rng:NextNumber(1.35, 1.6), "Cliffs") end
	for _, s in { -1, 1 } do B.put("rock_a", at(415, s * 92, 415, 0), 1, "Cliffs") B.put("rock_b", at(560, s * 88, 560, 0), 1, "Cliffs") B.put("rock_a", at(500, s * 185, 500, 0), 1.15, "Cliffs") end
	B.put("rock_c", at(-196, 128, -100, 128), 1, "Cliffs") B.put("rock_c", at(-225, -150, -120, -60), .9, "Cliffs") B.put("rockarch", at(398, 0, 0, 0), .92, "Cliffs") B.put("rockarch", at(596, 0, 0, 0), .98, "Cliffs")
	for _, e in { { "spire", 700, -95, 1.2 }, { "spire", 760, 120, 1 }, { "spire", 800, -160, 1.5 }, { "rock_c", 735, -215, 1 }, { "rock_c", 770, 245, 1.1 } } do B.put(e[1], at(e[2], e[3], 0, 0, B.height(e[2], e[3]) - 3), e[4], "Cliffs") end
	task.wait()
end
return B
