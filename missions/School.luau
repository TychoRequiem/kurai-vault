-- KuraiSchool 2026-12-26: the academy. What a pupil has to do before they are a genin, and the choice of a class.
-- Rules (owner, 2026-12-26): level 10 and every lesson: the rules of the field, the chakra paper, the first signs, the six ways.
-- Then one class, only out of those whose stat is far enough; it stays until a wipe.
-- The teacher speaks through KuraiNPC.Dialogue (Open and Pick give pages: { Line, Answers = { { Key, Text } }, Later }, or "teach" = go on to the signs).
-- A passed lesson is kept as "lesson:<name>" in OwnedParts, so a wipe takes it away with everything else.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")
local ServerStorage = game:GetService("ServerStorage")

local Kurai = ServerScriptService:WaitForChild("Kurai")
local ClassService = require(Kurai:WaitForChild("ClassService"))
local StatsService = require(Kurai:WaitForChild("StatsService"))
local Progression = require(Kurai:WaitForChild("ProgressionService"))
local Book = require(ReplicatedStorage:WaitForChild("Kurai"):WaitForChild("JutsuBook"))
local Remote = ReplicatedStorage:WaitForChild("KuraiMissions"):WaitForChild("School")

local School = {}

School.Level = 10 -- needed to graduate
School.Stat = 5 -- needed in the stat of the class you choose
School.XP = { Field = 40, Ways = 80 }

-- Key, what you answer, which stats count (one of them is enough), the move that is lent in the lesson of the six ways and given at graduation
local CLASSES = {
	{ Id = "Taijutsu", Text = "Fists.", Stats = { "Strength", "Dexterity" }, Sure = "Fists. Then your body is the weapon, and it has to last." },
	{ Id = "Kenjutsu", Text = "The blade.", Stats = { "Strength", "Dexterity" }, Sure = "The blade. You will clean it more often than you use it." },
	{ Id = "Ninjutsu", Text = "My element.", Stats = { "Ninjutsu" }, Sure = "Ninjutsu. Your hands must never be slower than your fear." },
	{ Id = "Genjutsu", Text = "What the eye believes.", Stats = { "Chakra" }, Sure = "Genjutsu. Nobody will ever quite trust you again." },
	{ Id = "Medical", Text = "Mending people.", Stats = { "Chakra" }, Sure = "A medic. You will see more of the war than any of us." },
	{ Id = "Fuinjutsu", Text = "Ink and seals.", Stats = { "Ninjutsu" }, Sure = "Seals. Slow work. The people you use it on won't think so." },
}

---------------------------------------------------------------- what somebody has done
local function mark(name) return "lesson:" .. name end
function School.Has(player, name) return table.find(ClassService.getOwnedParts(player), mark(name)) ~= nil end
function School.Pass(player, name)
	if School.Has(player, name) then return false end
	local owned = ClassService.getOwnedParts(player)
	table.insert(owned, mark(name))
	ClassService.setOwnedParts(player, owned)
	if School.XP[name] then Progression.AddXP(player, School.XP[name]) end
	return true
end

function School.Pupil(player) return StatsService.rankTier(player) == "Academy" end
local function paperDone(player) return #(ClassService.getRevealedNatures(player) or {}) > 0 end
local function signsDone(player) return next((Book.read(ClassService.getOwnedParts(player)))) ~= nil end

function School.Classes(player)
	local list = {}
	for _, class in CLASSES do
		for _, stat in class.Stats do
			if StatsService.getRaw(player, stat) >= School.Stat then table.insert(list, class) break end
		end
	end
	return list
end

-- the first thing that is still missing, and how the teacher puts it; nil = ready
function School.Missing(player)
	if not School.Has(player, "Field") then return "Field", "Not before you know what a death costs. In the classroom." end
	if not paperDone(player) then return "Paper", "You don't even know your element. The paper first." end
	if not signsDone(player) then return "Signs", "A genin with no jutsu is a messenger. Learn your first signs." end
	if not School.Has(player, "Ways") then return "Ways", "You haven't walked the six ways. You can't choose what you haven't seen." end
	if Progression.Level(player) < School.Level then return "Level", "You have the lessons. Now the road. Work for the hall, get knocked down, get up. Then ask again." end
	if #School.Classes(player) == 0 then return "Stat", "Your head is ahead of your body. The training fields, until something hurts." end
	return nil
