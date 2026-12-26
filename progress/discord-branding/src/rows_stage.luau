-- KuraiSneakPeek 2026-12-26: the approved outfits standing in groups of three before a plain wall, for progress/discord-branding (rows.py). Editor only, nothing is saved.
-- 1) hold tools/studio-lock.ps1  2) run this  3) _G.Rows.Shoot() while src/shoot.ps1 runs  4) _G.Rows.Stop()
local O, V = game.ServerStorage.KuraiCombatOld, Vector3.new
local R = { At = V(6000, 300, 14000) }
local T = loadstring(O.KuraiClothTool_Figure.Source)()
T.At = R.At
function T.Folder()
	local f = workspace:FindFirstChild("KuraiSneakPeek") or Instance.new("Folder")
	f.Name, f.Archivable, f.Parent = "KuraiSneakPeek", false, workspace -- not archivable: never saved
	return f
end
local skins = { pale = "#e8b795", tan = "#d79c6e", mid = "#c98a5c", dark = "#9a6240" }
-- village, look, skin, hair number, hair colour, sex
R.List = {
	{ "Leaf", "autumn", "pale", 12, "#8e3b26", "Female" }, { "Leaf", "flak_fit", "tan", 5, "#33251e", "Female" }, { "Leaf", "grove", "dark", 17, "#2b1e18", "Male" },
	{ "Leaf", "cut", "tan", 3, "#4a3022", "Male" }, { "Leaf", "flak", "pale", 23, "#b98a4a", "Male" }, { "Leaf", "layers", "dark", 1, "#33251e", "Male" },
	{ "Leaf", "scout", "pale", 14, "#cdb47c", "Male" }, { "Leaf", "senior", "tan", 4, "#231d1c", "Male" }, { "Leaf", "townsfolk", "pale", 6, "#5a3524", "Female" },
	{ "Leaf", "nightguard", "tan", nil, "#1c1a1a", "Male" }, { "Leaf", "fighter", "mid", 18, "#33251e", "Male" }, { "Leaf", "worker", "dark", 19, "#241d1a", "Male" },
	{ "Sand", "sunshawl", "mid", 2, "#4a3022", "Male" }, { "Sand", "dune", "tan", 4, "#231d1c", "Male" }, { "Sand", "flak_fit", "pale", 8, "#7d4527", "Female" },
	{ "Sand", "flak", "mid", 31, "#33251e", "Male" }, { "Sand", "wound", "pale", 14, "#6d4a2c", "Male" }, { "Sand", "desert", "dark", 17, "#241d1a", "Male" },
	{ "Sand", "travel", "mid", 3, "#33251e", "Male" }, { "Sand", "duskwrap", "pale", 6, "#231d1c", "Female" }, { "Sand", "townsfolk", "dark", nil, "#241d1a", "Female" },
	{ "Sand", "cordjacket", "tan", 23, "#4a3022", "Male" }, { "Sand", "highrobe", "pale", 12, "#231d1c", "Female" }, { "Sand", "craftsfolk", "dark", nil, "#241d1a", "Male" },
}
function R.Make()
	local tmp = T.Fresh()
	local W, Cat = require(tmp.Wardrobe), require(tmp.Catalog)
	local o = {}
	for i, q in R.List do
		local worn
		for _, l in Cat.Looks(q[1]) do if l.Id == q[2] then worn = table.clone(l.Worn) end end
		worn.band = nil -- headbands carry the village sign
		local cf = CFrame.new(R.At + V((i - 1) % 3 * 4.75 - 4.75, 0, -math.floor((i - 1) / 3) * 200)) * CFrame.Angles(0, math.pi, 0)
		local rig = T.Figure("r" .. i, cf, Color3.fromHex(skins[q[3]]), q[4], Color3.fromHex(q[5]), Color3.fromHex("#50647a"), q[6])
		W.Put(rig, worn, q[1], false)
		if q[2] == "fighter" then for _, d in rig:GetDescendants() do if (d:IsA("Decal") or d:IsA("Texture")) and not d:IsDescendantOf(rig.Fake) then table.insert(o, "sign off " .. d.Parent:GetFullName()) d:Destroy() end end end
		for _, p in rig:GetChildren() do
			local h = p:IsA("Accessory") and p:FindFirstChild("Handle")
			local w = h and h:FindFirstChild("AccessoryWeld")
			if w and w.Part1 == h then table.insert(o, "bad weld " .. rig.Name .. " " .. p.Name) end
		end
		task.wait()
	end
	for g = 0, #R.List / 3 - 1 do
		local w = Instance.new("Part")
		w.Name, w.Anchored, w.CastShadow, w.Material, w.Size = "Wall" .. g, true, false, Enum.Material.SmoothPlastic, V(200, 120, 1)
		w.CFrame, w.Parent = CFrame.new(R.At + V(0, 0, -g * 200 - 50)), T.Folder()
	end
	local l = {}
	for _, d in T.Folder():GetDescendants() do if d:IsA("MeshPart") or d:IsA("SurfaceAppearance") or d:IsA("Shirt") or d:IsA("Pants") or d:IsA("Decal") then table.insert(l, d) end end
	game:GetService("ContentProvider"):PreloadAsync(l)
	return #R.List .. " figures " .. table.concat(o, ", ")
end
function R.View(g, white)
	local c = workspace.CurrentCamera
	for _, w in T.Folder():GetChildren() do if w.Name:find("^Wall") then w.Color = white and Color3.new(1, 1, 1) or Color3.new(0, 0, 0) end end
	c.FieldOfView = 20
	local eye = R.At + V(.87, -.6, 24.2 - g * 200) -- a little aside: Studio's own buttons cover the right and the bottom
	c.CFrame = CFrame.lookAt(eye, eye - V(0, 0, 1))
end
function R.Start()
	local c, g, L = workspace.CurrentCamera, game.StarterGui, game.Lighting
	R.Was = R.Was or { c.CFrame, c.FieldOfView, L.ClockTime, g.ShowDevelopmentGui }
	L.ClockTime, g.ShowDevelopmentGui = 8.3, false
end
function R.Shoot(wait_)
	R.Start()
	R.Log, R.Done = {}, false
	task.spawn(function()
		task.wait(wait_ or 3)
		for g = 0, #R.List / 3 - 1 do for _, white in { false, true } do
			R.View(g, white)
			table.insert(R.Log, g .. (white and "w " or "b ") .. DateTime.now().UnixTimestampMillis)
			task.wait(g == 0 and 2 or 1.6)
		end end
		table.insert(R.Log, "end " .. DateTime.now().UnixTimestampMillis)
		R.Done = true
	end)
end
function R.Back()
	if not R.Was then return end
	local c = workspace.CurrentCamera
	c.CFrame, c.FieldOfView, game.Lighting.ClockTime, game.StarterGui.ShowDevelopmentGui = R.Was[1], R.Was[2], R.Was[3], R.Was[4]
	R.Was = nil
end
function R.Stop() R.Back() T.Folder():Destroy() _G.Rows = nil end
_G.Rows = R
return R.Make()
