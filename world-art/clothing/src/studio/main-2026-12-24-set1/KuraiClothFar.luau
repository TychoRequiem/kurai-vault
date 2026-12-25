-- KuraiClothing 2026-12-23. Far away the small pieces are not drawn: the drawn shirt and trousers underneath carry the look.
-- One pass a second over the worn pieces, nothing per frame. Pieces carry the tag KuraiCloth and the attribute Part.
local CollectionService = game:GetService("CollectionService")
local MID, FAR, BACK = 70, 200, 6
local SMALL = { Boots = true, ShinTape = true, Sandal = true, PlainSandal = true, Sleeve = true, RobeSleeve = true, SleeveShort = true, SleeveLong = true, ArmWrap = true, ArmGuard = true, Belt = true, ThighPouch = true, Sash = true, RoadStrap = true, LeatherLeg = true, ApronLeg = true, Toes = true, SlimShort = true, CapriHip = true, FitSleeve = true, ThighKit = true, LongGlove = true }
local LARGE = { Trouser = true, LongLeg = true, WideSash = true, Panel = true, Skirt = true, PadSleeve = true, Headband = true, Collar = true, Scarf = true, HeadTie = true, Shawl = true, ZipSleeve = true, SplitSkirtLeg = true, WrapSandal = true, Capri = true, PuffCapri = true, TallBoot = true, SashTail = true }
local level = setmetatable({}, { __mode = "k" })

local function pass()
	local camera = workspace.CurrentCamera
	local eye, seen = camera.CFrame.Position, {}
	local zoom = 70 / math.max(camera.FieldOfView, 1)
	for _, piece in CollectionService:GetTagged("KuraiCloth") do
		local body = piece.Parent
		local handle = piece:FindFirstChild("Handle")
		if handle and body and body:IsDescendantOf(workspace) then
			local far = seen[body]
			if not far then
				far = ((body:FindFirstChild("HumanoidRootPart") or handle).Position - eye).Magnitude / zoom
				seen[body] = far
			end
			local old = level[handle] or 0
			local new = far > FAR + (old < 2 and BACK or 0) and 2 or far > MID + (old < 1 and BACK or 0) and 1 or 0
			if new ~= old then
				level[handle] = new
				local part = piece:GetAttribute("Part")
				local hide = new >= 1 and SMALL[part] or new == 2 and LARGE[part]
				handle.LocalTransparencyModifier = hide and 1 or 0
			end
		end
	end
end

while true do
	task.wait(1)
	pass()
end

