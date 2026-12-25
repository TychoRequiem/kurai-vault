-- KuraiCloth 2026-12-24: test stage of the clothing helpers (editor). Copy in Studio: KuraiCombatOld.KuraiClothTool_Stage. May be deleted.
-- S.Make{ Name, Look = "autumn" or Worn = {...}, Sex, Skin, Hair, HairColour, Drop = { "a_hip" }, Tint = { Part = Color3 } }  dressed through the wardrobe's own code, fresh modules
-- S.Row{ { name, x, y, yaw, pitch } }    yaw 0 = looks at the camera at +z; S.Camera(true / false) sets and restores camera, clock and development gui (hold tools/studio-main.lock)
local S = {}
local O = game.ServerStorage.KuraiCombatOld
S.T = loadstring(O.KuraiClothTool_Figure.Source)()
S.M = loadstring(O.KuraiClothTool_Motion.Source)()
local W, Cat
function S.Fresh()
	local tmp = S.T.Fresh()
	W, Cat = require(tmp.Wardrobe), require(tmp.Catalog)
	return W, Cat
end
function S.Look(id, village)
	if not Cat then S.Fresh() end
	for _, l in Cat.Looks(village or "Leaf") do if l.Id == id then return l.Worn end end
	error("no look " .. id)
end
S.Skins = { pale = "#e8b795", tan = "#d79c6e", mid = "#c98a5c", dark = "#9a6240" }
function S.Make(q)
	if not W then S.Fresh() end
	local rig = S.T.Figure(q.Name, CFrame.new(S.T.At), Color3.fromHex(S.Skins[q.Skin or "tan"]), q.Hair or nil, Color3.fromHex(q.HairColour or "#2b2320"), Color3.fromRGB(80, 100, 120), q.Sex or "Male")
	local worn = table.clone(q.Worn or S.Look(q.Look))
	for _, s in q.Drop or {} do worn[s] = nil end
	W.Put(rig, worn, "Leaf", false)
	for part, c in q.Tint or {} do
		for _, side in { "", "R", "L" } do
			local a = rig:FindFirstChild(part .. side)
			if a and a:IsA("Accessory") then a.Handle:FindFirstChildOfClass("SurfaceAppearance").Color = c end
		end
	end
	for _, d in rig:GetDescendants() do if d:IsA("BasePart") then d.CastShadow = false end end
	return rig
end
function S.Row(list)
	for _, q in list do
		local r = S.T.Folder()[q[1]]
		local cf = CFrame.new(S.T.At + Vector3.new(q[2], q[3] or 0, 0)) * CFrame.Angles(math.rad(q[5] or 0), 0, 0) * CFrame.Angles(0, math.rad(180 + (q[4] or 0)), 0)
		local face, hair = r.Fake.Head, r:FindFirstChild("TestHair")
		local off = hair and (hair:GetAttribute("On") or face.CFrame:ToObjectSpace(hair.CFrame))
		r.HumanoidRootPart.CFrame = cf
		face.CFrame = r.Head.CFrame
		if hair then hair.CFrame = face.CFrame * off end
	end
end
function S.Camera(on)
	local c, g, L = workspace.CurrentCamera, game.StarterGui, game.Lighting
	if on then
		if workspace:GetAttribute("ClothClock") == nil then
			workspace:SetAttribute("ClothCam", c.CFrame) workspace:SetAttribute("ClothFov", c.FieldOfView) workspace:SetAttribute("ClothClock", L.ClockTime) workspace:SetAttribute("ClothGui", g.ShowDevelopmentGui)
		end
		L.ClockTime, g.ShowDevelopmentGui, c.FieldOfView = 9.25, false, 30
	elseif workspace:GetAttribute("ClothClock") ~= nil then
		c.CFrame, c.FieldOfView, L.ClockTime, g.ShowDevelopmentGui = workspace:GetAttribute("ClothCam"), workspace:GetAttribute("ClothFov"), workspace:GetAttribute("ClothClock"), workspace:GetAttribute("ClothGui")
		for _, a in { "ClothCam", "ClothFov", "ClothClock", "ClothGui" } do workspace:SetAttribute(a, nil) end
	end
end
function S.Look2(x, y, z, tx, ty)
	workspace.CurrentCamera.CFrame = CFrame.lookAt(S.T.At + Vector3.new(x, y, z), S.T.At + Vector3.new(tx or x, ty or y, 0))
end
-- eight moments of the game in two rows. q as in S.Make; S.Turn(yaw, pitch) turns them all: 25, 0 = front, 200, -25 = from low behind
S.Moments = { { "sprint", .4 }, { "dashW", .4 }, { "slide", .5 }, { "sit", .5 }, { "fist3", .6 }, { "launchkick", .5 }, { "air4", .6 }, { "fling", .5 } }
function S.Sheet(q)
	for i, m in S.Moments do
		local one = table.clone(q)
		one.Name = "p" .. i
		S.M.Pose(S.Make(one), m[1], m[2])
	end
	S.T.Back(-9)
	S.Turn(25, 0)
end
function S.Turn(yaw, pitch)
	local row = {}
	for i in S.Moments do row[i] = { "p" .. i, -8.4 + (i - 1) % 4 * 5.6, i <= 4 and 3 or -3.6, yaw, pitch } end
	S.Row(row)
end
function S.Load(wait_)
	local t = {}
	for _, d in workspace.KuraiClothTest:GetDescendants() do if d:IsA("MeshPart") or d:IsA("Shirt") or d:IsA("Pants") or d:IsA("SurfaceAppearance") then t[#t + 1] = d end end
	game:GetService("ContentProvider"):PreloadAsync(t)
	task.wait(wait_ or 3)
	return #t
end
function S.Clear() local f = workspace:FindFirstChild("KuraiClothTest") if f then f:Destroy() end end
return S
