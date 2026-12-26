--!optimize 2
-- KuraiCloth 2026-12-25: long clothing moves as cloth. Client only, looks only, nothing is replicated.
-- A panel is a skinned MeshPart on the Torso with a grid of bones. One loop for everybody; each garment is a data entry in Garments.
-- How: every bone is a point that swings to where the cloth would hang now (gravity, air, speed), a limb pushes it out on the panel's own side, and its distance to the point above is fixed.
-- All sums are done in the space of the torso, so a teleport cannot whip the cloth. Note: vault-inbox/2026-12-25-helper-moving-cloth.md
local ClothMotion = {}

ClothMotion.Config = {
	On = true,
	Full = 10, -- so many characters move fully
	FullFar = 60, -- studs, at a field of view of 70
	Cheap = 20, -- so many more get one turn per column
	CheapFar = 120,
	Every = 5, -- the nearest so many every frame, the others every second frame
	Half = 25, -- from this distance every second frame too
	Back = 6, -- studs of play, so nobody flickers between two levels
	Budget = 1, -- milliseconds a frame for everything here; who does not fit waits a frame
	Share = 0.06, -- on a slow computer: this part of the frame when that is more, or people would wait for seconds and legs come through
	Pick = 0.2, -- seconds between two choices of who is near
	Tag = "KuraiCloth",
	Step = 1 / 28, -- a longer frame is cut into steps of at most this
	Steps = 4,
}

