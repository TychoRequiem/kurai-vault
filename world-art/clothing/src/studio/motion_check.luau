-- KuraiCloth 2026-12-24: motion check for clothing, for the editor (no playtest). Copy in Studio: KuraiCombatOld.KuraiClothTool_Motion. May be deleted.
-- Use:  local M = loadstring(game.ServerStorage.KuraiCombatOld.KuraiClothTool_Motion.Source)()
--       print(M.Check(rig))                 rig = a dressed test figure (KuraiClothTool_Figure + Wardrobe.Put): measures every clip of M.Clips
--       M.Pose(rig, "sprint", 0.4)          puts the figure at 40% of a clip; M.Pose(rig) = standing
-- Measured: points on arms, legs and torso that the outfit covers while standing (and everything between them and the joint, with the top of the limb).
--   "skin" = such a point can be seen and the drawn shirt / trousers are clear there: always a fault.
--   "flat" = it can be seen, but the drawn layer has cloth there: a sliver of the same colour, only a fault when it is large.
local M = {}
local D = game.ReplicatedStorage.DefaultAnims
local ACP, AS = game:GetService("AnimationClipProvider"), game:GetService("AssetService")
-- ids: StarterCharacterScripts.Animate.R6 (movement), DamageService (hits, blocks), DefaultAnims (fighting)
M.Clips = {
	{ "idle", 139911171538678 }, { "combatidle", 123319278338296 }, { "walk", 127345164058879 }, { "walkback", 74861537591584 }, { "walkleft", 96191550345274 }, { "walkright", 115818434343823 },
	{ "sprint", "Run" }, { "swordrun", "SwordRun" }, { "jump", 70369139763525 }, { "treejump", "TreeJump" }, { "fall", 106494178352219 }, { "climb", 127817746939382 }, { "swim", 118869936149696 }, { "land", "Land" }, { "longland", "LongLand" },
	{ "dashW", "DashW" }, { "dashA", "DashA" }, { "dashD", "DashD" }, { "dashS", "DashS" }, { "dodge", "Dodge2" }, { "slide", 18522310024 },
	{ "sit", 86574678730753 }, { "sitlong", "Sit" }, { "crouch", "Crouch" }, { "block1", 119962265494242 }, { "block2", 126198130838978 }, { "katanablock", "KatanaBlock" },
	{ "fist0", "StrongFist0" }, { "fist1", "StrongFist1" }, { "fist2", "StrongFist2" }, { "fist3", "StrongFist3" }, { "fist4", "StrongFist4" }, { "kick1", "Kick1" }, { "kick3", "Kick3" }, { "launchkick", "KLaunchKick" }, { "sweep", "KSweep" },
	{ "air0", "StrongAir0" }, { "air2", "StrongAir2" }, { "air4", "StrongAir4" }, { "katana0", "Katana0" }, { "katana2", "Katana2" }, { "katana4", "Katana4" }, { "katanaair", "KatanaAir2" },
	{ "breathhand", "BreathAnimHand" }, { "sign1", "KSign1" }, { "sign4", "KSign4" }, { "summon", "Summoning" },
	{ "stun1", 92080994483252 }, { "stun3", 79033707670583 }, { "fling", 132547909214472 }, { "lie", "Lie" }, { "recoil", "Recoil" },
}
local tracks = {}
-- { Joint name = { { time, CFrame } } }, length
function M.Load(name)
	if tracks[name] then return tracks[name] end
	local id
	for _, c in M.Clips do if c[1] == name then id = c[2] end end
	id = id or name
	id = type(id) == "number" and "rbxassetid://" .. id or D[id].AnimationId
	local seq = ACP:GetAnimationClipAsync(id)
	local t = { Length = 0, Joints = {} }
	if seq:IsA("KeyframeSequence") then
		local keys = seq:GetKeyframes()
		table.sort(keys, function(a, b) return a.Time < b.Time end)
		for _, k in keys do
			t.Length = math.max(t.Length, k.Time)
			for _, p in k:GetDescendants() do
				if p:IsA("Pose") and p.Weight > 0 then
					t.Joints[p.Name] = t.Joints[p.Name] or {}
					table.insert(t.Joints[p.Name], { k.Time, p.CFrame })
				end
			end
		end
	else
		t.Curve = seq.ClassName
	end
	tracks[name] = t
	return t
end
local function at(list, time)
	local last = list[1]
	for _, k in list do
		if k[1] >= time then
			local span = k[1] - last[1]
			return span > 0 and last[2]:Lerp(k[2], (time - last[1]) / span) or k[2]
		end
		last = k
	end
	return last[2]
