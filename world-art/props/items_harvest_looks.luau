-- Harvest looks for main (18519811112): adds Carrot, Tomato, Pepper and Soup to ReplicatedStorage.KuraiItemLooks. Changes nothing that exists, does not save.
-- For the tools: weld = C0 of the look on the Handle. Carrot, Tomato, Pepper: Handle and Grip of Tools.Food.Onigiri. Soup: Handle and Grip of Tools.Food.Ramen.
assert(game.PlaceId == 18519811112 and not game:GetService("RunService"):IsRunning())
local AS = game:GetService("AssetService")
local looks = game:GetService("ReplicatedStorage").KuraiItemLooks
local like = looks.Onigiri
local up = CFrame.Angles(-math.pi / 2, 0, 0)
local ITEMS = {
	Carrot = { mesh = 116785074305545, color = 117165907668498, normal = 121946904708724, rough = 86767197076960, weld = CFrame.new(0, -0.05, -0.18) * up },
	Tomato = { mesh = 105351392251231, color = 138230592595566, normal = 99590959436638, rough = 125498170992142, weld = CFrame.new(0, -0.14, -0.08) * up },
	Pepper = { mesh = 106327589520088, color = 78986616783304, normal = 93937420305585, rough = 80097294010939, weld = CFrame.new(0, -0.02, -0.20) * up },
	Soup = { mesh = 106582460894111, color = 124537952967422, normal = 124002189391710, rough = 115556606291720, weld = CFrame.new(0, 0.10, 0) * CFrame.Angles(math.pi, 0, 0) },
}
local done = {}
for name, item in ITEMS do
	if not looks:FindFirstChild(name) then
		local part = AS:CreateMeshPartAsync(Content.fromUri("rbxassetid://" .. item.mesh), { CollisionFidelity = like.CollisionFidelity, RenderFidelity = like.RenderFidelity })
		for _, key in { "Anchored", "CanCollide", "CanQuery", "CanTouch", "Massless", "Material", "Color", "CastShadow" } do part[key] = like[key] end
		part.Name = name
		part.Size = part.MeshSize
		part.CFrame = like.CFrame
		part:SetAttribute("Items", name)
		local skin = Instance.new("SurfaceAppearance")
		skin.ColorMap = "rbxassetid://" .. item.color
		skin.NormalMap = "rbxassetid://" .. item.normal
		skin.RoughnessMap = "rbxassetid://" .. item.rough
		skin.AlphaMode = Enum.AlphaMode.Overlay
		skin.Parent = part
		part.Parent = looks
		table.insert(done, name .. " " .. tostring(part.Size) .. " weld " .. tostring(item.weld))
	end
end
return table.concat(done, "\n")