-- Rest shape, lengths and clearances are read from the bones; only the feel is written here.
-- Bones: pattern (column, row), row 1 = the hinge; Columns and Rows: how many. Side: -1 front, 1 back. Push: limbs that push it.
-- Cut: columns with a slit behind them, { 2 } = columns 2 and 3 do not hold each other. Tail: cloth below the last bone; left out = down to the end of the part.
-- Follow: how far a column goes along when its leg swings outwards. 1 for cloth that runs round the side, little for a flat panel with open sides.
-- Drop: a narrow loose end; on a raised leg the part below the knee slides off the outside and hangs down.
-- Like: name of another garment with the same grid; worn together, this one makes exactly the same turns (and costs next to nothing).
-- Stiff: how fast it returns (rad/s), Damp: 1 = no swinging on. Air: lean at high speed (1 = 45 degrees), Swing: answer to speeding up and stopping, Sway: idle, studs.
-- Fall: lifted cloth with nothing under it drops faster, the higher it stands: Stiff x this when a piece must go down by its own length. 1 = as slow as it swings.
-- Puff: a raised leg pushes from this much further out (trousers are thicker than the leg). Edge: how far the hinge and the held top edge (bone "hold") may ride up on a raised thigh.
-- Hang: the limb it is joined to, "Torso" or a leg: everything is then calculated in the space of that leg and only that leg pushes it. Sides = { -1, 1 }: one part round the leg, column 1 = front, column 2 = back. Open: degrees that such a tube may stand off the leg.
-- Lift (KuraiClothKick 2026-12-26): degrees that a piece may stand up against the torso while the body is low or leans far (sweep, slide, kick; not walk and sprint). In front 70; behind 135, because somebody who slides has it under and behind them. A raised leg takes the limit along for the columns over it.
-- Carry: part of the movement of the point above that a point takes over at once.
-- Loose: how far the hinge may be pushed. Margin: most room between limb and cloth. Wide: how far two columns may be pulled apart.
local BASE = { Hang = "Torso", Columns = 3, Rows = 4, Side = 1, Follow = 0.3, Stiff = 16.5, Fall = 2.8, Damp = 0.85, Air = 0.75, Swing = 0.5, Sway = 0.012, Flutter = 0.05, Loose = 0.1, Margin = 0.18, Wide = 1.15, Carry = 0.6, Most = 1.2, Puff = 0.1, Edge = 0.3 }
ClothMotion.Garments = {
	-- Sand 7
	DressFront = { Bones = "F_c%d_r%d", Side = -1 },
	DressBack = { Bones = "B_c%d_r%d", Side = 1, Air = 0.95 },
	-- Sand 8: wide loose end of the sash
	DuneEnd = { Bones = "E_c%d_r%d", Side = -1, Follow = 0.5, Drop = true },
	-- Sand 9: slit in the middle, front and back
	SplitSkirtFront = { Bones = "F_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1 },
	SplitSkirtBack = { Bones = "B_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95 },
	-- Sand 10: short hem of the vest
	ToggleFront = { Bones = "VF_c%d_r%d", Side = -1, Rows = 2, Follow = 1, Edge = 0.15 },
	ToggleBack = { Bones = "VB_c%d_r%d", Side = 1, Rows = 2, Follow = 1, Edge = 0.15 },
	-- Sand 11: slanted drape
	DrapeFront = { Bones = "F_c%d_r%d", Side = -1, Follow = 1 },
	DrapeBack = { Bones = "B_c%d_r%d", Side = 1, Follow = 1, Air = 0.95 },
	-- Sand 12: open robe
	RobeFrontR = { Bones = "FR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	RobeFrontL = { Bones = "FL_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	RobeBack = { Bones = "B_c%d_r%d", Side = 1, Follow = 1, Air = 0.95 },
	-- Sand 48: open coat
	TravelFrontR = { Bones = "FR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	TravelFrontL = { Bones = "FL_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	TravelBack = { Bones = "B_c%d_r%d", Side = 1, Follow = 1, Air = 0.95 },
	-- Sand 50: dress and open vest on the same grid
	TownDressFront = { Bones = "TF_c%d_r%d", Side = -1, Follow = 1, Tail = 0.465 },
	TownDressBack = { Bones = "TB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Tail = 0.465 },
	TownVestFront = { Bones = "OF_c%d_r%d", Side = -1, Follow = 1, Tail = 0.465, Like = "TownDressFront" },
	TownVestBack = { Bones = "OB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Tail = 0.465, Like = "TownDressBack" },
	-- Sand 52: same grid as Sand 7
	HighRobeFront = { Bones = "F_c%d_r%d", Side = -1 },
	HighRobeBack = { Bones = "B_c%d_r%d", Side = 1, Air = 0.95 },
	-- Sand 53: leather apron
	WorkBibSkirt = { Bones = "WS_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Tail = 0.4, Stiff = 20, Damp = 1, Air = 0.55, Swing = 0.4, Sway = 0.006, Flutter = 0.015 },
	-- Sand 49: wide trouser legs, joined to the leg
	DuskLegR = { Bones = "WR_c%d_r%d", Hang = "Right Leg", Sides = { -1, 1 }, Rows = 3, Follow = 0, Edge = 0, Open = 53, Margin = 0.2, Tail = 0.2183 },
	DuskLegL = { Bones = "WL_c%d_r%d", Hang = "Left Leg", Sides = { -1, 1 }, Rows = 3, Follow = 0, Edge = 0, Open = 53, Margin = 0.2, Tail = 0.2183 },
	-- Leaf 43: long skirt, open in front. KuraiLeafCloth: Edge .05 for 43, 44 and the apron, or their top edge rode over sash and belt in a sprint
	SkirtFrontR = { Bones = "SFR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1, Edge = 0.05 },
	SkirtFrontL = { Bones = "SFL_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1, Edge = 0.05 },
	SkirtBack = { Bones = "SB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95 },
	-- KuraiMistSet9 2026-12-26: Mist 14, split wrap skirt; Mist 15, tunic whose lower half moves
	FogWrapFront = { Bones = "F_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1 },
	FogWrapBack = { Bones = "B_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95 },
	DiagTunicFront = { Bones = "F_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15 },
	DiagTunicBack = { Bones = "B_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15 },
	-- KuraiMistSet10 2026-12-26: Mist 16, long vest; Mist 18, wrap coat (hinge at -.50)
	HighVestFront = { Bones = "VF_c%d_r%d", Side = -1, Rows = 2, Follow = 1 },
	HighVestBack = { Bones = "VB_c%d_r%d", Side = 1, Rows = 2, Follow = 1 },
	TideCoatFront = { Bones = "TCF_c%d_r%d", Side = -1, Follow = 1 },
	TideCoatBack = { Bones = "TCB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95 },
	-- KuraiMistSet11 2026-12-26: Mist 54, hip panels (hinge at -.70); Mist 55, half skirt round the right leg; Mist 56, long apron
	WrapPanelR = { Bones = "HR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	WrapPanelL = { Bones = "HL_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	WrapPanelBack = { Bones = "HB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95 },
	HalfSkirtFront = { Bones = "HF_c%d_r%d", Side = -1, Columns = 2, Follow = 1 },
	HalfSkirtBack = { Bones = "HB_c%d_r%d", Side = 1, Columns = 2, Follow = 1, Air = 0.95 },
	LongBibSkirt = { Bones = "LB_c%d_r%d", Side = -1, Follow = 1, Tail = 0.36 },
	-- KuraiMistSet12 2026-12-26: Mist 57, hem of the top (hinge at -.62); Mist 58, split coat, a tail per leg; Mist 59, jacket and sash ends on one grid
	FunnelTopFront = { Bones = "NF_c%d_r%d", Side = -1, Rows = 2, Follow = 1 },
	FunnelTopBack = { Bones = "NB_c%d_r%d", Side = 1, Rows = 2, Follow = 1 },
	SplitCoatFront = { Bones = "SCF_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1 },
	SplitCoatBack = { Bones = "SCB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95 },
	BoatJacketFront = { Bones = "BF_c%d_r%d", Side = -1, Rows = 2, Follow = 1, Tail = 0.37 },
	BoatJacketBack = { Bones = "BB_c%d_r%d", Side = 1, Rows = 2, Follow = 1, Tail = 0.37 },
	BoatSashEnds = { Bones = "SE_c%d_r%d", Side = -1, Rows = 2, Follow = 1, Tail = 0.37 },
	-- KuraiStoneSet13 2026-12-26: Stone 19, cloth over the left thigh; Stone 20, wrap tunic; Stone 21, robe over one shoulder
	StoneThighFront = { Bones = "STF_c%d_r%d", Side = -1, Columns = 2, Follow = 1 },
	StoneThighBack = { Bones = "STB_c%d_r%d", Side = 1, Columns = 2, Follow = 1, Air = 0.95 },
	StoneWrapTunicFront = { Bones = "SWF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15 },
	StoneWrapTunicBack = { Bones = "SWB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15 },
	StoneOneRobeFrontR = { Bones = "ORR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	StoneOneRobeFrontL = { Bones = "ORL_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 },
	StoneOneRobeBack = { Bones = "ORB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95 },
	-- KuraiStoneSet14 2026-12-26: Stone 22, 23, 24
	StoneDropFront = { Bones = "SDF_c%d_r%d", Side = -1, Columns = 2, Follow = 1 },
	StoneDropBack = { Bones = "SDB_c%d_r%d", Side = 1, Columns = 2, Follow = 1, Air = 0.95 },
	StoneOpenVestFront = { Bones = "OVF_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Edge = 0.05 },
	StoneOpenVestBack = { Bones = "OVB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95, Edge = 0.05 },
	StoneLongClothFront = { Bones = "SLF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },
	StoneLongClothBack = { Bones = "SLB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },
	-- KuraiStoneSet15 2026-12-26: Stone 62 (the apron makes the turns of the tunic), 63 (cloak: front and back of the right leg in one part), 64, 65 (heavy leather)
	StoneFolkTunicFront = { Bones = "FTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Margin = 0.24, Tail = 0.36 },
	StoneFolkTunicBack = { Bones = "FTB_c%d_r%d", Side = 1, Rows = 2, Follow = 1, Air = 0.95, Margin = 0.24 },
	StoneWaistApron = { Bones = "FAP_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Margin = 0.24, Tail = 0.36, Like = "StoneFolkTunicFront" },
	StoneRoundTunicFront = { Bones = "SMF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15, Margin = 0.13 },
	StoneRoundTunicBack = { Bones = "SMB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15, Margin = 0.13 },
	StoneSideCloakHang = { Bones = "SC_c%d_r%d", Sides = { -1, 1 }, Rows = 3, Follow = 1, Edge = 0, Margin = 0.27, Tail = 0.73 },
	StoneElderClothFront = { Bones = "ELF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },
	StoneElderClothBack = { Bones = "ELB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },
	StoneCutterSkirt = { Bones = "CS_c%d_r%d", Side = -1, Follow = 1, Margin = 0.22, Stiff = 20, Damp = 1, Air = 0.55, Swing = 0.4, Sway = 0.006, Flutter = 0.015 },
	-- KuraiCloudSet17 2026-12-26: Cloud 26 to 30, 67, 68, 70; the pleated trousers hang on the legs, as those of Sand 49
	CloudRopeEnds = { Bones = "CRE_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1, Margin = 0.23 },
	CloudPleatLegR = { Bones = "WR_c%d_r%d", Hang = "Right Leg", Sides = { -1, 1 }, Rows = 3, Follow = 0, Edge = 0, Open = 53, Margin = 0.2, Tail = 0.2183 },
	CloudPleatLegL = { Bones = "WL_c%d_r%d", Hang = "Left Leg", Sides = { -1, 1 }, Rows = 3, Follow = 0, Edge = 0, Open = 53, Margin = 0.2, Tail = 0.2183 },
	CloudLongTunicFront = { Bones = "CTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15 },
	CloudLongTunicBack = { Bones = "CTB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15 },
	CloudCrossTunicFront = { Bones = "XTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.05 },
	CloudCrossTunicBack = { Bones = "XTB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.05 },
	CloudLongCoatFront = { Bones = "LCF_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Margin = 0.3, Edge = 0.05 },
	CloudLongCoatBack = { Bones = "LCB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95, Margin = 0.3, Edge = 0.05 },
	CloudTabardFront = { Bones = "TBF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },
	CloudTabardBack = { Bones = "TBB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },
	CloudPleatSkirtFront = { Bones = "PSF_c%d_r%d", Side = -1, Follow = 1, Edge = 0.05 },
	CloudPleatSkirtBack = { Bones = "PSB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Edge = 0.05 },
	CloudSlitSkirtFront = { Bones = "NSF_c%d_r%d", Side = -1, Follow = 1, Edge = 0.05, Margin = 0.24 },
	CloudSlitSkirtBack = { Bones = "NSB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Edge = 0.05, Margin = 0.24 },
	-- Leaf 44: wrap dress and apron, .03 apart on the same grid
	WrapSkirtFront = { Bones = "WF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Tail = 0.54, Edge = 0.05 },
	WrapSkirtBack = { Bones = "WB_c%d_r%d", Side = 1, Rows = 2, Follow = 1, Air = 0.95 },
	LinenApron = { Bones = "AP_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Tail = 0.54, Edge = 0.05, Like = "WrapSkirtFront" },
}
for _, data in ClothMotion.Garments do
	for key, value in BASE do
		if data[key] == nil then data[key] = value end
	end
	data.Lift = data.Lift or data.Side < 0 and 70 or 135 -- KuraiClothKick 2026-12-26
	data.Push = data.Push or data.Hang ~= "Torso" and { data.Hang } or { "Torso", "Right Leg", "Left Leg" }
	if data.Sides then -- every side is a panel of its own
		data.Split = {}
		for at, side in data.Sides do
			local one = {}
			for key, value in data do one[key] = value end
			one.Split, one.Sides, one.Side, one.Columns, one.First, one.Lift = nil, nil, side, 1, at - 1, 135
			data.Split[at] = one
		end
	end
end

---------------------------------------------------------------- the sums (no Roblox services here: dry-test runs this part outside Studio)
local Solver = {}
ClothMotion.Solver = Solver
local GRAVITY = 80 -- only the scale of speeding up against hanging; not the gravity of the place
local SPEED = 24 -- air reaches half its strength here
local FASTEST = 22 -- studs/s, the most a point may move in the space of the torso
local DOWN = Vector3.new(0, -1, 0)
local ZERO = Vector3.new(0, 0, 0)
local LIDMORE = 0.1 -- KuraiClothKick 2026-12-26: radians that cloth may stand higher than the raised leg under it
local LIDFALL = 9 -- radians a second that the limit comes down, so nothing snaps
local FREE = 2.6 -- from here there is no limit
local FIRST = 1.9 -- where the limit starts when the body goes low: above everything that walk, sprint and jump show
local abs, min, max, sin, cos, exp, sqrt, atan2 = math.abs, math.min, math.max, math.sin, math.cos, math.exp, math.sqrt, math.atan2

local LEG = { ["Right Leg"] = 1, ["Left Leg"] = -1 } -- the side they stand on
local FOOT = { [-1] = 0.3, [1] = 0.1 } -- shoes stand out from the leg: toes in front, heel behind; from .3 below the middle of the leg

-- rest: { column = { row = place in torso space } }, half: { limb name = half size }, bottom: height of the hem
function Solver.panel(data, rest, half, bottom)
	local side, rows, cols = data.Side, data.Rows + 1, data.Columns
	local panel = { Data = data, Side = side, N = rows, C = cols, P = {}, V = {}, Rest = {}, Long = {}, Dir = {}, Room = {}, Gain = {}, Wide = {}, Limbs = {}, With = {}, Beside = {}, Edge = {}, Out = {}, Near = {}, Lid = {}, Up = {}, Even = 1 }
	panel.Lift = math.rad(data.Lift)
	panel.Fold = side < 0 and Vector3.new(0, 0.48, 0.88) or nil -- the other end of that limit in front: it does not fold back to the belly over a raised leg (.5 radians)
	if cols > 1 and rest[2][1].X < rest[1][1].X then panel.Even = -1 end
	for c = 1, cols do
		panel.With[c], panel.Beside[c], panel.Near[c], panel.Lid[c] = {}, {}, {}, FIRST
		for k, name in data.Push do -- how much this column belongs to each leg: over its middle all, between the legs half
			local on = LEG[name]
			panel.With[c][k] = on and data.Follow * max(0, min(1, 0.5 + on * rest[c][1].X / (2 * half[name].X))) or 0
			panel.Near[c][k] = on and max(0, min(1, 1.35 - (abs(rest[c][1].X - on * half[name].X) - half[name].X) / 0.3)) or 0 -- 1 over the leg, 0 from .4 beside it
			if panel.With[c][k] > 0.9 then panel.Beside[c][k] = on * rest[c][1].X - half[name].X - 0.05 end
		end
		for r = 1, rows do
			local i = (c - 1) * rows + r
			local p = rest[c][r]
			if not p then
				local a, b = rest[c][r - 2], rest[c][r - 1]
				local way = (b - a).Unit
				p = b + way * (data.Tail or max((b.Y - bottom) / max(-way.Y, 0.3), 0.05))
			end
			rest[c][r] = p
			panel.P[i], panel.V[i], panel.Rest[i] = p, ZERO, p
			panel.Room[i] = {}
			for k, name in data.Push do
				panel.Room[i][k] = max(0.04, min(data.Margin, side * p.Z - half[name].Z))
			end
			if r > 1 then
				local d = p - rest[c][r - 1]
				panel.Long[i], panel.Dir[i] = d.Magnitude, d.Unit
				panel.Gain[i] = 0.65 + 0.55 * (r - 2) / max(rows - 2, 1) -- the hem gives way to the air more than the top
			end
			if c > 1 and not (data.Cut and table.find(data.Cut, c - 1)) then
				panel.Wide[i] = (p - rest[c - 1][r]).Magnitude
			end
		end
	end
	return panel
end

function Solver.reset(panel)
	for i, p in panel.Rest do
		panel.P[i], panel.V[i] = p, ZERO
	end
	for c in panel.Lid do panel.Lid[c] = FIRST end
end

-- a limb as a box: middle, length axis, width axis, and the way its front looks when the limb has only been swung (not twisted)
function Solver.limb(out, cf, half)
	local d = -cf.UpVector
	local c = -d.Y
	local n
	if c > -0.9 then
		n = Vector3.new(0, d.Z, c + d.X * d.X / (1 + c)) -- (0,0,1) turned by the shortest turn from down to the limb
		n = Vector3.new(-d.X * d.Z / (1 + c), n.Y, n.Z)
	else
		n = -cf.LookVector
	end
	local t = n:Cross(d)
	local right, look = cf.RightVector, cf.LookVector
	out.Now, out.At, out.D, out.N, out.T = cf, cf.Position, d, n, t
	out.Y, out.High = half.Y, cf.Position - d * half.Y
	out.Z = half.X * abs(n:Dot(right)) + half.Z * abs(n:Dot(look))
	out.X = half.X * abs(t:Dot(right)) + half.Z * abs(t:Dot(look))
	return out
end

-- cloth that would fall into a limb lies along it: turns the wanted direction (long studs from above) towards the limb it meets
-- the second value: how much the columns beside it may pull (cloth that lies on something stays there)
local function lie(above, dir, long, limbs, room, side, floor, height, drop, puff)
	local most, along, loose = 0, nil, 0
	local p = above + dir * long
	local foot = FOOT[side]
	for k, limb in limbs do
		local q = p - limb.At
		local deep = limb.Z + room[k] + (limb.On ~= 0 and foot * max(0, min(1, q:Dot(limb.D) * 2.5 - 0.75)) or 0) - side * q:Dot(limb.N) + (long * 0.5 + puff) * max(side * limb.D.Z, 0) -- over a raised limb a little before it touches
		if deep > most then
			deep -= 2 * (max(abs(q:Dot(limb.D)) - limb.Y, 0) + max(abs(q:Dot(limb.T)) - limb.X, 0))
			if deep > most then
				most, along = deep, limb.D
				if drop then -- past the knee of a raised leg: off the outside, and down
					loose = max(0, min(1, q:Dot(limb.D) * 2.5 + 0.5)) * max(0, min(1, side * limb.D.Z * 3 - 1.5))
					along = along:Lerp((drop + limb.T * (limb.On * 1.2)).Unit, loose)
				end
			end
		end
	end
	if floor then
		local n = floor.Normal
		local deep = height - p:Dot(n) + long * 0.4
		if deep > most then
			local out = Vector3.new(0, -0.4, side) -- on the floor it spreads away from the body
			out -= n * out:Dot(n)
			if out.Magnitude > 0.05 then most, along = deep, out.Unit end
		end
	end
	if along then return dir:Lerp(along, min(most / (long * 0.6), 1)), 0.15 end
	return dir, 0.5
end

-- pushes a point out of the limbs, always to the panel's own side: it can never come out at the back
-- beside[k]: a column that belongs to leg k stays at least this far out along the leg's own width, so cloth that runs round the side is carried by a leg that goes outwards
local function push(p, limbs, room, side, beside, puff)
	local foot = FOOT[side]
	for k, limb in limbs do
		local q = p - limb.At
		local n = limb.N
		local deep = limb.Z + room[k] + (limb.On ~= 0 and foot * max(0, min(1, q:Dot(limb.D) * 2.5 - 0.75)) or 0) - side * q:Dot(n) + puff * max(side * limb.D.Z, 0)
		if deep > 0 then
			deep -= 2 * (max(abs(q:Dot(limb.D)) - limb.Y, 0) + max(abs(q:Dot(limb.T)) - limb.X, 0)) -- less beyond the edges, so nothing jumps there
			if deep > 0 then p += n * (side * deep) end
		end
		local out = beside[k]
		if out then
			q = p - limb.At
			local lack = out - limb.On * q:Dot(limb.T) - 2 * max(abs(q:Dot(limb.D)) - limb.Y, 0)
			if lack > 0 then p += limb.T * (limb.On * lack) end
		end
	end
	return p
end
Solver.push = push

-- how high a thigh comes out of the garment above, in front of the hinge of a column (up to .25 above it in a sprint). Third value: how far out only the hinge goes, the edge above it stays on the body
local OUT = 0.35 -- outwards for every stud up
local FLAT = 0.45 -- so far the hinge goes out over the top end of a leg
local function rise(panel, limbs, rest)
	local most, out, bulge, side, edge = 0, 0, 0, panel.Side, panel.Data.Edge
	for k, limb in limbs do
		if limb.On ~= 0 then
			-- the flat top end of the leg, that the run, the sweep and the kick push out of the body: its furthest corner, and from there along its edges to the highest place where it leaves the garment
			local n, t, thick, high = limb.N, limb.T, limb.Z + panel.Data.Puff + 0.03, limb.High
			local over = side * (high.Z - rest.Z) + thick * abs(n.Z) + limb.X * abs(t.Z)
			if over > 0.06 and abs(rest.X - high.X) < thick * abs(n.X) + limb.X * abs(t.X) + 0.1 then
				local face, wide = side * n.Z < 0 and -1 or 1, side * t.Z < 0 and -1 or 1
				local up, left = high.Y + face * n.Y * thick + wide * t.Y * limb.X, over
				if wide * t.Y < 0 then
					local far = min(2 * limb.X, left / max(abs(t.Z), 0.01))
					up -= wide * t.Y * far
					left -= far * abs(t.Z)
				end
				if face * n.Y < 0 then up -= face * n.Y * min(2 * thick, left / max(abs(n.Z), 0.01)) end
				up -= rest.Y
				local much = min((over - 0.06) * 10, 1)
				most = max(most, min(up + 0.08, edge + 0.1) * much)
				bulge = max(bulge, min(over + 0.03, FLAT) * max(0, min(1, up * 6 + 1)) * much)
			end
			local ahead = side * limb.D.Z
			if ahead > 0.3 then -- a raised thigh: where its upper side crosses the front of the garment
				local skin = limb.At + limb.N * (side * thick) -- the side of the thigh that looks at the cloth, trousers included
				local along = max((rest.Z + side * 0.05 - skin.Z) / limb.D.Z, -limb.Y)
				if abs(rest.X - skin.X - limb.D.X * along) < limb.X + 0.1 then
					local up = max(min(skin.Y + limb.D.Y * along - rest.Y + 0.02, edge), 0) * min((ahead - 0.3) * 4, 1)
					most, out = max(most, up), max(out, up * OUT)
				end
			end
		end
	end
	return max(most, 0), out, max(bulge, out)
end

-- one step of one panel. down: where things fall, air and lag: pulls, all in torso space (1 = as strong as gravity). floor: { Normal, Height } or nil. low: the body is low or leans far
function Solver.step(panel, h, limbs, down, air, lag, spin, time, floor, low)
	local data, side, rows, cols = panel.Data, panel.Side, panel.N, panel.C
	local P, V, Rest = panel.P, panel.V, panel.Rest
	-- where the cloth wants to hang
	local pull = down + air * data.Air + lag * data.Swing
	local lift = max(pull:Dot(down), 0)
	local out = min(spin.Y * spin.Y * 0.6 / GRAVITY, 0.8) + max(1 - lift, 0) * 0.5 -- turning fast and falling open the skirt
	local aside = pull - down * pull:Dot(down) + Vector3.new(0, 0, side * out)
	local along = max(lift, 0.45)
	local size = aside.Magnitude
	if size > along * data.Most then aside *= along * data.Most / size end -- never stands out like a board
	local hang = (down * along + aside).Unit
	if panel.Own then -- a tube round a leg: little sideways, and not further from the leg than this
		local turn = max(-panel.Open, min(panel.Open, math.atan2(hang.Z, -hang.Y)))
		hang = Vector3.new(hang.X * 0.35, -math.cos(turn), sin(turn)).Unit
	end
	hang -= DOWN
	local blow = min(air.Magnitude, 1)
	local puff = data.Puff
	local least = floor and 0.3 or 1 -- between body and floor it may crumple for a moment, or it could never turn over
	-- a spring that cannot run away at any step (solved for the end of the step)
	local stiff, fall, damp = data.Stiff, data.Stiff * (data.Fall - 1), 2 * data.Damp * h
	if floor and floor.Height > -1.9 then fall = 0 end -- somebody low: soft, the cloth is still turning over
	local Up, Lid, fold = panel.Up, panel.Lid, panel.Fold -- KuraiClothKick 2026-12-26: how high each leg is raised on this side
	if low then
		for k, limb in limbs do Up[k] = limb.On ~= 0 and atan2(side * limb.D.Z, -limb.D.Y) + LIDMORE or 0 end
	end
	if side < 0 then -- KuraiClothKick 2026-12-26: a floor that came near threw the front up over the chest; now its hem goes into the floor, where nobody sees it
		if low then least, fall = 1, data.Stiff * (data.Fall - 1) end
		if low or floor and floor.Height > -2.2 then floor = nil end
	end
	for c = 1, cols do
		local first = (c - 1) * rows + 1
		local up, out, bulge = 0, 0, 0
		if data.Edge > 0 then up, out, bulge = rise(panel, limbs, Rest[first]) end
		panel.Edge[c], panel.Out[c] = up, out
		local base = Rest[first] + Vector3.new(0, up, side * bulge) -- the hinge rides up on the thigh together with the edge
		local above = push(base, limbs, panel.Room[first], side, panel.Beside[c], puff)
		local moved = above - base
		local far = moved.Magnitude
		if far > data.Loose then above = base + moved * (data.Loose / far) end
		moved = above - P[first]
		P[first] = above
		-- a leg that swings outwards takes its cloth along sideways
		local lean = 0
		for n, limb in limbs do
			local share = panel.With[c][n]
			if share > 0 then
				local wayOut = limb.D.X * limb.On
				if wayOut > 0 then lean += share * limb.On * min(wayOut / sqrt(max(1 - wayOut * wayOut, 0.05)), 2.5) end
			end
		end
		local beside = Vector3.new(lean, 0, 0)
		-- KuraiClothKick 2026-12-26: beyond this plane no piece may stand up, and the floor carries it no higher than its hinge
		local beyond, lid = nil, FIRST
		if low then
			lid = max(panel.Lift, Lid[c] - LIDFALL * h)
			for k, near in panel.Near[c] do lid = max(lid, Up[k] * near) end
			if lid < FREE then beyond = Vector3.new(0, sin(lid), side * cos(lid)) end
		end
		Lid[c] = lid
		local height = floor and min(floor.Height, above:Dot(floor.Normal) - 0.1)
		for r = 2, rows do
			local i = first + r - 1
			local old, long, room = P[i], panel.Long[i], panel.Room[i]
			local wave = (data.Sway * sin(time * 1.4 + c * 0.5) + data.Flutter * blow * sin(time * 13 - r * 1.1 + c * 1.7)) * panel.Gain[i]
			local dir, give = lie(above, (panel.Dir[i] + hang * panel.Gain[i] + beside).Unit, long, limbs, room, side, floor, height, data.Drop and down, puff)
			local want = above + dir.Unit * long + Vector3.new(0, 0, wave)
			old += moved * data.Carry -- goes along with the point above it, so the hem does not lag four times
			local way = want - old
			local k = stiff + fall * max(0, min(1, way:Dot(down) * 1.5 / long))
			local v = (V[i] + way * (h * k * k)) / (1 + damp * k + h * h * k * k)
			local speed = v.Magnitude
			if speed > FASTEST then v *= FASTEST / speed end
			local p = old + v * h
			-- the columns hold on to each other, then fixed length, then out of the limbs; twice brings it together
			for _ = 1, 2 do
				for other = i - rows, i + rows, rows * 2 do
					local wide = panel.Wide[max(i, other)]
					local near = P[other]
					if wide and near then
						local d = near - p
						local gap = d.Magnitude
						if gap > wide * data.Wide then
							p += Vector3.new(0, d.Y, d.Z) * (give * (1 - wide * data.Wide / gap)) -- up and forward only: nothing slides off a thigh
						elseif gap < wide * 0.7 and gap > 0.01 then
							p -= d * (0.3 * (wide * 0.7 / gap - 1))
						end
					end
				end
				local line = p - above
				if beyond then
					local back = fold and line:Dot(fold) or 0
					if back > 0 then line -= fold * back end
					local over = line:Dot(beyond)
					if over > 0 then line -= beyond * over end
				end
				local reach = line.Magnitude
				if not (reach > 0.001) then line, reach = panel.Dir[i], 1 end -- never divides by nothing
				p = above + line * (max(min(reach, long), long * least) / reach)
				if side * p.Z < 0.08 then p = Vector3.new(p.X, p.Y, side * 0.08) end
				if floor then
					local deep = p:Dot(floor.Normal) - height
					if deep < 0 then
						p -= floor.Normal * deep
						if beyond then
							local over = (p - above):Dot(beyond)
							if over > 0 then p -= beyond * over end
						end
					end
				end
				p = push(p, limbs, room, side, panel.Beside[c], puff)
			end
			V[i] = (p - old) / h
			moved = p - P[i]
			P[i] = p
			above = p
		end
	end
end

-- how the held top edge gives way to a thigh that rises through the garment above it: up and a little out at the side of that leg, still at the other side
function Solver.edge(panel)
	local C = panel.C
	local up1, up2, out1, out2 = panel.Edge[1] or 0, panel.Edge[C] or 0, panel.Out[1] or 0, panel.Out[C] or 0
	if up1 < 0.002 and up2 < 0.002 then return CFrame.identity end
	local a, b = panel.Rest[1], panel.Rest[(C - 1) * panel.N + 1]
	local wide = max(abs(a.X - b.X), 0.3) * (a.X < b.X and -1 or 1) / 0.8
	local up, out = (up1 + up2) / 2 + 0.1 * abs(up1 - up2), (out1 + out2) / 2 + 0.1 * abs(out1 - out2)
	local middle = CFrame.new((a + b) / 2)
	return middle * CFrame.new(0, up, panel.Side * out) * CFrame.Angles(0, -panel.Side * (out1 - out2) / wide, (up1 - up2) / wide) * middle:Inverse()
end

-- for a panel on a leg: the pulls in the space of that leg, the wind of its own swinging, and how far the tube may open
function Solver.own(body, panel, dt, down, air, lag, floor)
	local i = panel.Own
	local cf, was = body.Limbs[i].Now, body.Was[i]
	if was then
		local wind = (was.Position - body.Now[i].Position) / (max(dt, 1 / 240) * SPEED)
		local size = wind.Magnitude
		air += size > 1 and wind / size or wind
	end
	local open = math.rad(panel.Data.Open or 53)
	if floor then -- a leg near the floor: no room to open under it
		open *= max(0, min(1, (cf.Position:Dot(floor.Normal) - floor.Height - 0.6) * 1.5))
	end
	panel.Open = open
	return cf:VectorToObjectSpace(down), cf:VectorToObjectSpace(air), cf:VectorToObjectSpace(lag)
end

-- a frame of one character: body = { Panels, Now, Was, Half, Limbs }, Now = limb places in torso space (list in the order of body.Names)
function Solver.frame(body, dt, down, air, lag, spin, time, floor, step, most)
	local steps = min(math.ceil(dt / step - 0.05), most)
	if steps < 1 then steps = 1 end
	local h = min(dt / steps, 1 / 20)
	for s = 1, steps do
		for i, now in body.Now do
			local cf = now
			if s < steps and body.Was[i] then cf = body.Was[i]:Lerp(now, s / steps) end
			Solver.limb(body.Limbs[i], cf, body.Half[i])
		end
		for _, panel in body.Panels do
			if panel.Lead then continue end
			if panel.Own then
				local fall, wind, late = Solver.own(body, panel, dt, down, air, lag, floor)
				Solver.step(panel, h, panel.Limbs, fall, wind, late, ZERO, time - dt + s * h, nil)
			else
				Solver.step(panel, h, panel.Limbs, down, air, lag, spin, time - dt + s * h, floor, body.Low)
			end
		end
	end
	for i, now in body.Now do body.Was[i] = now end
end

-- the frame of the bone in column c, row r: down the cloth, and across to the columns beside it
function Solver.turn(panel, points, c, r)
	local rows = panel.N
	local i = (c - 1) * rows + r
	local p = points[i]
	local d = (points[i + 1] - p).Unit
	local up = -d
	local a, b = panel.Wide[i] and i - rows or i, c < panel.C and panel.Wide[i + rows] and i + rows or i
	local across, down = Vector3.new(1, 0, 0), -d.Y
	if down > -0.9 then across = Vector3.new(down + d.Z * d.Z / (1 + down), d.X, -d.X * d.Z / (1 + down)) end -- sideways, turned by the shortest turn from down to the cloth
	across *= panel.Even
	if a ~= b then -- the outer columns twist less: the edge of the cloth reaches past them
		across = across:Lerp((points[b] - points[a] + points[b + 1] - points[a + 1]).Unit, (a == i or b == i) and 0.4 - 0.25 * panel.Data.Follow or 0.7)
	end
	local x = (across - up * across:Dot(up)).Unit
	return CFrame.fromMatrix(p, x, up, x:Cross(up))
end

-- the cheap way: how far one column must swing (radians) to lie in front of the limbs
function Solver.angle(panel, c, down, air)
	local side = panel.Side
	local x = panel.Rest[(c - 1) * panel.N + 1].X
	local pull = down + air * panel.Data.Air
	local most = max(-0.3, min(0.9, math.atan2(side * pull.Z, max(-pull.Y, 0.3))))
	for k, limb in panel.Limbs do
		if panel.Data.Push[k] ~= "Torso" and abs(x - limb.At.X) < limb.X + 0.05 then
			local a = math.atan2(side * limb.D.Z, -limb.D.Y)
			if a > 0.1 and a + 0.12 > most then most = a + 0.12 end
		end
	end
	return min(most, 2.4)
end

---------------------------------------------------------------- the characters
local bodies, list = {}, {} -- [character] = body; list = the same, sorted by distance
local pieces = {} -- [accessory] = character or false (not ready yet)
local frame, clock, sincePick = 0, 0, 1
ClothMotion.Bodies = bodies -- for the test tools
ClothMotion.Stats = { Full = 0, Cheap = 0, Known = 0, Last = 0, Mean = 0, Max = 0, Late = 0, PerBody = 0, Broken = 0 }
local Stats, Config = ClothMotion.Stats, ClothMotion.Config
ClothMotion.Edit = false -- true in the editor: turns go into Bone.CFrame, because nobody plays there

local function write(bone, transform)
	bone.Turn = transform
	if ClothMotion.Edit then bone.Bone.CFrame = bone.Local * transform else bone.Bone.Transform = transform end
end

-- a garment that lies on another with the same grid takes over its turns
local function copy(panel)
	for i, bone in panel.Bones do write(bone, panel.Lead.Bones[i].Turn or CFrame.identity) end
	if panel.Hold and panel.Lead.Hold then write(panel.Hold, panel.Lead.Hold.Turn or CFrame.identity) end
end

-- who leads whom; after every change of clothes
local function lead(body)
	for _, panel in body.Panels do
		panel.Lead = nil
		for _, other in body.Panels do
			if other ~= panel and panel.Data.Like and other.Data == ClothMotion.Garments[panel.Data.Like] and #other.Bones == #panel.Bones then panel.Lead = other end
		end
	end
end

local function flat(panel) -- back to the modelled shape
	for _, bone in panel.Bones do write(bone, CFrame.identity) end
	if panel.Hold then write(panel.Hold, CFrame.identity) end
end

local function release(piece)
	local character = pieces[piece]
	pieces[piece] = nil
	local body = character and bodies[character]
	if not body then return end
	for i = #body.Panels, 1, -1 do
		if body.Panels[i].Piece == piece then
			local panel = table.remove(body.Panels, i)
			if piece.Parent then pcall(flat, panel) end
		end
	end
	lead(body)
	if #body.Panels == 0 then
		bodies[character] = nil
		local at = table.find(list, body)
		if at then table.remove(list, at) end
	end
end
ClothMotion.Release = release

-- the panel of a worn Accessory, one for each side. nil = its bones or limbs are not here yet
local function build(piece, data)
	local character = piece.Parent
	local handle = piece:FindFirstChild("Handle")
	local torso = character and character:FindFirstChild(data.Hang)
	if not (handle and torso and handle:IsA("MeshPart")) then return nil end
	-- where the part sits on the torso: from the clothing data, or as it is now
	local offset = piece:GetAttribute("Offset")
	local seat = torso.CFrame:ToObjectSpace(handle.CFrame)
	if offset then seat = CFrame.new(offset.Position * (torso.Size / Vector3.new(data.Hang == "Torso" and 2 or 1, 2, 1))) * offset.Rotation end
	local rest, bones, half = {}, {}, {}
	local home = {} -- [bone] = rest place in torso space
	local function place(bone)
		if not home[bone] then
			local parent = bone.Parent
			home[bone] = (parent == handle and seat or place(parent)) * bone.CFrame
		end
		return home[bone]
	end
	for c = 1, data.Columns do
		rest[c] = {}
		for r = 1, data.Rows do
			local bone = handle:FindFirstChild(string.format(data.Bones, c + (data.First or 0), r), true)
			if not bone then return nil end
			place(bone)
			rest[c][r] = home[bone].Position
			bones[(c - 1) * data.Rows + r] = { Bone = bone, Local = bone.CFrame, Home = home[bone] }
		end
	end
	for _, name in data.Push do
		local limb = character:FindFirstChild(name)
		if not limb then return nil end
		half[name] = limb.Size / 2
	end
	local panel = Solver.panel(data, rest, half, seat.Position.Y - handle.Size.Y / 2)
	panel.Piece, panel.Handle, panel.Bones, panel.Angle = piece, handle, bones, {}
	local hold = bones[1].Bone.Parent -- the still bone above row 1: gives way to a thigh that rises under it
	if hold:IsA("Bone") and hold.Parent ~= handle and data.Edge > 0 then
		panel.Hold = { Bone = hold, Local = hold.CFrame, Home = home[hold], In = hold.CFrame:Inverse() * place(hold.Parent):Inverse() }
	end
	for c = 1, data.Columns do
		panel.Angle[c] = 0
		for r = 1, data.Rows do
			local bone = bones[(c - 1) * data.Rows + r]
			local parent = bone.Bone.Parent
			local above = r > 1 and bones[(c - 1) * data.Rows + r - 1]
			bone.Chain = above and above.Bone == parent or false
			bone.Fix = Solver.turn(panel, panel.Rest, c, r):Inverse() * bone.Home
			bone.In = bone.Local:Inverse() * (bone.Chain and CFrame.identity or (parent == handle and seat or place(parent)):Inverse())
		end
	end
	return panel, half
end

-- false = not a garment of ours, nil = not ready
local function attach(piece)
	local data = ClothMotion.Garments[piece:GetAttribute("Part")]
	if not data then return false end
	local character = piece.Parent
	local torso = character and character:FindFirstChild("Torso")
	if not torso then return nil end
	local panels, half = {}, nil
	for at, one in data.Split or { data } do
		panels[at], half = build(piece, one)
		if not panels[at] then return nil end
	end
	local body = bodies[character]
	if not body then
		body = { Character = character, Torso = torso, Root = character:FindFirstChild("HumanoidRootPart") or torso, Panels = {}, Names = {}, Parts = {}, Now = {}, Was = {}, Half = {}, Limbs = {}, Level = 0, Wait = 0, Far = 0, Phase = #list, Air = nil }
		bodies[character] = body
		table.insert(list, body)
	end
	for k, name in data.Push do
		local at = table.find(body.Names, name)
		if not at then
			at = #body.Names + 1
			body.Names[at], body.Parts[at], body.Half[at], body.Limbs[at] = name, character[name], half[name], { On = LEG[name] or 0 }
		end
		for _, panel in panels do
			panel.Limbs[k] = body.Limbs[at]
			if data.Hang ~= "Torso" then
				panel.Own, panel.Limbs[k] = at, Solver.limb({ On = 0 }, CFrame.identity, half[name])
			end
		end
	end
	for _, panel in panels do table.insert(body.Panels, panel) end
	lead(body)
	body.Fresh, sincePick = true, 1
	return character
end
ClothMotion.Attach = function(piece)
	local ok = attach(piece)
	if ok ~= false then pieces[piece] = ok or false end
	return ok
end

-- where the character is, in the space of its torso
local function read(body, dt)
	local at = body.Torso.CFrame
	for i, part in body.Parts do
		body.Now[i] = part == body.Torso and CFrame.identity or at:ToObjectSpace(part.CFrame)
	end
	local speed = body.Root.AssemblyLinearVelocity
	if body.Speed then speed = body.Speed end -- test tools
	local was = body.At
	if body.Fresh or not was or dt > 0.4 or (at.Position - was.Position).Magnitude > max(12, 300 * dt) then
		for _, panel in body.Panels do Solver.reset(panel) end
		table.clear(body.Was)
		body.Air, body.Lag, body.Spin, was, body.Fresh, body.Settle = speed, ZERO, ZERO, at, false, true
	end
	local ease = 1 - exp(-dt * 18)
	local air = body.Air:Lerp(speed, ease)
	local lag = (body.Air - air) / (max(dt, 1 / 240) * GRAVITY)
	if lag.Magnitude > 1 then lag = lag.Unit end
	body.Lag = body.Lag:Lerp(lag, ease)
	local axis, angle = was:ToObjectSpace(at):ToAxisAngle()
	body.Spin = body.Spin:Lerp(axis * min(angle / max(dt, 1 / 240), 25), ease)
	body.Air, body.At = air, at
	local size = air.Magnitude
	return at:VectorToObjectSpace(DOWN), at:VectorToObjectSpace(air * (-size / (size * size + SPEED * SPEED))), at:VectorToObjectSpace(body.Lag), body.Spin, at
end

-- the floor under somebody low or lying: one short ray, again after every fifth of a second
local rays
local function ground(body, at, time)
	local up, sunk = at.UpVector.Y, body.Root.Position.Y - at.Position.Y
	if up < 0.8 or sunk > 0.53 then body.Down = time end -- KuraiClothKick 2026-12-26: our sprint leans to .84 and sinks .49, that must not count
	body.Low = body.Down and time - body.Down < 0.3 -- and a little longer, until cloth and leg are down again
	if up > 0.85 and sunk < 0.4 then
		body.Floor, body.Cast = nil, nil
	elseif not body.Cast or time - body.Cast > 0.2 then
		rays = rays or RaycastParams.new()
		rays.FilterDescendantsInstances = { body.Character }
		rays.RespectCanCollide = true
		body.Floor, body.Cast = workspace:Raycast(at.Position, Vector3.new(0, -4, 0), rays), time
	end
end

local function full(body, dt, time)
	local down, air, lag, spin, at = read(body, dt)
	ground(body, at, time)
	local floor
	if body.Floor then
		local n = at:VectorToObjectSpace(body.Floor.Normal)
		floor = { Normal = n, Height = body.Floor.Normal:Dot(body.Floor.Position - at.Position) + 0.04 }
	end
	if body.Settle then -- just dressed, respawned or teleported: fall into place before it is seen
		body.Settle = false
		for _ = 1, 12 do Solver.frame(body, 1 / 30, down, air, lag, spin, time + body.Phase, floor, 1 / 30, 1) end
	end
	Solver.frame(body, dt, down, air, lag, spin, time + body.Phase, floor, Config.Step, Config.Steps)
	for _, panel in body.Panels do
		if panel.Lead then continue end
		local rows, P = panel.Data.Rows, panel.P
		if not (P[#P].Magnitude < 20) then -- should never happen; if it does, back to the modelled shape and on
			Solver.reset(panel)
			Stats.Broken += 1
		end
		local hold, back = panel.Hold, nil
		if hold then -- the top edge moves out, the rows below keep their own place
			local out = Solver.edge(panel)
			write(hold, hold.In * out * hold.Home)
			back = out:Inverse()
		end
		for c = 1, panel.C do
			local before
			for r = 1, rows do
				local bone = panel.Bones[(c - 1) * rows + r]
				local now = Solver.turn(panel, P, c, r) * bone.Fix
				write(bone, bone.In * (bone.Chain and before:ToObjectSpace(now) or back and back * now or now))
				before = now
			end
		end
	end
	for _, panel in body.Panels do if panel.Lead then copy(panel) end end
end

local function cheap(body, dt)
	local down, air = read(body, dt)
	for i, now in body.Now do Solver.limb(body.Limbs[i], now, body.Half[i]) end
	local ease = 1 - exp(-dt * 16)
	for _, panel in body.Panels do
		if panel.Lead then continue end
		local fall, wind = down, air
		if panel.Own then fall, wind = Solver.own(body, panel, dt, down, air, ZERO) end
		for c = 1, panel.C do
			local angle = panel.Angle[c]
			local want = Solver.angle(panel, c, fall, wind)
			angle = want > angle and want or angle + (want - angle) * ease -- a leg pushes at once, falling back is soft
			panel.Angle[c] = angle
			local bone = panel.Bones[(c - 1) * panel.Data.Rows + 1]
			local home = bone.Home
			write(bone, bone.In * (CFrame.new(home.Position) * CFrame.Angles(-panel.Side * angle, 0, 0) * home.Rotation))
		end
	end
	for _, panel in body.Panels do if panel.Lead then copy(panel) end end
end

local function level(body, new)
	if body.Level == new then return end
	body.Level, body.Wait, body.Fresh = new, 0, true
	for _, panel in body.Panels do
		if new < 2 then pcall(flat, panel) end
	end
end

local function pick(everyone)
	-- pieces whose bones came later than the piece itself, or that were dressed outside the world (a stored character)
	for piece, character in pieces do
		if character == false and piece:IsDescendantOf(workspace) then
			local ok = attach(piece)
			if ok ~= nil then pieces[piece] = ok or nil end
		end
	end
	local camera = workspace.CurrentCamera
	local eye, look = camera.CFrame.Position, camera.CFrame.LookVector
	local zoom = 70 / max(camera.FieldOfView, 1)
	local wide = math.cos(math.rad(min(camera.FieldOfView * 0.95 + 8, 89))) -- half the picture from corner to corner, and a little
	for _, body in list do
		body.Away = not body.Torso:IsDescendantOf(workspace) -- put away: no work until it is back
		local d = body.Torso.Position - eye
		local far = d.Magnitude
		body.Seen = everyone or far < 12 or d:Dot(look) > far * wide
		body.Far = body.Away and 1e6 or everyone and 0 or body.Seen and far / zoom or far / zoom + 1000
	end
	table.sort(list, function(a, b) return a.Far < b.Far end)
	local fulls, cheaps = 0, 0
	for _, body in list do
		local play = body.Level == 2 and Config.Back or 0
		if body.Far < Config.FullFar + play and fulls < Config.Full then
			fulls += 1
			level(body, 2)

		elseif body.Far < Config.CheapFar + (body.Level == 1 and Config.Back or 0) and cheaps < Config.Cheap then
			cheaps += 1
			level(body, 1)
		else
			level(body, 0)
		end
	end
	Stats.Full, Stats.Cheap, Stats.Known = fulls, cheaps, #list
end

-- one frame for everybody. The test tools call it by hand.
function ClothMotion.Pump(dt, everyone)
	if not Config.On then return end
	local start = os.clock()
	frame += 1
	clock += dt
	sincePick += dt
	if sincePick > Config.Pick then
		sincePick = 0
		pick(everyone)
	end
	local limit, done, late = start + max(Config.Budget / 1000, dt * Config.Share), 0, 0
	for pass = 1, 2 do -- those who had to wait go first
		for i, body in list do
			if body.Level == 0 then continue end
			if pass == 1 then body.Wait += dt end
			if body.Frame ~= frame and (pass == 2 or body.Skipped or i == 1) then
				body.Frame = frame
				local turn = body.Level == 2 and (i <= Config.Every and body.Far < Config.Half or (frame + body.Phase) % 2 == 0) or body.Level == 1 and (frame + body.Phase) % 2 == 0
				if turn or body.Skipped then
					if os.clock() > limit then
						body.Skipped = true
						late += 1
					else
						body.Skipped = false
						if body.Level == 2 then full(body, body.Wait, clock) else cheap(body, body.Wait) end
						body.Wait = 0
						done += 1
					end
				end
			end
		end
	end
	local took = (os.clock() - start) * 1000
	Stats.Last, Stats.Late = took, Stats.Late + late
	Stats.Mean += (took - Stats.Mean) * 0.02
	Stats.Max = max(Stats.Max, took)
	if done > 0 then Stats.PerBody += (took / done - Stats.PerBody) * 0.02 end
end

function ClothMotion.Reset()
	for _, body in list do body.Fresh = true end
	Stats.Max, Stats.Late = 0, 0
end

-- the only connection: one loop on this client
function ClothMotion.Start()
	if ClothMotion.Loop then return end
	local tags = game:GetService("CollectionService")
	local function add(piece)
		if not ClothMotion.Garments[piece:GetAttribute("Part")] or not (piece.Parent and piece.Parent:FindFirstChild("Torso")) then return end -- the pieces of the wardrobe itself are not worn
		if piece:IsDescendantOf(workspace) then ClothMotion.Attach(piece) else pieces[piece] = false end
	end
	ClothMotion.Added = tags:GetInstanceAddedSignal(Config.Tag):Connect(add)
	ClothMotion.Removed = tags:GetInstanceRemovedSignal(Config.Tag):Connect(release)
	for _, piece in tags:GetTagged(Config.Tag) do add(piece) end
	-- PreRender: the limbs already stand as this frame shows them, animation included
	ClothMotion.Loop = game:GetService("RunService").PreRender:Connect(function(dt)
		if #list == 0 and next(pieces) == nil then return end
		debug.profilebegin("KuraiClothMotion")
		ClothMotion.Pump(dt)
		debug.profileend()
	end)
end

function ClothMotion.Stop()
	for _, name in { "Loop", "Added", "Removed" } do
		if ClothMotion[name] then ClothMotion[name]:Disconnect() end
		ClothMotion[name] = nil
	end
	for piece in pieces do release(piece) end
	table.clear(pieces)
end

return ClothMotion
