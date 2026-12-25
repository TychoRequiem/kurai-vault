-- Spots of the Leaf place, already built there 2026-12-23. Rebuild: loadstring(<build_spots.luau>)()(<this table>)
local parts = game.ServerStorage.KuraiCombatOld:FindFirstChild("MissionParts_missions_2026-12-23") or workspace.Missions
local land = RaycastParams.new() land.FilterType = Enum.RaycastFilterType.Include land.FilterDescendantsInstances = { workspace.Terrain }
local function P(x, z) local h = workspace:Raycast(Vector3.new(x, 420, z), Vector3.new(0, -200, 0), land) return { x, z, h and h.Position.Y or 300 } end
local function all(f) local t = {} for _, p in f:GetChildren() do table.insert(t, { p.Position.X, p.Position.Z, p.Position.Y - 2 }) end return t end
return {
 Village="Leaf", Y=300, Board={-21,24026}, Front={0,1}, Wild=P(849,24106), WildLook={849,24080}, BoardLook=workspace.KuraiRegions.Leaf.Props.MissionBoardProp,
 Cloth={Color3.fromRGB(74,98,58),Color3.fromRGB(206,190,150)},
 Teams={
  Antenna={{Antenna=P(364,24196),Team1=P(350,23776),Team2=P(350,24196)},{Antenna=P(658,24798),Team1=P(462,24224),Team2=P(686,24784)}},
  Forest={{Tree=P(767,23354),Team1=P(350,24112),Team2=P(784,23356)},{Tree=P(-715,23358),Team1=P(-840,23790),Team2=P(-700,23342)}},
  Dojo={Team1=P(570,23440),Team2=P(700,23440)},
  Subdue={{Area=P(-770,24014),Team1=P(-686,23874),Team2=P(-490,23986)},{Area=P(-476,24574),Team1=P(-798,24588),Team2=P(-714,24700)}},
  Cart={{Cart=P(720,23440),Along={500,23440},Team1=P(726,23452),Team2=P(600,23456)},{Cart=P(-560,23890),Along={-560,24100},Team1=P(-572,23884),Team2=P(-548,24010)}},
  Escort={{Spawn=P(364,23454),Team1=P(370,23454),Team2=P(610,23930),Road={P(434,23468),P(546,23524),P(546,23650),P(532,23776),P(560,23902)}},{Spawn=P(-770,23916),Team1=P(-764,23916),Team2=P(-496,24000),Road={P(-672,23874),P(-588,23860),P(-504,23930),P(-462,24042),P(-490,24000)}}},
  Letter={Letter=P(392,24665),Drop=P(602,24308),Team1=P(350,24112),Team2=P(462,24224)},
  Pizza={{Pizza=P(336,23678),Drop=P(798,24364),Team1=P(728,23734),Team2=P(266,24462)},{Pizza=P(-406,24084),Drop=P(-532,23202),Team1=P(-392,23608),Team2=P(-392,24098)}},
  Pig={Spawn=P(-588,23860),Drop=P(-175,24125),Team1=P(-130,23930),Team2=P(-602,23846)},
  Scroll={Spawn=P(-546,23342),Drop=P(-560,23734),Team1=P(-574,23762),Team2=P(-532,23342)},
  Headband={{Drop=P(770,24126),Team1=P(784,24140),Team2=P(784,23538)},{Drop=P(-630,23370),Team1=P(-630,23342),Team2=P(-378,23804)}},
  Bomb={{Spawn=P(-532,24056),Team1=P(-546,24070),Team2=P(-175,24110)},{Spawn=P(518,23874),Team1=P(504,23860),Team2=P(140,23930)}},
 },
 Bags=all(parts.Trash.Leaf.Bags), Bins=all(parts.Trash.Leaf.Dumpsters), Plants=all(parts.Water.Leaf.Plants),
 Crates={P(546,23510),P(588,24196),P(686,23986),P(644,24602)}, CrateDrop={0,24180},
 Tree=function(cf) for _,s in parts.Forest.Spawns:GetChildren() do local t=s:FindFirstChild("Tree") if t and (t.Chop.Position-cf.Position).Magnitude<60 then return t:Clone() end end end,
}
