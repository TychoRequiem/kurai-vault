-- KuraiProgression 2026-12-26: levels. The only place that knows what a level costs and what it gives.
-- Rules agreed with the owner: vault notes/classes/progression-design.md.
-- Saved values (made by DataStore.Handler): Level, LevelXP (towards the next level), JutsuPoints.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StatsService = require(script.Parent:WaitForChild("StatsService"))

local Progression = {}

-- the last level of each rank; the next one needs the promotion first
Progression.Last = { Academy = 10, Genin = 30, Chunin = 60, Jonin = 90, Top = 100 }

-- XP from this level to the next. Academy about 2 hours, Genin about 10, at 50 to 90 XP for a mission.
function Progression.Need(level) return 60 + 12 * level end

local function value(player, name)
	local folder = StatsService.dataFolder(player)
	return folder and folder:FindFirstChild(name)
end

local function thought(player, line)
	local kurai = ReplicatedStorage:FindFirstChild("Kurai")
	local remotes = kurai and kurai:FindFirstChild("Remotes")
	if remotes then remotes.Learned:FireClient(player, "progress", { line = line }) end
end

function Progression.Level(player)
	local level = value(player, "Level")
	return level and math.max(1, level.Value) or 1
end

-- true when only the promotion to the next rank is missing
function Progression.Ready(player)
	local xp, level = value(player, "LevelXP"), Progression.Level(player)
	local last = Progression.Last[StatsService.rankTier(player)] or 10
	return xp ~= nil and last < 100 and level >= last and xp.Value >= Progression.Need(level)
end

-- P (stand-in): until the graduation exam exists, the academy lets you go once its last level is full.
local function graduate(player)
	local title = value(player, "Title")
	if not title or title.Value ~= "Academy Student" then return false end
	title.Value = "Genin"
	thought(player, "The academy has nothing left to teach you. From today they call you a genin.")
	return true
end

-- Returns the number of levels gained.
function Progression.AddXP(player, amount)
	if not StatsService.enabled() then return 0 end
	if type(amount) ~= "number" or amount ~= amount or amount <= 0 then return 0 end
	local level, xp, points = value(player, "Level"), value(player, "LevelXP"), value(player, "JutsuPoints")
	if not level or not xp then return 0 end
	local now, have, gained, promoted = math.max(1, level.Value), xp.Value + math.floor(amount + 0.5), 0, false
	while have >= Progression.Need(now) do
		if now >= (Progression.Last[StatsService.rankTier(player)] or 10) then
			if now >= 100 or not graduate(player) then
				-- full: it waits here for the promotion
				have = Progression.Need(now)
				break
			end
			promoted = true
		end
		have -= Progression.Need(now)
		now += 1
		gained += 1
	end
	level.Value, xp.Value = now, have
	if gained > 0 then
		if points then points.Value += gained end
		if not promoted then thought(player, "You feel it in your hands. What was hard last week is not hard now.") end
	end
	return gained
end

return Progression
