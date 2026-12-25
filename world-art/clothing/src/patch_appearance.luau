	-- KuraiClothing 2026-12-22: slim 3D parts (vest, boots, belt...) that belong to our shirts
	local clothingFolder = game.ServerStorage:FindFirstChild("KuraiClothing")
	if clothingFolder and not (Stats.Morph.Value ~= "" and Stats.MorphEnabled.Value == true) then
		local Wear = require(clothingFolder.Wear)
		local outfit = Wear.Find(Stats.Shirt.Value)
		if outfit then
			for _, piece in Wear.Dress(character, outfit, Stats.Village.Value, {band = band}) do
				if piece:GetAttribute("Part") == "Headband" then -- the blank band replaces the old textured one
					for _, old in character:GetChildren() do
						if old:IsA("Accessory") and old:FindFirstChild("IsHeadband") then old:Destroy() end
					end
				end
				table.insert(AppearanceThings, piece)
			end
		else
			Wear.Undress(character)
		end
	end
