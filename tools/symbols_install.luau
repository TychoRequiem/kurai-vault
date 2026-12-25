-- Kurai: puts the village symbols (KuraiSymbols) into the open place: main or a village (2026-12-23). Edit only, publishes nothing. May be run again.
-- Made from world-art/symbols/Symbols.luau + install_part2.luau. Set PLACE to the place you mean. DRY = true only checks.
local PLACE, DRY = 0, true
assert(game.PlaceId == PLACE, "wrong place")
local MODULE = [==[
-- KuraiSymbols 2026-12-23: ONE picture per village. The Decals beside this module (Leaf, Sand, Mist, Cloud, Stone, Whirlpool) are the source.
-- Change the Texture of one Decal, then run tools/symbols_apply.luau (or: require(game.ReplicatedStorage.KuraiSymbols.Symbols).applyAll()).
-- A place that shows a symbol: a Decal or image with the tag VillageSymbol and the attribute Village ("Home" = the village of this place).
-- The pictures are white on transparent; Color3 / ImageColor3 of each place gives the tint.
local CollectionService = game:GetService("CollectionService")
local Symbols = {}
local ROOT = script.Parent
local TAG = "VillageSymbol"
local HOME = { [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local ENGRAVED = Color3.fromRGB(8, 8, 12)

function Symbols.home()
	return HOME[game.PlaceId] or "Leaf"
end

-- "" = this village has no symbol of its own (Waterfall, Snow, Sound)
function Symbols.image(village)
	local source = village and ROOT:FindFirstChild(village == "Home" and Symbols.home() or village)
	return source and source:IsA("Decal") and source.Texture or ""
end

-- how much larger the picture can be on a headband, so the drawing fills the plate (attribute Fit, measured by applyAll)
local function fit(village)
	local source = ROOT:FindFirstChild(village == "Home" and Symbols.home() or village)
	return source and source:GetAttribute("Fit") or 1
end

function Symbols.paint(item)
	local village = item:GetAttribute("Village")
	if not village then return end
	local image = Symbols.image(village)
	if item:IsA("Decal") then
		if item.Texture ~= image then item.Texture = image end
		local side = item.Parent and item.Parent:GetAttribute("SymbolSide")
		if side then
			side *= fit(village)
			if math.abs(item.Parent.Size.X - side) > 0.001 then item.Parent.Size = Vector3.new(side, side, 0.02) end
		end
	elseif item:IsA("ImageLabel") or item:IsA("ImageButton") then
		if item.Image ~= image then item.Image = image end
	end
end

-- makes a Decal or image show the symbol of a village from now on
function Symbols.bind(item, village)
	item:SetAttribute("Village", village or "")
	item:AddTag(TAG)
	Symbols.paint(item)
end

-- the scratch of somebody who left the village, over an image of the screen
function Symbols.show(label, village, rogue)
	if Symbols.image(village) == "" then
		label:RemoveTag(TAG)
		if label:FindFirstChild("Scratch") then label.Scratch.Visible = false end
		return false
	end
	Symbols.bind(label, village)
	local scratch = label:FindFirstChild("Scratch")
	if rogue and not scratch then
		scratch = Instance.new("ImageLabel")
		scratch.Name, scratch.BackgroundTransparency, scratch.Size = "Scratch", 1, UDim2.fromScale(1.3, 1.3)
		scratch.AnchorPoint, scratch.Position, scratch.ZIndex = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5), label.ZIndex + 1
		scratch.Image, scratch.ImageColor3, scratch.Parent = ROOT:GetAttribute("Scratch"), Color3.fromRGB(196, 74, 60), label
	end
	if scratch then scratch.Visible = rogue == true end
	return true
end

-- the clear square that carries the picture. size: side in studs
function Symbols.square(village, size, tint, rogue)
	local part = Instance.new("Part")
	part.Name, part.Size, part.Transparency, part.Color = "Symbol", Vector3.new(size, size, 0.02), 1, Color3.fromRGB(204, 200, 188)
	part.CanCollide, part.CanQuery, part.CanTouch, part.Massless, part.CastShadow = false, false, false, true, false
	part:SetAttribute("SymbolSide", size)
	local decal = Instance.new("Decal")
	decal.Face, decal.Color3, decal.Parent = Enum.NormalId.Front, tint or ENGRAVED, part
	Symbols.bind(decal, village)
	if rogue then
		local scratch = Instance.new("Decal")
		scratch.Name, scratch.Face, scratch.Color3, scratch.Texture, scratch.ZIndex = "Scratch", Enum.NormalId.Front, ENGRAVED, ROOT:GetAttribute("Scratch"), 2
		scratch.Parent = part
	end
	return part
end

-- where the plate of a headband is, in the space of its mesh: the attachment Symbol_Plate, or the attributes SymbolAt and SymbolSize on older bands
function Symbols.spot(handle)
	local at = handle:FindFirstChild("Symbol_Plate")
	if at then
		local size = at:GetAttribute("Size")
		return at.CFrame, (size and size.Y or 0.17) * 1.3
	end
	return handle:GetAttribute("SymbolAt"), handle:GetAttribute("SymbolSize") or 0.25
end

-- puts the symbol on the plate of a headband. weld: false = stands still (shop goods)
function Symbols.plate(handle, village, rogue, weld)
	local at, size = Symbols.spot(handle)
	if not at or Symbols.image(village) == "" then return nil end
	local base = handle:GetAttribute("SymbolBase")
	local grown = base and handle.Size / base or Vector3.one
	local offset = CFrame.new(at.Position * grown) * at.Rotation
	local part = Symbols.square(village, size * math.min(grown.X, grown.Y), nil, rogue)
	part.CFrame = handle.CFrame * offset
	if weld == false then
		part.Anchored = true
	else
		local join = Instance.new("Weld")
		join.Part0, join.Part1, join.C0, join.Parent = handle, part, offset, part
	end
	return part
end

-- the older headbands: plain steel and cloth, the cloth in the colour of the village, the symbol on top
local BLACK = Color3.fromRGB(26, 26, 28)
local CLOTH = { Mist = Color3.fromRGB(20, 24, 78), Whirlpool = Color3.fromRGB(52, 128, 126) }
local BRIGHT = { Stone = Color3.fromRGB(150, 68, 78), Leaf = Color3.fromRGB(58, 62, 96), Cloud = Color3.fromRGB(208, 206, 208), Whirlpool = CLOTH.Whirlpool }
function Symbols.oldBand(handle, village, rogue, bright)
	handle.Color = (bright and BRIGHT or CLOTH)[village] or BLACK
	local part = Symbols.plate(handle, village, rogue)
	if part then part.Parent = handle.Parent end
end

-- Studio: reads a new picture once and notes how much of it is drawn on
local function measure(source)
	if source:GetAttribute("FitOf") == source.Texture then return end
	local ok, value = pcall(function()
		local image = game:GetService("AssetService"):CreateEditableImageAsync(Content.fromUri(source.Texture))
		local w, h = image.Size.X, image.Size.Y
		local pixels = image:ReadPixelsBuffer(Vector2.zero, image.Size)
		image:Destroy()
		local x0, x1, y0, y1 = w, 0, h, 0
		for y = 0, h - 1, 4 do
			for x = 0, w - 1, 4 do
				if buffer.readu8(pixels, (y * w + x) * 4 + 3) > 60 then
					x0, x1, y0, y1 = math.min(x0, x), math.max(x1, x), math.min(y0, y), math.max(y1, y)
				end
			end
		end
		return math.clamp(math.min(0.86 * h / (y1 - y0), 1.9 * w / (x1 - x0)), 0.8, 1.7)
	end)
	source:SetAttribute("Fit", ok and value or nil)
	source:SetAttribute("FitOf", ok and source.Texture or nil)
end

-- Studio: writes the central pictures into every place that shows one, so Edit looks like the game. Returns how many, per village
function Symbols.applyAll()
	local count = {}
	for _, source in ROOT:GetChildren() do
		if source:IsA("Decal") then measure(source) end
	end
	for _, item in CollectionService:GetTagged(TAG) do
		Symbols.paint(item)
		local village = item:GetAttribute("Village") or "?"
		count[village] = (count[village] or 0) + 1
	end
	local loading = game:GetService("ReplicatedFirst"):FindFirstChild("KuraiLoading")
	for _, source in ROOT:GetChildren() do
		if loading and source:IsA("Decal") then loading:SetAttribute("Mark_" .. source.Name, source.Texture) end
	end
	return count
end

-- in the game (one small client script starts this): set at start, when something new appears and when a central picture changes. Nothing runs per frame
function Symbols.follow()
	CollectionService:GetInstanceAddedSignal(TAG):Connect(Symbols.paint)
	for _, item in CollectionService:GetTagged(TAG) do Symbols.paint(item) end
	local function watch(source)
		if not source:IsA("Decal") then return end
		source:GetPropertyChangedSignal("Texture"):Connect(function()
			for _, item in CollectionService:GetTagged(TAG) do Symbols.paint(item) end
		end)
	end
	ROOT.ChildAdded:Connect(watch)
	for _, source in ROOT:GetChildren() do watch(source) end
end

return Symbols
]==]

-- 1. the folder
local SES, CS = game:GetService("ScriptEditorService"), game:GetService("CollectionService")
local SS, SSS, RS = game.ServerStorage, game.ServerScriptService, game.ReplicatedStorage
local TAG, out = "_symbols_2026-12-23", {}
local store = SS:FindFirstChild("KuraiCombatOld") or Instance.new("Folder")
store.Name, store.Parent = "KuraiCombatOld", SS
assert(loadstring(MODULE))
local function put(s, src) SES:UpdateSourceAsync(s, function() return src end) assert(s.Source == src, s.Name) end
local function keep(x, name)
	if store:FindFirstChild(name .. TAG) then return end
	local c = x:Clone() c.Name = name .. TAG
	if c:IsA("BaseScript") then c.Enabled = false end
	for _, d in c:GetDescendants() do if d:IsA("BaseScript") then d.Enabled = false end end
	c.Parent = store
end
-- 2. script changes: all anchors are checked before anything is written
local REQ = 'require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiSymbols"):WaitForChild("Symbols"))'
local P = {
{ SS.KuraiClothing.Wear, "Wear", {
 { "local ROOT = script.Parent\n", "local ROOT = script.Parent\nlocal Symbols = " .. REQ .. " -- KuraiSymbols 2026-12-23\n" },
 { "local function symbol(limb, village, spot, cf, size, scale)", "local function symbol(limb, village, spot, cf, size, scale, rogue)" },
 { [[	if id == "" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = "Symbol_" .. spot
	p.Size = Vector3.new(size.X, size.Y, 0.02) * Vector3.new(scale.X, scale.Y, 1)
	p.Transparency, p.CanCollide, p.CanQuery, p.CanTouch, p.Massless, p.CastShadow = 1, false, false, false, true, false
	local d = Instance.new("Decal")
	d.Face, d.Texture, d.Parent = Enum.NormalId.Front, id, p
]], [[	local p
	if id == "" then -- KuraiSymbols: the plate of a headband shows the central picture of the village
		if spot ~= "Plate" or Symbols.image(village) == "" then return nil end
		p = Symbols.square(village, size.Y * 1.3 * math.min(scale.X, scale.Y), nil, rogue)
	else
		p = Instance.new("Part")
		p.Size = Vector3.new(size.X, size.Y, 0.02) * Vector3.new(scale.X, scale.Y, 1)
		p.Transparency, p.CanCollide, p.CanQuery, p.CanTouch, p.Massless, p.CastShadow = 1, false, false, false, true, false
		local d = Instance.new("Decal")
		d.Face, d.Texture, d.Parent = Enum.NormalId.Front, id, p
	end
	p.Name = "Symbol_" .. spot
]] },
 { [[a:GetAttribute("Size"), scale)]], [[a:GetAttribute("Size"), scale, opts.rogue)]] },
} },
{ SS.KuraiClothing.Wardrobe, "Wardrobe", {
 { "function Wardrobe.Put(character, worn, village)", "function Wardrobe.Put(character, worn, village, rogue)" },
 { "Wear.Dress(character, folder, village, { band = bandOf(folder) })", "Wear.Dress(character, folder, village, { band = bandOf(folder), rogue = rogue })" },
 { "local sig, village = signature(character, worn), who.Village or who.Former", "local gone = who.Rogue and \"|rogue\" or \"\" -- KuraiSymbols: a rogue's plate is scratched\n\tlocal sig, village = signature(character, worn) .. gone, who.Village or who.Former" },
 { "Wardrobe.Put(character, worn, village)\n\tfor class", "Wardrobe.Put(character, worn, village, who.Rogue)\n\tfor class" },
 { "sig or signature(character, worn), village, want", "sig or signature(character, worn) .. gone, village, want" },
 { "Texture = band.Handle.TextureID, Colours", "Cloth = band.Handle.Color, Colours" },
 { "Old = old, Worn", "Old = old, Symbol = { Village = who.Village or who.Former, Rogue = who.Rogue }, Worn" },
} },
{ game.StarterGui.KuraiWardrobe.View, "KuraiWardrobe_View", {
 { "model.Handle.TextureID = piece.Texture", "model.Handle.Color = piece.Cloth" },
 { "\tDress.Hides = new.Hides or {}\n", "\tDress.Hides = new.Hides or {}\n\tDress.Symbol = new.Symbol -- KuraiSymbols: whose symbol is on the plate\n" },
} },
{ game.StarterGui.KuraiWardrobe.Dress, "Dress", {
 { "local Dress = { Hides = {} }\n", "local Dress = { Hides = {} }\nlocal Symbols = " .. REQ .. " -- KuraiSymbols 2026-12-23\n" },
 { "if not seen[item] or cloth and (", "if not seen[item] or item:GetAttribute(\"KuraiWear\") or cloth and (" },
 { "offset.Rotation\n\tpart.Parent = parent\n", "offset.Rotation\n\tpart.Parent = parent\n\tlocal at, side = Symbols.spot(handle)\n\tif at and Dress.Symbol then\n\t\tlocal symbol = Symbols.square(Dress.Symbol.Village, side * math.min(scale.X, scale.Y), nil, Dress.Symbol.Rogue)\n\t\tsymbol.Anchored = true\n\t\tsymbol.CFrame = part.CFrame * CFrame.new(at.Position * scale) * at.Rotation\n\t\tsymbol.Parent = parent\n\tend\n" },
} },
{ SSS.KuraiPlayers.LoadMenu.Look, "LoadMenu_Look", {
 { "Wear.Dress(body, outfit, data.Village, { band = band })", "Wear.Dress(body, outfit, data.BandVillage or data.Village, { band = band, rogue = data.BandVillage ~= nil })" },
 { "\t\tVillage = value(stats, \"Village\", \"\"),\n", "\t\tVillage = value(stats, \"Village\", \"\"),\n\t\tBandVillage = value(stats, \"Village\", \"\") == \"Rogue\" and value(stats, \"HeadbandVillage\", \"\") or nil, -- KuraiSymbols\n" },
 { "\t\t\tmade:FindFirstChildOfClass(\"Decal\"):Clone().Parent = part\n", "\t\t\tfor _, one in made:GetChildren() do\n\t\t\t\tif one:IsA(\"Decal\") then one:Clone().Parent = part end\n\t\t\tend\n" },
} },
{ SSS.KuraiNPC.Looks, "KuraiNPC_Looks", {
 { "\t\t\t\town(part, limb, off, model)\n", "\t\t\t\town(part, limb, off, model)\n\t\t\t\tif kind == \"Headband\" then -- KuraiSymbols 2026-12-23: the symbol of the village on the plate\n\t\t\t\t\tlocal Symbols = " .. REQ .. "\n\t\t\t\t\tlocal at, side = Symbols.spot(part)\n\t\t\t\t\tif at then own(Symbols.square(person.Village or def.Name, side), limb, off * CFrame.new(at.Position * (part.Size / item.Handle.Size)) * at.Rotation, model) end\n\t\t\t\tend\n" },
} },
{ game.StarterPlayer.StarterCharacterScripts.AppearanceHandler, "AppearanceHandler", {
 { "headbandClone.Handle.TextureID = textureToUse", "require(game.ReplicatedStorage.KuraiSymbols.Symbols).oldBand(headbandClone.Handle, HeadbandVillage, Village == \"Rogue\" or Village == \"Akatsuki\", Stats:FindFirstChild(\"HeadbandColor\") ~= nil and Stats.HeadbandColor.Value == 1) -- KuraiSymbols 2026-12-23" },
} },
{ RS.KuraiInk, "KuraiInk", {
 { [[	item.Image = current.Mark and Ink.Image.marks or ""
	item.Visible = current.Mark ~= nil
	if current.Mark then
		item.ImageRectOffset = Vector2.new(current.Mark % 3 * CELL, math.floor(current.Mark / 3) * CELL)
		item.ImageRectSize = Vector2.new(CELL, CELL)
	end
]], [[	Symbols.bind(item, current.Mark and current.Title or "") -- KuraiSymbols 2026-12-23: the one picture of the village
	item.Visible = item.Image ~= ""
	item.ImageRectOffset, item.ImageRectSize = Vector2.zero, Vector2.zero
]] },
 { "\nlocal function mark(item)\n", "\nlocal Symbols = " .. REQ .. "\nlocal function mark(item)\n" },
} },
{ game.StarterGui.Main.KuraiHud.Handler, "KuraiHud_Handler", {
 { "\tif img then crest.VillageIcon.Image = img end\n", "\tlocal rogue = village == \"Rogue\" -- KuraiSymbols 2026-12-23: the one picture of the village; icons is only for villages without one\n\tlocal own = Symbols.show(crest.VillageIcon, rogue and stat(\"HeadbandVillage\") or village, rogue)\n\tcrest.VillageIcon.ImageColor3 = not own and Color3.new(1, 1, 1) or rogue and Color3.fromRGB(150, 150, 154) or Color3.fromRGB(232, 224, 206)\n\tif img and not own then crest.VillageIcon.Image = img end\n" },
 { "local crest = hud.Crest\n", "local crest = hud.Crest\nlocal Symbols = " .. REQ .. "\n" },
} },
{ game.ReplicatedFirst.KuraiLoading.LoadingScreen, "LoadingScreen", {
 { "\tmark.Image = look.Mark\n", "\tmark.Image = look.Symbol and script.Parent:GetAttribute(\"Mark_\" .. look.Symbol) or look.Mark -- KuraiSymbols 2026-12-23\n\tif look.Symbol then\n\t\ttask.spawn(function()\n\t\t\tlocal all = game:GetService(\"ReplicatedStorage\"):WaitForChild(\"KuraiSymbols\", 10)\n\t\t\tlocal own = all and all:WaitForChild(look.Symbol, 5)\n\t\t\tif own then mark.Image = own.Texture end\n\t\tend)\n\tend\n" },
 { "\tLeaf = { Size = 0.32,", "\tLeaf = { Symbol = \"Leaf\", Size = 0.32," },
 { "\tSand = { Size = 0.32,", "\tSand = { Symbol = \"Sand\", Size = 0.32," },
} },
}
local plan, bad = {}, {}
for _, e in P do
	local s, src = e[1], e[1].Source:gsub("\r\n", "\n")
	if src:find("KuraiSymbols", 1, true) then table.insert(out, "had it: " .. e[2]) continue end
	for i, r in e[3] do
		local a, b = src:find(r[1], 1, true)
		if not a or src:find(r[1], b + 1, true) then table.insert(bad, e[2] .. " #" .. i .. (a and " twice" or " missing")) continue end
		src = src:sub(1, a - 1) .. r[2] .. src:sub(b + 1)
	end
	local f, err = loadstring(src)
	if not f then table.insert(bad, e[2] .. " " .. tostring(err)) end
	table.insert(plan, { s, src, e[2] })