end

---------------------------------------------------------------- 1. the rules of the field: in the classroom, with chalk on the board
-- Chalk = which drawing is on the board. Every answer leads to the next page; the last question has to be answered right.
local FIELD = {
	start = { Chalk = 1, Line = "Before any signs, this. Every mark on the board is a village. Every line is a promise.",
		Answers = { { "promise", "What kind of promise?" }, { "noline", "And without a line?" } } },
	promise = { Chalk = 1, Line = "That is an alliance. We walk their roads, we fight in one squad, and nobody touches their people.",
		Answers = { { "noline", "And without a line?" } } },
	noline = { Chalk = 1, Line = "Then nobody has promised anything. It's quiet. Don't mistake that for peace.",
		Answers = { { "beaten", "Go on." } } },
	beaten = { Chalk = 2, Line = "Now you're out there. Somebody from another village lies at your feet. He can't get up. What do you do?",
		Answers = { { "walk", "Walk away." }, { "kill", "Finish it." } } },
	walk = { Chalk = 2, Line = "Good. You won when he went down. The hall pays for that, and for nothing after it.",
		Answers = { { "answer", "And if I had finished it?" } } },
	kill = { Chalk = 2, Line = "Then he isn't beaten. He's dead. Everything he was is gone, and no medic brings it back.",
		Answers = { { "answer", "Who answers for that?" } } },
	answer = { Chalk = 3, Line = "Your village. Those at the top have one day. They cast you out, or they stay silent, and silence is war.",
		Answers = { { "war", "A war, over one man?" }, { "ally", "And if he was an ally?" } } },
	war = { Chalk = 3, Line = "Every war had a first one. Everybody in this street would pay for your bad temper.",
		Answers = { { "own", "And one of our own?" } } },
	ally = { Chalk = 3, Line = "Then the line is gone too. It took years to draw. You need one hand to wipe it off.",
		Answers = { { "own", "And one of our own?" } } },
	own = { Chalk = 4, Line = "Then there is nothing to decide. No village. A price on your head, and the higher he stood, the higher the price.",
		Answers = { { "hide", "I'd hide." }, { "allowed", "Is it ever allowed?" } } },
	hide = { Chalk = 4, Line = "They hunt you. Lie down to sleep while they do, and you don't wake up.",
		Answers = { { "allowed", "Is it ever allowed?" } } },
	allowed = { Chalk = 4, Line = "Somebody with a price on his head. An enemy, once it is war. Then nobody asks. You still will.",
		Answers = { { "you", "I understand." } } },
	you = { Chalk = 2, Line = "One more thing. That one on the ground can be you. Nobody spares you for being a pupil. So: he's down. What have you done?",
		Answers = { { "wrong", "Nothing yet." }, { "right", "I've won." } } },
	wrong = { Chalk = 2, Line = "Wrong. Look at the board again. He can't get up. What have you done?",
		Answers = { { "right", "I've won." }, { "wrong", "Half the job." } } },
}

local function chalk(player, n) Remote:FireClient(player, "chalk", n, School.def.Board) end

local function field(player, key)
	local page = FIELD[key]
	if page then
		chalk(player, page.Chalk)
		local answers = {}
		for _, answer in page.Answers do table.insert(answers, { Key = "field:" .. answer[1], Text = answer[2] }) end
		return { Line = page.Line, Answers = answers }
	end
	chalk(player, nil)
	School.Pass(player, "Field")
	return { Line = "Yes. Remember it when you're angry, because that's when it counts. Now your hands. Ask me again.", Served = false }
end

