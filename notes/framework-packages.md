# Shared framework = Roblox Packages (2026-12-22)

86 linked packages owned by group 10611047, all named `Kurai ...`. The main menu, Leaf and Sand must run the same ones. Checked in Edit only, never play-tested.

| Path | Packages: child = asset id | Holds |
|---|---|---|
| ServerScriptService, combat | Services = 73840412574762, MainModule = 110609880781351, Kurai = 75105009047106, Functions = 121309187011116, FabServer = 127201761094492, Hitboxes = 101228062171288, CollisionService = 115720788932839, RotatedRegion3 = 97638410691709, RegionHitboxModule = 134026326045797, RegionModule = 85179684424730, NB2CompatbilityLayer = 83393489726989, globvariables = 134575501189609 | damage, attacks, casting, classes, hitboxes, `_G` helpers |
| ServerScriptService, players | DataStore = 102938437985414, KuraiPlayers = 95735919335997, KuraiProgress = 107502028126342, PlayerInteraction = 113682680489328, KuraiWorld = 129832902986607, SpawnResolver = 100828001866403, KuraiTravel = 85272010293316, Cosmetics = 136839061044975, Aero = 84022228357234 | saving, joining, exams, shops, parties, weather, spawning, travel between places |
| ServerStorage | Jutsus = 129762350801165, JutsuTools = 118777994241717, Tools = 119261644745975, Assets = 85821201342315, Missions = 80992637144057, Jobs = 104832620920542, Cosmetics = 78845192284239, Sounds = 94362957918223, Throwables = 110708618901892, Remotes = 119585671326084, KuraiWardrobe = 134635256457338, Morphs = 137334610971824, Aero = 109223203659357 | jutsu, tools, missions, clothing |
| ReplicatedStorage | Kurai = 80606459272071, Assets = 89793398429753, JutsuFXFolder = 114775697574835, KuraiCombatFX = 116911134978697, ModesAssets = 91474401526030, GripzFX = 123939257834737, LocalEffects = 82743211053846, DefaultAnims = 124542628095984, KageCloaks = 110745899706091, Modules = 112944132030574, ReplicatedModules = 116316967650579, Shared = 117416288427589, CLibrary = 82667063364094, Aero = 127701908079993, Remotes = 114301585267601, PartySystem = 86572680021192, QoL = 80808972772974, BlessingControl = 133591786886479 | effects, animations, shared code, remotes |
| StarterGui | Main = 132935944068948, TopBar = 100370236131741, SkillTree = 116703806863140, Squads = 90497570260225, NpcDialogue = 88097589086030, KuraiPlayerMenu = 74005582111953, KuraiClassUI = 112755082925262, KuraiServerInfo = 89063547153655, Shop = 74960277267905, Leaderboard = 117717753107255, BountyHud = 93619253818825, ComboCounter = 132555042781212, Prompts = 121454777096453, AreaGui = 119556086884735, KuraiGuiScripts = 79080601659669 | screens |
| StarterPlayer | StarterCharacter = 134437275030268; in StarterPlayerScripts: StarterPlayerScripts = 131876505929744, KuraiClient = 99723969215587; in StarterCharacterScripts: Input = 78729681783509, AppearanceHandler = 80940281787999, MiscHandler = 97423473946430, DoEffect = 71286720850507, Animate = 83397754295972, Ragdoll = 107304719808207, KuraiPostureBar = 139072499245374, Sliding = 71796887114720, Tilt = 77619803803593, Swimming = 126280078567499, WalkingStuff = 102148174312516 | body, movement, client code |
| ReplicatedFirst | KuraiLoading = 70835092931913 | loading screen: joining, menu, travel (a new village = one line in `LoadingScreen.Places`) |
| StarterPack | Combat V2 = 120744280031002, Grip = 92342929197894, Throw = 125090786929282, Blessing = 80657533942550 | basic combat input |

**Stays per place (plain):** ReplicatedStorage.KuraiFlags (place switches, including `PlaceRole`, set to Menu, Leaf, Sand or All), ServerStorage.Webhooks (secret), ServerStorage.PlayerData (live data), Workspace, Lighting, map kits, KuraiSwitchedOff, DevStuff. Also plain, so they only travel when a place is copied: loose RemoteEvents and small modules in ReplicatedStorage, Dialogues, Kagunes, WalkingSounds, Trainings, Conquest_Manager, PlayerModule, character `Effects`/`Anims`, small screens. Put new remotes in `ReplicatedStorage.Remotes`, not loose.

**Change once, update everywhere**
1. Edit inside the package in any one place, then right-click its top folder > **Publish to Package**.
2. Right-click it > **Update All** > tick the places > **Update**. This saves those places; publish them as usual.
3. Optional, automatic: Explorer search `is:PackageLink`, select the framework ones, tick **AutoUpdate** in Properties. They then update whenever a place is opened in Studio.

Never delete or move a `PackageLink`. Code that loops over a package's direct children must skip it (`IsA` check). Agents: `AssetService:CreateAssetVersionAsync` publishes a version, but the copy in the place stays on the old one until it is updated.

**Moved:** ServerScriptService Map, GlobalEvents, GameScripts, Misc into `KuraiWorld`; 15 client scripts into `StarterPlayerScripts.KuraiClient`; 4 loose scripts into `StarterGui.KuraiGuiScripts` (attribute `MovedFrom`).

**Undo:** the originals and script backups were removed from the main file on 2026-12-22 at the owner's request. They are in saved version 819; the whole place before packaging is version 812.
