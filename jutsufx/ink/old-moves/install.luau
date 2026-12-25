-- KuraiOldForms: puts the live InkJutsu together with InkForms. return function(live text) -> new text
return function(s)
	local a = "function Ink.run(cast, jutsu, core)"
	assert(not s:find("KuraiOldForms", 1, true), "already in")
	local i = assert(s:find(a, 1, true))
	assert(not s:find(a, i + 1, true))
	return s:sub(1, i - 1) .. "-- KuraiOldForms 2026-12-25 (SmexyWaffles): the moves of the older jutsu\nrequire(script.InkForms)(Moves, { core = function() return Core end, show = show, id = id, still = still, turnTo = turnTo, strike = strike, blank = blank, met = met })\n\n" .. s:sub(i)
end
