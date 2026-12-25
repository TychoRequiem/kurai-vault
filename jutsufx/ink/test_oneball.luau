-- TESTING only: client. Casts each jutsu of _G.LIST through the real remotes and looks at every drawn frame: how many flying pictures, where the
-- last one was, where the burst began, and how many frames showed both.
local RS = game.ReplicatedStorage
local R, rf = RS.Kurai.Remotes, RS:WaitForChild("TESTING_RF")
local Book = require(RS.Kurai.JutsuBook)
local me = game.Players.LocalPlayer
local fx = workspace.KuraiInkFX
local load_ = me.PlayerGui:FindFirstChild("Load") if load_ then load_.Enabled = false end
if _G.VIEW then
	workspace.CurrentCamera.CameraType = Enum.CameraType.Scriptable
	pcall(function() game:GetService("RunService"):UnbindFromRenderStep("TESTING_View") end)
	game:GetService("RunService"):BindToRenderStep("TESTING_View", 3000, function() workspace.CurrentCamera.CFrame = _G.VIEW workspace.CurrentCamera.FieldOfView = 70 end)
end
local SIDE = { Fire_Ember = "83657390077478", Fire_Sparks = "83657390077478", Lightning_Pearl = _G.PEARL[1], Water_Drop = "", Wind_Coil = "" }
local BURST = { Fire_Ember = "97150024825910", Fire_Sparks = "97150024825910", Lightning_Pearl = _G.PEARL[2] }
local function mode(on)
	for _ = 1, 8 do R.CastMode:FireServer(on) for _ = 1, 6 do task.wait(0.05) if (me:GetAttribute("KuraiCastingMode") == true) == on then return end end end
end
local out = {}
for _, id in _G.LIST do
	local j = Book.ById[id]
	local at = rf:InvokeServer("set", _G.DIST or 24)
	rf:InvokeServer("chakra", 250)
	local frames, both, most, lastFly, firstBurst, gap, bursts, jump, prev = 0, 0, 0, nil, nil, 0, 0, 0, nil
	local watch = game:GetService("RunService").PreRender:Connect(function() -- after the Ink scripts have drawn
		local fly, burst, flyAt, burstAt = 0, 0, nil, nil
		for _, d in fx:GetDescendants() do
			if id == "Earth_Stone" then
				if d.Name == "boulder" and d.Position.Y > 200 then fly += 1 flyAt = d.Position end
				if d.Name == "piece0" and d.Position.Y > 200 then burst += 1 burstAt = d.Position end
			elseif d:IsA("ParticleEmitter") and SIDE[id] then
				if d.Parent:IsA("Attachment") and d.Texture:find(SIDE[id], 1, true) then fly += 1 flyAt = d.Parent.Parent.Position end
				if d.Parent:IsA("BasePart") and d.Rate ~= 0.2 and BURST[id] and d.Texture:find(BURST[id], 1, true) and d.Lifetime.Max < 1.5 then burst += 1 burstAt = d.Parent.Position end
			end
		end
		if fly > 0 then
			frames += 1 most = math.max(most, fly)
			if prev and not firstBurst then jump = math.max(jump, (flyAt - prev).Magnitude) end
			prev, lastFly = flyAt, flyAt
		end
		if burst > 0 and not firstBurst then firstBurst = burstAt end
		if fly > 0 and burst > 0 then both += 1 end
		if lastFly and fly == 0 and not firstBurst then gap += 1 end
		bursts = math.max(bursts, burst)
	end)
	mode(true)
	for c in j.Signs:gmatch(".") do task.wait(0.3) R.Sign:InvokeServer(c) end
	task.wait(0.2)
	local ok, why = R.Release:InvokeServer(at, 0)
	task.wait(2.4)
	watch:Disconnect()
	local h, h2 = rf:InvokeServer("hits")
	if h2 then table.insert(h, "& " .. table.concat(h2, "+")) end
	table.insert(out, string.format("%s cast %s hit %s | frames %d, pictures at once %d, with burst %d, empty %d, bursts %d | biggest step %.1f | ball to burst %s | burst to dummy %s",
		id, tostring(ok) .. (why and " " .. why or ""), table.concat(h, "+"), frames, most, both, gap, bursts, jump,
		lastFly and firstBurst and ("%.2f"):format((lastFly - firstBurst).Magnitude) or "-", firstBurst and ("%.2f"):format((firstBurst - at).X) or "-"))
end
return table.concat(out, "\n")