---------------------------------------------------------------- 2. the six ways: one strong move of every class, lent for one try
-- Juro is a genin who helps out in the yard: he talks, and he takes the hits.
local JURO = "Juro"
local WAYS = {
	{ Class = "Taijutsu", Action = "Tai_Quake", Stat = "Strength", Say = "Fists. All your weight, into the ground.", Then = "That was the ground. Now think it was me. No. Don't." },
	{ Class = "Kenjutsu", Action = "Ken_Cleave", Stat = "Dexterity", Blade = true, Say = "Take the blade. Over your head, and down. I'll stand a bit to the left.", Then = "Nobody blocks that one. People do try." },
	{ Class = "Fuinjutsu", Action = "Fuin_TagBarrage", Stat = "Ninjutsu", Say = "Five tags, one throw. I hate this one.", Then = "Ink and paper. Never looks like much, until it does." },
	{ Class = "Medical", Action = "Med_Rebirth", Stat = "Chakra", Say = "Now I stand too close. Mend yourself, and throw me off in the same breath.", Then = "Everybody wants to fight next to a medic. Nobody says it." },
	{ Class = "Genjutsu", Dream = "Hallucination", Stat = "Chakra", Say = "This one you don't do. This one is done to you. Look at me.", Then = "None of that was here. You found the edge of it. Some never do." },
	{ Class = "Ninjutsu", Dragon = true, Stat = "Ninjutsu", Say = "Last one. Your own element, the way it looks in twenty years. Slowly. Every sign counts.", Then = "...I'm going to sit down now." },
}
local DREAM = 14 -- seconds before it lets go by itself

local at = {} -- player -> { Step, Body, Spot, Loan, Dream, Since }
local taken = {} -- spot -> player

local function rootOf(player)
	local character = player.Character
	local human = character and character:FindFirstChildOfClass("Humanoid")
	return human and human.Health > 0 and character:FindFirstChild("HumanoidRootPart") or nil
end
local function say(player, line) Remote:FireClient(player, "say", JURO, line) end
local function flat(v) return v * Vector3.new(1, 0, 1) end

local function takeBack(mine)
	if mine.Loan then mine.Loan:Destroy() mine.Loan = nil end
	if mine.Dream then mine.Dream:Destroy() mine.Dream = nil end
end

local function stop(player)
	local mine = at[player]
	if not mine then return end
	at[player] = nil
	taken[mine.Spot] = nil
	ClassService.lend(player, nil)
	takeBack(mine)
	if mine.Body then mine.Body:Destroy() end
	if player.Parent then Remote:FireClient(player, "hint", nil) end
end
School.Stop = stop

local function dragonOf(player)
	local nature = (ClassService.getRevealedNatures(player) or {})[1]
	return nature and Book.ById[nature .. "_Dragon"]
end

local step

local function done(player, mine, n)
	if at[player] ~= mine or mine.Step ~= n or mine.Did then return end
	mine.Did = true
	local way = WAYS[n]
	Remote:FireClient(player, "hint", nil)
	task.wait(way.Dream and 0.4 or 2.6) -- let it land first
	if at[player] ~= mine then return end
	ClassService.lend(player, nil)
	takeBack(mine)
	StatsService.train(player, way.Stat, 1, "train")
	say(player, way.Then)
	task.wait(4)
	if at[player] ~= mine then return end
	if WAYS[n + 1] then return step(player, mine, n + 1) end
	School.Pass(player, "Ways")
	say(player, "Six ways. You'll walk one of them. Morio asks at your graduation, so sleep on it.")
	task.wait(5)
	if at[player] == mine then stop(player) end
end

-- the teacher's genjutsu: the same mark on the body that a real one leaves, so the screen does the rest. X breaks it.
local function dream(player, mine, kind)
	local effects = player.Character and player.Character:FindFirstChild("Effects")
	if not effects then return end
	local now, folder = workspace:GetServerTimeNow(), Instance.new("Folder")
	folder.Name = "KuraiGenjutsu"
	for name, v in { Kurai = true, Kind = kind, Caster = 0, EndsAt = now + DREAM, Strong = false, Presses = 1, LockUntil = now + 2.5, Subtle = false, Layer = 1, Resonance = 0 } do folder:SetAttribute(name, v) end
	folder.Parent = effects
	mine.Dream = folder
	local n = mine.Step
	task.delay(DREAM, function()
		if mine.Dream ~= folder then return end
		folder:Destroy()
		mine.Dream = nil
		if at[player] ~= mine or mine.Step ~= n or mine.Did then return end
		say(player, "It lasts as long as you believe it. Again. Push it out.")
		task.wait(4)
		if at[player] == mine and mine.Step == n and not mine.Did then dream(player, mine, kind) end
	end)
end

