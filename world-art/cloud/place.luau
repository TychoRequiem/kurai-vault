-- Cloud Village: working objects, lights, marks (edit time only). ServerStorage.KuraiCloudKit.Place ; needs B (Build module) with data loaded
local FOLD_HALL = { lordtower = true, academy = true, clinic = true, tea = true, shop = true, smithy = true, dojo = true, gate = true }
return function(B)
	local L = B.L local V = Vector3.new local SS = game:GetService("ServerStorage") local CS = game:GetService("CollectionService")
	local R = L.region() local M = { log = {} }
	local rep = SS:FindFirstChild("KuraiCloudReplaced_2026-12-23") or Instance.new("Folder") rep.Name = "KuraiCloudReplaced_2026-12-23" rep.Parent = SS
	local old = rep:FindFirstChild("OldPlaces") or Instance.new("Folder") old.Name = "OldPlaces" old.Parent = rep
	local function remember(o, par) if o:GetAttribute("KC_moved") then return end local v = Instance.new("CFrameValue") v.Name = o:GetFullName() v.Value = o:IsA("BasePart") and o.CFrame or o:GetPivot() v:SetAttribute("OldParent", o.Parent:GetFullName()) v.Parent = old o:SetAttribute("KC_moved", true) end
	M.remember = remember
	local function aabb(o) local lo, hi = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9) for _, p in (o:IsA("BasePart") and { o } or o:GetDescendants()) do if p:IsA("BasePart") then local c, s = p.CFrame, p.Size / 2 local e = V(math.abs(c.RightVector.X) * s.X + math.abs(c.UpVector.X) * s.Y + math.abs(c.LookVector.X) * s.Z, math.abs(c.RightVector.Y) * s.X + math.abs(c.UpVector.Y) * s.Y + math.abs(c.LookVector.Y) * s.Z, math.abs(c.RightVector.Z) * s.X + math.abs(c.UpVector.Z) * s.Y + math.abs(c.LookVector.Z) * s.Z) lo = lo:Min(c.Position - e) hi = hi:Max(c.Position + e) end end return lo, hi end
	M.aabb = aabb
	-- move o so that its lowest middle point stands on p (region coordinates), turned by yaw degrees
	function M.mv(o, p, yaw) remember(o) local k0 = o:GetAttribute("KC_old") if k0 then if o:IsA("BasePart") then o.CFrame = k0 else o:PivotTo(k0) end else o:SetAttribute("KC_old", o:IsA("BasePart") and o.CFrame or o:GetPivot()) end local lo, hi = aabb(o) local b = V((lo.X + hi.X) / 2, lo.Y, (lo.Z + hi.Z) / 2) local cf = o:IsA("BasePart") and o.CFrame or o:GetPivot() local n = CFrame.new(L.O + p) * CFrame.Angles(0, math.rad(yaw or 0), 0) * CFrame.new(-b) * cf if o:IsA("BasePart") then o.CFrame = n else o:PivotTo(n) end end
	function M.set(o, cf) remember(o) if o:IsA("BasePart") then o.CFrame = cf else o:PivotTo(cf) end end
	local rp = RaycastParams.new() rp.FilterType = Enum.RaycastFilterType.Include rp.FilterDescendantsInstances = { workspace.Terrain, R }
	function M.ground(x, z, from) local r = workspace:Raycast(L.O + V(x, from or 60, z), V(0, -140, 0), rp) return r and r.Position.Y - L.O.Y or 5 end
	-- the n-th placed piece of a kit, and points in its Blender coordinates
	function M.piece(folder, name, n) local i = 0 for _, m in R[folder]:GetChildren() do if m.Name == name then i += 1 if i == (n or 1) then return m end end end end
	function M.W(m, x, y, z, a) return m:GetPivot() * CFrame.new(-x, z, y) * CFrame.Angles(0, a and math.rad(a + 90) or 0, 0) end -- a = Blender direction the front (-Z) looks

	function M.lights()
		local F = L.region("Lights") F:ClearAllChildren() local host = Instance.new("Part") host.Name = "LightHost" host.Anchored = true host.CanCollide = false host.CanQuery = false host.CanTouch = false host.Transparency = 1 host.CastShadow = false host.Size = V(1, 1, 1) host.CFrame = CFrame.new(L.O + V(0, -30, 0)) host.Parent = F
		local n, nl = 0, 0
		local function add(cf, range, br, col) local a = Instance.new("Attachment") a.Parent = host a.WorldPosition = cf.Position local l = Instance.new("PointLight") l.Range = range l.Brightness = br l.Color = col or Color3.fromRGB(255, 214, 158) l.Shadows = false l.Parent = a n += 1 end
		for _, m in R.Buildings:GetChildren() do local k = B.D.K[m.Name] if k and FOLD_HALL[m.Name] then for i, q in k.a.light or {} do add(M.W(m, q[1], q[2], q[3]), m.Name == "lordtower" and 34 or 24, m.Name == "lordtower" and 1.1 or .9) end for _, q in k.a.fire or {} do add(M.W(m, q[1], q[2], q[3]), 12, 1.6, Color3.fromRGB(255, 150, 70)) end end end
		for _, m in R.Props:GetChildren() do if m.Name == "pavil" then local q = B.D.K.pavil.a.light[1] add(M.W(m, q[1], q[2], q[3]), 20, .8) elseif m.Name == "lampc" then nl += 1 if nl % 3 == 0 then add(M.W(m, 0, -2.8, 10.8), 16, .5) end end end
		return n
	end
	function M.marks()
		local F = L.region("Marks") F:ClearAllChildren() local n = 0
		for _, m in R.Buildings:GetChildren() do local k = B.D.K[m.Name] for _, q in k and k.a.mark or {} do
			local p = Instance.new("Part") p.Name = "VillageMark" p.Anchored = true p.CanCollide = false p.CanQuery = false p.CanTouch = false p.CastShadow = false p.Transparency = 1 p.Size = V(q[5] * 2, q[5] * 2, .05) p.CFrame = M.W(m, q[1], q[2], q[3], q[4]) p.Parent = F
			local d = Instance.new("Decal") d.Name = "Symbol" d.Face = Enum.NormalId.Front d.Texture = "rbxassetid://87551366887575" d:SetAttribute("Village", "Cloud") d.Parent = p CS:AddTag(d, "VillageSymbol") n += 1 end end
		return n
	end
	function M.travel()
		local g = workspace.KuraiTravelGates:FindFirstChild("SandCanyon") or workspace.KuraiTravelGates:FindFirstChild("CloudPass") remember(g) g.Name = "CloudPass" g:SetAttribute("To", "Leaf") g:SetAttribute("From", "Cloud") g.CFrame = CFrame.new(L.O + V(M.roadx(478), 14, 478)) * CFrame.Angles(0, math.rad(90), 0)
		for i, n in { "Leaf", "Sand" } do local a = workspace.KuraiArrivals[n] remember(a) a.CFrame = CFrame.new(L.O + V(M.roadx(372) + (i == 1 and -4 or 4), 9.2, 372)) end
		local zs = workspace.Areas.KuraiMapFix_Zones local z = zs:FindFirstChild("Kumogakure") or zs["Leaf Village"]:Clone() z.Name = "Kumogakure" z.Size = V(1000, 1, 1180) z.CFrame = CFrame.new(L.O + V(0, 1200, 40)) z.Parent = zs
		local P, i = { -10, 235 }, 0 for _, p in workspace.ClanSpawn:GetChildren() do i += 1 local r, a = 5 + 20 * math.sqrt(i / 63), i * 2.39996 remember(p) p.CFrame = CFrame.new(L.O + V(P[1] + r * math.cos(a), 5.75, P[2] + r * math.sin(a))) end
		return i
	end
	function M.roadx(z) local best, bx = 1e9, 0 for _, e in M.road do if math.abs(e[2] - z) < best then best = math.abs(e[2] - z) bx = e[1] end end return bx end
	return M
end
