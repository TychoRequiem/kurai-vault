-- Cloud Village builder (edit time only). ServerStorage.KuraiCloudKit.Build : B.load(id) then B.group("B") ...
local SS = game:GetService("ServerStorage")
local Kit = SS.KuraiCloudKit
local L = loadstring(Kit.Lib.Source)()
local B = { L = L }
local FOLD = { rnd_a = "Homes", rnd_b = "Homes", rnd_c = "Homes", rnd_d = "Homes", twin = "Homes", box_a = "Homes", box_b = "Homes", box_c = "Homes", pod = "Homes" }
local function find(m) for _, f in {"Homes", "Halls", "Props", "Trees", "Rock"} do local x = Kit:FindFirstChild(f) x = x and x:FindFirstChild(m) if x then return x end end end
B.find = find
function B.load(id) local s, sum = loadstring(Kit.Read.Source)()(id) B.D = game:GetService("HttpService"):JSONDecode(s) return sum end
-- invisible solid parts from the Blender list; Blender (x,y,z) -> here (-x,z,y)
function B.cols(m, list)
	local old = m:FindFirstChild("col") if old then old:Destroy() end
	if #list == 0 then return end
	local f = Instance.new("Model") f.Name = "col"
	for _, c in list do
		local p = Instance.new("Part") p.Anchored = true p.Transparency = 1 p.CastShadow = false p.CanTouch = false p.TopSurface = Enum.SurfaceType.Smooth p.BottomSurface = Enum.SurfaceType.Smooth p.Name = "Solid"
		if c[1] == "c" then
			local x, y, r, z0, z1 = c[2], c[3], c[4], c[5], c[6] p.Shape = Enum.PartType.Cylinder p.Size = Vector3.new(math.max(.05, z1 - z0), r * 2, r * 2) p.CFrame = CFrame.new(-x, (z0 + z1) / 2, y) * CFrame.Angles(0, 0, math.rad(90))
		else
			p.Size = Vector3.new(math.max(.05, c[5]), math.max(.05, c[7]), math.max(.05, c[6])) p.CFrame = CFrame.new(-c[2], c[4], c[3]) * CFrame.Angles(0, math.rad(c[8] or 0), 0) * CFrame.Angles(math.rad(-(c[10] or 0)), 0, math.rad(c[9] or 0))
		end
		p.Parent = f
	end
	f.WorldPivot = CFrame.new() f.Parent = m m.WorldPivot = CFrame.new()
end
function B.allcols() local n = 0 for m, k in B.D.K do local x = find(m) if x then B.cols(x, k.c) n += 1 end end return n end
-- wall colours per house, so that neighbours differ
local C3 = Color3.new
B.TINT = {
	[0] = {}, [1] = { plaster = C3(.93, .90, .84), tileb = C3(.50, .36, .32) }, [2] = { plaster = C3(.84, .90, .96), tileb = C3(.36, .52, .60), blue = C3(.20, .42, .60) }, [3] = { plaster = C3(1, .95, .86), tile = C3(.20, .40, .70), plum = C3(.36, .30, .44), blue = C3(.22, .28, .50) },
}
B.NS = { P = true, U = true }
function B.group(g, folder, from, to)
	local F = L.region(folder) local n = 0
	for i = from or 1, math.min(to or 1e9, #B.D[g]) do
		local q = B.D[g][i] local src = find(q[1])
		if src then
			local m = src:Clone() if q[6] ~= 1 then m:ScaleTo(q[6]) end m:PivotTo(L.cf(q[2], q[3], q[4], q[5]))
			local t = g == "B" and B.TINT[q[7] or 0]
			if t then for _, p in m:GetChildren() do local c = t[L.base(p.Name)] local s = c and p:FindFirstChildOfClass("SurfaceAppearance") if s then s.Color = c end end end
			if B.NS[g] then for _, p in m:GetChildren() do if p:IsA("BasePart") and math.max(p.Size.X, p.Size.Y, p.Size.Z) < 9 then p.CastShadow = false end end end
			m.Parent = F n += 1 if n % 25 == 0 then task.wait() end
		else warn("no master", q[1]) end
	end
	return n
end
function B.edge()
	local F = L.region("Edge") F:ClearAllChildren()
	for _, e in B.D.E do
		local a, b = Vector3.new(e[1], 0, e[2]), Vector3.new(e[3], 0, e[4]) local d = b - a
		local p = Instance.new("Part") p.Name = "NoClimb" p.Anchored = true p.Transparency = 1 p.CastShadow = false p.CanTouch = false p.CanQuery = false p.Size = Vector3.new(4, 560, d.Magnitude + 3) p.CFrame = CFrame.lookAt((a + b) / 2, b) + L.O + Vector3.new(0, 210, 0) p.Parent = F
	end
	return #B.D.E
end
function B.count()
	local n, tri, ls = 0, 0, 0 for _, d in L.region():GetDescendants() do if d:IsA("BasePart") then n += 1 elseif d:IsA("Light") then ls += 1 end end return n, ls
end
-- leaf colours: the picture is grey, each tree gets its own green
B.LEAF = { pine = { 92, 122, 54 }, ceda = { 76, 102, 48 }, cyp_ = { 84, 110, 50 }, umb_ = { 122, 158, 70 } }
function B.leaves(root)
	local r = Random.new(5)
	for _, m in root:GetChildren() do local t = B.LEAF[m.Name:sub(1, 4)] or { 104, 144, 66 } local k, w = r:NextNumber(.86, 1.12), r:NextNumber(-8, 8)
		for _, p in m:GetChildren() do if p.Name:sub(1, 4) == "leaf" then local a = p:FindFirstChildOfClass("SurfaceAppearance") if a then a.Color = Color3.fromRGB(math.clamp(t[1] * k + w, 0, 255), math.clamp(t[2] * k, 0, 255), math.clamp(t[3] * k - w / 2, 0, 255)) end end end
	end
end
return B
