-- test helper of clothing-import: figures in a pose, with moving cloth, for pictures. Nothing of it stays in the place.
-- H.Three(look, village, sex, hair, skin, tint, hairColour)      front, side, back of one look
-- H.Move(list, village, clip, at, yaw, pitch)                    list = { { look, sex, hair, skin } }, up to six, in rows of three
local O = game.ServerStorage.KuraiCombatOld
local H = {}
local S = loadstring(O.KuraiClothTool_StageS5.Source)()
H.S = S
local CLIP = { highkick = "launchkick", standing = nil }
-- how far the camera must stand to see so many studs across
function H.Far(studs) local v = workspace.CurrentCamera.ViewportSize return studs / (2 * math.tan(math.rad(15)) * v.X / v.Y) end
local function start() S.Clear() S.Fresh() end
function H.Three(look, village, sex, hair, skin, tint, hairColour, side)
	start()
	for i = 1, 3 do S.Make{ Name = "a" .. i, Look = look, Village = village, Sex = sex, Hair = hair, Skin = skin, Tint = tint, HairColour = hairColour } end
	S.T.Back(-9)
	S.Row{ { "a1", -4.3, 0, 0, 0 }, { "a2", 0, 0, side or -90, 0 }, { "a3", 4.3, 0, 180, 0 } }
	S.Camera(true) S.Look2(0, -.35, math.max(13.6, H.Far(13)), 0, -.35)
	return S.Load(3)
end
function H.Move(list, village, clip, at, yaw, pitch)
	start()
	local out = {}
	for i, l in list do
		local r = S.Make{ Name = "a" .. i, Look = l[1], Village = village, Sex = l[2], Hair = l[3], Skin = l[4] }
		local E = loadstring(O.KuraiClothTool_Cloth.Source)()
		local t = E.Start(r)
		if #t > 0 then
			table.insert(out, l[1] .. ": " .. (string.gsub(t, ", mesh scale[^\n]*", "")))
			E.Show(clip, at)
		else
			S.M.Pose(r, CLIP[clip] or clip, at)
		end
		task.wait()
	end
	S.T.Back(-12)
	H.Turn(#list, yaw or 25, pitch or 0)
	S.Camera(true) S.Load(3)
	return table.concat(out, "\n")
end
function H.Turn(n, yaw, pitch)
	local row, two = {}, n > 3
	for i = 1, n do row[i] = { "a" .. i, -6 + (i - 1) % 3 * 6, two and (i <= 3 and 3.1 or -3.5) or 0, yaw, pitch or 0 } end
	S.Row(row)
	S.Look2(0, two and -.3 or -.35, math.max(two and 24.5 or 13.4, H.Far(17.6)), 0, two and -.3 or -.35)
end
function H.Done() S.Camera(false) S.Clear() end
return H
