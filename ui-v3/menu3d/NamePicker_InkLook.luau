-- KuraiInk 2026-12-22: the spare name screen (only used when the character creator is missing). Its own script stays as it was:
-- Overlays.Male / Overlays.Female say what is chosen, the border colour of PlayerName says whether the name is allowed.
local Ink = require(game:GetService("ReplicatedStorage"):WaitForChild("KuraiInk"))
local gui = script.Parent
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
local back, box, overlays = gui:WaitForChild("ImageLabel"), gui:WaitForChild("PlayerName"), gui:WaitForChild("Overlays")
back.Image, back.BackgroundColor3, back.BackgroundTransparency, back.ZIndex = "", Ink.Color.Night, 0, 0
for _, item in gui:GetChildren() do
	if item:IsA("TextLabel") then item.Visible = false end
end
for _, item in overlays:GetChildren() do item.ImageTransparency, item.BackgroundTransparency = 1, 1 end

local canvas = Ink.canvas(gui, function() end, { Name = "Words" })
canvas.ZIndex, canvas.Active = 3, false
local page = Ink.make("Frame", { Name = "Page", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(900, 560) }, canvas)
Ink.text(page, 0, 0, "Who are you?", 64, { Width = 900, Align = "Center" })
Ink.rule(page, 170, 100, 560)
Ink.text(page, 0, 440, "Ten letters at most. Enter when it is right.", 22, { Font = "Small", Width = 900, Align = "Center" })

local loose = {}
for i, name in { "Male", "Female" } do
	local button, shown = gui:WaitForChild(name), overlays:WaitForChild(name)
	button.ImageTransparency, button.BackgroundTransparency, button.AutoButtonColor, button.ZIndex = 1, 1, false, 5
	for _, child in button:GetChildren() do if child:IsA("GuiObject") then child.Visible = false end end
	-- its script looks for the buttons and the box as children of the gui, so they stay there and follow the page
	button.AnchorPoint, button.Size = Vector2.zero, UDim2.fromOffset(220, 90)
	table.insert(loose, { button, Ink.make("UIScale", {}, button), i == 1 and -250 or 30 })
	local word = Ink.text(button, 0, 12, i == 1 and "Man" or "Woman", 42, { Width = 220, Align = "Center", Fade = 0.35 })
	local line = Ink.accent(Ink.stroke(button, "line", 30, 70, 160, 11))
	local over = false
	local function show()
		line.Visible = shown.Visible
		word.TextTransparency = (shown.Visible or over) and 0 or 0.35
	end
	button.MouseEnter:Connect(function() over = true show() end)
	button.MouseLeave:Connect(function() over = false show() end)
	button.MouseButton1Down:Connect(function() word.TextTransparency = 0.5 end)
	button.MouseButton1Up:Connect(show)
	shown:GetPropertyChangedSignal("Visible"):Connect(show)
	show()
end

for _, child in box:GetChildren() do if child:IsA("GuiObject") then child.Visible = false end end
box.BackgroundTransparency, box.BorderSizePixel, box.TextScaled, box.FontFace, box.TextColor3, box.ZIndex = 1, 0, false, Ink.Font.Title, Ink.Color.Bone, 6
box.PlaceholderText, box.PlaceholderColor3, box.TextStrokeTransparency, box.AnchorPoint = "your name", Ink.Color.Bone:Lerp(Ink.Color.Night, 0.5), 1, Vector2.new(0.5, 0.5)
local line = Ink.rule(page, 230, 392, 440, 0.4)
local function place()
	local s = Ink.scale(gui.AbsoluteSize)
	box.Position, box.Size, box.TextSize = UDim2.new(0.5, 0, 0.5, 72 * s), UDim2.fromOffset(440 * s, 64 * s), math.floor(50 * s)
	for _, item in loose do item[1].Position, item[2].Scale = UDim2.new(0.5, item[3] * s, 0.5, -120 * s), s end
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(place)
place()
local function allowed()
	local no = box.BorderColor3.R > 0.9 and box.BorderColor3.G < 0.1 and box.Text ~= ""
	box.TextColor3 = no and Ink.Color.Life:Lerp(Ink.Color.Bone, 0.25) or Ink.Color.Bone
	line.ImageColor3 = no and Ink.Color.Life or Ink.Color.Bone
end
box:GetPropertyChangedSignal("BorderColor3"):Connect(allowed)
box:GetPropertyChangedSignal("Text"):Connect(allowed)
box:GetPropertyChangedSignal("BorderSizePixel"):Connect(function() if box.BorderSizePixel ~= 0 then box.BorderSizePixel = 0 end end)
