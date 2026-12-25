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
	Half = 25, -- from this distance every second frame
	Back = 6, -- studs of play, so nobody flickers between two levels
	Budget = 1, -- milliseconds a frame for everything here; who does not fit waits a frame
	Pick = 0.2, -- seconds between two choices of who is near
	Tag = "KuraiCloth",
	Step = 1 / 45, -- a longer frame is cut into steps of at most this
	Steps = 5,
}

-- Rest shape, lengths and clearances are read from the bones; only the feel is written here.
-- Bones: pattern (column, row), row 1 = the hinge. Tail = cloth below the last bone. Side: -1 front, 1 back. Push: limbs that push it.
-- Stiff: how fast it returns (rad/s), Damp: 1 = no swinging on. Air: lean at high speed (1 = 45 degrees), Swing: answer to speeding up and stopping, Sway: idle, studs.
-- Carry: part of the movement of the point above that a point takes over at once.
-- Loose: how far the hinge may be pushed. Margin: most room between limb and cloth. Wide: how far two columns may be pulled apart.
local BASE = { Hang = "Torso", Columns = 3, Rows = 4, Tail = 0, Side = 1, Stiff = 16.5, Damp = 0.85, Air = 0.75, Swing = 0.5, Sway = 0.012, Flutter = 0.05, Loose = 0.1, Margin = 0.18, Wide = 1.15, Carry = 0.6, Most = 1.2 }
ClothMotion.Garments = {
	DressFront = { Bones = "F_c%d_r%d", Tail = 0.375, Side = -1, Push = { "Torso", "Right Leg", "Left Leg" } },
	DressBack = { Bones = "B_c%d_r%d", Tail = 0.375, Side = 1, Push = { "Torso", "Right Leg", "Left Leg" }, Air = 0.95 },
}
for _, data in ClothMotion.Garments do
	for key, value in BASE do
		if data[key] == nil then data[key] = value end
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
local abs, min, max, sin, exp, sqrt = math.abs, math.min, math.max, math.sin, math.exp, math.sqrt

-- rest: { column = { row = place in torso space } }, half: { limb name = half size }
function Solver.panel(data, rest, half)
	local side, rows, cols = data.Side, data.Rows + 1, data.Columns
	local panel = { Data = data, Side = side, N = rows, C = cols, P = {}, V = {}, Rest = {}, Long = {}, Dir = {}, Room = {}, Gain = {}, Wide = {}, Near = {}, Limbs = {} }
	for c = 1, cols do
		for r = 1, rows do
			local i = (c - 1) * rows + r
			local p = rest[c][r]
			if not p then
				local a, b = rest[c][r - 2], rest[c][r - 1]
				p = b + (b - a).Unit * data.Tail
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
			if c > 1 then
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
	out.At, out.D, out.N, out.T = cf.Position, d, n, t
	out.Y = half.Y
	out.Z = half.X * abs(n:Dot(right)) + half.Z * abs(n:Dot(look))
	out.X = half.X * abs(t:Dot(right)) + half.Z * abs(t:Dot(look))
	return out
end

-- the second value: how much the columns beside it may pull (cloth that lies on something stays there)
-- cloth that would fall into a limb lies along it: turns the wanted direction (long studs from above) towards the limb it meets
local function lie(above, dir, long, limbs, room, side, floor)
	local most, along = 0, nil
	local p = above + dir * long
	for k, limb in limbs do
		local q = p - limb.At
		local deep = limb.Z + room[k] - side * q:Dot(limb.N) + long * 0.5 * max(side * limb.D.Z, 0) -- over a raised limb a little before it touches
		if deep > most then
			deep -= 2 * (max(abs(q:Dot(limb.D)) - limb.Y, 0) + max(abs(q:Dot(limb.T)) - limb.X, 0))
			if deep > most then most, along = deep, limb.D end
		end
	end
	if floor then
		local n = floor.Normal
		local deep = floor.Height - p:Dot(n)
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
local function push(p, limbs, room, side)
	for k, limb in limbs do
		local q = p - limb.At
		local n = limb.N
		local deep = limb.Z + room[k] - side * q:Dot(n)
		if deep > 0 then
			deep -= 2 * (max(abs(q:Dot(limb.D)) - limb.Y, 0) + max(abs(q:Dot(limb.T)) - limb.X, 0)) -- less beyond the edges, so nothing jumps there
			if deep > 0 then p += n * (side * deep) end
		end
	end
	return p
