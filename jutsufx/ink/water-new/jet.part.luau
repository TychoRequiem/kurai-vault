	---------------------------------------------------------------- RIVER JET, KuraiSolidJet 2026-12-25 (style of Water Lash, like the ball): one firm stream out of both hands, strands wound round
	-- it, behind a heavy head. The stream is stretched to the length it has; stream and head spin round the flight. Shapes: vfx-models/elemental-3d/water-new/jet.py. Once it has met
	-- something it bursts there and the rest of the water runs up behind it.
	View.Charge.Water_Jet = function(d)
		local root = d.char:FindFirstChild("HumanoidRootPart")
		if not root then return end
		local function hands() return root.CFrame * CFrame.new(0, 0.4, -2) end
		local host = FX.host(hands(), Vector3.one * 0.2, d.time + 0.35)
		local body = solid("wball", 4)
		growing[host] = true
		local run
		host.Destroying:Once(function()
			growing[host] = nil
			FX.stop(run)
			body.destroy()
		end)
		FX.sound(root.Position, "waterIn", 0.45, 1.3)
		run = FX.run(d.time + 0.3, 0, function(_, t)
			if not root.Parent then return end
			host.CFrame = hands()
			local wide = 0.1 + 0.65 * out(math.min(1, t / math.max(0.1, d.time)), 1.6)
			body.show(math.floor(t / FRAME) % 4, hands() * CFrame.Angles(0, 0, -t * 16), V3(wide, wide, wide * 0.55))
		end)
	end

	local LONG = 14 -- studs, the stream as it was modelled
	View.Fly.Water_Jet = function(d)
		for h in growing do if (h.Position - d.from).Magnitude < 8 then h:Destroy() end end
		local k, life = d.size / 2.2, d.range / d.speed + 0.8
		local root = d.from - d.dir * 0.9
		local host = FX.host(CFrame.new(d.from), Vector3.one * k, life + 1)
		local stream, head = solid("wjet", 4), solid("wjethead", 4)
		local spray = drops(host, { life = { 0.3, 0.55 }, speed = { 3, 10 }, size = 0.17, spread = WIDE, pull = V3(0, -36, 0), shape = BALL })
		spray.Rate, spray.Enabled = 30, true
		FX.sound(d.from, "waterGo", 0.7, 1.35)

		local far, goal, done, moving, met = 0, d.range, nil, nil, false
		local function draw(t)
			if not done then
				far = math.max(far, math.min(d.speed * t, goal))
				if far >= goal then
					done = t
					spray.Enabled = false
					head.destroy()
					View.splash(d.from + d.dir * far, 3.2 * k, d.dir, true, met)
				end
			end
			local gone = done and ss(0.06, 0.26, t - done) or 0
			local front = d.from + d.dir * far
			local tail = root:Lerp(front, gone)
			local long = (front - tail).Magnitude
			local shape, look = math.floor(t / FRAME) % 4, CFrame.lookAt(Vector3.zero, d.dir) * CFrame.Angles(0, 0, -t * 11)
			-- a short stream is a thin one, not a squeezed one
			local wide = k * math.min(1, 0.45 + long / 9) * (1 - 0.45 * gone)
			stream.show(shape, look + tail, V3(wide, wide, math.max(0.02, long / LONG)))
			if not done then
				host.CFrame = CFrame.new(front)
				head.show(shape, look + front, Vector3.one * k * (0.5 + 0.4 * out(t / 0.12, 2)))
			end
		end
		draw(0)
		moving = FX.run(life, 0, function(_, t)
			draw(t)
			if done and t - done > 0.26 then FX.stop(moving) end
		end, function()
			stream.destroy()
			head.destroy()
		end)
		return { stop = function(e)
			goal = math.max(far, e.at and (e.at - d.from):Dot(d.dir) or far)
			met = e.hit
		end }
	end

