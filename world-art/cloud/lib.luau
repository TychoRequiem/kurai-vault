-- Cloud Village build helper (edit time only). ServerStorage.KuraiCloudKit.Lib
local L = {}
L.O = Vector3.new(11550, 360, 24000)
local SS = game:GetService("ServerStorage")
L.Kit = SS.KuraiCloudKit
local function region(n) local r = workspace.KuraiRegions:FindFirstChild("Cloud") if not r then r = Instance.new("Folder") r.Name = "Cloud" r.Parent = workspace.KuraiRegions end if not n then return r end local f = r:FindFirstChild(n) if not f then f = Instance.new("Folder") f.Name = n f.Parent = r end return f end
L.region = region
local T = {
	lime = {115926798265702, 93358113092721, 99515686950388}, granite = {88113434596312, 72531340564670, 106758399270606}, lacq = {120139375703451, 92903575295265, 127139964014546},
	glaze = {83026282126636, 92576498747254, 128712113046155}, plate = {113576767364978, 78543145754467, 86642569957206}, pave = {126260412680843, 136654056381652, 75308728175148},
	block = {111311564469872, 131900526940165, 131510546834788}, drift = {91047989755736, 86325448115443, 118642895846140}, moss = {137675247385301, 81087518227017, 118468196245188},
	puff = {123848449635636, 117932645726207}, fern = {97678947653409}, reed = {139436882506104}, linen = {113657749272321, 138544461117588, 98538266016143},
}
L.T = T
L.M = {
	plaster = {"lime", 1, .985, .95}, plasterg = {"lime", .70, .73, .78}, plasterb = {"lime", .58, .74, .90}, warm = {"lime", .93, .80, .62}, sage = {"lime", .74, .82, .70}, clay = {"lime", .80, .52, .40},
	timber = {"drift", .46, .34, .28}, trim = {"drift", .98, .84, .66}, board = {"lacq", .24, .44, .68}, blue = {"lacq", .17, .33, .60}, navy = {"lacq", .13, .19, .30}, red = {"lacq", .76, .17, .13}, gold = {"lacq", .95, .70, .22},
	tile = {"glaze", .24, .48, .84}, bigblue = {"glaze", .16, .38, .78}, tileb = {"plate", .66, .43, .33}, plum = {"plate", .52, .25, .31}, teal = {"plate", .36, .62, .70}, verdi = {"plate", .36, .62, .70},
	stone = {"block", 1, .98, .95}, flag = {"pave", 1, .98, .94}, moss = {"moss", .98, 1, .62}, rock = {"granite", 1, .97, .93}, rockb = {"granite", .95, .86, .78}, rocko = {"granite", 1, .93, .82}, basalt = {"granite", 1, .96, .90}, shore = {"granite", .9, .9, .9}, shoreb = {"granite", 1, .96, .9},
	bark = {"drift", .62, .46, .36}, logb = {"drift", .62, .46, .36}, branch = {"drift", .62, .46, .36}, barkd = {"drift", .80, .72, .62}, cane = {"drift", .66, .72, .44}, leaf = {"puff", 1, 1, 1},
	rope = {"linen", .62, .52, .38}, cloth = {"linen", .15, .28, .52}, sail = {"linen", .90, .87, .78}, rust = {"linen", .66, .17, .13}, fern = {"fern", 1, 1, .82}, reed = {"reed", 1, 1, .85}, golds = {"linen", .86, .62, .22}, green = {"linen", .30, .44, .28},
}
local P = { iron = {.33, .35, .37, "Metal"}, pane = {.30, .43, .54, "Glass"}, paper = {.97, .87, .66, "SmoothPlastic"}, bronze = {.62, .46, .22, "Metal"}, straw = {.72, .64, .42, "Fabric"}, leafy = {.2, .3, .15, "Grass"}, dusk = {.58, .64, .66, "SmoothPlastic"}, pale = {.82, .83, .80, "SmoothPlastic"}, ember = {1, .5, .16, "Neon"}, cloud = {.97, .98, 1, "SmoothPlastic"}, fish = {.45, .55, .6, "SmoothPlastic"}, fishd = {.38, .46, .5, "SmoothPlastic"}, veg = {.75, .45, .22, "SmoothPlastic"}, vegg = {.36, .52, .28, "SmoothPlastic"}, coal = {.16, .16, .17, "Slate"}, ink = {.14, .20, .32, "SmoothPlastic"}, lily = {.3, .45, .3, "SmoothPlastic"}, bloom = {.88, .72, .78, "SmoothPlastic"}, glow = {1, .84, .52, "Neon"} }
L.P = P
local function base(m) if L.M[m] or P[m] then return m end m = m:gsub("_%d+$", "") if L.M[m] or P[m] then return m end m = m:gsub("%d+$", "") return m end
L.base = base
L.unknown = {}
function L.style(p, mat)
	p.Anchored = true p.CanTouch = false p.Massless = true
	for _, c in p:GetChildren() do if c:IsA("SurfaceAppearance") or c:IsA("Texture") then c:Destroy() end end
	if mat:sub(1, 3) == "col" then p.Transparency = 1 p.CastShadow = false p.CanCollide = true p.CanQuery = true p.CollisionFidelity = Enum.CollisionFidelity.Hull p.RenderFidelity = Enum.RenderFidelity.Performance p.Color = Color3.new(1, 0, 1) return end
	p.CanCollide = false p.CanQuery = false p.CollisionFidelity = Enum.CollisionFidelity.Box p.TextureID = ""
	local m = base(mat) local t = L.M[m]
	if t then
		p.Color = Color3.new(1, 1, 1) p.Material = Enum.Material.SmoothPlastic
		local s = Instance.new("SurfaceAppearance") local x = T[t[1]] s.ColorMap = "rbxassetid://" .. x[1] if x[2] then s.NormalMap = "rbxassetid://" .. x[2] else s.AlphaMode = Enum.AlphaMode.Transparency end if x[3] then s.RoughnessMap = "rbxassetid://" .. x[3] end s.Color = Color3.new(t[2], t[3], t[4]) s.Parent = p
	elseif P[m] then local q = P[m] p.Color = Color3.new(q[1], q[2], q[3]) p.Material = Enum.Material[q[4]] if m == "pane" then p.Reflectance = .12 end if m == "paper" or m == "pane" then p.CastShadow = false end
	else L.unknown[m] = true end