end
if #bad > 0 then return "NOTHING WRITTEN\n" .. table.concat(bad, "\n") end
if DRY then return "DRY RUN, nothing written. Fits: " .. #plan .. "\n" .. table.concat(out, "\n") end
local root = RS:FindFirstChild("KuraiSymbols")
if not root then
	root = Instance.new("Folder") root.Name = "KuraiSymbols"
	root:SetAttribute("Scratch", "rbxassetid://81543431562318")
	for n, id in { Leaf = "71410360573921", Sand = "78506566510719", Mist = "95940193611100", Cloud = "87551366887575", Stone = "98392300863945", Whirlpool = "73012360563035" } do
		local d = Instance.new("Decal") d.Name, d.Texture, d.Parent = n, "rbxassetid://" .. id, root
	end
	Instance.new("ModuleScript", root).Name = "Symbols"
	local start = Instance.new("Script") start.Name, start.RunContext, start.Parent = "Start", Enum.RunContext.Client, root
	root.Parent = RS
	put(start, "-- KuraiSymbols 2026-12-23: keeps every village symbol equal to the central picture\nrequire(script.Parent:WaitForChild(\"Symbols\")).follow()\n")
end
put(root.Symbols, MODULE)
for _, p in plan do keep(p[1], p[3]) put(p[1], p[2]) table.insert(out, "changed: " .. p[3]) end
-- 3. models: the older headbands get plain steel and cloth, the symbol goes on top
local copy = root.Symbols:Clone() copy.Parent = root
local S = require(copy) copy:Destroy()
local function clean(h, at, size)
	h.TextureID = ""
	local s = h:FindFirstChildOfClass("SurfaceAppearance") or Instance.new("SurfaceAppearance")
	s.ColorMap, s.AlphaMode, s.Parent = "rbxassetid://138993728935833", Enum.AlphaMode.Overlay, h
	h:SetAttribute("SymbolAt", at) h:SetAttribute("SymbolSize", size or 0.25) h:SetAttribute("SymbolBase", h.Size)
