-- KuraiTravel 2026-12-22: black fade while travelling between villages, kept up until the new place is ready.
local TeleportService = game:GetService("TeleportService")
local TweenService = game:GetService("TweenService")
local player = game:GetService("Players").LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local function blackout(name)
	local gui = Instance.new("ScreenGui")
	gui.Name = name
	gui.IgnoreGuiInset = true
	gui.ResetOnSpawn = false
	gui.DisplayOrder = 1000
	local frame = Instance.new("Frame")
	frame.Size = UDim2.fromScale(1, 1)
	frame.BackgroundColor3 = Color3.new(0, 0, 0)
	frame.BorderSizePixel = 0
	frame.Parent = gui
	return gui, frame
end

-- Arriving: hold the black screen from the last place until the spawn fade has taken over.
local arriving = TeleportService:GetArrivingTeleportGui()
if arriving then
	arriving.Parent = playerGui
	task.spawn(function()
		playerGui:WaitForChild("SpawnFade", 60)
		task.wait(0.5)
		arriving:Destroy()
	end)
end

TeleportService:SetTeleportGui((blackout("KuraiTravelFade")))

local gui, frame
player:GetAttributeChangedSignal("KuraiTravelling"):Connect(function()
	if player:GetAttribute("KuraiTravelling") then
		if gui then return end
		gui, frame = blackout("KuraiTravelNow")
		frame.BackgroundTransparency = 1
		gui.Parent = playerGui
		TweenService:Create(frame, TweenInfo.new(0.8), { BackgroundTransparency = 0 }):Play()
	elseif gui then
		local old = gui
		local tween = TweenService:Create(frame, TweenInfo.new(0.6), { BackgroundTransparency = 1 })
		gui, frame = nil, nil
		tween:Play()
		tween.Completed:Wait()
		old:Destroy()
	end
end)
