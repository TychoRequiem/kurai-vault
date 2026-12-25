-- KuraiMissionSpots 2026-12-23: where a mission happens in this place, and the safe way to run one.
-- Workspace.KuraiMissionSpots.<Mission>.<Set>.<Point>; for the village jobs the set is the village (Litter.Sand.Litter).
-- A mission without a complete set on solid ground is not offered anywhere.
-- Attributes on KuraiMissionSpots or on a mission folder replace words shown to players (see Words).
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Spots = {}

local TEAMS = {
	Antenna = { "Team1", "Team2", "Antenna" },
	Forest = { "Team1", "Team2", "Tree" },
	Dojo = { "Team1", "Team2" },
	Subdue = { "Team1", "Team2", "Area" },
	Cart = { "Team1", "Team2", "Cart" },
	Escort = { "Team1", "Team2", "Spawn", "1", "2" },
	Letter = { "Team1", "Team2", "Letter", "Drop" },
	Pizza = { "Team1", "Team2", "Pizza", "Drop" },
	Pig = { "Team1", "Team2", "Spawn", "Drop" },
	Scroll = { "Team1", "Team2", "Spawn", "Drop" },
	Headband = { "Team1", "Team2", "Drop" },
	Bomb = { "Team1", "Team2", "Spawn" },
}
local JOBS = {
	Litter = { "Litter" },
	Trash = { "Bags", "Dumpsters" },
	Water = { "Plants" },
}
local WHOLE = { Supplies = { "Spawns", "Dropoff" }, CrateEvent = { "Spawn", "DropOff" } }

local good = setmetatable({}, { __mode = "k" })
local runs = {}

function Spots.Root(mission)
	local root = workspace:FindFirstChild("KuraiMissionSpots")
	return root and root:FindFirstChild(mission)
end

local function standing(point)
	if point:IsA("Folder") then
		local kids = point:GetChildren()
		for _, kid in kids do
			if not standing(kid) then return false end
		end
		return #kids > 0
	end
	if not point:IsA("PVInstance") then return false end
	local params = RaycastParams.new()
	params.FilterDescendantsInstances = { workspace.KuraiMissionSpots, workspace:FindFirstChild("Alive") }
	return workspace:Raycast(point:GetPivot().Position + Vector3.new(0, 2, 0), Vector3.new(0, -24, 0), params) ~= nil
end

local function complete(set, need)
	if not set then return false end
	if good[set] then return true end
	for _, name in need do
		local point = set:FindFirstChild(name)
		if not point or not standing(point) then return false end
	end
	good[set] = true
	return true
end

-- a random complete set of a mission, or the village's own set of a job; nil if there is none
function Spots.Pick(mission, village)
	local root = Spots.Root(mission)
	if not root then return nil end
	if WHOLE[mission] then return complete(root, WHOLE[mission]) and root or nil end
	if JOBS[mission] then
		local set = village and root:FindFirstChild(village)
		return complete(set, JOBS[mission]) and set or nil
	end
	local sets = {}
	for _, set in root:GetChildren() do
		if TEAMS[mission] and complete(set, TEAMS[mission]) then table.insert(sets, set) end
	end
	return #sets > 0 and sets[math.random(#sets)] or nil
end

function Spots.Ready(mission, village)
	return Spots.Pick(mission, village) ~= nil
end

function Spots.Words(mission, key, words)
	local root = workspace:FindFirstChild("KuraiMissionSpots")
	local from = root and (mission and root:FindFirstChild(mission) or not mission and root)
	return from and from:GetAttribute(key) or words
end

-- a squad whose last member left the game has no Members any more
function Spots.Members(party)
	local members = party and party:FindFirstChild("Members")
	return members and members:GetChildren() or {}
end

-- knocked out, dead, respawned or gone
function Spots.Down(player, char)
	if player.Parent ~= Players or player.Character ~= char then return true end
	local human = char:FindFirstChildOfClass("Humanoid")
	local effects = char:FindFirstChild("Effects")
	if not human or human.Health <= 0 or not effects or not char:FindFirstChild("HumanoidRootPart") then return true end
	return effects:FindFirstChild("Ragdolled") ~= nil and effects:FindFirstChild("Executable") ~= nil
end

function Spots.AllDown(party, down)
	for _, member in Spots.Members(party) do
		if not table.find(down, member.Name) then return false end
	end
	return true
end

-- the pay looks at every member's character, so wait a moment for someone who is just respawning
function Spots.Settle(party)
	local untilTime = os.clock() + 8
	for _, member in Spots.Members(party) do
		local player = Players:FindFirstChild(member.Name)
		while player and player.Parent == Players and os.clock() < untilTime do
			if player.Character and player.Character:FindFirstChild("Effects") then break end
			task.wait(0.2)
		end
	end
end

local function clear(mission, party)
	for _, member in Spots.Members(party) do
		local player = Players:FindFirstChild(member.Name)
		if player then
			local effects = player.Character and player.Character:FindFirstChild("Effects")
			local flag = effects and effects:FindFirstChild("InMission")
			if flag then flag:Destroy() end
			ReplicatedStorage.Countdown:FireClient(player, false)
			ReplicatedStorage.MissionText:FireClient(player, true, "", true)
			for _, from in { player:FindFirstChild("Backpack") or false, player.Character or false } do
				for _, tool in from and from:GetChildren() or {} do
					if tool:IsA("Tool") and tool:GetAttribute("KuraiMission") then tool:Destroy() end
				end
			end
			local root = Spots.Root(mission)
			for _, point in root and root:GetDescendants() or {} do
				if point:IsA("BasePart") and point:FindFirstAncestorOfClass("Model") == nil or point.Name == "Chop" then
					ReplicatedStorage.placeTarget:FireClient(player, point, false)
				end
			end
		end
	end
end

-- Runs a mission to its end. Whatever goes wrong inside it, both squads are free again and the mission comes back.
function Spots.Run(mission, party1, party2)
	local module = script.Parent[mission]
	local mine = (runs[mission] or 0) + 1
	runs[mission] = mine
	local ok, why = xpcall(function()
		require(module).Mission(party1, party2)
	end, debug.traceback)
	if not ok then
		warn("[KuraiMissionSpots] " .. mission .. " stopped: " .. tostring(why))
		clear(mission, party1)
		clear(mission, party2)
	end
	for _, party in { party1 or false, party2 or false } do
		local state = party and party:FindFirstChild("Mission")
		if state then state.Value = "false" end
	end
	local active = module:FindFirstChild("Active")
	if active and active:IsA("BoolValue") then
		task.delay(35, function()
			if runs[mission] == mine then active.Value = false end
		end)
	elseif active and not ok then
		active.Value = math.max(0, active.Value - 1)
	end
	return ok
end

return Spots
