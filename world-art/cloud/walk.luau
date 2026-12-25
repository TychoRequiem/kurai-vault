-- Cloud Village walk check (edit time only): layered grid, walk = steps up to 2.4, drops and jumps (6) one way
return function(L, goals, start, step)
	local G = step or 4 local X0, Z0, N = -452, -452, math.floor(1010 / G) local O = L.O local V = Vector3.new
	local rp = RaycastParams.new() rp.FilterType = Enum.RaycastFilterType.Include rp.RespectCanCollide = true rp.FilterDescendantsInstances = { workspace.Terrain, L.region(), workspace.Shops.Cloud, workspace.MissionBoard.Cloud, workspace.TrainingBoard.Cloud, workspace.Train, workspace.MineStuff.Cloud, workspace.PublicKitchens, workspace.QoL }
	local cells, nodes, n0 = {}, {}, 0
	for i = 0, N do for j = 0, N do
		local x, z = X0 + i * G, Z0 + j * G local y = 330 local list = {}
		for _ = 1, 9 do
			local r = workspace:Raycast(O + V(x, y, z), V(0, -(y + 30), 0), rp) if not r then break end
			local h = r.Position.Y - O.Y local ok = r.Normal.Y > .62
			if ok and h > -28 then
				local wet = false if h < -.6 and r.Instance:IsA("Terrain") then h = -.6 wet = true end
				local up = workspace:Raycast(O + V(x, h + .3, z), V(0, 5.2, 0), rp)
				if not up then nodes[#nodes + 1] = { x, h, z, i, j, wet } list[#list + 1] = #nodes end
			end
			y = r.Position.Y - O.Y - (r.Instance:IsA("Terrain") and 400 or 1.2) if y < -28 then break end
		end
		cells[i * 1000 + j] = list n0 += 1 if n0 % 1500 == 0 then task.wait() end
	end end
	-- edges: E[a] walk both ways, D[a] one way (drop or jump)
	local E, D, RD = table.create(#nodes), {}, {}
	local function clear(a, b, h) local p = O + V(a[1], h, a[3]) local d = V(b[1] - a[1], 0, b[3] - a[3]) return not workspace:Raycast(p, d, rp) and not workspace:Raycast(O + V(b[1], h, b[3]), -d, rp) end
	for a, p in nodes do
		E[a] = E[a] or {}
		for _, q in { { 1, 0 }, { 0, 1 }, { 1, 1 }, { 1, -1 }, { -1, 0 }, { 0, -1 }, { -1, -1 }, { -1, 1 } } do
			for _, b in cells[(p[4] + q[1]) * 1000 + p[5] + q[2]] or {} do
				local t = nodes[b] local dh = t[2] - p[2] local lim = G * .9 * math.sqrt(q[1] * q[1] + q[2] * q[2]) + .6
				if math.abs(dh) <= math.min(lim, G <= 2 and 2.4 or 3.6) and not (t[6] ~= p[6] and math.abs(dh) > 2.6) then if b > a then local h = math.max(p[2], t[2]) if clear(p, t, h + 1.3) and clear(p, t, h + 4) then E[a][#E[a] + 1] = b E[b] = E[b] or {} E[b][#E[b] + 1] = a end end
				elseif dh < 0 or dh <= 6.2 then local h = math.max(p[2], t[2]) local lo, w = dh < 0 and t or p, dh < 0 and t or p local v = workspace:Raycast(O + V(w[1], h + 1, w[3]), V(0, -math.max(.1, h - lo[2] - .4), 0), rp) if clear(p, t, h + 1.6) and clear(p, t, h + 4) and not v then D[a] = D[a] or {} D[a][#D[a] + 1] = b RD[b] = RD[b] or {} RD[b][#RD[b] + 1] = a end end
			end
		end
		if a % 1500 == 0 then task.wait() end
	end
	local function near(g, rad) local best, bd = nil, rad or 9 for a, p in nodes do local d = math.sqrt((p[1] - g[1]) ^ 2 + (p[3] - g[3]) ^ 2 + (2 * (p[2] - g[2])) ^ 2) if d < bd then bd = d best = a end end return best end
	local s = near(start, 14) local W = { [s] = true } local Q = { s } local h = 1
	while h <= #Q do for _, b in E[Q[h]] do if not W[b] then W[b] = true Q[#Q + 1] = b end end h += 1 end
	local walk = #Q
	local F = table.clone(W) local Q2 = table.clone(Q) h = 1
	while h <= #Q2 do local a = Q2[h] for _, t in { E[a], D[a] or {} } do for _, b in t do if not F[b] then F[b] = true Q2[#Q2 + 1] = b end end end h += 1 end
	local R = table.clone(W) local Q3 = table.clone(Q) h = 1
	while h <= #Q3 do local a = Q3[h] for _, t in { E[a], RD[a] or {} } do for _, b in t do if not R[b] then R[b] = true Q3[#Q3 + 1] = b end end end h += 1 end
	-- a place counts as stuck only when it is really free: not inside a solid part or below the ground surface
	local probe = Instance.new("Part") probe.Anchored = true probe.CanCollide = false probe.Size = Vector3.new(1.2, 3.4, 1.2) probe.Transparency = 1 probe.Parent = workspace.Terrain.Parent
	local op = OverlapParams.new() op.FilterType = Enum.RaycastFilterType.Include op.FilterDescendantsInstances = rp.FilterDescendantsInstances op.RespectCanCollide = true
	local tp = RaycastParams.new() tp.FilterType = Enum.RaycastFilterType.Include tp.FilterDescendantsInstances = { workspace.Terrain }
	local stuck = {} for a in F do if not R[a] then local p = nodes[a] local t = workspace:Raycast(O + V(p[1], 330, p[3]), V(0, -400, 0), tp) probe.CFrame = CFrame.new(O + V(p[1], p[2] + 2.4, p[3]))
		if not (t and t.Position.Y - O.Y > p[2] + 1.2) and #workspace:GetPartsInPart(probe, op) == 0 then stuck[#stuck + 1] = p end end end probe:Destroy()
	local miss = {} for n, g in goals do local ok = false for a, p in nodes do if W[a] and math.abs(p[2] - g[2]) < 4.5 and (p[1] - g[1]) ^ 2 + (p[3] - g[3]) ^ 2 < (g[4] or 9) ^ 2 then ok = true break end end if not ok then miss[#miss + 1] = n end end
	return { nodes = nodes, W = W, F = F, walk = walk, fall = #Q2, stuck = stuck, miss = miss }
end
