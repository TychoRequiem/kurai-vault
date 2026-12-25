-- Runs the lightning module on a clock of its own, off the screen (Edit, nothing in Workspace, no camera, no lock): is Thunderbolt on level ground still the same, what does a slope do,
-- and what does each cast cost. Packed by build.py <n> family as "check". return loadstring(check)()({ now = source, bolt = source })
return function(S)
local K = game.ReplicatedStorage.Kurai
local out = {}
local function say(...) local t = table.pack(...) for i = 1, t.n do t[i] = tostring(t[i]) end table.insert(out, table.concat(t, " ")) end
local f, e = loadstring(S.bolt) say("compiles", f ~= nil, e, #S.bolt)
local H = {}
_G.LH = H
H.debris = { AddItem = function(_, i, t) H.delay(t or 1, function() i:Destroy() end) end }
H.delay = function(t, f) table.insert(H.q, { H.t + (t or 0), f }) end
H.connect = function(f) H.step = f return { Disconnect = function() H.step = nil end } end
H.n = function(x) H.count += x return x end
local iv = K.InkView.Source
local i0 = iv:find("local function flight(", 1, true)
local i1 = iv:find("\nend\n", i0, true)
local mkflight = "return function(FX) " .. iv:sub(i0, i1 + 4) .. " return flight end"
local function patch(s)
	return (s:gsub("os%.clock%(%)", "_G.LH.t"):gsub("task%.delay%(", "_G.LH.delay("):gsub('game:GetService%("Debris"%)', "_G.LH.debris")
		:gsub("RunService%.RenderStepped:Connect%(step%)", "_G.LH.connect(step)"):gsub('workspace:FindFirstChild%("KuraiInkFX"%)', "nil"):gsub("home%.Parent = workspace", "")
		:gsub("local rng = Random%.new%(%)", "local rng = Random.new(_G.LH.seed)"):gsub(":Emit%(([^%)]*)%)", ":Emit(_G.LH.n(%1))"))
end
function H.run(src, seed, normal, go, time)
	H.t, H.q, H.seed, H.step, H.count, H.flash, H.kinds = 0, {}, seed, nil, 0, 0, {}
	local box = Instance.new("Folder")
	K.InkParts:Clone().Parent = box
	local function mod(n, s) local m = Instance.new("ModuleScript") m.Name, m.Source, m.Parent = n, patch(s), box return require(m) end
	local FX = mod("InkFX", K.InkFX.Source)
	FX.Sheet.f9glow = "f9glow"
	FX.sound, FX.shake, FX.flash = function() end, function() end, function() H.flash += 1 end
	FX.ground = function(pos) return Vector3.new(pos.X, -(normal.X * pos.X + normal.Z * pos.Z) / normal.Y, pos.Z), normal, { Material = Enum.Material.Ground, Variant = "", Color = Color3.new(.5, .4, .3), Dust = "earth" } end
	local V = { FX = FX, Kit = { flight = mod("fl", mkflight)(FX) }, Fly = {}, Charge = {}, Strike = {}, Hit = {} }
	mod("InkGround", K.InkGround.Source)(V)
	mod("InkLightning", src)(V)
	local home = FX.Home
	home.DescendantAdded:Connect(function(d) H.kinds[d.ClassName] = (H.kinds[d.ClassName] or 0) + 1 end)
	go(V)
	for k = 1, math.floor(time * 60) do
		H.t = k / 60
		for i = #H.q, 1, -1 do local x = H.q[i] if x and H.t >= x[1] then table.remove(H.q, i) x[2]() end end
		if H.step then H.step(1 / 60) end
		if H.each then H.each(home, H.t) end
	end
	local left = #home:GetDescendants()
	home:Destroy() box:Destroy()
	return left
end
local function strike(V) V.Strike.Lightning_Spark({ at = Vector3.zero, wait = 0.6, radius = 7 }) end
-- everything on every sixtieth of a second: place, size, light. The pictures' own addresses are left out (local files against ids)
local function f(x) return typeof(x) == "CFrame" and table.concat((function() local t = { x:GetComponents() } for i, n in t do t[i] = ("%.3f"):format(n + 0.00001) end return t end)(), ",") or tostring(x) end
local diff, total = 0, 0
for seed = 1, 8 do
	local A = { {}, {} }
	for n, src in { S.now, S.bolt } do
		H.each = function(home)
			for _, d in home:GetDescendants() do
				local s = d.ClassName
				if d:IsA("BasePart") then s ..= f(d.CFrame) .. f(d.Size)
				elseif d:IsA("Attachment") then s ..= f(d.CFrame)
				elseif d:IsA("Beam") then s ..= f(d.Enabled) .. f(d.Width0) .. f(d.Width1) .. f(d.CurveSize0) .. f(d.Transparency) .. f(d.TextureLength) .. f(d.Brightness)
				elseif d:IsA("ParticleEmitter") then s ..= f(d.Size) .. f(d.Rate) .. f(d.Lifetime) .. f(d.Speed) .. f(d.Orientation) .. f(d.Transparency) .. f(d.Brightness) .. f(d.Color) .. f(d.Acceleration)
				elseif d:IsA("PointLight") then s ..= f(d.Brightness) .. f(d.Range) end
				table.insert(A[n], s)
			end
		end
		H.run(src, seed, Vector3.yAxis, strike, 2.4)
	end
	total += #A[1]
	for i, s in A[1] do if s ~= A[2][i] then diff += 1 end end
	if #A[1] ~= #A[2] then diff += 1e6 end
end
say("Thunderbolt level ground: compared", total, "different", diff)
for _, deg in { 20, 35 } do
	for n, src in { now = S.now, new = S.bolt } do
		local a = math.rad(deg)
		local N = Vector3.new(math.sin(a), math.cos(a), 0)
		local st, low, far = {}, 9, 0
		for seed = 1, 6 do
			H.each = function(home, t)
				if math.abs(t - 1.6) < 0.001 then for _, p in home:GetChildren() do if p:IsA("BasePart") and p.Transparency < 1 then table.insert(st, ("%.1f"):format(p.Position:Dot(N))) far = math.max(far, p.Position.Magnitude) end end end
				for _, b in home:GetDescendants() do if t > 0.8 and b:IsA("Beam") and b.Enabled and b.TextureMode == Enum.TextureMode.Wrap and b.Width0 < 9 then
					for _, q in { b.Attachment0, b.Attachment1 } do low = math.min(low, (b.Parent.CFrame * q.Position):Dot(N)) end end end
			end
			H.run(src, seed, N, strike, 2.4)
		end
		say("slope", deg, n, "| stones over the ground", table.concat(st, " "), ("| furthest %.1f | lowest end of an arc %.2f"):format(far, low))
	end
end
local V3 = Vector3.new
local char = Instance.new("Model")
for n, p in { HumanoidRootPart = V3(0, 3, 0), ["Right Arm"] = V3(1.5, 3, 0) } do local q = Instance.new("Part") q.Name, q.Size, q.CFrame, q.Parent = n, V3(1, 2, 1), CFrame.new(p), char end
local function thrown(name, speed, range, size)
	return function(V)
		local go = V.Fly["Lightning_" .. name]({ from = V3(0, 3.4, -2.5), dir = V3(0, 0, -1), speed = speed, range = range, size = size })
		H.delay(18.5 / speed, function() go.stop({ at = V3(0, 3.4, -21), hit = true }) end)
		return 18.5 / speed
	end
end
local function list() local k = "" for c, n in H.kinds do k ..= c .. "=" .. n .. " " end return k end
for name, go in {
	Fork = function(V) V.Hit.Lightning_Fork({ char = char, from = V3(0, 3.6, -1.5), ends = { { at = V3(-3.5, 3, -20), hit = true }, { at = V3(4.5, 3, -17), hit = true } } }) return 0 end,
	Needle = thrown("Needle", 160, 70, 1.2), Pearl = thrown("Pearl", 70, 80, 2.6),
} do
	for _, w in { "now", "bolt" } do
		local rate, last, base, beam = 0, 0, 0, 0
		local function rates(home) for _, d in home:GetDescendants() do if d:IsA("ParticleEmitter") and d.Enabled then rate += d.Rate / 60 end end end
		H.each = function(home, t) rates(home) if #home:GetChildren() > 0 then last = t end for _, d in home:GetDescendants() do if d:IsA("Beam") and d.Enabled then beam = t end end end
		local left = H.run(S[w], 3, Vector3.yAxis, function(V) base = go(V) end, 4)
		say(name, w, "|", list(), "+ flash", H.flash, "| particles", H.count + math.ceil(rate), ("| after the hit: last beam %.2f, last part %.2f | left"):format(beam - base, last - base), left)
		rate, H.each = 0, rates
		H.run(S[w], 3, Vector3.yAxis, function(V) V.Charge["Lightning_" .. name]({ char = char, time = 0.35 }) end, 1.5)
		say("   hand", w, list(), "particles", H.count + math.ceil(rate))
	end
end
_G.LH = nil
return table.concat(out, "\n")
end
