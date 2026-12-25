-- KuraiSmoothCast 2026-12-25 (SmexyWaffles: "smooth all jutsu animations please"): turns the live texts of InkJutsu and Jutsu into the smooth ones. return function(ink, core) -> ink, core
-- Every spot is looked for first; one that is not there exactly once stops it all. Only animations: no waiting time, damage or range changes.
return function(ink, core)
	local function once(s, a, b, what)
		local i, j = s:find(a, 1, true)
		assert(i, "not found: " .. (what or a:sub(1, 70)))
		assert(not s:find(a, j + 1, true), "more than once: " .. (what or a:sub(1, 70)))
		return s:sub(1, i - 1) .. b .. s:sub(j + 1)
	end
	-- inside one move only
	local function within(s, move, list)
		local i = s:find("function Moves." .. move .. "(", 1, true)
		assert(i, "no move " .. move)
		local j = s:find("\nend\n", i, true)
		local part = s:sub(i, j)
		for _, x in list do part = once(part, x[1], x[2], move .. ": " .. x[1]:sub(1, 60)) end
		return s:sub(1, i - 1) .. part .. s:sub(j + 1)
	end

	-- the old helper out, the new one in front of all moves
	local a = ink:find("-- KuraiSmoothCast (SmexyWaffles", 1, true)
	local b = ink:find("-- LIGHTNING  a wire out of the hand", 1, true)
	assert(a and b and a < b, "helper")
	ink = ink:sub(1, a - 1) .. ink:sub(b)
	ink = once(ink, "\nlocal Moves = {}\n", [[

-- KuraiSmoothCast 2026-12-25 (SmexyWaffles: "smooth all jutsu animations please"): nothing jumps into the middle of a clip any more. The arm draws back slowly, swings through and is at
-- the clip's own release pose the moment the jutsu leaves the hand, stays there for as long as it lasts, and sinks back softly.
-- reach = seconds until the release (the move's own wind-up)
-- where in the clip the swing begins, where the release is, and which part of the wind-up goes to drawing back: the clips swing in a few hundredths of a second, here the swing gets the rest of the time
local RELEASE = { ReleaseThrow = { 0.11, 0.16, 0.55 }, ReleasePush = { 0.165, 0.205, 0.5 }, ReleaseRaise = { 0.21, 0.26, 0.55 }, ReleaseGroundSlam = { 0.2, 0.31, 0.42 } }
local clips = setmetatable({}, { __mode = "k" })
local function strike(char, name, reach, fade)
	local none = { hold = function() end, go = function() end, stop = function() end }
	local hum = char:FindFirstChildOfClass("Humanoid")
	local bank = ReplicatedStorage:FindFirstChild("DefaultAnims")
	local animator, clip = hum and hum:FindFirstChildOfClass("Animator") or hum, bank and bank:FindFirstChild(name)
	if not animator or not clip then return none end
	clips[animator] = clips[animator] or {}
	local c = clips[animator][name]
	if not c then
		local ok, made = pcall(animator.LoadAnimation, animator, clip)
		if not ok or not made then return none end
		c = { track = made, turn = 0 }
		made.Priority, made.Looped = Enum.AnimationPriority.Action2, RELEASE[name] == nil -- a breath goes on and on, a throw ends
		clips[animator][name] = c
	end
	local t, pose = c.track, RELEASE[name]
	c.turn += 1
	local turn, busy = c.turn, true
	-- later on, unless the same clip was started again meanwhile
	local function later(time, fn) task.delay(time, function() if c.turn == turn then fn() end end) end
	local function out(time) if t.IsPlaying then t:Stop(time) end end
	if pose then
		t:Play(fade or math.min(0.16, reach * 0.6), 1, pose[1] / (pose[3] * reach))
		later(pose[3] * reach, function() if busy then t:AdjustSpeed((pose[2] - pose[1]) / ((1 - pose[3]) * reach)) end end)
	else
		t:Play(fade or 0.18)
	end
	later(8, function() out(0.3) end) -- never stuck in a pose
	return {
		hold = function() busy = false t:AdjustSpeed(pose and 0.02 or 1) end,
		-- follows through and fades out on the way
		go = function(after, time) busy = false t:AdjustSpeed(pose and 0.9 or 1) later(after or 0.18, function() out(time or 0.35) end) end,
		stop = function(time) busy = false out(time or 0.2) end,
	}
end

local Moves = {}
]])

	ink = within(ink, "Fireball", {
		{ '	Core.playAnim(char, "BreathAnimHand", 0.9)\n', '	local body = strike(char, "BreathAnimHand", j.Values.wind)\n' },
		{ "	task.wait(j.Values.wind)\n	if not still(char) then return end\n", "	task.wait(j.Values.wind)\n	if not still(char) then return body.stop() end\n	body.go(0.35)\n" },
	})
	ink = within(ink, "Volley", {
		{ '	Core.playAnim(char, "BreathAnimHand", 0.9)\n', '	local body = strike(char, "BreathAnimHand", v.wind)\n' },
		{ "		if not still(char) then return end\n", "		if not still(char) then return body.stop() end\n" },
		{ "		if k < 3 then task.wait(v.gap) end\n	end\n", "		if k < 3 then task.wait(v.gap) end\n	end\n	body.go(0.25)\n" },
	})
	ink = within(ink, "Blade", {
		{ '	Core.playAnim(char, j.Values.anim or "ReleaseThrow", 0.55)\n', '	local body = strike(char, j.Values.anim or "ReleaseThrow", j.Values.wind)\n' },
		{ "	if not still(char) then return end\n", "	if not still(char) then return body.stop() end\n	body.go()\n" },
	})
	ink = within(ink, "Strike", {
		{ '	Core.playAnim(char, "ReleaseRaise", 0.7)\n', '	local body = strike(char, "ReleaseRaise", v.wind)\n' },
		{ "	if not still(char) then\n", "	if not still(char) then\n		body.stop()\n" },
		{ "	Core.splashHit(cast,", "	body.go(0.2, 0.4)\n	Core.splashHit(cast," },
	})
	ink = within(ink, "Fork", {
		{ '	Core.playAnim(char, "ReleaseThrow", 0.55)\n', '	local body = strike(char, "ReleaseThrow", v.wind)\n' },
		{ "	if not still(char) then return end\n", "	if not still(char) then return body.stop() end\n	body.go()\n" },
	})
	ink = within(ink, "Wave", {
		{ '	Core.playAnim(char, v.anim or "ReleasePush", 0.8)\n', '	local body = strike(char, v.anim or "ReleasePush", v.wind)\n' },
		{ "	if not still(char) then return end\n", "	if not still(char) then return body.stop() end\n	body.go(0.25, 0.4)\n" },
	})
	ink = within(ink, "Rampart", {
		{ '	Core.playAnim(char, "ReleaseGroundSlam", 0.7)\n', "" },
		{ "	if not spot then return end\n", '	if not spot then return end\n	local body = strike(char, "ReleaseGroundSlam", v.wind)\n' },
		{ "	if not Core.alive(char) then return end\n", "	if not Core.alive(char) then return body.stop() end\n	body.go(0.25, 0.4)\n" },
	})
	ink = within(ink, "Wire", { { 'strike(char, "ReleaseThrow", 0.17, v.wind)', 'strike(char, "ReleaseThrow", v.wind)' } })
	ink = within(ink, "Lance", {
		{ 'strike(char, "ReleaseRaise", 0.25, 0.4, 0.2)', 'strike(char, "ReleaseRaise", 0.4, 0.2)' },
		{ 'strike(char, "ReleaseThrow", 0.15, 0.2, 0.14)', 'strike(char, "ReleaseThrow", 0.2, 0.14)' },
	})
	ink = within(ink, "Sky", { { 'strike(char, "ReleaseRaise", 0.25, v.wind)', 'strike(char, "ReleaseRaise", v.wind)' } })
	-- if the PvP moves are in as well they keep the plain way
	local left = select(2, ink:gsub("Core%.playAnim%(", ""))
	assert(left == 0, left .. " plain casts left")

	-- the older jutsu: their effect leaves the hand at once, so they still begin just before the release; but they blend into it and out of it, and an earlier cast no longer cuts off a later one
	local i = core:find("local function playAnim(", 1, true)
	local j = core:find("\nend\n", i, true)
	local part = core:sub(i, j)
	part = once(part, "	t:Play(0.05)\n", "	t:Play(0.12) -- KuraiSmoothCast 2026-12-25: was 0.05, and 0.15 at the end\n	local turn = (t:GetAttribute(\"Turn\") or 0) + 1\n	t:SetAttribute(\"Turn\", turn)\n")
	part = once(part, "if t.IsPlaying then t:Stop(0.15) end", "if t.IsPlaying and t:GetAttribute(\"Turn\") == turn then t:Stop(0.32) end")
	core = core:sub(1, i - 1) .. part .. core:sub(j + 1)
	return ink, core
end