function step(player, mine, n)
	local way, root = WAYS[n], rootOf(player)
	if not root then return stop(player) end
	mine.Step, mine.Did, mine.Since = n, false, os.clock()
	-- Juro takes his place again, wherever the last one has thrown him
	local spot, body = mine.Spot, mine.Body
	local out = flat(root.Position - spot.Position)
	out = out.Magnitude > 1 and out.Unit or spot.LookVector
	body:PivotTo(CFrame.lookAt(spot.Position, spot.Position + out))
	body.HumanoidRootPart.AssemblyLinearVelocity = Vector3.zero
	body.Humanoid.Health = body.Humanoid.MaxHealth
	local chakra = player.Character.Effects:FindFirstChild("Chakra")
	if chakra then chakra.Value = chakra.MaxValue end
	say(player, way.Say)
	task.wait(1.6)
	if at[player] ~= mine or mine.Step ~= n then return end
	if way.Dream then
		dream(player, mine, way.Dream)
		task.wait(2.5)
		if at[player] == mine and mine.Step == n and not mine.Did then Remote:FireClient(player, "hint", { Key = "X", Words = "Push it out" }) end
		return
	end
	if way.Blade then
		local human, source = player.Character:FindFirstChildOfClass("Humanoid"), ServerStorage.JutsuTools:FindFirstChild("Katana")
		if human and source then
			human:UnequipTools()
			mine.Loan = source:Clone()
			mine.Loan.CanBeDropped = false
			mine.Loan.Parent = player:FindFirstChildOfClass("Backpack")
			human:EquipTool(mine.Loan)
		end
	end
	local dragon = way.Dragon and dragonOf(player)
	ClassService.lend(player, { Class = way.Class, Action = way.Action, Jutsu = dragon and dragon.Id, Used = function() task.spawn(done, player, mine, n) end })
	Remote:FireClient(player, "hint", dragon and { Signs = Book.spaced(dragon.Signs) } or { Cast = "G", Words = "Let go" })
end

-- three taps are not needed here: the real break costs chakra too, this one is a lesson
local function pushOut(player)
	local mine = at[player]
	local folder = mine and mine.Dream
	if not folder or mine.Did or workspace:GetServerTimeNow() < (folder:GetAttribute("LockUntil") or 0) then return end
	folder:Destroy()
	mine.Dream = nil
	task.spawn(done, player, mine, mine.Step)
end

local function begin(player)
	if at[player] then return { Line = "Juro is waiting in the yard. He doesn't like waiting." } end
	local free
	for _, spot in School.def.Spots do if not taken[spot] then free = spot break end end
	local source = ServerStorage:FindFirstChild("KuraiMissions") and ServerStorage.KuraiMissions:FindFirstChild("Juro")
	if not free or not source then return { Line = "The yard is full. Come back when it's quieter." } end
	local body = source:Clone()
	body:PivotTo(free)
	body.Parent = workspace:FindFirstChild("Alive") or workspace
	for _, part in body:GetDescendants() do
		if part:IsA("BasePart") and part:CanSetNetworkOwnership() then part:SetNetworkOwner(nil) end
	end
	local mine = { Step = 0, Body = body, Spot = free, Since = os.clock() }
	at[player], taken[free] = mine, player
	-- one look a second, only while the lesson lasts
	task.spawn(function()
		while at[player] == mine do
			local root = rootOf(player)
			local away = root and flat(root.Position - free.Position).Magnitude or math.huge
			if not root or os.clock() - mine.Since > 420 or away > 260 then return stop(player) end
			if mine.Step == 0 and away < 22 then
				mine.Step = -1
				task.spawn(function()
					say(player, "You're the one for the six ways? Good. I'm the one who gets hit.")
					task.wait(4)
					if at[player] == mine then step(player, mine, 1) end
				end)
			end
			task.wait(1)
		end
	end)
	return { Line = "There are six ways to be a shinobi. Nobody can explain them. Juro waits in the yard, he'll let you try each of them once." }
end

---------------------------------------------------------------- 3. graduation
local function ready(player)
	local what, line = School.Missing(player)
	if what then return { Line = line } end
	local answers = {}
	for _, class in School.Classes(player) do table.insert(answers, { Key = "class:" .. class.Id, Text = class.Text }) end
	return { Line = "You are. Of the six, there was one you kept thinking about. Which one?", Answers = answers, Later = true }
end

