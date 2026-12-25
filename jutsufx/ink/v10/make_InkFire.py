# OLD: makes v10 without the burn-out (KuraiFire10b). The current source is jutsufx/ink/InkFire.luau; running this overwrites v10/InkFire.luau.
import re
D=r"C:\Users\matvo\Documents\Claude Game\jutsufx\ink"
s=open(D+r"\InkFire_v9_2026-12-24.luau.bak",encoding="utf8",newline="").read()

nl="\r\n" if "\r\n" in s else "\n"; s=s.replace("\r\n","\n")
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
def block(a,z,b):                                   # from a up to (not with) z
    global s
    assert s.count(a)==1,a[:60]; i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
sub("""-- KuraiFire9 2026-12-24: FIRE, the great ball, after the owner's reference clip: white-hot core, big smooth folds, soft red rim, warm light around it.
-- Layers: the flame itself (blended, so it holds against a bright sky), a glow in and around it (added light), a few sparks, a little dark smoke, one lamp.
-- One body, one burst. No marks, cracks or rings on the floor. Pictures: vfx-models/elemental-3d/fire_v9.py (own render).
""","""-- KuraiFire10 2026-12-24: FIRE, the great ball, after the owner's reference clip, in layers: the head (from the side, or the round ball), a torn tail from an
-- own fire simulation laid over its back, and the hit in 30 moments over two sheets. Plus a few sparks, a little dark smoke, one lamp.
-- One body, one burst. No marks, cracks or rings on the floor. Pictures: vfx-models/elemental-3d/fire_v10.py (head, ball, hit) and tools/vfx/warp-fire/tail_v10.py (tail).
""")
sub("""	FX.Sheet.f9side, FX.Sheet.f9quarter, FX.Sheet.f9behind = "rbxassetid://107114684961607", "rbxassetid://137171565969429", "rbxassetid://111149944685653"
	FX.Sheet.f9burst, FX.Sheet.f9smoke, FX.Sheet.f9glow = "rbxassetid://103575516194372", "rbxassetid://128330263831238", "rbxassetid://116708927256421"
""","""	FX.Sheet.f9side, FX.Sheet.f9smoke, FX.Sheet.f9glow = "rbxassetid://107114684961607", "rbxassetid://128330263831238", "rbxassetid://116708927256421"
	FX.Sheet.f10head, FX.Sheet.f10ball, FX.Sheet.f10tail = "@head", "@ball", "@simtail"
	FX.Sheet.f10hitA, FX.Sheet.f10hitB = "@burst1", "@burst2"
""")
sub("local LAMP, HALO, CORE = C(255, 158, 84), C(255, 116, 36), C(255, 206, 120)","local LAMP, HALO = C(255, 158, 84), C(255, 116, 36)")
sub("""	local BIG = 1.22 -- the ball as drawn, against the size in the book
""","""	local BIG = 1.22 -- the ball as drawn, against the size in the book
	local UNIT = 1 / 3.5 -- the pictures were drawn in units; the ball is three and a half of them wide
	local RATE = 17.9 -- pictures a second of the looping fire
""")
sub('local e = shape(host, "f9behind", 1, life, 24, 0.6)','local e = shape(host, "f10ball", 1, life, RATE, 0.6)')
block("	View.Fly.Fire_Ember = function(d)","	-- SCATTERING SPARKS",'''	View.Fly.Fire_Ember = function(d)
		local life = d.range / d.speed + 1
		local host = FX.host(CFrame.new(d.from), Vector3.one * 0.2, life + 3)
		local across, swell = d.size * BIG, math.min(0.16 / life, 0.4)
		local U = across * UNIT
		-- wide: whole picture in units, back: how far its middle lies behind the ball's middle
		local parts = {}
		for k, o in { { "f10head", 7.4, 0.55, 2 }, { "f10ball", 5.6, 0, 2.05 }, { "f10tail", 8.8, 2.8, 3 } } do
			local at = Instance.new("Attachment")
			at.Parent = host
			local e = shape(at, o[1], o[2] * U, life, RATE, o[4])
			if k == 2 then e.LockedToPart = true else along(e) end
			e.Size = key({ 0, o[2] * U * 0.2 }, { swell, o[2] * U * 0.5 }, { 1, o[2] * U * 0.5 })
			parts[k] = { at = at, e = e, wide = o[2] * U, back = o[3] * U, clear = -1, z = o[4] }
		end
		local tail = parts[3]
		local grown = 0.4 -- (the pictures start at the same share) it swells for a moment: the ball stays where it is while the picture grows
		-- side on: head and tail. Turning away the head becomes the round ball and the tail shortens by itself; right from behind only the ball is left
		local function face(pos)
			local see = pos - workspace.CurrentCamera.CFrame.Position
			see = see.Magnitude > 0.1 and see.Unit or d.dir
			local right = d.dir:Cross(see)
			right = right.Magnitude > 0.02 and right.Unit or Vector3.xAxis
			local on = d.dir:Dot(see)
			local q, f = FX.ss(0.3, 0.5, math.abs(on)), FX.ss(0.87, 0.97, math.abs(on))
			local z = on > -0.5 and 3 or 1 -- coming at you the tail hides behind the ball
			if z ~= tail.z then tail.z, tail.e.ZOffset = z, z end
			for k, v in parts do
				if k ~= 2 then v.at.CFrame = CFrame.fromMatrix(d.dir * -v.back * grown, right, d.dir) end
				-- the ball comes up before the head goes, so the sky never shines through
				local clear = k == 1 and FX.ss(0.5, 1, q) or k == 2 and 1 - FX.ss(0, 0.5, q) or f
				if math.abs(clear - v.clear) > 0.02 or clear % 1 == 0 and clear ~= v.clear then
					v.clear, v.e.Transparency = clear, NumberSequence.new(clear)
				end
			end
		end
		face(d.from)
		for _, v in parts do v.e:Emit(1) end
		local full = across * 0.5
		local halo = glow(host, HALO, key({ 0, full }, { swell, full * 2.4 }, { 1, full * 2.4 }), life, 0.8, 1, 1)
		halo:Emit(1)
		local bits = sparks(host, { 0.3, 0.55 }, { 2, 6 }, 0.1)
		local l = light(host, 1.2 * lamp(), across * 4.5)
		FX.sound(d.from, "fireGo", d.size > 3 and 0.7 or 0.45, d.size > 3 and 1 or 1.3)
		local gone, last = 0, d.from

		-- KuraiFireStays 2026-12-24 (owner: it must not vanish when it hits): the same fire stays where it hit. Its tail runs into it while the burst
		-- swells out of it, then it tears open, burns out and leaves thin smoke. At the end of its range it burns out the same way, only small and quiet.
		local spent = false
		local f = Kit.flight(d, life, function(at, t)
			watch()
			grown = 0.4 + 0.6 * math.min((t or 1) / (swell * life), 1)
			host.CFrame = CFrame.new(at)
			face(at)
			gone += (at - last).Magnitude
			last = at
			if gone > across then -- a spark for every ball's length it flies
				gone -= across
				bits:Emit(1)
			end
		end, function(at)
			host.CFrame = CFrame.new(at)
			local from, bright = grown, l.Brightness
			local peak = spent and bright or bright * 1.8
			FX.run(0.26, 0, function(q)
				grown = from * (1 - 0.5 * q)
				face(at)
				for _, v in parts do
					v.e.Size = NumberSequence.new(v.wide * 0.5 * grown)
					v.e.Transparency = NumberSequence.new(1 - (1 - math.max(v.clear, 0)) * (1 - FX.ss(0.35, 1, q)))
				end
			end, function()
				for _, v in parts do v.e:Destroy() end
			end)
			FX.run(0.9, 0, function(q) -- glow and lamp go out together with the fire
				halo.Transparency = NumberSequence.new(0.8 + 0.2 * FX.ss(0.1, 0.8, q))
				l.Brightness = q < 0.08 and bright + (peak - bright) * q / 0.08 or peak * (1 - FX.ss(0.08, 1, q))
			end, function()
				halo:Destroy()
				l:Destroy()
			end)
			Debris:AddItem(host, 1.5)
			View.burst(at, d.dir, d.size, spent)
		end)
		return { stop = function(e)
			spent = not e.hit and (e.quiet or e.at and (e.at - d.from).Magnitude > d.range - 3) or false
			f.stop(e)
		end }
	end

''')
block("		local wide = across * (small and 2.2 or 2.55)\n","		if not spent then\n",'''		local wide = across * UNIT * 13.2 * (spent and 0.6 or small and 0.85 or 1)
		local mid = pos + V3(0, wide * 0.087, 0) -- the fire rises: its picture stands a little higher than the hit
		if mid.Y > ground.Y - 3 and mid.Y < ground.Y + wide * 0.3 then mid = V3(pos.X, ground.Y + wide * 0.3, pos.Z) end
		if spent then mid += dir * 2 end
		local host = FX.host(CFrame.new(pos), Vector3.one * 0.3, 2.6)
		FX.run(0.35, 0, function(q) host.CFrame = CFrame.new(pos:Lerp(mid, FX.out(q))) end) -- it starts exactly where the ball is
		-- thirty moments over two sheets; the second starts with the last two of the first and takes over there
		local speed, step = 1 / math.clamp(1 / (pace * 16), 0.25, 1), 0.94 / 30
		for k, name in { "f10hitA", "f10hitB" } do
			local a = shape(host, name, wide, 1.05, speed / step, 3 + k * 0.1)
			a.FlipbookStartRandom, a.LockedToPart, a.Transparency, a.Size = false, true, NumberSequence.new(1), NumberSequence.new(wide / 2)
			local swap = 14 * step
			FX.run(k == 1 and swap + step * 1.2 or 15.4 * step, k == 1 and 0 or swap, function(q, t)
				local on
				if k == 1 then on = FX.ss(0, 0.05, t) * (t > swap + step * 0.9 and 0 or 1) else on = FX.ss(0, step, t) * (1 - FX.ss(0.86, 1, q)) end
				if not a:GetAttribute("Lit") then a:SetAttribute("Lit", true) a:Emit(1) end
				a.Transparency = NumberSequence.new(1 - on)
			end, function() a:Destroy() end)
		end
''')
sub("smoke(host, wide * 0.8, small and 0.9 or 1.3, 0.42, 2)","smoke(host, wide * 0.55, small and 0.9 or 1.3, 0.6, 2)")
sub("{ 0, wide * 0.3 }, { 1, wide * 0.5 }), 0.14","{ 0, wide * 0.2 }, { 1, wide * 0.36 }), 0.14")
sub("		local now = tick()\n","		local now = tick()\n		if now - seen < 0.004 then return end -- several balls in one frame count once\n")
open(D+r"\InkFire_v10_src.luau","w",encoding="utf8",newline="").write(s.replace("\n",nl))
# test copy: pictures straight from Studio's folder
t=s
for n,tag in dict(head="c",ball="c",simtail="g",burst1="e",burst2="e").items(): t=t.replace('"@%s"'%n,'"rbxasset://n2r/fire10/%s_%s.png"'%(n,tag))
open(D+r"\v10\InkFire.luau","w",encoding="utf8",newline="").write(t)
