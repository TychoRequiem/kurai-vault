# Animation list (R6): 108 animations replace the old 537. ALL DONE
L = loop. Priority: Idle < Movement < Action < Action2. Times in seconds (from the files). `Hit`, `Release`, `Sign`, `Launch`, `Footstep` = markers. `ComboEnd` = the next action may start here; what follows is only the settle back to guard.

| Animation | Length | Priority | Markers |
|---|---|---|---|
| **Fists, katana, guard, handsigns (21)** | | | |
| Fist1-4 | 0.67 | Action | Hit .20, ComboEnd .40 |
| Fist5 | 0.82 | Action | Hit .20, ComboEnd .82 |
| Heavy | 1.00 | Action | Hit .45, ComboEnd .70 |
| KatanaIdle | 1.60 L | Idle | - |
| Katana1-4 | 0.70 | Action | Hit .20, ComboEnd .45 |
| Katana5 | 0.90 | Action | Hit .20, ComboEnd .60 |
| Block | 0.80 L | Action | - |
| HitReact1 | 0.60 | Action | Hit .05 |
| Sign1-6 | 0.50 | Action, arms only | Sign .07 |
| ReleaseGroundSlam | 1.00 | Action | Release .30 |
| **Movement (16)** | | | |
| Idle | 8.00 L | Idle | - |
| CombatIdle | 2.00 L | Idle | - |
| Walk | 0.60 L | Movement | Footstep 0/.30 |
| Sprint, WallRun | 0.40 L | Movement | Footstep 0/.20 |
| DashForward | 0.50 | Action | Launch .05, Footstep .33 |
| Jump | 0.40 | Movement | Launch .02 |
| Fall | 0.80 L | Movement | - |
| Land | 0.35 | Movement | Footstep 0 |
| TreeJump | 0.60 | Action | Launch .10 |
| Swim | 1.00 L | Movement | - |
| SwimIdle | 2.00 L | Movement | - |
| Climb | 0.80 L | Movement | Footstep .20/.60 |
| CampfireRest | 6.00 L | Action | - |
| Meditate | 5.00 L | Action | - |
| KatanaCarry | 0.40 L | Movement, sword arm only | - |
| **Rest of combat (24)** | | | |
| KatanaHeavy | 1.00 | Action | Hit .45, ComboEnd .70 |
| KatanaBlock | 0.80 L | Action | - |
| ParryCounter, KatanaParryCounter | 0.45 | Action2 | Hit .05 |
| Recoil | 0.90 | Action | - |
| Push | 0.80 | Action | Hit .15, ComboEnd .40 |
| GuardBreak | 1.20 | Action | - |
| DashBack, DashLeft, DashRight | 0.50 | Action | Launch .05, Footstep .33 |
| Substitution | 0.50 | Action2 | Release .10 |
| Throw | 0.55 | Action | Release .15, ComboEnd .32 |
| HitReact2-3 | 0.60 | Action | Hit .05 |
| HitHeavy | 0.75 | Action | Hit .05, Footstep .34 |
| BlockFlinch1-2 | 0.20 | Action2 | Hit .02 |
| Knocked | 2.40 L | Action | - |
| KnockedFall | 0.65 | Action | Footstep .38 |
| GetUp | 0.80 | Action | - |
| GripFinisher, GripVictim | 1.60 | Action2 | Hit .90 |
| Carry | 1.20 L | Action, arms only | - |
| Carried | 1.20 L | Action | - |
| **Releases (4)** | | | |
| ReleaseThrow | 0.70 | Action | Release .15, ComboEnd .44 |
| ReleaseRaise | 0.90 | Action | Release .25, ComboEnd .60 |
| ReleasePush | 0.80 | Action | Release .20, ComboEnd .52 |
| ChargeHold | 0.80 L | Action | - |
| **Weapon families (21)** | | | |
| HeavyBladeIdle | 2.40 L | Idle | - |
| HeavyBlade1-4 | 0.92 | Action | Hit .26, ComboEnd .60 |
| HeavyBlade5 | 1.05 | Action | Hit .26, ComboEnd .70 |
| HeavyBladeHeavy | 1.40 | Action | Hit .60, ComboEnd 1.00 |
| DualIdle | 1.80 L | Idle | - |
| Dual1-4, Staff1-4 | 0.70 | Action | Hit .20, ComboEnd .45 |
| Dual5, Staff5 | 0.90 | Action | Hit .20, ComboEnd .60 |
| DualHeavy, StaffHeavy | 1.00 | Action | Hit .45, ComboEnd .70 |
| StaffIdle | 2.00 L | Idle | - |
| **Class moves (22)** | | | |
| Kick | 0.75 | Action | Hit .20, ComboEnd .40 |
| Charge | 0.40 L | Action | Footstep 0/.20 |
| LaunchKick | 0.75 | Action | Hit .20, ComboEnd .45 |
| Sweep | 0.80 | Action | Hit .25, ComboEnd .52 |
| GrabThrow | 1.10 | Action | Hit .20, Release .65, ComboEnd .86 |
| GrabThrowVictim | 1.10 | Action2 | Hit .45 |
| CounterStance, RiposteStance | 0.75 | Action | Release .05, ComboEnd .60 |
| AirStrike | 0.60 | Action | Hit .15, ComboEnd .36 |
| AirSpike | 0.70 | Action | Hit .22, ComboEnd .46 |
| Flurry | 0.40 L | Action | Hit 0/.10/.20/.30 |
| DrawCut | 0.70 | Action | Hit .15, ComboEnd .42 |
| SpinSlash | 0.85 | Action | Hit .25, ComboEnd .54 |
| PlaceSeal | 0.85 | Action | Release .25, ComboEnd .55 |
| PalmSeal | 0.65 | Action | Release .15, ComboEnd .40 |
| OpenScroll | 1.00 | Action | Release .30, ComboEnd .68 |
| Glare | 0.65 | Action | Release .15, ComboEnd .42 |
| IllusionCast | 0.95 | Action | Release .25, ComboEnd .65 |
| Melody | 2.40 L | Action | - |
| GenjutsuVictim | 1.80 L | Action | - |
| HealTouch, KneelHeal | 1.60 L | Action | - |