end
local side = CFrame.new(-0.578, 0, 0) * CFrame.Angles(0, math.rad(90), 0)
local AT = { Forehead = CFrame.new(0, 0.071, -0.664), Neck = CFrame.new(0, 0.071, -0.664), Durag = CFrame.new(0, 0.135, -0.726), Waist = CFrame.new(0, 0, 0.578) * CFrame.Angles(0, math.pi, 0), ["Left Shoulder"] = side, ["Right Shoulder"] = side }
keep(SS.Assets.Headbands, "Headbands")
local SIZE = { Forehead = 0.23, Neck = 0.23, Durag = 0.22 }
for n, at in AT do clean(SS.Assets.Headbands[n].Handle, at, SIZE[n]) end
local lic = SS:FindFirstChild("KuraiLicensed") and SS.KuraiLicensed:FindFirstChild("Characters and items")
for _, m in { SS.Missions.Headband["Stolen Headband"], lic and lic:FindFirstChild("MissionHeadband") } do
	keep(m, (m.Name:gsub(" ", ""))) clean(m, AT.Forehead, 0.23) m.Color = Color3.fromRGB(26, 26, 28)
	if not m:FindFirstChild("Symbol") then S.plate(m, "Home", false).Parent = m end
end
-- 4. screens, map markers and the decals in the world
local n, V = 0, { Leaf = 1, Sand = 1, Mist = 1, Cloud = 1, Stone = 1, Whirlpool = 1 }
local bar, book = game.StarterGui.Main.HealthBar, SSS.PlayerInteraction.BingoBook.BingoDataHandler
keep(RS.VillageMarkers, "VillageMarkers") keep(bar.Main.Village, "HealthBarVillage") keep(book.VillageIcons, "VillageIcons")
for _, f in { bar.Main.Village, bar.MainOLD.Village, book.VillageIcons } do
	for _, i in f:GetChildren() do if V[i.Name] and i:IsA("ImageLabel") then S.bind(i, i.Name) n += 1 end end
end
for _, m in RS.VillageMarkers:GetChildren() do
	local i = m:FindFirstChild("ImageLabel", true)
	if i and V[m.Name] then S.bind(i, m.Name) n += 1 end
end
book.BingoBook.LocalScript.BountyTemplate.VillageSymbolContainer.Symbol.Image = ""
game.StarterGui.Main.KuraiHud.Crest.VillageIcon.Image, game.StarterGui.Main.TOGHud.VillageIcon.Image = "", ""
local IDS = { ["71410360573921"] = "Leaf", ["85178312810266"] = "Leaf", ["78506566510719"] = "Sand", ["139706869862188"] = "Sand", ["95940193611100"] = "Mist" }
local world = 0
for i, d in workspace:GetDescendants() do
	if i % 8000 == 0 then task.wait() end
	local v = d:IsA("Decal") and IDS[d.Texture:match("%d+") or ""]
	if v then S.bind(d, v) world += 1 end
end
local total = {}
for v, c in S.applyAll() do table.insert(total, v .. " " .. c) end
table.sort(total)
table.insert(out, "screen images " .. n .. ", world decals " .. world .. ", tagged: " .. table.concat(total, ", "))
return table.concat(out, "\n")
