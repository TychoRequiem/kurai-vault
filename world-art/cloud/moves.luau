-- Cloud Village: moves the working objects of the old map into the village (edit time only). Old places are kept in ServerStorage["KuraiCloudReplaced_2026-12-23"].OldPlaces
local function dist(a, b) return math.sqrt((a[1] - b[1]) ^ 2 + (a[2] - b[2]) ^ 2) end
return function(B, M)
	local L, V, R = B.L, Vector3.new, B.L.region() local O = L.O local W, WS = M.W, workspace local log = {}
	local function yaw(v) return math.deg(math.atan2(-v.X, -v.Z)) end
	local function lookcf(p, d) return CFrame.lookAt(O + p, O + p + d) end
	local function P(n, i) return M.piece("Props", n, i) end
	local function H(n) return M.piece("Buildings", n) end
	local function turn(o, p, f0, d) M.mv(o, p, yaw(d) - yaw(f0)) end
	local function op(q, any) return OverlapParams.new() end
	local ov = OverlapParams.new() ov.FilterType = Enum.RaycastFilterType.Include ov.FilterDescendantsInstances = { R, WS.MineStuff.Cloud, WS.QoL }
	local used = {}
	local function clearSpot(cx, cz, r0, r1, rad, y0) for r = r0, r1, 1.5 do for a = 0, 330, 30 do
		local x, z = cx + r * math.cos(math.rad(a + r * 7)), cz + r * math.sin(math.rad(a + r * 7)) local h = M.ground(x, z, (y0 or 5) + 9) local bad = math.abs(h - (y0 or 5)) > 1.6
		for _, u in used do if (u[1] - x) ^ 2 + (u[2] - z) ^ 2 < (u[3] + rad) ^ 2 then bad = true end end
		if not bad then for _, p in WS:GetPartBoundsInBox(CFrame.new(O + V(x, h + 3.4, z)), V(rad * 2, 5.6, rad * 2), ov) do if p.CanCollide or p.Transparency < 1 then bad = true break end end end
		if not bad then used[#used + 1] = { x, z, rad } return x, h, z end end end log[#log + 1] = ("no spot %d,%d"):format(cx, cz) end
	-- boards
	local mp for _, m in R.Props:GetChildren() do if m.Name == "pavil" then local p = m:GetPivot().Position - O if math.abs(p.X + 44) < 6 and math.abs(p.Z + 146) < 6 then mp = m end end end
	local p = mp:GetPivot().Position - O turn(WS.MissionBoard.Cloud, V(p.X, p.Y + .3, p.Z), V(1, 0, 0), V(12 - p.X, 0, -112 - p.Z))
	turn(WS.TrainingBoard.Cloud, V(-233, M.ground(-233, 195), 195), V(.29, 0, -.96), V(1, 0, .1))
	-- training ground
	local T = WS.Train local S = T.Kunai.Cloud M.mv(S.Start, V(-256, M.ground(-256, 188) + .05, 188)) local i = 0
	for _, t in S:GetChildren() do if t.Name == "Target" then i += 1 local m = P("target", i) M.set(t, m:GetPivot() * CFrame.new(0, 4.6, -.6) * CFrame.Angles(0, math.rad(90), 0)) end end
	M.mv(T.ChakraControl.Cloud.Start, V(-262, M.ground(-262, 100), 100)) M.mv(T.Parkour.Cloud.Start, V(-238, M.ground(-238, 170), 170)) M.mv(T.Parkour.Cloud.End, V(-296, 28.2, -92))
	local RP = { { -290, 152 }, { -312, 158 }, { -296, 222 }, { -276, 224 } } i = 0
	for _, s in T.Rock.Cloud:GetChildren() do if s.Name == "Start" then i += 1 local q = RP[i] local list = { s } for _, d in s:GetDescendants() do if d:IsA("BasePart") then list[#list + 1] = d end end for _, d in T.Rock.Cloud:GetChildren() do if d ~= s and d:IsA("BasePart") and d.Name ~= "Start" and (d.Position - s.Position).Magnitude < 8 then list[#list + 1] = d end end
		local lo = 1e9 for _, d in list do lo = math.min(lo, (M.aabb(d)).Y) end local dv = O + V(q[1], M.ground(q[1], q[2]) - .35, q[2]) - V(s.Position.X, s.Position.Y - s.Size.Y / 2, s.Position.Z) if not s:GetAttribute("KC_moved") then for _, d in list do local c = d.CFrame + dv M.remember(d) d.CFrame = c end end end end
	-- ore field, furnace, benches
	local MS, C = WS.MineStuff.Mist, WS.MineStuff.Cloud
	local function take(o, par) M.remember(o) o.Parent = par end
	for n = 1, 3 do for _, o in MS.Ores[tostring(n)]:GetChildren() do take(o, C.Ores[tostring(n)]) end end
	local loose, k = {}, 0 for _, o in WS:GetChildren() do if (o.Name == "Coal" or o.Name == "Iron") and (o.Position - V(7080, 526, -1550)).Magnitude < 90 then loose[#loose + 1] = o end end table.sort(loose, function(a, b) return a.Name < b.Name end) for q, o in loose do take(o, C.Ores[tostring((q - 1) % 3 + 1)]) end
	local spots = {} for a = 0, 345, 15 do for _, r in { 26, 14 } do spots[#spots + 1] = { 232 + r * math.cos(math.rad(a + (r == 14 and 8 or 0))), -268 + r * math.sin(math.rad(a + (r == 14 and 8 or 0))) } end end
	local ores = {} for n = 1, 3 do for _, o in C.Ores[tostring(n)]:GetChildren() do ores[#ores + 1] = o end end local put = {}
	for q, o in ores do local best, bd for _, s in spots do local d = 1e9 for _, u in put do d = math.min(d, dist(u, s)) end for _, tn in { P("oretools", 1), P("oretools", 2) } do local c = tn:GetPivot().Position - O d = math.min(d, dist({ c.X, c.Z }, s) - 3) end d = math.min(d, dist({ 217, -249 }, s) - 6, dist({ 236, -236 }, s) - 2) if not bd or d > bd then bd = d best = s end end put[#put + 1] = best M.mv(o, V(best[1], M.ground(best[1], best[2]) - .5, best[2]), q * 77) end
	for _, f in MS.Furnaces:GetChildren() do local d0 = f.Display.Position - f.Furnace.Position take(f, C.Furnaces) turn(f, V(236, M.ground(236, -238) - .05, -238), V(d0.X, 0, d0.Z), V(-4, 0, -30)) end
	for _, f in MS.Pickaxes:GetChildren() do take(f, C.Pickaxes) f.CFrame = W(P("oretools", 1), 0, 0, 3.5) end
	local order, n = { "Kunai", "Kunais", "Shurikens", "Katana", "Explosive Kunais" }, 0
	for _, nm in order do local o = MS.Craft:FindFirstChild(nm) or C.Craft:FindFirstChild(nm) if o then n += 1 take(o, C.Craft) o.CFrame = W(P("craftb", math.ceil(n / 2)), n % 2 == 1 and -2.1 or 2.1, -.55, 3.17) end end
	local so = MS.Craft:FindFirstChild("Sell Ore") or C.Craft:FindFirstChild("Sell Ore") take(so, C.Craft) M.set(so, W(P("oretools", 2), 0, 0, 3.12) * (so:GetPivot():ToObjectSpace((so:FindFirstChild("Head") or so:FindFirstChildWhichIsA("BasePart", true)).CFrame)):Inverse())
	-- counters: Blender coordinates of the piece, flat plates
	local SH = WS.Shops.Cloud local function plate(nm, m, x, y, z, a) local o = SH:FindFirstChild(nm) if not o then log[#log + 1] = "no " .. nm return end M.set(o, W(m, x, y, z, a)) end
	local function front(nm, m, x) local o = SH:FindFirstChild(nm) M.set(o, W(m, x, -2.56, 1.75, 270) * CFrame.Angles(math.rad(-90), 0, 0)) end -- hangs on the front board of a stall
	local sh, tea, lt = H("shop"), H("tea"), H("lordtower")
	for q, nm in { "Katana", "Flak", "Weighted Gear" } do local a = ({ -62, -22, 18 })[q] plate(nm, sh, -7.5 + 6.5 * math.cos(math.rad(a)), 4.5 + 6.5 * math.sin(math.rad(a)), 4.63, a) end
	plate("Pouch Upgrade 1", sh, -11.4, -8.2, 3.95, 270) plate("Pouch Upgrade 2", sh, -7.4, -8.2, 3.95, 270) plate("Pouch Upgrade 3", sh, 6.7, 11.3, 4.55, 270) plate("Pouch Upgrade 4", sh, 10.9, 11.3, 4.55, 270)
	for q, nm in { "Ramen", "Dango", "Onigiri" } do local a = ({ 270, 150, 30 })[q] plate(nm, tea, 4.5 * math.cos(math.rad(a)), 4.5 * math.sin(math.rad(a)), 4.92, a) end
	front("Kunai", P("stall_c", 1), -2.15) front("Kunais", P("stall_c", 1), 2.15) front("Shurikens", P("stall_c", 2), -2.15) front("Chakra Paper", P("stall_c", 2), 2.15) front("Fishing Rod", P("stall_a", 1), 0)
	for q, nm in { "Empty Eight Triagrams Seal", "Empty Monkey Seal", "Empty Iron Armor Seal", "Spoon" } do local a = 45 + 90 * q plate(nm, lt, 3.6 * math.cos(math.rad(a)), 3.6 * math.sin(math.rad(a)), 55.1, a) end
	i = 0 local hb = {} for _, o in WS:GetChildren() do if o.Name:find("Headband:") and ((o:GetPivot().Position - V(7281, 508, -2219)).Magnitude < 60 or o:GetAttribute("KC_moved")) then hb[#hb + 1] = o end end for q, o in hb do local h = o:FindFirstChildWhichIsA("BasePart", true) M.set(o, W(sh, -14.2 + 1.9 * (q - 1), 12, 1, 270) * o:GetPivot():ToObjectSpace(h.CFrame):Inverse()) end M.hb = hb
	-- seat, barber, kitchen, fire
	local kc for _, c in WS:GetChildren() do if c.Name == "KageChair" and ((c:GetPivot().Position - V(6043, 1223, -1725)).Magnitude < 20 or c:GetAttribute("KC_moved")) then kc = c end end
	local st = B.D.K.lordtower.a.seat[1] M.set(kc, W(lt, st[1], st[2], st[3], 270) * kc:GetPivot():ToObjectSpace(kc.Seat.CFrame):Inverse()) for _, d in kc:GetDescendants() do if d:IsA("BasePart") and d.Name ~= "Seat" then if d:GetAttribute("OldTransparency") == nil then d:SetAttribute("OldTransparency", d.Transparency) end d.Transparency = 1 d.CanCollide = false d.CanQuery = false end end
	local hc for _, c in WS.KuraiOldFunctional:GetChildren() do if c.Name == "HAIRCUT" and ((c:GetPivot().Position - V(7994, 533, -2487)).Magnitude < 20 or c:GetAttribute("KC_moved")) then hc = c end end
	M.set(hc, W(P("barberset"), 0, -3.95, 3.0, 270) * hc:GetPivot():ToObjectSpace(hc.Head.CFrame):Inverse())
	local kp for _, m in R.Props:GetChildren() do if m.Name == "pavil" then local c = m:GetPivot().Position - O if math.abs(c.X - 232) < 8 and math.abs(c.Z - 262) < 8 then kp = m end end end M.kp = kp
	local kit = WS.PublicKitchens.Kitchen local f0 = kit.primpart.CFrame.LookVector local c = kp:GetPivot().Position - O local d = kp:GetPivot().LookVector turn(kit, V(c.X, c.Y + .34, c.Z), f0, M.kitflip and -d or d)
	local x, y, z = clearSpot(232, 262, 17, 26, 5) if x then M.mv(WS.QoL.Campfires.Campfire_Cloud_1, V(x, y - .1, z)) end
	-- mission spots
	local Q = WS.Missions local back = {} for q, h in B.D.B do if #h[1] < 6 and h[3] == 5 then local a = math.rad(h[5]) local dep = 22 back[#back + 1] = { h[2] + math.sin(a) * dep, h[4] + math.cos(a) * dep } end end -- cans and bags stand behind the houses
	i = 0 for _, l in { Q.Trash.Cloud.Dumpsters, Q.Trash.Cloud.Bags } do for q, o in l:GetChildren() do i += 1 local g = back[(i * 5) % #back + 1] x, y, z = clearSpot(g[1], g[2], 0, 24, 2.6) if x then M.mv(o, V(x, y - .05, z), q * 40) end end end
	for q, o in Q.Litter.Cloud.Litter:GetChildren() do local g = ({ { -20, 224 }, { 6, 246 }, { 0, -104 }, { 24, -122 } })[(q - 1) % 4 + 1] M.mv(o, V(g[1], M.ground(g[1], g[2], 12) + .12, g[2])) end
	local beds = {} for _, m in R.Props:GetChildren() do if m.Name == "flowerbox" or m.Name == "planter" then beds[#beds + 1] = m end end for q, o in Q.Water.Cloud.Plants:GetChildren() do local m = beds[math.floor((q - 1) * #beds / 8) + 1] local c1 = m:GetPivot().Position - O M.mv(o, V(c1.X, c1.Y + 1.2, c1.Z), select(2, m:GetPivot():ToOrientation()) and math.deg(select(2, m:GetPivot():ToOrientation())) or 0) end
	return log
end
