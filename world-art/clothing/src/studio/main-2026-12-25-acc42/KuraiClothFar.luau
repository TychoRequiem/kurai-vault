-- KuraiClothing 2026-12-23. Far away the small pieces are not drawn: the drawn shirt and trousers underneath carry the look.
-- One pass a second over the worn pieces, nothing per frame. Pieces carry the tag KuraiCloth and the attribute Part.
local CollectionService = game:GetService("CollectionService")
local MID, FAR, BACK = 70, 200, 6
local SMALL = { MapStrap = true, QuiltKnee = true, LeatherPatch = true, WoodWhistle = true, BuckleStrap = true, LayerShoulder = true, PackStraps = true, SatchelStrap = true, RopeHank = true, Canteen = true, WoodBeads = true, PlateCuff = true, DarkGlasses = true, EarHoops = true, TagNecklace = true, ThighKit = true, Boots = true, ShinTape = true, Sandal = true, PlainSandal = true, Sleeve = true, RobeSleeve = true, SleeveShort = true, SleeveLong = true, ArmWrap = true, ArmGuard = true, Belt = true, ThighPouch = true, Sash = true, RoadStrap = true, LeatherLeg = true, ApronLeg = true, Toes = true, SlimShort = true, CapriHip = true, ShortHip = true, PuffHip = true, FitSleeve = true, ThighKit = true, LongGlove = true, CargoHip = true, CargoPocket = true, Legging = true, ShinWrap = true, BareToes = true, Bracer = true, BloomHip = true, TeeSleeve = true, RibSleeve = true, RibSleeveR = true, RibNeck = true, BraidBelt = true, ForeWrap = true, CoatHem = true, CoatLining = true, StrapShaft = true, CuffHip = true, CalfLeg = true, HalfGlove = true, PlateGuard = true, BaggyHip = true, SkirtVeil = true, SeniorSleeve = true, ScoutBelt = true }
local LARGE = { MapWallet = true, Bedroll = true, ScrollCase = true, Satchel = true, NeckWarmer = true, Trouser = true, LongLeg = true, WideSash = true, Panel = true, Skirt = true, PadSleeve = true, Headband = true, Collar = true, Scarf = true, HeadTie = true, Shawl = true, ZipSleeve = true, SplitSkirtLeg = true, WrapSandal = true, Capri = true, PuffCapri = true, TallBoot = true, SashTail = true, HoodSleeve = true, CargoShort = true, OpenSandal = true, Bloom = true, LongTail = true, CapeArm = true, CuffShort = true, HighBoot = true, BaggyLeg = true, SkirtTail = true, WaistWrap = true }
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
