-- KuraiInkFlame 2026-12-23: FIRE, Tongue of Flame, a short breath. One tongue of fire in a narrow cone, the same fire as the Fireball.
-- Pictures: vfx-models/elemental-3d/flame_src.py (one life, 16 pictures). No marks, smoke or stones on the floor (owner).
-- The server lets something unseen run along the breath (move "Fireball", pierce): it decides who is hit, each one once.
return function(View)
	local FX = View.FX
	local V3 = Vector3.new
	local LIFE, LONG = 0.9, 21.2 -- seconds; studs from the mouth to the far end as drawn
	-- name, how wide the whole picture is in studs, how much of the length the eye still sees in it (across, half along, from behind)
	local VIEWS = { { "flameSide", 24.8, 1 }, { "flameQuarter", 20.4, 0.71 }, { "flameBehind", 19.2, 0.53 } }
	FX.Sheet.flameSide = "rbxassetid://114522066310657"
	FX.Sheet.flameQuarter = "rbxassetid://133751640897362"
	FX.Sheet.flameBehind = "rbxassetid://97824031993641"

	local mouths = {} -- the breath in tells whose mouth it is
	View.Charge.Fire_Tongue = function(d)
		View.Charge.Fire_Ember(d)
		local head = d.char:FindFirstChild("Head")
		if head then
			table.insert(mouths, { head = head, till = os.clock() + d.time + 1 })
		end
	end
	local function mouthAt(from, dir)
		for i = #mouths, 1, -1 do
			local m = mouths[i]
			if os.clock() > m.till or not m.head.Parent then
				table.remove(mouths, i)
			elseif (m.head.Position - from).Magnitude < 8 then
				table.remove(mouths, i)
				return (m.head.CFrame * CFrame.new(0, -0.15, -0.6)).Position
			end
		end
		return from - dir * 2.4
	end

	View.Fly.Fire_Tongue = function(d)
		local dir = d.dir.Unit
		local mouth = mouthAt(d.from, dir)
		local far = d.from + dir * d.range
		dir = (far - mouth).Unit
		local k = (far - mouth).Magnitude / LONG
		local host = FX.host(CFrame.new(mouth), Vector3.one * 0.2, LIFE + 1)
		local at = Instance.new("Attachment")
		at.Parent = host

		-- the picture hangs on the mouth, stands along the breath as the eye sees it, and is as big as its far end looks from here
		local cam = workspace.CurrentCamera
		local on = math.abs(dir:Dot((mouth + dir * 10 * k - cam.CFrame.Position).Unit))
		local view = VIEWS[on < 0.45 and 1 or on < 0.8 and 2 or 3]
		local size
		local function face()
			local cf = cam.CFrame
			local m, e = cf:PointToObjectSpace(mouth), cf:PointToObjectSpace(far)
			local zm, ze = math.max(-m.Z, 1.5), math.max(-e.Z, 1.5)
			local z = math.min(zm, ze) + 0.3 * math.abs(zm - ze)
			local a, b = V3(m.X, m.Y, 0) * (z / zm), V3(e.X, e.Y, 0) * (z / ze)
			local way = b - a
			local up = way.Magnitude > 0.05 and way.Unit or Vector3.yAxis
			size = size or math.max(way.Magnitude / (LONG * view[3]), 0.9 * k * math.min(z / ze, 1.6))
			local mid = a + up * 10 * view[3] * size + V3(0, 0, -z)
			at.WorldCFrame = cf * CFrame.fromMatrix(mid, V3(up.Y, -up.X, 0), up)
		end
		face()
		local wide = view[2] * size
		local e = FX.dust(at, view[1], { fire = 1, life = { LIFE, LIFE }, speed = { 0, 0 }, size = { wide / 2, wide / 2 }, turn = 0, roll = 0, drag = 0, spread = Vector2.zero, z = 1.5 })
		e.LightEmission, e.Brightness, e.Transparency = 0, 1.5, NumberSequence.new(0)
		-- KuraiNoHaze 2026-12-24: blended, the white root of the fire hung half see-through before the mouth as it let go
		e.FlipbookBlendFrames = false
		e.Orientation, e.Speed, e.Rotation, e.LockedToPart = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(0.02), NumberRange.new(-90), true
		e:Emit(1)

		local glow = FX.host(CFrame.new(mouth + dir * 7 * k), Vector3.one * 0.2, LIFE + 1)
		local l = View.fireLight(glow, 0) -- KuraiCalmGlow 2026-12-24
		local embers = FX.flecks(glow, { life = { 0.35, 0.6 }, speed = { 8, 15 }, size = 0.09, spread = Vector2.new(35, 35), pull = V3(0, 3, 0), drag = 2 })
		glow.CFrame = CFrame.lookAt(glow.Position, glow.Position + dir) * CFrame.Angles(-math.pi / 2, 0, 0)
		task.delay(0.22, function() embers:Emit(6) end)
		FX.sound(mouth, "fireGo", 0.7, 1.2)

		local done = false
		local moving = FX.run(LIFE, 0, function(q)
			face()
			l.Brightness = 0.2 * math.min(1, q * 6) * math.clamp((1 - q) * 2.2, 0, 1)
		end, function() l:Destroy() end)
		return { stop = function(x)
			-- something solid close by stops it: then the fire goes out early. Else it burns out by itself.
			if done then return end
			done = true
			local went = x.at and (x.at - d.from):Dot(d.dir.Unit) or d.range
			if went > d.range * 0.55 then return end
			FX.run(0.2, 0, function(q) e.Transparency = NumberSequence.new(q) end, function()
				FX.stop(moving)
				e:Destroy()
				l:Destroy()
			end)
		end }
	end
end
