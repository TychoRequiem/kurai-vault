-- KuraiMissions 2026-12-26: hands out missions, follows every step and pays. The server decides everything.
-- Talking goes through the people of the village (KuraiNPC.Service asks Offers, Take, Busy, Remind, Drop and Errand here).
-- Things that lie somewhere are only sent to the player whose mission it is; what they carry on their back everybody sees.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Shared = ReplicatedStorage:WaitForChild("KuraiMissions")
local Points, Act, Props = Shared:WaitForChild("Points"), Shared:WaitForChild("Act"), Shared:WaitForChild("Props")

local Service = {}
local def, people, stats, progression, hour
local jobs, last, begun = {}, {}, {} -- player -> mission in hand; id of the one before; what they are busy with now
local dice = Random.new()

local RANGE, SLACK, STAY = 7, 5, 300
local ORDER = { Academy = 1, Genin = 2, Chunin = 3, Jonin = 4, Top = 5 }
-- where it hangs on an R6 torso
local BACK = {
	crate = CFrame.new(0, 0.15, 1.6), barrel = CFrame.new(0, 0.1, 1.5), cat = CFrame.new(1.5, 1.85, 0.05) * CFrame.Angles(0, math.rad(-12), 0),
}

local function rootOf(player)
	local character = player.Character
	local human = character and character:FindFirstChildOfClass("Humanoid")
	return human and human.Health > 0 and character:FindFirstChild("HumanoidRootPart") or nil
end

local function saved(player, name)
	local folder = stats.dataFolder(player)
	return folder and folder:FindFirstChild(name)
end

local function thought(player, line)
	if line then ReplicatedStorage.Kurai.Remotes.Learned:FireClient(player, "mission", { line = line }) end
end