end
local base = game.ServerScriptService.PlayerInteraction.KuraiCreator.Rig
-- fraction 0..1 of the clip; no name = standing. Transform does not move anything in the editor, so the turn goes into C0.
function M.Pose(rig, name, fraction)
	local clip = name and M.Load(name)
	for _, j in rig:GetDescendants() do
		if j:IsA("Motor6D") and j.Part1 then
			local from = base:FindFirstChild(j.Parent.Name) and base[j.Parent.Name]:FindFirstChild(j.Name)
			local list = clip and clip.Joints[j.Part1.Name]
			if from then j.C0 = from.C0 * (list and at(list, fraction * clip.Length) or CFrame.identity) end
		end
	end
	local face, hair, head = rig:FindFirstChild("Fake") and rig.Fake:FindFirstChild("Head"), rig:FindFirstChild("TestHair"), rig.Head
	if hair and not hair:GetAttribute("On") then hair:SetAttribute("On", face.CFrame:ToObjectSpace(hair.CFrame)) end
	if face then face.CFrame = head.CFrame end
	if hair then hair.CFrame = head.CFrame * hair:GetAttribute("On") end
end
-- the moments that are looked at: five even ones and the one with the widest legs
function M.Moments(name)
	local clip, list = M.Load(name), { 0, .2, .4, .6, .8 }
	local best, when = -1, 1
	for _, leg in { "Right Leg", "Left Leg" } do
		for _, k in clip.Joints[leg] or {} do
			local _, a = k[2]:ToAxisAngle()
			if math.abs(a) > best and clip.Length > 0 then best, when = math.abs(a), k[1] / clip.Length end
		end
	end
	table.insert(list, when)
	return list
end

---------------------------------------------------------------- measuring
local SIZE = { Torso = Vector3.new(2, 2, 1) }
local LIMBS = { "Torso", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }
local FACE = { R = { "x", 1 }, L = { "x", -1 }, F = { "z", -1 }, B = { "z", 1 }, U = { "y", 1 }, D = { "y", -1 } }
local MAP = {
	Torso = { R = { 165, 74, 64, 128 }, F = { 231, 74, 128, 128 }, L = { 361, 74, 64, 128 }, B = { 427, 74, 128, 128 }, U = { 231, 8, 128, 64 }, D = { 231, 204, 128, 64 } },
	Right = { L = { 19, 355, 64, 128 }, B = { 85, 355, 64, 128 }, R = { 151, 355, 64, 128 }, F = { 217, 355, 64, 128 }, U = { 217, 289, 64, 64 }, D = { 217, 485, 64, 64 } },
	Left = { F = { 308, 355, 64, 128 }, L = { 374, 355, 64, 128 }, B = { 440, 355, 64, 128 }, R = { 506, 355, 64, 128 }, U = { 308, 289, 64, 64 }, D = { 308, 485, 64, 64 } },
}
local images, meshes = {}, {}
local function picture(id)
	if id == "" then return nil end
	if images[id] == nil then
		local ok, im = pcall(function() return AS:CreateEditableImageAsync(Content.fromUri(id)) end)
		images[id] = ok and im and { im.Size, im:ReadPixelsBuffer(Vector2.zero, im.Size) } or false
		if ok and im then im:Destroy() end
	end
	return images[id]
end
local function clear(id, limb, face, u, v)
	local im = picture(id)
	if not im then return true end
	local m = (MAP[limb] or MAP[string.match(limb, "^%a+")])[face]
	local x = math.clamp(math.floor((m[1] + u * m[3]) / 585 * im[1].X), 0, im[1].X - 1)
	local y = math.clamp(math.floor((m[2] + v * m[4]) / 559 * im[1].Y), 0, im[1].Y - 1)
	return buffer.readu8(im[2], (y * im[1].X + x) * 4 + 3) < 90
end
local function meshOf(id)
	if meshes[id] == nil then
		local ok, e = pcall(function() return AS:CreateEditableMeshAsync(Content.fromUri(id)) end)
		meshes[id] = ok and { Mesh = e, Normal = {} } or false
		if not ok then warn("no mesh " .. id .. ": " .. tostring(e)) end
	end
	return meshes[id]
end
local function normal(m, face)
	local n = m.Normal[face]
	if not n then
		local v = m.Mesh:GetFaceVertices(face)
		local a, b, c = m.Mesh:GetPosition(v[1]), m.Mesh:GetPosition(v[2]), m.Mesh:GetPosition(v[3])
		n = (b - a):Cross(c - a)
		m.Normal[face] = n
	end
	return n