end
Solver.push = push

-- one step of one panel. down: where things fall, air and lag: pulls, all in torso space (1 = as strong as gravity). floor: { Normal, Height } or nil
function Solver.step(panel, h, limbs, down, air, lag, spin, time, floor)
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
	local hang = (down * along + aside).Unit - DOWN
	local blow = min(air.Magnitude, 1)
	-- a spring that cannot run away at any step (solved for the end of the step)
	local k = data.Stiff * data.Stiff
	local soft = 1 / (1 + h * 2 * data.Damp * data.Stiff + h * h * k)
	for c = 1, cols do
		local first = (c - 1) * rows + 1
		local above = push(Rest[first], limbs, panel.Room[first], side)
		local moved = above - Rest[first]
		local far = moved.Magnitude
		if far > data.Loose then above = Rest[first] + moved * (data.Loose / far) end
		moved = above - P[first]
		P[first] = above
		for r = 2, rows do
			local i = first + r - 1
			local old, long, room = P[i], panel.Long[i], panel.Room[i]
			local wave = (data.Sway * sin(time * 1.4 + c * 0.5) + data.Flutter * blow * sin(time * 13 - r * 1.1 + c * 1.7)) * panel.Gain[i]
			local dir, give = lie(above, (panel.Dir[i] + hang * panel.Gain[i]).Unit, long, limbs, room, side, floor)
			local want = above + dir.Unit * long + Vector3.new(0, 0, wave)
			old += moved * data.Carry -- goes along with the point above it, so the hem does not lag four times
			local v = (V[i] + (want - old) * (h * k)) * soft
			local speed = v.Magnitude
			if speed > FASTEST then v *= FASTEST / speed end
			local p = old + v * h
			-- the columns hold on to each other, then fixed length, then out of the limbs; three times brings it together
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
				p = above + (p - above).Unit * long
				if side * p.Z < 0.08 then p = Vector3.new(p.X, p.Y, side * 0.08) end
				if floor then
					local low = p:Dot(floor.Normal) - floor.Height
					if low < 0 then p -= floor.Normal * low end
				end
				p = push(p, limbs, room, side)
			end
			V[i] = (p - old) / h
			moved = p - P[i]
			P[i] = p
			above = p
		end
	end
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
			Solver.step(panel, h, panel.Limbs, down, air, lag, spin, time - dt + s * h, floor)
		end
	end
	for i, now in body.Now do body.Was[i] = now end
end

-- the frame of the bone in column c, row r: down the cloth, and across to the columns beside it
function Solver.turn(panel, points, c, r)
	local rows = panel.N
	local i = (c - 1) * rows + r
	local p = points[i]
	local up = (p - points[i + 1]).Unit
	local a, b = c > 1 and i - rows or i, c < panel.C and i + rows or i
	local across = points[b] - points[a] + points[b + 1] - points[a + 1]
	local even = Vector3.new(across.X < 0 and -1 or 1, 0, 0)
	across = even:Lerp(across.Unit, (a == i or b == i) and 0.35 or 0.7) -- the outer columns twist less: the edge of the cloth reaches past them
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
ClothMotion.Stats = { Full = 0, Cheap = 0, Known = 0, Last = 0, Mean = 0, Max = 0, Late = 0, PerBody = 0 }
local Stats, Config = ClothMotion.Stats, ClothMotion.Config
ClothMotion.Edit = false -- true in the editor: turns go into Bone.CFrame, because nobody plays there

local function write(bone, transform)
	if ClothMotion.Edit then bone.Bone.CFrame = bone.Local * transform else bone.Bone.Transform = transform end
end

local function flat(panel) -- back to the modelled shape
	for _, bone in panel.Bones do write(bone, CFrame.identity) end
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
	if #body.Panels == 0 then
		bodies[character] = nil
		local at = table.find(list, body)
		if at then table.remove(list, at) end
	end
end
ClothMotion.Release = release

