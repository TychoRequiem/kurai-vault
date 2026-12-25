-- Leaf only, after main says Leaf is published. Swaps the plants of every vegetable bed; wood and soil stay. DONE 2026-12-23 in Leaf v181, all 27 beds (placed by hand with the same steps; do not run again).
assert(game.PlaceId == 108793610032865)
local LIMIT = 1
local bk = game.ServerStorage["KuraiModelsReplaced_2026-12-23"]
local src; local m = game:GetService("InsertService"):LoadAsset(97033578923356)
for _, d in m:GetDescendants() do if d:IsA("MeshPart") then src = d end end
local n = 0
for _, g in workspace.KuraiRegions.Leaf:GetDescendants() do
	if g:IsA("Model") and g:FindFirstChild("vegl") and g:FindFirstChild("timber") and g:FindFirstChild("fruit_a") and not g:FindFirstChild("plants") and n < LIMIT then
		n += 1
		local box = Instance.new("Model") box.Name = "garden_plants_old" box:SetAttribute("Path", g:GetFullName()) box:SetAttribute("At", g.timber.Position) box.Parent = bk
		local p = src:Clone() p:ClearAllChildren() p.Name = "plants"
		-- bed model was built turned 180 degrees against its own axes; its floor is 0.35 under the middle of the wood
		p.CFrame = g.timber.CFrame * CFrame.new(0, -.35, 0) * src.CFrame
		p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow, p.DoubleSided = true, false, false, false, false, true
		p.Color, p.Material = Color3.new(1, 1, 1), Enum.Material.SmoothPlastic
		local s = Instance.new("SurfaceAppearance") s.ColorMap, s.NormalMap, s.RoughnessMap = "rbxassetid://103468466989016", "rbxassetid://126904710264360", "rbxassetid://98243224198622" s.Parent = p
		for _, k in { "veg", "vegl", "bamboo", "fruit_a", "cloth2" } do local q = g:FindFirstChild(k) if q then q.Parent = box end end
		p.Parent = g
	end
end
m:Destroy()
return n .. " beds"