-- "Kanbei the smith, Orie the seamstress and Mitsu the herb woman"
local function names(ids)
	local list = {}
	for id in ids do
		local person = people.Person(id)
		table.insert(list, person.Name .. " " .. string.lower(string.sub(person.Seen, 1, 1)) .. string.sub(person.Seen, 2))
	end
	table.sort(list)
	if #list < 2 then return list[1] or "nobody" end
	return table.concat(list, ", ", 1, #list - 1) .. " and " .. list[#list]
end
local function fill(line, ids) return line and (string.gsub(line, "{names}", function() return names(ids or {}) end)) end

local function pick(list, n)
	list = table.clone(list)
	dice:Shuffle(list)
	return table.move(list, 1, math.min(n or #list, #list), 1, {})
end

local function outside(ids)
	local list = {}
	for _, id in ids do if people.Out(id, STAY) then table.insert(list, id) end end
	return list
end

---------------------------------------------------------------- on the back
local function unload(player)
	local character = player.Character
	local old = character and character:FindFirstChild("KuraiCargo")
	if old then old:Destroy() end
end

local function load(player)
	unload(player)
	local job, character = jobs[player], player.Character
	local torso, source = character and character:FindFirstChild("Torso"), job and job.Cargo and Props:FindFirstChild(job.Cargo)
	if not torso or not source then return end
	local cargo = source:Clone()
	cargo.Name = "KuraiCargo"
	for _, part in cargo:GetDescendants() do
		if part:IsA("BasePart") then
			part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.Massless = false, false, false, false, true
		end
	end
	local weld = Instance.new("Weld")
	weld.Part0, weld.Part1, weld.C0, weld.Parent = torso, cargo.PrimaryPart, BACK[job.Cargo] or CFrame.new(0, 0, 1.5), cargo.PrimaryPart
	cargo.Parent = character
end

---------------------------------------------------------------- the steps
local function tell(player)
	local job = jobs[player]
	local step, list = job and job.Mission.Steps[job.Step], {}
	for n, floor in job and job.Points or {} do
		table.insert(list, { N = n, Floor = floor, Do = step.Do, Hold = step.Hold, Range = step.Range or RANGE, Prop = step.Prop, Dark = step.Dark, Anim = step.Anim })
	end
	Points:FireClient(player, list)
end

local function pay(player, mission)
	-- the same work twice in a row is worth half
	local worth = last[player] == mission.Id and 0.5 or 1
	last[player] = mission.Id
	local purse = saved(player, "Currency")
	if purse then purse.Value = math.min(75000, purse.Value + math.floor(mission.Ryo * worth)) end
	progression.AddXP(player, mission.XP * worth)
end

local function advance(player)
	local job = jobs[player]
	local mission = job.Mission
	job.Step += 1
	job.Points, job.People, begun[player] = nil, nil, nil
	local step = mission.Steps[job.Step]
	if not step then
		jobs[player] = nil
		unload(player)
		Points:FireClient(player, {})
		pay(player, mission)
		return
	end
	if step.At then
		job.Points = {}
		for n, floor in pick(step.At, step.Pick) do job.Points[n] = floor end
	else
		job.People = {}
		for _, id in step.Pick and pick(outside(step.To), step.Pick) or step.To do job.People[id] = true end
	end
	tell(player)
end

---------------------------------------------------------------- training (KuraiGrowth 2026-12-26)
local tired = {} -- [player][stat] = { Since, Rounds }
local WORN = { Strength = "Your arms won't come up any more. Enough for now.", Dexterity = "Your legs shake. Enough for now.", Health = "Your back has had enough. Rest first.",
	Chakra = "You can't sit still any longer. Later again.", HandsignSpeed = "Your fingers are stiff. Rest them for a while." }
local BETTER = { Strength = "The post gave way a little.", Dexterity = "Your feet were there before you thought of it.", Health = "The stone felt lighter than last time.",
	Chakra = "For a moment there was nothing but the breath.", HandsignSpeed = "One sign flowed into the next." }

local function spots()
	local list = {}
	for i, spot in def.Training and def.Training.Spots or {} do
		table.insert(list, { N = "T" .. i, Floor = spot.At, Do = spot.Do, Hold = spot.Hold, Range = spot.Range, Anim = spot.Anim, Face = spot.Face, Quiet = 3.4 })
	end
	return list
end

local function train(player, what, n)
	local spot, root = def.Training and def.Training.Spots[tonumber(string.match(n, "^T(%d+)$")) or 0], rootOf(player)
	local fight = saved(player, "InCombat")
	if not spot or not root or fight and fight.Value or ((root.Position - spot.At) * Vector3.new(1, 0, 1)).Magnitude > spot.Range + SLACK or math.abs(root.Position.Y - spot.At.Y) > 12 then
		begun[player] = nil
		return
	end
	tired[player] = tired[player] or {}
	local mine = tired[player][spot.Stat]
	if not mine or os.clock() - mine.Since > 3600 then
		mine = { Since = os.clock(), Rounds = 0 }
		tired[player][spot.Stat] = mine
	end
	if what == "begin" then
		begun[player] = { N = n, At = os.clock() }
	elseif what == "done" then
		local since = begun[player]
		begun[player] = nil
		if not since or since.N ~= n or os.clock() - since.At < spot.Hold * 0.85 then return end
		if mine.Rounds >= def.Training.Rounds then thought(player, WORN[spot.Stat]) return end
		mine.Rounds += 1
		local gained = stats.train(player, spot.Stat, def.Training.Gain, "train")
		if gained > 0 then thought(player, BETTER[spot.Stat]) end
	end
end

function Service.Act(player, what, n)
	if type(n) == "string" then return train(player, what, n) end
	local job, root = jobs[player], rootOf(player)
	local floor = job and job.Points and type(n) == "number" and job.Points[n]
	if not floor or not root then begun[player] = nil return end
	local step = job.Mission.Steps[job.Step]
	local fight = saved(player, "InCombat")
	if fight and fight.Value or ((root.Position - floor) * Vector3.new(1, 0, 1)).Magnitude > (step.Range or RANGE) + SLACK or math.abs(root.Position.Y - floor.Y) > 12 then
		begun[player] = nil
		return
	end
	if what == "begin" then
		begun[player] = { N = n, At = os.clock() }
	elseif what == "done" then
		local mine = begun[player]
		begun[player] = nil
		if not mine or mine.N ~= n or os.clock() - mine.At < step.Hold * 0.85 then return end
		job.Points[n] = nil
		if next(job.Points) then
			thought(player, step.Left)
			tell(player)
			return
		end
		job.Cargo = step.Carry -- a step without Carry takes the load off again
		load(player)
		thought(player, step.Then)
		advance(player)
	end
end

---------------------------------------------------------------- what the people ask (KuraiNPC.Service)
function Service.Gives(id) return def ~= nil and def.Givers[id] == true end
function Service.Busy(player) return jobs[player] ~= nil end

local function open(player, mission)
	if ORDER[mission.Rank] > ORDER[stats.rankTier(player)] then return false end
	local from, to = mission.When and mission.When[1] or 0, mission.When and mission.When[2] or 24
	local h = hour()
	if from <= to and (h < from or h > to) or from > to and h < from and h > to then return false end
	for _, step in mission.Steps do
		if step.To and step.Pick and #outside(step.To) < step.Pick then return false end
	end
	return true
end

-- what this player may choose from now: at most three, highest rank first, not the last one again if there is something else
function Service.Offers(player)
	local list = {}
	for i, mission in def.Missions do
		if open(player, mission) then table.insert(list, { Id = mission.Id, Text = mission.Offer, Sort = (last[player] == mission.Id and 100 or 0) - ORDER[mission.Rank] * 10 + i * 0.1 }) end
	end
	table.sort(list, function(a, b) return a.Sort < b.Sort end)
	return table.move(list, 1, math.min(3, #list), 1, {}), #list > 0 and "This is what has a stamp on it. One at a time." or "Nothing now. Come back in a few hours."
end

function Service.Take(player, id)
	if jobs[player] then return "First finish what you started." end
	for _, mission in def.Missions do
		if mission.Id == id and open(player, mission) then
			jobs[player] = { Mission = mission, Step = 0 }
			advance(player)
			return fill(mission.Brief, jobs[player].People)
		end
	end
	return "That one is gone. Somebody was faster."
end

function Service.Remind(player)
	local job = jobs[player]
	if not job then return "You have nothing open with us." end
	local step = job.Mission.Steps[job.Step]
	if job.Step == 1 and not step.Left then return fill(job.Mission.Brief, job.People) end
	if job.People then return "You still have to see " .. names(job.People) .. "." end
	return fill(job.Mission.Brief, job.People)
end

function Service.Drop(player)
	if jobs[player] then
		jobs[player] = nil
		unload(player)
		Points:FireClient(player, {})
	end
	return "Then somebody else does it. No shame in it, once."
end

-- what the player has for this person now: { Text, Do() -> line }, or nil
function Service.Errand(player, id)
	local job = jobs[player]
	local step = job and job.People and job.Mission.Steps[job.Step]
	if not step then return nil end
	local for_, words, reply = nil, step.Say, step.Reply
	if job.People[id] then
		for_ = { id }
		if type(reply) == "table" then reply = reply[id] end
	elseif def.Givers[id] then
		-- whoever has gone home for the night: the hall takes it in
		for_ = {}
		for one in job.People do if not people.Out(one, 0) then table.insert(for_, one) end end
		if #for_ == 0 then return nil end
		words, reply = "Nobody opened the door.", "Leave it with me. They'll have it in the morning."
	else
		return nil
	end
	return { Text = words, Do = function()
		if jobs[player] ~= job or job.Mission.Steps[job.Step] ~= step then return "Later." end
		for _, one in for_ do job.People[one] = nil end
		if step.Any or not next(job.People) then
			job.Cargo = nil
			unload(player)
			advance(player)
		else
			thought(player, fill(step.Left, job.People))
		end
		return reply or "Thank you."
	end }
end

---------------------------------------------------------------- start
function Service.Start(village, npc)
	if def then return end
	local kurai = ServerScriptService:WaitForChild("Kurai")
	stats, progression = require(kurai:WaitForChild("StatsService")), require(kurai:WaitForChild("ProgressionService"))
	people, hour, def = npc, npc.Hour, village
	Act.OnServerEvent:Connect(function(player, what, n) Service.Act(player, what, n) end)
	local function hook(player)
		Points:FireClient(player, {}, spots())
		player.CharacterAdded:Connect(function(character)
			begun[player] = nil
			if jobs[player] and jobs[player].Cargo and character:WaitForChild("Torso", 10) then
				task.wait(1)
				if player.Character == character then load(player) end
			end
		end)
	end
	Players.PlayerAdded:Connect(hook)
	for _, player in Players:GetPlayers() do hook(player) end
	Players.PlayerRemoving:Connect(function(player) jobs[player], last[player], begun[player], tired[player] = nil, nil, nil, nil end)
end

-- a list of everything that is wrong in a village file (for tests)
function Service.Check(village, npc)
	local bad, seen = {}, {}
	for _, mission in village.Missions do
		if seen[mission.Id] then table.insert(bad, mission.Id .. ": twice") end
		seen[mission.Id] = true
		if not ORDER[mission.Rank] or not mission.XP or not mission.Ryo or not mission.Brief or not mission.Offer then table.insert(bad, mission.Id .. ": field missing") end
		for i, step in mission.Steps do
			if step.Prop and not Props:FindFirstChild(step.Prop) then table.insert(bad, mission.Id .. ": no prop " .. step.Prop) end
			if step.Carry and not Props:FindFirstChild(step.Carry) then table.insert(bad, mission.Id .. ": no prop " .. step.Carry) end
			if step.At and not (step.Do and step.Hold) or step.To and not (step.Say and step.Reply) or not step.At and not step.To then table.insert(bad, mission.Id .. " step " .. i) end
			for _, id in step.To or {} do
				if not npc.Person(id) then table.insert(bad, mission.Id .. ": nobody called " .. id) end
				if type(step.Reply) == "table" and not step.Reply[id] then table.insert(bad, mission.Id .. ": no reply from " .. id) end
			end
		end
		if not mission.Steps[#mission.Steps].To then table.insert(bad, mission.Id .. ": nobody pays at the end") end
	end
	return bad
end

Service._jobs = jobs
return Service