-- piece = the worn Accessory. false = not a garment of ours, nil = its bones or limbs are not here yet
local function attach(piece)
	local data = ClothMotion.Garments[piece:GetAttribute("Part")]
	if not data then return false end
	local character = piece.Parent
	local handle = piece:FindFirstChild("Handle")
	local torso = character and character:FindFirstChild(data.Hang)
	if not (handle and torso and handle:IsA("MeshPart")) then return nil end
	-- where the part sits on the torso: from the clothing data, or as it is now
	local offset = piece:GetAttribute("Offset")
	local seat = torso.CFrame:ToObjectSpace(handle.CFrame)
	if offset then seat = CFrame.new(offset.Position * (torso.Size / Vector3.new(2, 2, 1))) * offset.Rotation end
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
			local bone = handle:FindFirstChild(string.format(data.Bones, c, r), true)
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
	local panel = Solver.panel(data, rest, half)
	panel.Piece, panel.Handle, panel.Bones, panel.Angle = piece, handle, bones, {}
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
			body.Names[at], body.Parts[at], body.Half[at], body.Limbs[at] = name, character[name], half[name], {}
		end
		panel.Limbs[k] = body.Limbs[at]
	end
	table.insert(body.Panels, panel)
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
	if at.UpVector.Y > 0.85 and body.Root.Position.Y - at.Position.Y < 0.4 then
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
		local rows, P = panel.Data.Rows, panel.P
		for c = 1, panel.C do
			local before
			for r = 1, rows do
				local bone = panel.Bones[(c - 1) * rows + r]
				local now = Solver.turn(panel, P, c, r) * bone.Fix
				write(bone, bone.In * (bone.Chain and before:ToObjectSpace(now) or now))
				before = now
			end
		end
	end
end

local function cheap(body, dt)
	local down, air = read(body, dt)
	for i, now in body.Now do Solver.limb(body.Limbs[i], now, body.Half[i]) end
	local ease = 1 - exp(-dt * 16)
	for _, panel in body.Panels do
		for c = 1, panel.C do
			local angle = panel.Angle[c]
			local want = Solver.angle(panel, c, down, air)
			angle = want > angle and want or angle + (want - angle) * ease -- a leg pushes at once, falling back is soft
			panel.Angle[c] = angle
			local bone = panel.Bones[(c - 1) * panel.Data.Rows + 1]
			local home = bone.Home
			write(bone, bone.In * (CFrame.new(home.Position) * CFrame.Angles(-panel.Side * angle, 0, 0) * home.Rotation))
		end
	end
end

local function level(body, new)
	if body.Level == new then return end
	body.Level, body.Wait, body.Fresh = new, 0, true
	for _, panel in body.Panels do
		if new < 2 then pcall(flat, panel) end
	end
end

local function pick(everyone)
	-- pieces whose bones came later than the piece itself
	for piece, character in pieces do
		if character == false and piece.Parent then
			local ok = attach(piece)
			if ok ~= nil then pieces[piece] = ok or nil end
		end
	end
	local camera = workspace.CurrentCamera
	local eye, look = camera.CFrame.Position, camera.CFrame.LookVector
	local zoom = 70 / max(camera.FieldOfView, 1)
	local wide = math.cos(math.rad(min(camera.FieldOfView * 0.95 + 8, 89))) -- half the picture from corner to corner, and a little
	for _, body in list do
		local d = body.Torso.Position - eye
		local far = d.Magnitude
		body.Seen = everyone or far < 12 or d:Dot(look) > far * wide
		body.Far = everyone and 0 or body.Seen and far / zoom or far / zoom + 1000
	end
	table.sort(list, function(a, b) return a.Far < b.Far end)
	local fulls, cheaps = 0, 0
	for _, body in list do
		local play = body.Level == 2 and Config.Back or 0
		if body.Far < Config.FullFar + play and fulls < Config.Full and body.Torso:IsDescendantOf(workspace) then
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
	local limit, done, late = start + Config.Budget / 1000, 0, 0
	for pass = 1, 2 do -- those who had to wait go first
		for i, body in list do
			if body.Level == 0 then continue end
			if pass == 1 then body.Wait += dt end
			if body.Frame ~= frame and (pass == 2 or body.Skipped or i == 1) then
				body.Frame = frame
				local turn = body.Level == 2 and (body.Far < Config.Half or (frame + body.Phase) % 2 == 0) or body.Level == 1 and (frame + body.Phase) % 2 == 0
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
		if ClothMotion.Garments[piece:GetAttribute("Part")] and piece:IsDescendantOf(workspace) then ClothMotion.Attach(piece) end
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
