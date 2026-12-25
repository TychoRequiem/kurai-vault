-- KuraiTravel 2026-12-22: walking out along a road takes you to the next village.
-- Each part in workspace.KuraiTravelGates has the attributes To (village key) and From (arrival point there).
local Players = game:GetService("Players")
local Travel = require(game:GetService("ServerScriptService"):WaitForChild("KuraiTravel"):WaitForChild("Travel"))

Travel.Start()

local COOLDOWN = 8
local last = setmetatable({}, { __mode = "k" })

local function mayTravel(player, character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.Health <= 0 then return false end
	local effects = character:FindFirstChild("Effects")
	if effects and effects:FindFirstChild("Combat") then return false end
	return not last[player] or os.clock() - last[player] > COOLDOWN
end

local function bind(gate)
	if not gate:IsA("BasePart") then return end
	gate.Touched:Connect(function(hit)
		local character = hit.Parent
		local player = character and Players:GetPlayerFromCharacter(character)
		if not player or not mayTravel(player, character) then return end
		local to = gate:GetAttribute("To")
		if not Travel.Places[to] then return end
		last[player] = os.clock()
		Travel.Go(player, to, gate:GetAttribute("From"))
	end)
end

local gates = workspace:FindFirstChild("KuraiTravelGates")
if gates then
	for _, gate in gates:GetChildren() do bind(gate) end
	gates.ChildAdded:Connect(bind)
end