end
function M.Worn(rig)
	local list = {}
	for _, a in rig:GetChildren() do
		local h = a:IsA("Accessory") and a:FindFirstChild("Handle")
		if h and h:IsA("MeshPart") and a:GetAttribute("Limb") and a:GetAttribute("Limb") ~= "Head" then
			local m = meshOf(h.MeshId)
			if m then table.insert(list, { Name = a.Name, Handle = h, M = m, Scale = h.MeshSize / h.Size, Half = h.Size / 2, Both = h.DoubleSided }) end
		end
	end
	return list
end
local function slab(o, d, half)
	local t0, t1 = 0, math.huge
	for _, k in { "X", "Y", "Z" } do
		local oo, dd, h = o[k], d[k], half[k]
		if math.abs(dd) < 1e-6 then
			if math.abs(oo) > h then return nil end
		else
			local a, b = (-h - oo) / dd, (h - oo) / dd
			if a > b then a, b = b, a end
			t0, t1 = math.max(t0, a), math.min(t1, b)
			if t0 > t1 then return nil end
		end
	end
	return t0, t1
end
-- is somebody who looks along -dir at this point stopped by cloth or by the body?
local function covered(p, dir, worn, body, own)
	for _, b in body do
		if b ~= own then
			local o, d = b.CFrame:PointToObjectSpace(p), b.CFrame:VectorToObjectSpace(dir)
			if slab(o, d, b.Size / 2) then return true end
		end
	end
	for _, w in worn do
		local cf = w.Handle.CFrame
		local o, d = cf:PointToObjectSpace(p), cf:VectorToObjectSpace(dir)
		if slab(o, d, w.Half) then
			o, d = o * w.Scale, d * w.Scale
			for _ = 1, 4 do
				local face, hit = w.M.Mesh:RaycastLocal(o, d * 6)
				if not face then break end
				if w.Both or normal(w.M, face):Dot(d) > 0 then return true end -- the outside looks at the viewer; the back of a face is not drawn
				o = hit + d * .004
			end
		end
	end
	return false
end
local function points(limb)
	local half, list = (SIZE[limb] or Vector3.new(1, 2, 1)) / 2, {}
	for face, f in FACE do
		if face ~= "D" or limb == "Torso" then
			local wide, tall = (f[1] == "x" and 4 or limb == "Torso" and 8 or 4), (f[1] == "y" and 4 or 16)
			for i = 1, wide do for j = 1, tall do
				local u, v = (i - .5) / wide, (j - .5) / tall
				local p, n
				if f[1] == "x" then p, n = Vector3.new(f[2] * half.X, half.Y - v * 2 * half.Y, f[2] * (half.Z - u * 2 * half.Z)), Vector3.new(f[2], 0, 0)
				elseif f[1] == "z" then p, n = Vector3.new(-f[2] * (half.X - u * 2 * half.X), half.Y - v * 2 * half.Y, f[2] * half.Z), Vector3.new(0, 0, f[2])
				else p, n = Vector3.new(half.X - u * 2 * half.X, f[2] * half.Y, f[2] * (half.Z - v * 2 * half.Z)), Vector3.new(0, f[2], 0) end
				table.insert(list, { P = p, N = n, Face = face, U = u, V = v, Row = f[1] == "y" and (face == "U" and 0 or 17) or j })
			end end
		end
	end
	return list
end
-- skin that shows while standing is meant to show (a neck opening)
function M.Rest(rig, need, worn, body)
	for l, list in need do
		local part = rig[l]
		for i = #list, 1, -1 do
			local q = list[i]
			local n = part.CFrame:VectorToWorldSpace(q.N)
			if q.Skin and not covered(part.CFrame:PointToWorldSpace(q.P) + n * .004, n, worn, body, part) then table.remove(list, i) end
		end
	end
