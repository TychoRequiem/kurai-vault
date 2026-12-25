-- KuraiCloth 2026-12-25: looks at the moving cloth in the editor, without a playtest. Place: KuraiCombatOld.KuraiClothTool_Cloth (ModuleScript). May be deleted.
-- Use:  local E = loadstring(game.ServerStorage.KuraiCombatOld.KuraiClothTool_Cloth.Source)()
--       print(E.Start(rig))            rig = a dressed test figure with Sand 7 (KuraiClothTool_Figure + Wardrobe.Put). Says what it found: bones, scale, places
--       print(E.Show("sprint", 0.4))   runs up to 40% of the clip, as if it had been playing for two seconds, and leaves the figure like that for a picture
--       E.Stop()                       cloth and figure back to standing, bones as they were. Always do this before saving.
-- Clips: standing, walk, sprint, stop, slide, highkick, sweep, jump, thrown
local E = {}
local Old = game.ServerStorage.KuraiCombatOld
local Motion = loadstring(Old.KuraiClothTool_Motion.Source)()
local Cloth, rig
local FORWARD = Vector3.new(0, 0, -1)
-- clip of KuraiClothTool_Motion, speed of the body in its own space, seconds of one round
E.Moves = {
	standing = { nil, Vector3.zero },
	walk = { "walk", FORWARD * 14 },
	sprint = { "sprint", FORWARD * 32 },
	stop = { nil, Vector3.zero, From = "sprint" },
	slide = { "slide", FORWARD * 36, Once = true },
	highkick = { "launchkick", Vector3.zero, Once = true },
	sweep = { "sweep", Vector3.zero, Once = true },
	jump = { "jump", Vector3.new(0, 30, -14), Once = true },
	thrown = { "fling", Vector3.new(0, 10, 50), Once = true },
}

local function panels()
	local list = {}
	for _, piece in rig:GetChildren() do
		if piece:IsA("Accessory") and Cloth.Garments[piece:GetAttribute("Part")] then table.insert(list, piece) end
	end
	return list
end

function E.Start(figure)
	rig = figure
	Cloth = loadstring((game.ReplicatedStorage.KuraiWardrobeNet:FindFirstChild("ClothMotion") or Old:FindFirstChild("ClothMotion")).Source)()
	Cloth.Edit = true
	Cloth.Config.Budget = 1000
	Motion.Pose(rig)
	local out = {}
	for _, piece in panels() do
		local handle, bones, count = piece.Handle, 0, 0
		for _, b in handle:GetDescendants() do if b:IsA("Bone") then count += 1 end end
		local data = Cloth.Garments[piece:GetAttribute("Part")]
		local first, last = handle:FindFirstChild(string.format(data.Bones, 1, 1), true), handle:FindFirstChild(string.format(data.Bones, 1, data.Rows), true)
		local ok = Cloth.Attach(piece)
		if first and last then bones = (first.WorldPosition - last.WorldPosition).Magnitude end
		table.insert(out, ("%s: %d bones, attached %s, mesh scale %s, r1 to r%d %.3f studs (Sand 7 at scale 1: 1.129), r1 in torso space %s"):format(
			piece.Name, count, tostring(ok ~= nil and ok ~= false), tostring(handle.Size / handle.MeshSize), data.Rows, bones, first and tostring(rig.Torso.CFrame:PointToObjectSpace(first.WorldPosition)) or "?"))
	end
	return table.concat(out, "\n")
end

local function run(move, seconds, from, till)
	local body = Cloth.Bodies[rig]
	local clip = move[1]
	local length = clip and math.max(Motion.Load(clip).Length, 0.05) or 1
	local time = 0
	while time < seconds do
		time += 1 / 60
		local at = move.Once and math.min(time / length, till or 1) or (from + time / length) % 1
		Motion.Pose(rig, clip, at)
		body.Speed = rig.HumanoidRootPart.CFrame:VectorToWorldSpace(move[2])
		Cloth.Pump(1 / 60, true)
	end
	return length
end

-- fraction: which part of the clip is in the picture (stop: seconds after stopping)
function E.Show(name, fraction)
	local move = E.Moves[name]
	fraction = fraction or 0.5
	Cloth.Reset()
	if move.From then
		run(E.Moves[move.From], 2, 0)
		run(move, fraction, 0)
	elseif move.Once then
		run(E.Moves.standing, 0.2, 0)
		run(move, math.max(Motion.Load(move[1]).Length, 0.05) * fraction, 0, fraction)
	elseif move[1] then
		local length = math.max(Motion.Load(move[1]).Length, 0.05)
		local rounds = math.ceil(2 / length) + fraction
		run(move, rounds * length, 0)
	else
		run(move, 2, 0)
	end
	return ("%s at %.2f, %.3f ms a frame"):format(name, fraction, Cloth.Stats.Mean)
end

function E.Stop()
	if not Cloth then return end
	Cloth.Stop()
	Motion.Pose(rig)
	Cloth, rig = nil, nil
end

return E