## Who uses what
- **Fists:** fists, kunai, tools, Chakra Scalpel, Strike. Fist4 = Rising, Fist5 = Spin, Heavy = Chakra Fist and the Heavy modifier.
- **Katana:** all light blades, Tanto, Uchiha Sword. Katana2 = Disarm, Katana3 = Thrust, Katana5 = Cleave, DrawCut x3 = Blade Dance. **KatanaBlock** serves every blade and staff.
- **HeavyBlade:** Executioner, Cleaver, Kabutowari, Samehada type. **Dual:** Kiba, Chakra Blades. **Staff:** Black Rod, Jitte, scythes, chained weapons.
- **Taijutsu:** Quake GroundSlam, Blink DashForward, Anchor ReleasePush, Diving AirSpike. **Ninjutsu:** Flicker DashForward, Pulse ReleaseRaise, Shield ReleasePush, Shadow Step DashBack.
- **Fuinjutsu:** tags Throw, Barrier ReleaseRaise, Release Sign6, mines and Wire Trap PlaceSeal. **Genjutsu:** Bind and Torment IllusionCast. **Medical:** Transfer HealTouch, Mist ReleaseThrow, Rebirth ReleaseRaise, Revive and Purify KneelHeal.

## What can be dropped from the old 537 (by rule; the old bank was not checked name by name)
- A separate set for each weapon: use the 5 families (fists, katana, heavy, dual, staff).
- A separate Run, Block, Stun, Counter or Recoil for each weapon: one shared version each. Heavy0-4 for each weapon: one Heavy per family.
- One animation per jutsu or element: 6 signs + 4 releases cover them.
- Keep for now: unique movesets (Puppet, Crow Puppet, Taekwondo, Scythe2, Susanoo/Ribcage/Sand blocks) and NPC, boss and emote animations, until they get their own pass.
