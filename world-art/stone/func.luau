-- Stone Village: moves the working objects of the old map into the village. Old places are kept in ServerStorage.KuraiStoneReplaced_2026-12-23.OldPlaces.
assert(game.PlaceId == 73611000959865)
local kit = game.ServerStorage.KuraiStoneKit local B = require(kit.Build:Clone()) local K, P = B.data(KID), B.data(PID) local W = workspace local V, C = Vector3.new, CFrame.new local log = {}
local old = game.ServerStorage:FindFirstChild("KuraiStoneReplaced_2026-12-23") if not old then old = Instance.new("Folder") old.Name = "KuraiStoneReplaced_2026-12-23" old.Parent = game.ServerStorage end
local rec = old:FindFirstChild("OldPlaces") if not rec then rec = Instance.new("Folder") rec.Name = "OldPlaces" rec.Parent = old end
local seen = {} for _, v in rec:GetChildren() do if v:FindFirstChild("Object") and v.Object.Value then seen[v.Object.Value] = true end end
local function box(x) if x:IsA("Model") then return x:GetBoundingBox() end return x.CFrame, x.Size end
local function note(x) if seen[x] then return end seen[x] = true local v = Instance.new("CFrameValue") v.Name = x.Name v.Value = x:IsA("Model") and x:GetPivot() or x.CFrame v:SetAttribute("Parent", x.Parent:GetFullName()) if x:IsA("BasePart") then v:SetAttribute("Size", x.Size) end local o = Instance.new("ObjectValue") o.Name = "Object" o.Value = x o.Parent = v v.Parent = rec end
local function put(x, cf) note(x) local c = box(x) x:PivotTo(cf * c:Inverse() * x:GetPivot()) end -- cf = new box centre
local function sit(x, cf) local _, s = box(x) put(x, cf * C(0, s.Y / 2, 0)) end -- cf = point on the floor
local rp = RaycastParams.new() rp.FilterType = Enum.RaycastFilterType.Include rp.FilterDescendantsInstances = { W.Terrain, W.KuraiRegions.Stone.Ground, W.KuraiRegions.Stone.Collision }
local function floor(cf) local r = W:Raycast(cf.Position + V(0, 5, 0), V(0, -14, 0), rp) return r and C(cf.X, r.Position.Y, cf.Z) * cf.Rotation or cf end
local F = {} for _, f in P.F do F[f[1]] = F[f[1]] or {} table.insert(F[f[1]], floor(B.at(f[2], f[3], f[4], f[5]))) end
local I = {} for _, q in P.I do I[q[1]] = I[q[1]] or {} table.insert(I[q[1]], B.at(q[2], q[3], q[4], q[5])) end
local function loc(f, x, y, z, r) return f * C(-x, z, y) * CFrame.Angles(0, math.rad(r or 0), 0) end -- a Blender point in the frame of a building
local function try(name, fn) local ok, e = pcall(fn) if not ok then log[#log + 1] = name .. ": " .. tostring(e) end end
local R180 = CFrame.Angles(0, math.pi, 0)
try("boards", function() sit(W.MissionBoard.Stone, F._mboard[1] * R180) sit(W.TrainingBoard.Stone, F._tboard[1] * R180) end)
-- shop goods
local S = W.Shops.Stone
local function slots(f) return { loc(f, -2.2, -1.62, 2.72), loc(f, 2.2, -1.62, 2.72), loc(f, -2.2, .43, 3.72), loc(f, 2.2, .43, 3.72) } end
local inside = B.folder("Props") for _, n in { "display_smithy", "display_hall" } do local o = inside:FindFirstChild(n) if o then o:Destroy() end end
local function show(name, cf) local m = B.put(K, "display", cf, 1, "Props") m.Name = name return cf end
local smithy, hall, shop, tea = I.smithy[1], I.hall[1], I.shop[1], I.tea[1]
try("shops", function()
	for i, L in { { "Kunai", "Kunais", "Shurikens", "Katana" }, { "Pouch Upgrade 1", "Pouch Upgrade 2", "Pouch Upgrade 3", "Pouch Upgrade 4" }, { "Flak", "Weighted Gear", "Fishing Rod", "Spoon" } } do local s = slots(i == 3 and I.stall_f[1] or I.stall_e[i]) for j, n in L do put(S[n], s[j]) end end
	for i, n in { "Chakra Paper", "Smoke Bombs", "Explosive Kunais" } do put(S[n], loc(shop, -.6 + 4.2 * (i - 1), 3.3, 4.86)) end
	put(S.Onigiri, loc(tea, -9, 1, 5.26, 90)) put(S.Dango, loc(tea, -9, 5.5, 5.26, 90))
	local h = slots(show("display_hall", hall * C(25.1, 1.86, -6.7) * CFrame.Angles(0, math.rad(105), 0))) put(S["Empty Eight Triagrams Seal"], h[1]) put(S["Empty Monkey Seal"], h[2]) put(S["Empty Iron Armor Seal"], h[3])
	local w = S["White Scarf | $1500"] note(w.Head) w.Head.Size = V(4, .2, 2) put(w, h[4])
	local n = 0 for _, x in W:GetChildren() do if x.Name:sub(1, 9) == "Headband:" and (seen[x] and x:GetAttribute("StoneSet") or math.abs(x:GetPivot().X - 14880) < 30) then x:SetAttribute("StoneSet", true) put(x, loc(shop, -10.6, -7.2 + 1.2 * n, 4.17)) n += 1 end end log[#log + 1] = "headbands " .. n
end)
-- mine: the full set of the Mist folder goes into the Stone folder
try("mine", function()
	local M, T = W.MineStuff.Mist, W.MineStuff.Stone
	local function into(x, p) if x then note(x) x.Parent = p end end
	for _, n in { "Pickaxes", "Furnaces", "Craft" } do for _, x in M[n]:GetChildren() do into(x, T[n]) end end for i = 1, 3 do for _, x in M.Ores[tostring(i)]:GetChildren() do into(x, T.Ores[tostring(i)]) end end
	local q = slots(I.display[1]) put(T.Pickaxes.Part, q[1] * C(0, .4, 0)) local sell = T.Craft["Sell Ore"] put(sell, q[4]) sell.Requirements.Village.Value = "Stone"
	local j = 0 for i = 1, 3 do for _, x in T.Ores[tostring(i)]:GetChildren() do j += 1 sit(x, F._ore[j] * C(0, -.35, 0)) end end
	local a = slots(show("display_smithy", smithy * C(11.2, .6, -1) * CFrame.Angles(0, math.rad(90), 0))) for i, n in { "Katana", "Kunai", "Shurikens", "Explosive Kunais" } do put(T.Craft[n], a[i]) end put(T.Craft.Kunais, loc(smithy, 10.6, -.4, 3.72, 90))
	local fu, kiln = T.Furnaces.Model, I.kiln[1] note(fu) local d = (fu.Input.Position - fu.Furnace.Position) * V(1, 0, 1) local c = C(fu.Furnace.Position, fu.Furnace.Position + d) local low = math.huge for _, x in fu:GetChildren() do if x:IsA("MeshPart") then low = math.min(low, x.Position.Y - x.Size.Y / 2) end end
	c = C(c.X, low, c.Z) * c.Rotation fu:PivotTo(kiln * C(0, 1.25, -1.6) * c:Inverse() * fu:GetPivot()) for _, x in fu:GetChildren() do if x:IsA("MeshPart") and x.Name ~= "NeonPart" then x.Transparency = 1 x.CanCollide = false elseif x.Name == "NeonPart" then x.Size = V(3.4, 1.6, 3.4) x.CanCollide = false end end
	note(fu.SmokeParticle) fu.SmokeParticle.Position = (kiln * C(0, 13.9, .54)).Position
end)
try("barber", function() for _, x in W.KuraiOldFunctional:GetChildren() do if x.Name == "HAIRCUT" and (x:GetAttribute("StoneSet") or math.abs(x:GetPivot().X - 14145) < 30) then x:SetAttribute("StoneSet", true) put(x, loc(I.barber[1], 1.9, 2.7, 3.8)) end end end)
try("kitchen", function() sit(W.PublicKitchens.Kitchen, F._kitchen[1]) end)
try("camp", function() for i = 1, 2 do local m = W.QoL.Campfires["Campfire_Stone_" .. i] note(m) local c = m.Base.CFrame local low = m.Base.Position.Y - .2 m:PivotTo(F._camp[i] * C(0, .05, 0) * C(m.Base.Position.X, low, m.Base.Position.Z):Inverse() * m:GetPivot()) end end)
try("train", function()
	sit(W.Train.Kunai.Stone.Start, F._kunai[1]) sit(W.Train.ChakraControl.Stone.Start, F._chakra[1]) sit(W.Train.Parkour.Stone.Start, F._park1[1]) sit(W.Train.Parkour.Stone.End, F._park2[1])
	for i, t in W.Train.Kunai.Stone.Targets:GetChildren() do local f = I.target[i + 1] note(t) local d = f:VectorToWorldSpace(V(0, .18, -1)).Unit t.CFrame = CFrame.fromMatrix((f * C(0, 4.3, -.6)).Position, d, d:Cross(Vector3.yAxis).Unit:Cross(d)) end
	for i, r in W.Train.Rock.Stone:GetChildren() do sit(r, F._rock[i] * C(0, -.7, 0)) end
	for i, n in { "EXPTHINGY", "HANDSIGNEXP" } do for _, x in W:GetChildren() do if x.Name == n and (x:GetAttribute("StoneSet") or math.abs(x:GetPivot().X - 14180) < 30) then x:SetAttribute("StoneSet", true) sit(x, F._exp[i] * C(0, -.4, 0)) end end end
end)
try("missions", function()
	local M = W.Missions for i, x in M.Trash.Stone.Dumpsters:GetChildren() do sit(x, F._trash[i]) end for i, x in M.Trash.Stone.Bags:GetChildren() do sit(x, F._bag[i]) end
	for i, x in M.Litter.Stone.Litter:GetChildren() do sit(x, F._lit[i] * C(0, .1, 0)) end sit(M.Supplies.Spawns.Stone.Spawn1, F._sup1[1]) sit(M.Supplies.Spawns.Stone.Spawn2, F._sup2[1]) sit(M.Supplies.Dropoff.Stone.Drop, F._drop[1])
	for i, x in M.Water.Stone.Plants:GetChildren() do local f = F._plant[i] sit(x, f) B.put(K, "planter", f, .92, "Nature") B.put(K, "agave", f * C(4.4, 0, .6), .9, "Nature") B.put(K, "agave", f * C(-4.3, 0, -.5), 1, "Nature") end
end)
try("seat", function() for _, x in W:GetChildren() do if x.Name == "KageChair" and (x:GetAttribute("StoneSet") or math.abs(x:GetPivot().X - 15533) < 30) then x:SetAttribute("StoneSet", true) note(x) local s = x:FindFirstChildWhichIsA("Seat", true) x:PivotTo(hall * C(0, 5.3 - s.Size.Y / 2, 24.5) * s.CFrame:Inverse() * x:GetPivot()) for _, p in x:GetDescendants() do if p:IsA("BasePart") then p.Transparency = 1 p.CanCollide = false end end end end end)
try("travel", function()
	for i, n in { "Leaf", "Sand" } do local a = W.KuraiArrivals[n] note(a) a.CFrame = CFrame.lookAt(B.O + V(-22 + 8 * i, 11, 552), B.O + V(-6 + 2 * i, 11, 470)) end
	local g = W.KuraiTravelGates:FindFirstChild("SandCanyon") or W.KuraiTravelGates.StoneGorge note(g) g.Name = "StoneGorge" g:SetAttribute("To", "Leaf") g:SetAttribute("From", "Stone") g.Size = V(52, 30, 4) g.CFrame = C(B.O + V(0, 22, 614))
	for i, p in W.ClanSpawn:GetChildren() do note(p) local u, v = (i - 1) % 9, (i - 1) // 9 p.CFrame = C(B.O + V((u - 4) * 3.2, 11, 358 + v * 3.2)) end
	local Z = W.Areas.KuraiMapFix_Zones local z = Z:FindFirstChild("Stone") if not z then z = Z["Leaf Village"]:Clone() z.Name = "Stone" z.Parent = Z end z.Size = V(1100, 1, 1500) z.CFrame = C(B.O + V(0, 1200, 60))
end)
try("ladders", function()
	local g = B.folder("Ladders") g:ClearAllChildren() B.folder("Col_Ladders"):ClearAllChildren() local lp = RaycastParams.new() lp.FilterType = Enum.RaycastFilterType.Include lp.FilterDescendantsInstances = { W.KuraiRegions.Stone.Collision }
	for _, f in P.F do if f[1] == "_ladder" then local c = B.at(f[2], f[3], f[4], f[5]) local s = f[3] > 20 and 1.42 or .7 local out = -99 for _, y in { -.6, -2, -4, -7, -11, -16, -21 } do if f[3] + y > -2 then local r = W:Raycast((c * C(0, y, -14)).Position, c.LookVector * -26, lp) if r then out = math.max(out, 14 - r.Distance) end end end
		if out < -9 then out = 0 end local cf = c * C(0, 0, -out - .1) B.put(K, "ladder", cf, s, "Ladders") local t = Instance.new("TrussPart") t.Name = "climb" t.Anchored = true t.Transparency = 1 t.CastShadow = false t.Size = V(2, math.floor((f[3] + 6) / 2) * 2, 2) t.CFrame = cf * C(0, 1 - t.Size.Y / 2 + 1, -.8 * s - .2) t.Parent = B.folder("Col_Ladders") log[#log + 1] = string.format("ladder out %.1f", out) end end
end)
return #rec:GetChildren() .. " recorded; " .. table.concat(log, " | ")