local function classOf(player, id)
	for _, class in School.Classes(player) do if class.Id == id then return class end end
	return nil
end

function School.Graduate(player, id)
	if not School.Pupil(player) or School.Missing(player) or not classOf(player, id) then return false end
	stop(player)
	ClassService.lend(player, nil)
	if not ClassService.setClass(player, id) then return false end
	-- everything the academy teaches of that class, quietly: no list of messages
	local owned, first = ClassService.getOwnedParts(player), nil
	for partId, part in ClassService.data().Parts do
		local source = part.unlock and part.unlock.source
		if part.class == id and source and source.kind == "lesson" then
			if not table.find(owned, partId) then table.insert(owned, partId) end
			if part.kind == "Action" and (not first or (part.chakra or 0) < (first.chakra or 0)) then first = part end
		end
	end
	ClassService.setOwnedParts(player, owned)
	if first then ClassService.setBuild(player, "G", first.id, {}, true) end
	Progression.Promote(player, "Genin")
	return true
end

---------------------------------------------------------------- what the teacher asks
-- inClass: this talk happens in the classroom
function School.Open(player, inClass)
	if not School.Pupil(player) or not School.def then return "teach" end
	if not School.Has(player, "Field") then
		if not inClass then return { Line = "That starts in the classroom, like everything. Find me there, in the morning or in the evening." } end
		return field(player, "start")
	end
	if not paperDone(player) then return "teach" end
	local answers = { { Key = "signs", Text = "Show me a jutsu." } }
	if not School.Has(player, "Ways") then table.insert(answers, { Key = "ways", Text = "The six ways." }) end
	table.insert(answers, { Key = "ready", Text = "Am I ready for the plate?" })
	return { Line = "What will it be today?", Answers = answers, Later = true }
end

function School.Pick(player, key)
	if not School.Pupil(player) then return { Line = "Out there it's Morio." } end
	local kind, rest = string.match(key, "^(%a+):?(%a*)$")
	if kind == "field" then return field(player, rest)
	elseif kind == "signs" then return "teach"
	elseif kind == "ways" then return begin(player)
	elseif kind == "ready" then return ready(player)
	elseif kind == "class" then
		local class = classOf(player, rest)
		if not class then return { Line = "Not that one. Not yet." } end
		return { Line = class.Sure .. " This is for as long as you live. Are you sure?", Answers = { { Key = "take:" .. class.Id, Text = "I'm sure." }, { Key = "ready", Text = "Let me think." } } }
	elseif kind == "take" then
		if not School.Graduate(player, rest) then return { Line = "Not today." } end
		return { Line = "Then we're done here. Stand up straight. From today they call you a genin, and nobody holds your hand any more.", Served = true }
	end
	return { Line = "Later." }
end

---------------------------------------------------------------- start (KuraiMissions.Main)
function School.Start(def)
	if School.def or not def then return end
	School.def = def
	ReplicatedStorage.Kurai.Remotes.GenjutsuBreak.OnServerEvent:Connect(pushOut)
	local function hook(player)
		player.CharacterRemoving:Connect(function() stop(player) end)
	end
	Players.PlayerAdded:Connect(hook)
	for _, player in Players:GetPlayers() do hook(player) end
	Players.PlayerRemoving:Connect(stop)
end

-- everything that is wrong in the lessons (for tests)
function School.Check()
	local bad = {}
	for name, page in FIELD do
		for _, answer in page.Answers do
			if answer[1] ~= "right" and not FIELD[answer[1]] then table.insert(bad, name .. ": no page " .. answer[1]) end
		end
		if #page.Line > 150 then table.insert(bad, name .. ": too long") end
	end
	for _, way in WAYS do
		if way.Action and not ClassService.getPart(way.Action) then table.insert(bad, "no move " .. way.Action) end
		if not ClassService.getClass(way.Class) then table.insert(bad, "no class " .. way.Class) end
	end
	for _, nature in Book.Natures do if not Book.ById[nature .. "_Dragon"] then table.insert(bad, "no dragon of " .. nature) end end
	if not ServerStorage:FindFirstChild("KuraiMissions") or not ServerStorage.KuraiMissions:FindFirstChild("Juro") then table.insert(bad, "no Juro") end
	return bad
end

School._at = at
return School
