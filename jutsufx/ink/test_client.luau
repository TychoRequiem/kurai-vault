-- TESTING only: client half of the jutsu check. LIST = the ids to test, set on the first line by whoever runs it.
local LIST = _G.LIST
local RS = game.ReplicatedStorage
local R, rf = RS.Kurai.Remotes, RS:WaitForChild("TESTING_RF")
local Book = require(RS.Kurai.JutsuBook)
local load_ = game.Players.LocalPlayer.PlayerGui:FindFirstChild("Load") if load_ then load_.Enabled = false end
local CD for _, x in RS.Kurai:GetDescendants() do if x.Name == "ClassData" then CD = require(x) end end
local out = {}
local function fx() local n = 0 for _ in workspace.KuraiInkFX:GetDescendants() do n += 1 end return n end
local fx0, S0 = fx(), rf:InvokeServer("end")
local function signs(s)
	local ok, why, raw, name
	for c in s:gmatch(".") do task.wait(0.21) ok, why, raw, name = R.Sign:InvokeServer(c) end
	return ok, why, name
end
local me = game.Players.LocalPlayer
local function mode(on)
	for _ = 1, 8 do
		R.CastMode:FireServer(on)
		for _ = 1, 6 do task.wait(0.05) if (me:GetAttribute("KuraiCastingMode") == true) == on then return end end
	end
end
local function cast(j, aim) mode(true) signs(j.Signs) return R.Release:InvokeServer(aim, 0) end
local function hits() local h, h2 = rf:InvokeServer("hits") return (#h == 0 and "0" or table.concat(h, "+")) .. (h2 and "&" .. (#h2 == 0 and "0" or table.concat(h2, "+")) or "") end
for _, id in LIST do
	local j = Book.ById[id]
	local v, line = j.Values, {}
	local off = (j.Move == "Fireball" or j.Move == "Volley") and v.size / 2 + 1.5 or j.Move == "Blade" and 2.5 or j.Move == "Wave" and 4.5 or 0
	local far = off + v.range
	local reach = j.Move == "Strike" and v.radius or j.Move == "Rampart" and v.radius or (v.size or v.width) / 2 + 1.5 + (v.splash or 0) + v.speed * 0.15
	local function add(k, x) table.insert(line, k .. " " .. tostring(x)) end
	local function fly(dist) return v.wind + (v.speed and math.min(dist, far) / v.speed or 0) + (j.Move == "Volley" and 1.1 or 0.7) end
	local function try(k, dist, wallAt, aimAt)
		local at = rf:InvokeServer("set", dist, wallAt)
		local ok, why = cast(j, aimAt or at)
		task.wait(fly(dist))
		add(k, hits() .. (ok and "" or " (" .. tostring(why) .. ")"))
	end
	local cost = Book.numbers(j, CD)
	add("row", v.damage)
	local near = math.min(20, far - 3)
	local before = rf:InvokeServer("chakra", 200)
	try("hit", near) add("cost", before - rf:InvokeServer("chakra") .. "/" .. cost)
	try("hit2", near)
	rf:InvokeServer("chakra", 250)
	try("inside@" .. math.floor(far - 1), far - 1)
	try("outside@" .. math.ceil(far + reach + 3), far + reach + 3)
	if j.Move ~= "Rampart" then try("wall", near, near * 0.45) end
	-- too little chakra
	local at = rf:InvokeServer("set", near)
	rf:InvokeServer("chakra", cost - 1)
	local ok, why = cast(j, at) task.wait(fly(near))
	add("poor", tostring(why) .. " " .. hits() .. " left " .. rf:InvokeServer("chakra") - (cost - 1)) mode(false)
	rf:InvokeServer("chakra", 250)
	-- cooldown
	at = rf:InvokeServer("set", near) rf:InvokeServer("nocd", nil)
	local a = cast(j, at) local b, bw = cast(j, at) task.wait(fly(near))
	add("cd", tostring(a) .. ">" .. tostring(bw) .. " " .. hits()) mode(false) rf:InvokeServer("nocd", true)
	-- wrong signs: the first two right, the last one wrong
	at = rf:InvokeServer("set", near) mode(true)
	local last = j.Signs:sub(3, 3) == "6" and "5" or "6"
	local _, sw = signs(j.Signs:sub(1, 2) .. last) local rok, rw = R.Release:InvokeServer(at, 0) task.wait(fly(near))
	add("wrong", tostring(sw) .. ">" .. tostring(rw) .. " " .. hits()) mode(false)
	-- hit while making the signs, thrown down before them, hit between release and throw
	for _, n in { "Stunned", "Ragdolled" } do
		at = rf:InvokeServer("set", near) mode(true) signs(j.Signs:sub(1, 2)) rf:InvokeServer("fx", n, 0.6)
		local _, s3 = R.Sign:InvokeServer(j.Signs:sub(3, 3)) local _, w3 = R.Release:InvokeServer(at, 0) task.wait(0.9)
		add(n, tostring(s3) .. ">" .. tostring(w3) .. " " .. hits()) mode(false)
	end
	at = rf:InvokeServer("set", near) cast(j, at) rf:InvokeServer("fx", "Stunned", 0.8) task.wait(fly(near) + 0.2)
	add("hitInWind", hits())
	table.insert(out, id .. " | " .. table.concat(line, " | "))
end
rf:InvokeServer("set", 20)
task.wait(_G.REST or 6)
local E = rf:InvokeServer("end")
local bad = {} for _, l in game:GetService("LogService"):GetLogHistory() do if l.message:find("Ink") then table.insert(bad, l.message:sub(1, 160)) end end
table.insert(out, "caster lost " .. E.low .. " | server " .. S0.n .. ">" .. E.n .. E.s .. " | client fx " .. fx0 .. ">" .. fx() .. " | log S" .. #E.log .. " C" .. #bad .. " " .. table.concat(E.log, " ; ", 1, math.min(4, #E.log)) .. table.concat(bad, " ; ", 1, math.min(4, #bad)))
return table.concat(out, "\n")