end
-- which points the outfit covers: a row that is closed while standing, and the end of the limb next to it
function M.Need(rig)
	M.Pose(rig)
	local worn, body, need = M.Worn(rig), {}, {}
	for _, l in LIMBS do table.insert(body, rig[l]) end
	local shirt, pants = rig:FindFirstChildOfClass("Shirt"), rig:FindFirstChildOfClass("Pants")
	for _, l in LIMBS do
		local part, list, row = rig[l], points(l), {}
		local scale = part.Size / (SIZE[l] or Vector3.new(1, 2, 1))
		local mine = {}
		for _, w in worn do table.insert(mine, w) end
		for _, q in list do
			q.P *= scale
			local face = q.Face
			local seen = (face == "F" or face == "B" or l ~= "Torso" and face == string.sub(l, 1, 1)) -- the sides you see while standing
			if seen then
				local r = row[q.Row] or { 0, 0 }
				row[q.Row] = r
				r[1] += 1
				if covered(part.CFrame:PointToWorldSpace(q.P + q.N * .004), part.CFrame:VectorToWorldSpace(q.N), mine, {}, nil) then r[2] += 1 end
			end
			q.Skin = (not shirt or l:find("Leg") or clear(shirt.ShirtTemplate, l, face, q.U, q.V)) and (not pants or l:find("Arm") or clear(pants.PantsTemplate, l, face, q.U, q.V))
		end
		local ok = {}
		for j = 1, 16 do ok[j] = row[j] and row[j][2] / row[j][1] > .85 end
		ok[0], ok[17] = ok[1] and l ~= "Torso", ok[16] and l == "Torso"
		if l:find("Leg") then for j = 1, 5 do if ok[j] then for i = 0, j do ok[i] = true end end end end -- cloth that starts a little below the hip
		local use = {}
		for _, q in list do
			local edge = l ~= "Torso" and q.Row > 0 and ok[q.Row] and not ok[q.Row + 1] -- the last row above a hem may be looked into
			if ok[q.Row] and not edge then table.insert(use, q) end
		end
		need[l] = use
	end
	M.Rest(rig, need, worn, body)
	return need, worn, body
end
local TILT = {}
for i = 0, 3 do TILT[i + 1] = { math.cos(i * math.pi / 2) * .75, math.sin(i * math.pi / 2) * .75 } end
function M.Look(rig, need, worn, body)
	local skin, flat, total, where, spots = 0, 0, 0, {}, {}
	for _, l in LIMBS do
		local part = rig[l]
		for _, q in need[l] do
			total += 1
			local n = part.CFrame:VectorToWorldSpace(q.N)
			local a = part.CFrame:VectorToWorldSpace(math.abs(q.N.Y) > .5 and Vector3.xAxis or Vector3.yAxis)
			local b, p = n:Cross(a), part.CFrame:PointToWorldSpace(q.P) + n * .004
			local open = not covered(p, n, worn, body, part) and 2 or 0
			if open == 0 then
				for _, t in TILT do if not covered(p, (n + a * t[1] + b * t[2]).Unit, worn, body, part) then open += 1 if open >= 2 then break end end end
			end
			if open >= 2 then
				if q.Skin then skin += 1 else flat += 1 end
				local key = string.gsub(l, "(%a)%a* ?(%a?)%a*", "%1%2") .. "." .. q.Face .. (q.Row == 0 and "" or q.Row <= 4 and "top" or q.Row >= 13 and "low" or "mid") .. (q.Skin and "!" or "")
				where[key] = (where[key] or 0) + 1
				table.insert(spots, { p, q.Skin })
			end
		end
	end
	return skin, flat, total, where, spots
end
-- every clip, six moments: one line per clip that shows something, worst first. Also returns the worst moments for the contact sheet.
function M.Check(rig, clips, limit)
	local need, worn, body = M.Need(rig)
	local rows, sum, seen, worst = {}, {}, 0, {}
	for _, c in clips or M.Clips do
		local ok, moments = pcall(M.Moments, c[1])
		if not ok then table.insert(rows, { 1e9, c[1] .. " NOT LOADED " .. tostring(moments) }) continue end
		local top
		for _, f in moments do
			M.Pose(rig, c[1], f)
			local s, fl, t, where = M.Look(rig, need, worn, body)
			seen += 1
			for k, v in where do sum[k] = (sum[k] or 0) + v end
			if not top or s * 4 + fl > top[1] then top = { s * 4 + fl, s, fl, t, f, where } end
		end
		local parts = {}
		for k, v in top[6] do table.insert(parts, k .. "=" .. v) end
		table.sort(parts)
		if top[1] > 0 then table.insert(rows, { top[1], ("%s @%.2f skin %d flat %d of %d: %s"):format(c[1], top[5], top[2], top[3], top[4], table.concat(parts, " ")) }) end
		table.insert(worst, { c[1], top[5], top[1] })
		task.wait()
	end
	table.sort(rows, function(a, b) return a[1] > b[1] end)
	local out, all = {}, {}
	for i, r in rows do if i <= (limit or 12) then table.insert(out, r[2]) end end
	for k, v in sum do table.insert(all, { v, k .. "=" .. v }) end
	table.sort(all, function(a, b) return a[1] > b[1] end)
	for i, a in all do all[i] = i <= 14 and a[2] or nil end
	M.Pose(rig)
	return ("%d moments, %d clips show something\nSUM %s\n%s"):format(seen, #rows, table.concat(all, " "), table.concat(out, "\n")), worst
end
function M.Free()
	for _, m in meshes do if m then m.Mesh:Destroy() end end
	table.clear(meshes)
	table.clear(images)
end
return M
