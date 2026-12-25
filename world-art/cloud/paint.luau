-- Cloud Village: paints the ground (edit time only): no grass under houses, trodden earth from every door to the street
return function(B)
	local O, T, M = B.L.O, workspace.Terrain, Enum.Material local D = B.D local n = 0
	local x0, x1, z0, z1 = math.floor((O.X - 380) / 4) * 4, math.floor((O.X + 372) / 4) * 4, math.floor((O.Z - 330) / 4) * 4, math.floor((O.Z + 360) / 4) * 4
	local bx = 128 local r = Random.new(3) local grass = { [M.Grass] = true, [M.LeafyGrass] = true }
	local function inside(x, z, q) local c, k = false, #q - 1 local j = k - 1 for i = 1, k, 2 do if (q[i + 1] > z) ~= (q[j + 1] > z) and x < (q[j] - q[i]) * (z - q[i + 1]) / (q[j + 1] - q[i + 1]) + q[i] then c = not c end j = i end return c end
	local function seg(x, z, s) local dx, dz = s[3] - s[1], s[4] - s[2] local t = math.clamp(((x - s[1]) * dx + (z - s[2]) * dz) / (dx * dx + dz * dz + 1e-6), 0, 1) return math.sqrt((x - s[1] - t * dx) ^ 2 + (z - s[2] - t * dz) ^ 2) end
	for X = x0, x1 - 1, bx do for Z = z0, z1 - 1, bx do
		local reg = Region3.new(Vector3.new(X, O.Y - 8, Z), Vector3.new(X + bx, O.Y + 56, Z + bx)) local m, o = T:ReadVoxels(reg, 4) local ch = false
		for i = 1, #m do for k = 1, #m[1][1] do
			local x, z = X + i * 4 - 2 - O.X, Z + k * 4 - 2 - O.Z local y
			for _, q in D.Z do if math.abs(x - q[1]) < 90 and math.abs(z - q[2]) < 90 and inside(x, z, q) then y = q[#q] break end end
			if not y then for _, s in D.W do if seg(x, z, s) < s[6] + r:NextNumber(-.3, .7) then y = s[5] break end end end
			if y then for j = 1, #m[1] do local h = O.Y - 8 + j * 4 - 2 - O.Y if math.abs(h - y) < 9 and grass[m[i][j][k]] then m[i][j][k] = M.Ground ch = true n += 1 end end end
		end end
		if ch then T:WriteVoxels(reg, 4, m, o) end task.wait()
	end end
	-- the lawn on the small pillars reaches under the stone ring (no gap to look through)
	for _, q in {{90,{119.7,-213.9,120.2,-220.8,123.1,-227.8,129.9,-233.5,134.9,-235.4,143.4,-235.6,149.7,-234.1,156.7,-228.1,160.0,-222.4,160.3,-214.3,160.4,-209.0,155.4,-200.1,151.4,-197.1,143.4,-194.7,136.1,-194.6,128.7,-196.9,124.0,-201.4,120.2,-208.5}},{86,{-189.2,-273.2,-190.0,-281.2,-189.1,-287.5,-186.1,-293.3,-181.9,-298.8,-175.8,-302.9,-167.6,-304.9,-162.2,-304.8,-154.6,-303.0,-147.6,-298.4,-144.2,-294.2,-140.5,-286.1,-139.9,-280.9,-140.8,-274.1,-143.4,-267.1,-149.3,-260.7,-154.8,-257.1,-161.5,-255.3,-167.8,-255.1,-175.7,-257.2,-181.5,-260.7,-186.3,-266.5}},{84,{277.1,-89.1,277.7,-96.8,281.4,-105.1,284.6,-109.6,292.1,-114.8,298.1,-117.2,306.3,-118.3,311.9,-117.1,319.4,-114.1,325.2,-109.6,329.5,-103.9,332.6,-96.0,332.9,-90.0,332.5,-83.9,329.9,-77.1,325.6,-70.7,318.4,-65.0,313.3,-63.0,304.1,-61.9,297.4,-63.2,291.6,-65.2,285.9,-69.6,281.5,-74.8,278.0,-82.3}},{36,{-81.5,38.4,-82.6,30.0,-82.2,23.0,-78.3,15.3,-71.4,9.9,-63.3,7.5,-56.4,7.7,-47.3,10.7,-43.0,13.7,-38.4,23.7,-37.4,28.9,-38.8,37.7,-43.0,45.6,-48.8,50.6,-57.4,52.6,-64.3,52.7,-70.9,50.1,-77.3,46.1}}} do
		local P = q[2] local cx, cz = 0, 0 for i = 1, #P, 2 do cx += P[i] * 2 / #P cz += P[i + 1] * 2 / #P end
		local function f(v) return math.floor(v / 4) * 4 end
		local lo = Vector3.new(f(O.X + cx - 36), f(O.Y + q[1] - 14), f(O.Z + cz - 36)) local reg = Region3.new(lo, lo + Vector3.new(76, 20, 76)) local m, o = T:ReadVoxels(reg, 4) local c = 10
		for i = 1, #m do for k = 1, #m[1][1] do local x, z = lo.X + i * 4 - 2 - O.X, lo.Z + k * 4 - 2 - O.Z
			local ins, d, j = false, 1e9, #P - 1 for a = 1, #P, 2 do local ax, az, bx, bz = P[a], P[a + 1], P[j], P[j + 1] if (az > z) ~= (bz > z) and x < (bx - ax) * (z - az) / (bz - az) + ax then ins = not ins end d = math.min(d, seg(x, z, { ax, az, bx, bz })) j = a end
			for h = 2, #m[1] do local low = lo.Y + h * 4 - O.Y < q[1] - 2.5 local w = ins and math.clamp((d - (low and 5 or .2)) / 2.4, 0, 1) or 0 local want = o[c][h][c] * w if w == 0 or want < .01 then m[i][h][k] = M.Air o[i][h][k] = 0 elseif want > o[i][h][k] + .01 or low then o[i][h][k] = want if m[i][h][k] == M.Air then m[i][h][k] = m[c][h][c] end end end
		end end
		T:WriteVoxels(reg, 4, m, o)
	end
	-- the pass: the earth behind the rock faces is cut down, so that rock and not bare slope is seen
	local road = {{-18.2,325.0},{-20.0,345.0},{-19.4,365.2},{-18.4,385.4},{-21.3,404.7},{-29.7,423.1},{-39.8,441.0},{-48.0,460.2},{-55.1,480.7},{-60.0,500.0},{-61.0,523.1},{-60.0,540.0},{-60.0,540.0},{-60,600}}
	for zz = 344, 592, 64 do
		local lo = Vector3.new(math.floor((O.X - 150) / 4) * 4, O.Y - 8, math.floor((O.Z + zz) / 4) * 4) local reg = Region3.new(lo, lo + Vector3.new(220, 112, 64)) local m, o = T:ReadVoxels(reg, 4)
		for i = 1, #m do for k = 1, #m[1][1] do local x, z = lo.X + i * 4 - 2 - O.X, lo.Z + k * 4 - 2 - O.Z local d = 1e9 for a = 1, #road - 1 do d = math.min(d, seg(x, z, { road[a][1], road[a][2], road[a + 1][1], road[a + 1][2] })) end
			if z > 352 and d > 13 and d < 80 then local cap = 8 + (d - 13) * .3 + math.max(0, d - 44) * 3 + math.max(0, 366 - z) * 2 for h = 1, #m[1] do local w = math.clamp((cap - (-8 + (h - 1) * 4)) / 4, 0, 1) if o[i][h][k] > w then o[i][h][k] = w if w == 0 then m[i][h][k] = M.Air end end end end
		end end
		T:WriteVoxels(reg, 4, m, o) task.wait()
	end
	return n
end