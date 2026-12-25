-- KuraiAccessories 2026-12-23: how accessories sit on what is worn under them, and hair under hoods and hats. Used by the server (Wear) and the clothing screen (Dress).
-- The models fit over a flak vest. ThinScale and ThinShift on a part say how it moves in when the chest is bare (ThinOn = "Hip": when there is no belt).
local Fit = {}
local VEST = { Vest = true, ChestArmor = true }

-- list: the worn parts. Returns how bare chest and hips are: 0 = vest, 1 = shirt only
function Fit.level(list, flak)
	local chest, hip = 1, 1
	for _, part in list do
		local slot = part:GetAttribute("Slot")
		if VEST[part:GetAttribute("Part")] then
			chest, hip = 0, 0
		elseif slot == "Chest" then
			chest, hip = math.min(chest, 0.55), math.min(hip, 0.55)
		elseif slot == "Waist" then
			hip = 0
		end
	end
	if flak then return 0, 0 end
	return chest, hip
end

-- size factor and move of one part, in the space of its limb
function Fit.at(part, chest, hip)
	local scale, shift = part:GetAttribute("ThinScale"), part:GetAttribute("ThinShift")
	if not scale and not shift then return nil end
	local bare = part:GetAttribute("ThinOn") == "Hip" and hip or chest
	return Vector3.one:Lerp(scale or Vector3.one, bare), (shift or Vector3.zero) * bare
end

function Fit.offset(offset, grow, shift)
	return CFrame.new(offset.Position * grow + shift) * offset.Rotation
end

function Fit.hides(list)
	for _, part in list do
		if part:GetAttribute("HidesHair") then return true end
	end
	return false
end

-- KuraiCloth1 2026-12-24: bare toes in open sandals (Handle attribute Skin) take the colour of the limb they sit on
function Fit.skin(part, limb)
	local surface = part:GetAttribute("Skin") and part:FindFirstChildOfClass("SurfaceAppearance")
	if surface then surface.Color = limb.Color end
	return surface ~= nil and surface ~= false
end

-- hair = an Accessory with IsHair in it
function Fit.hair(model, hide)
	for _, item in model:GetChildren() do
		if item:IsA("Accessory") and item:FindFirstChild("IsHair") then
			for _, part in item:GetDescendants() do
				if part:IsA("BasePart") then
					local was = part:GetAttribute("HairWas")
					if hide and not was then
						part:SetAttribute("HairWas", part.Transparency)
						part.Transparency = 1
					elseif was and not hide then
						part.Transparency = was
						part:SetAttribute("HairWas", nil)
					end
				end
			end
		end
	end
end

return Fit

