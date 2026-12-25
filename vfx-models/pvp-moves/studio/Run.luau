-- Loader and film list. In Studio: local P = loadstring(game:GetObjects("rbxasset://n2r/code/kurai_pvp.rbxmx")[1].Run.Source)() P.go("ShoulderCheck", { { kind = "still", dist = 12, slow = 7, length = 2.2 }, ... })
-- Runs the tests one after the other and always puts everything back. Returns one line per test: start ms : slow : length, and the log.
local P = {}
function P.go(name, list, look, keep)
	assert(game.PlaceId == 18519811112, "wrong place")
	assert(workspace:GetAttribute("ClothCam") == nil and not workspace:FindFirstChild("KuraiPvpTest"), "someone else has the camera, stop") -- ClothCam: a clothing helper's camera is on; their figures may stand there, leave them
	local pack = game:GetObjects("rbxasset://n2r/code/kurai_pvp.rbxmx")[1]
	local function load(n) return assert(loadstring(pack[n].Source, "=" .. n))() end
	local H, M, About = load("Harness"), load(name), load("About")
	local out = {}
	local ok, err = xpcall(function()
		M.about, M.all = About[M.Name], About
		H.open(look or "flak_dark")
		H.load(M.Pictures)
		if M.warm then M.warm(H) end
		for _, t in list do
			local r = H.test(M, t, t.cam)
			table.insert(out, ("%d:%s:%s %s %s %s | %s"):format(r.began, tostring(t.slow or 1), tostring(t.length), t.kind, tostring(t.dist), t.react or "", table.concat(r.log, " / ")))
		end
	end, debug.traceback)
	if not keep then H.close() end
	pack:Destroy()
	if not ok then table.insert(out, "ERROR " .. tostring(err)) end
	return table.concat(out, "\n")
end
return P