end
-- raw import -> one Model per kit piece, origin = pivot
function L.masters(rawName, folder)
	local raw = L.Kit.Raw[rawName] local dst = L.Kit:FindFirstChild(folder) or Instance.new("Folder") dst.Name = folder dst.Parent = L.Kit local G, n = {}, 0
	for _, d in raw:GetDescendants() do
		if d:IsA("MeshPart") then
			local a, mat = d.Name:match("^(.-)__(.+)$")
			if a and mat:sub(1, 1) == "_" then a, mat = a .. "_", mat:sub(2) end
			if a then
				if not G[a] then local old = dst:FindFirstChild(a) if old then old:Destroy() end local m = Instance.new("Model") m.Name = a m.WorldPivot = CFrame.new() G[a] = m end
				local c = d:Clone() c:ClearAllChildren() c.Name = mat L.style(c, mat) c.Parent = G[a] n += 1 if n % 60 == 0 then task.wait() end
			end
		end
	end
	for _, m in G do m.PrimaryPart = nil m.WorldPivot = CFrame.new() m.Parent = dst end
	return n
end
function L.cf(x, y, z, r) return CFrame.new(L.O + Vector3.new(x, y, z)) * CFrame.Angles(0, math.rad(r or 0), 0) end
function L.put(folder, name, parent, x, y, z, r, s, tint)
	local m = L.Kit[folder][name]:Clone() if s and s ~= 1 then m:ScaleTo(s) end m:PivotTo(L.cf(x, y, z, r)) if tint then for k, c in tint do for _, p in m:GetChildren() do if base(p.Name) == k and p:FindFirstChildOfClass("SurfaceAppearance") then p:FindFirstChildOfClass("SurfaceAppearance").Color = c end end end end m.Parent = parent return m
end
return L
