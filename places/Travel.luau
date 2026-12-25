-- KuraiTravel 2026-12-22: which place is this, where does a player belong, and how do they get there.
-- Shared by every place. The only per-place setting is ReplicatedStorage.KuraiFlags.PlaceRole:
-- "Menu", "Leaf", "Sand", or "All" (everything in one place, as before the split).
local AssetService = game:GetService("AssetService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TeleportService = game:GetService("TeleportService")
local Players = game:GetService("Players")

local Travel = {}

-- Villages keep the coordinates they had in the old single place, so a saved position says which
-- village it belongs to. Name must match the place's name on the Creator Dashboard.
Travel.Places = {
	Leaf = { Name = "Leaf Village", Min = Vector3.new(-1400, 280, 23400), Max = Vector3.new(1402, 5000, 25100) },
	Sand = { Name = "Sand Village", Min = Vector3.new(1700, 280, 23100), Max = Vector3.new(4000, 5000, 24900) },
}

-- Everyone starts in Leaf for now (owner). To send Sand players home, add: Sand = "Sand"
Travel.HomeByVillage = {}
Travel.DefaultHome = "Leaf"

local ATTEMPTS = 4
local ids

function Travel.Role()
	local flags = ReplicatedStorage:FindFirstChild("KuraiFlags")
	local role = flags and flags:FindFirstChild("PlaceRole")
	return role and role.Value or "All"
end

function Travel.KeyForPosition(p)
	for key, place in Travel.Places do
		local a, b = place.Min, place.Max
		if p.X > a.X and p.X < b.X and p.Y > a.Y and p.Y < b.Y and p.Z > a.Z and p.Z < b.Z then
			return key
		end
	end
	return nil
end

-- The place a player continues in: where they left, otherwise their village's home.
function Travel.HomeOf(stats)
	local saved = stats:FindFirstChild("PlayerCF")
	local key = saved and saved:IsA("CFrameValue") and Travel.KeyForPosition(saved.Value.Position)
	if key then return key end
	local village = stats:FindFirstChild("Village")
	return village and Travel.HomeByVillage[village.Value] or Travel.DefaultHome
end

local function loadIds()
	local found = {}
	local pages = AssetService:GetGamePlacesAsync()
	while true do
		for _, place in pages:GetCurrentPage() do
			for key, info in Travel.Places do
				if place.Name == info.Name then found[key] = place.PlaceId end
			end
		end
		if pages.IsFinished then break end
		pages:AdvanceToNextPageAsync()
	end
	return found
end

function Travel.PlaceId(key)
	if not ids or not ids[key] then
		local ok, result = pcall(loadIds)
		if not ok then
			warn("[KuraiTravel] could not list places:", result)
			return nil
		end
		ids = result
	end
	return ids[key]
end

local function teleport(player, placeId, options)
	local ok, err
	for attempt = 1, ATTEMPTS do
		if player.Parent ~= Players then return false end
		ok, err = pcall(TeleportService.TeleportAsync, TeleportService, placeId, { player }, options)
		if ok then return true end
		task.wait(attempt)
	end
	warn("[KuraiTravel] teleport failed:", err)
	return false
end

-- Sends one player to a village. `from` picks the arrival point there; leave it out to continue at
-- the saved position. The KuraiTravelling attribute drives the fade on the client.
function Travel.Go(player, key, from)
	if player:GetAttribute("KuraiTravelling") then return true end
	player:SetAttribute("KuraiTravelling", key)
	local placeId = Travel.PlaceId(key)
	if placeId then
		local options = Instance.new("TeleportOptions")
		options:SetTeleportData({ kuraiTravel = true, from = from })
		player:SetAttribute("KuraiTravelFrom", from)
		if teleport(player, placeId, options) then return true end
	else
		warn("[KuraiTravel] no place named " .. Travel.Places[key].Name .. " in this experience yet")
	end
	player:SetAttribute("KuraiTravelling", nil)
	return false
end

-- True when the player came from another Kurai place, plus the name of the arrival point.
-- Teleport data can be forged by a client, so it only ever picks between fixed arrival points.
function Travel.Arrival(player)
	local join = player:GetJoinData()
	local data = join and join.TeleportData
	if type(data) ~= "table" or data.kuraiTravel ~= true then return false, nil end
	return true, type(data.from) == "string" and data.from or nil
end

function Travel.ArrivalCFrame(player)
	local arrived, from = Travel.Arrival(player)
	local folder = workspace:FindFirstChild("KuraiArrivals")
	local marker = arrived and from and folder and folder:FindFirstChild(from)
	return marker and marker:IsA("BasePart") and marker.CFrame or nil
end

-- A teleport can still fail after the call succeeded; try again a few times, then give the player back.
local retries = setmetatable({}, { __mode = "k" })
function Travel.Start()
	TeleportService.TeleportInitFailed:Connect(function(player, result, message, placeId, options)
		if not player:GetAttribute("KuraiTravelling") then return end
		retries[player] = (retries[player] or 0) + 1
		local again = result == Enum.TeleportResult.Flooded or result == Enum.TeleportResult.Failure
		if again and retries[player] <= ATTEMPTS then
			task.wait(result == Enum.TeleportResult.Flooded and 15 or 2)
			if teleport(player, placeId, options) then return end
		end
		warn("[KuraiTravel] gave up:", result.Name, message)
		retries[player] = nil
		player:SetAttribute("KuraiTravelling", nil)
	end)
end

return Travel
