-- Kurai: takes over the village symbols everywhere in the open place (2026-12-23). Edit only, publishes nothing.
-- Change a symbol: ReplicatedStorage > KuraiSymbols > click the village (Leaf, Sand, Mist, Cloud, Stone, Whirlpool) > paste the new picture in Texture.
-- Then paste this in the command bar (View > Command Bar). The picture has to be white on transparent, square; every place gives it its own tint.
local folder = game:GetService("ReplicatedStorage"):FindFirstChild("KuraiSymbols")
assert(folder, "KuraiSymbols is not in this place yet")
local copy = folder.Symbols:Clone() -- a copy, so a changed module is read again
copy.Parent = folder
local ok, count = pcall(function() return require(copy).applyAll() end)
copy:Destroy()
assert(ok, count)
local line = {}
for village, n in count do table.insert(line, village .. " " .. n) end
table.sort(line)
print("[KuraiSymbols] " .. game.Name .. ": " .. table.concat(line, ", "))
return table.concat(line, ", ")
