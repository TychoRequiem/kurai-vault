-- KuraiInkJutsu 2026-12-23: what all jutsu do to the ground: slabs pushed up, cracks that glow and cool, scorch, furrows, real dust in the
-- ground's own colour. Stones are the Earth Wall's own, in the material of the ground they come from.
return function(View)
	local FX, Kit = View.FX, View.Kit
	local ss, out, V3, C = FX.ss, FX.out, Vector3.new, Color3.fromRGB
	local rng = Random.new()
	local function r(a, b) return rng:NextNumber(a, b) end
	local TAU, AWAY, WHITE = math.pi * 2, CFrame.new(0, -5000, 0), Color3.new(1, 1, 1)

	function Kit.flatOn(pos, up)
		local ground, normal, rock = FX.ground(pos, up or 3)
		return CFrame.lookAt(ground, ground + normal) * CFrame.Angles(-math.pi / 2, 0, 0), ground, rock
	end
	-- dust is the ground itself, only paler
	function Kit.tone(rock) return rock.Color:Lerp(WHITE, 0.1) end
	function Kit.puff(flat, spread, rock, n, speed, size, life)
		local ring = FX.host(flat * CFrame.new(0, 0.6, 0), spread, life[2] + 1)
		local tone, pull = Kit.tone(rock), V3(0, 3, 0)
		FX.dust(ring, "dustA", { life = life, speed = speed, size = size, color = tone, turn = 40, roll = 24, spread = Vector2.new(24, 24), pull = pull }):Emit(math.ceil(n / 2))
		FX.dust(ring, "dustB", { life = life, speed = speed, size = size, color = tone, turn = 40, roll = 24, spread = Vector2.new(34, 34), pull = pull, z = 0.4 }):Emit(math.floor(n / 2))
	end
	-- cracks that glow and then go dark
	function Kit.cracks(flat, size, glow, time, color)
		local k = FX.Parts.Cracks:Clone()
		k.Size = V3(size, 0.05, size)
		k.CFrame = flat * CFrame.new(0, 0.09, 0) * CFrame.Angles(0, r(0, TAU), 0)
		k.Parent = FX.Home
		local dark = k.Cold
		dark.Color3 = C(54, 38, 36)
		local hot = dark:Clone()
		hot.Color3, hot.ZIndex, hot.Parent = color, dark.ZIndex + 1, k
		FX.run(time, 0, function(q, t)
			dark.Transparency = math.max(1 - ss(0, 0.1, t), ss(0.6, 1, q))
			hot.Transparency = math.max(1 - ss(0, 0.06, t), 0.02 + 0.98 * ss(0.12, 0.62, q)) + 0.03 * math.sin(t * 17)
			hot.EmissiveStrength = glow * (1 - ss(0, 0.6, q))
		end, function() k:Destroy() end)
	end
	local function mark(cf, size, time)
		local p = FX.stone("scorch")
		p.Size, p.CFrame = size, cf
		local face = p:FindFirstChildOfClass("Decal")
		FX.run(time, 0, function(q, t) face.Transparency = math.max(1 - ss(0, 0.08, t), ss(0.6, 1, q)) end, function() p:Destroy() end)
	end
	function Kit.burnt(flat, size, time)
		mark(flat * CFrame.new(0, 0.05 + r(0, 0.02), 0) * CFrame.Angles(0, r(0, TAU), 0), V3(size, 0.05, size), time)
	end
	function Kit.furrow(run, wide, long, time) mark(run * CFrame.new(0, 0.05 + r(0, 0.02), 0), V3(wide, 0.05, long), time) end

	-- one slab: comes up, leans over away from the middle (which lies on +z), sinks away later
	local SHARDS = { "spire12", "spire15", "spire17", "spire0", "spire10", "butt0", "butt2", "spire16", "spire13" }
	function Kit.shard(cf, big, rock, time)
		local p = FX.Parts.Wall:FindFirstChild(SHARDS[rng:NextInteger(1, #SHARDS)]):Clone()
		p.Size *= V3(big * 1.25, big, big * 1.25)
		FX.skin(p, rock)
		local tall = p.Size.Y
		local foot = cf * CFrame.Angles(-r(0.5, 0.95), r(-0.5, 0.5), 0)
		p.CFrame = AWAY
		p.Parent = FX.Home
		FX.run(time, r(0, 0.05), function(q, t)
			local e = out(t / 0.16, 2.2) + 0.08 * math.sin(math.clamp((t - 0.1) / 0.18, 0, 1) * math.pi)
			p.CFrame = foot * CFrame.new(0, tall * (0.22 - 0.85 * (1 - e) - 0.9 * ss(0.8, 1, q)), 0)
		end, function() p:Destroy() end)
	end
	function Kit.slabs(flat, s, rock, n, near, far)
		for k = 1, n do
			Kit.shard(flat * CFrame.Angles(0, (k + r(-0.3, 0.3)) / n * TAU, 0) * CFrame.new(0, 0, -r(near, far) * s), r(0.42, 0.8) * s, rock, 4.6)
		end
	end
end