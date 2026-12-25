-- Kurai package check (2026-12-23). Reads only. Run in Edit in any Kurai place: compares every package with its newest published version.
-- MAIN after publishing: DIFF has to be 0 (anything listed was forgotten). VILLAGE after updating: DIFF has to be 0 too.
-- Selects every package that differs, so they can be right-clicked in the Explorer.
local places = { [18519811112] = "main", [108793610032865] = "Leaf", [98054327347819] = "Sand", [118521070278340] = "Mist" }
local place = assert(places[game.PlaceId], "not a Kurai place")
local PROPS = { "MeshId", "TextureID", "SoundId", "AnimationId", "Value", "Text", "Image", "ShirtTemplate", "PantsTemplate", "Color", "Material", "Transparency", "Enabled", "Disabled", "Texture", "Visible", "BackgroundColor3", "TextColor3", "ImageColor3" }
local seen = 0
local function hash(h, s)
	h = (h * 31 + #s) % 2147483647
	for i = 1, #s do h = (h * 31 + s:byte(i)) % 2147483647 end
	return h
end
local function print_of(root)
	local total, count, all = 0, 0, root:GetDescendants()
	table.insert(all, root)
	for _, d in all do
		if d:IsA("PackageLink") then continue end
		count += 1 seen += 1
		if seen % 1500 == 0 then task.wait() end
		local x = hash(7, (d == root and "" or d.Name) .. d.ClassName)
		if d:IsA("LuaSourceContainer") then x = hash(x, d.Source) end
		for _, k in PROPS do
			local ok, v = pcall(function() return d[k] end)
			if ok and typeof(v) ~= "Instance" then x = hash(x, k .. tostring(v)) end
		end
		total = (total + x) % 2147483647
	end
	return total, count
end
local old, links, diff, bad, same, pick = game.ServerStorage:FindFirstChild("KuraiCombatOld"), {}, {}, {}, 0, {}
for _, l in game:GetDescendants() do
	if l:IsA("PackageLink") and not (old and l:IsDescendantOf(old)) and not l:IsDescendantOf(workspace) and not l:GetFullName():find("Kit") then table.insert(links, l) end
end
for _, l in links do
	local id, root = l.PackageId:match("%d+"), l.Parent
	local ok, got = pcall(function() return game:GetObjects("rbxassetid://" .. id) end)
	if ok and got[1] then
		local a, n = print_of(root)
		local b, m = print_of(got[1])
		if a == b then same += 1 else table.insert(diff, `{root:GetFullName()} ({id}) here {n}, published {m}`) table.insert(pick, root) end
		for _, x in got do x:Destroy() end
	else
		table.insert(bad, `{root:GetFullName()} ({id}) could not be loaded`)
	end
	task.wait()
end
table.sort(diff)
game:GetService("Selection"):Set(pick)
return `{place}: same {same}, DIFF {#diff}, not loaded {#bad}\n` .. table.concat(diff, "\n") .. "\n" .. table.concat(bad, "\n")