-- KuraiSchool 2026-12-26: what a pupil sees of a lesson. Everything here is only on their own screen.
-- "chalk", n, { At = CFrame, Size = Vector2 } = drawing n on the blackboard, nil = wiped off.   "say", who, line = somebody in the yard speaks.
-- "hint", { Key, Words } | { Cast = "G", Words } | { Signs = "1 2 3" } | nil = the key for the move that is lent.
local ContentProvider = game:GetService("ContentProvider")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local Remote = ReplicatedStorage:WaitForChild("KuraiMissions"):WaitForChild("School")
local View = require(player:WaitForChild("PlayerScripts"):WaitForChild("KuraiNPCClient"):WaitForChild("View"))
local Ink = require(ReplicatedStorage:WaitForChild("KuraiInk"))
local Talk = require(ReplicatedStorage.KuraiInk:WaitForChild("Dialogue"))

---------------------------------------------------------------- chalk
local board, picture, shown
local function drawing(n) return "rbxassetid://" .. tostring(Remote:GetAttribute("Chalk" .. n)) end

local function wipe()
	shown = nil
	if not board then return end
	local old = board
	board, picture = nil, nil
	TweenService:Create(old.Face.Drawing, TweenInfo.new(0.8), { ImageTransparency = 1 }):Play()
	task.delay(0.9, function() old:Destroy() end)
end

local function chalk(n, place)
	if not n then return wipe() end
	if shown == n then return end
	if not board then
		board = Instance.new("Part")
		board.Name = "KuraiChalk"
		board.Anchored, board.CanCollide, board.CanTouch, board.CanQuery, board.CastShadow = true, false, false, false, false
		board.Transparency, board.Size, board.CFrame = 1, Vector3.new(place.Size.X, place.Size.Y, 0.05), place.At
		local face = Instance.new("SurfaceGui")
		face.Name, face.Face, face.SizingMode, face.CanvasSize = "Face", Enum.NormalId.Front, Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(1024, 512)
		face.LightInfluence, face.MaxDistance, face.Parent = 0.7, 120, board
		picture = Instance.new("ImageLabel")
		picture.Name, picture.BackgroundTransparency, picture.Size, picture.ImageTransparency, picture.Parent = "Drawing", 1, UDim2.fromScale(1, 1), 1, face
		board.Parent = workspace
		local all = {}
		for i = 1, 4 do table.insert(all, drawing(i)) end
		task.spawn(function() ContentProvider:PreloadAsync(all) end)
	end
	shown = n
	local mine, label = board, picture
	-- the sleeve goes over it, then the next drawing
	TweenService:Create(label, TweenInfo.new(0.25), { ImageTransparency = 1 }):Play()
	task.delay(0.28, function()
		if board ~= mine or shown ~= n then return end
		label.Image = drawing(n)
		TweenService:Create(label, TweenInfo.new(0.7), { ImageTransparency = 0.06 }):Play()
	end)
	-- walking off ends the talk: then the board is wiped as well
	task.delay(1.5, function()
		while board == mine and shown == n do
			if not Talk.isOpen() then
				task.wait(1)
				if board == mine and shown == n and not Talk.isOpen() then wipe() end
				return
			end
			task.wait(0.5)
		end
	end)
end

---------------------------------------------------------------- the key
local page, wide, tall, item, want, last

local function draw()
	local key, words
	if want and not Talk.isOpen() then
		local casting = player:GetAttribute("KuraiCastingMode") == true
		if want.Key then key, words = want.Key, want.Words
		elseif not casting then key, words = "Z", "Gather your chakra"
		elseif want.Cast then key, words = want.Cast, want.Words
		else key, words = "1-6", want.Signs .. ", then strike" end
	end
	local now = key and key .. words or nil
	if now == last then return end
	last = now
	if item then item:Destroy() item = nil end
	if not key then return end
	if not page then
		local gui = Ink.make("ScreenGui", { Name = "KuraiSchool", ResetOnSpawn = false, DisplayOrder = 6, IgnoreGuiInset = true, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, player:WaitForChild("PlayerGui"))
		page = Ink.canvas(gui, function(w, h)
			wide, tall = w, h
			if item then item.Position = UDim2.fromOffset(w / 2, h - 350) end
		end)
	end
	item = Ink.make("Frame", { AnchorPoint = Vector2.new(0.5, 0), BackgroundTransparency = 1, Position = UDim2.fromOffset(wide / 2, tall - 350), Size = UDim2.fromOffset(10, 34) }, page)
	local row = Ink.key(item, 0, 0, key, words)
	local w = row.Size.X.Offset
	item.Size = UDim2.fromOffset(w, 34)
	Ink.stroke(item, "patch", -70, -34, w + 140, 100, nil, 0.3).ZIndex = 0
end

player:GetAttributeChangedSignal("KuraiCastingMode"):Connect(draw)

Remote.OnClientEvent:Connect(function(what, a, b)
	if what == "chalk" then chalk(a, b)
	elseif what == "say" then View.subtitle(a, b, 1.6 + #b * 0.05)
	elseif what == "hint" then
		want = a
		draw()
	end
end)
