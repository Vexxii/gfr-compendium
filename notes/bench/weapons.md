# Weapons: game data and how the bench plays them

Generated 2026-12-10 from the game's weapon table (benchdump/weapon.json, 77 weapons).
`Trigger` is the game's fire type; `Group` is its WeaponType code (meaning not confirmed).
`Bench` is how the Act V screen fires it now. **Check** column is for you: blank = fine, or note what's wrong.

| Group | Weapon | ID | Trigger | Mag | Charge time (assumed 1/100 s) | Weapon skill modes | Weapon skill (game text) | Bench | Check |
|---|---|---|---|---|---|---|---|---|---|
| 1001 | **Angelic Aura** | 1102 | auto | 28 |  | Auto |  | hold fire | |
| 1001 | **Arc Light** | 1514 | auto | 1 |  | Auto / Semi-auto | Resource Cap:$num. Cast a fan of daggers, marking hit enemies. Inflict 2 extra lightnings when a dagger or lighting hits the marked enemy. | hold fire | |
| 1001 | **Argus** | 1304 | single | 8 |  |  |  | hold fire | |
| 1001 | **Big Hippo** | 1010 | auto | 80 |  |  |  | hold fire | |
| 1001 | **Bloody Drill** | 1507 | single | 5 |  |  |  | hold fire | |
| 1001 | **Bone Dragon** | 1407 | auto_charge | 2 |  |  |  | hold fire | |
| 1001 | **Cavalry** | 1002 | auto | 42 |  | Auto / Semi-auto |  | hold fire | |
| 1001 | **Cloud Weaver** | 1214 | flysword | 40 |  |  |  | hold fire | |
| 1001 | **Concealed Ammo** | 1107 | auto | 28 |  |  | Throw the weapon to create an explosion and consume all the Ammo in the magazine. The more Ammo remains in the magazine when thrown, the higher the DMG is. | hold fire | |
| 1001 | **Crimson Firescale** | 1004 | auto | 30 |  |  | Resource Cap:$num. Costs 5 firescale bombs to project multiple explosive fireballs. | hold fire | |
| 1001 | **Deafening Mortar** | 1409 | single | 3 |  |  | Fire three mortar shells after a brief charge. | hold fire | |
| 1001 | **Demonlore** | 1104 | auto | 30 |  |  |  | hold fire | |
| 1001 | **Double Caliber** | 1502 | single | 8 |  |  |  | hold fire | |
| 1001 | **Dragon Breath** | 1416 | auto_charge | 1 | 0.45 s |  | Activating at the right time will fire a sky laser at enemies hit by this shot | fire=charge, charge_s=0.7, after_shot=right_click | |
| 1001 | **Dragonchaser** | 1006 | auto | 35 |  |  | Launch a mark and shots home in on the mark. | hold fire | |
| 1001 | **Dual Fang** | 1103 | auto | 45 |  |  |  | hold fire | |
| 1001 | **Glimmering** | 1512 | auto | 1 |  | Auto / Semi-auto | Resource limit: $num. Cost all resources to fire multiple instant-explosion darts simultaneously. Hold to charge and increase Accuracy | hold fire | |
| 1001 | **Goshawk** | 1503 | auto_charge | 5 | 0.10 s |  |  | hold fire | |
| 1001 | **Hell** | 1302 | single | 6 |  |  |  | hold fire | |
| 1001 | **Hexagon** | 1007 | auto | 30 |  | Press / hold | Resource limit: $num. Creates a shield that blocks attacks and can be closed early by activating it again. Enter the enhance state for 10s after blocking: +50%  | hold fire | |
| 1001 | **Illusion** | 1303 | auto | 24 |  |  |  | hold fire | |
| 1001 | **Jackpot** | 1314 | single | 1 |  |  |  | hold fire | |
| 1001 | **Lightning Blast** | 1008 | auto | 35 |  |  | Launches a forcefield sphere. Any projectile going through the sphere grants 50% lucky shot chance, +100% Effective Range of the firing weapon. Bullets speed in | hold fire | |
| 1001 | **Lightning Ksana** | 1513 | single | 6 |  |  | Max resources: $num. Charge when applying a Shield or scoring a Critical hit without aiming. Aiming and shooting consumes energy to Enhance the next shot with h | hold fire | |
| 1001 | **Meltpaint** | 1110 | auto | 40 |  | Auto Throw / Manual Throw | Resources limit: $num. Throws the Magazine to reload; after it explodes, it releases paint projectiles that track enemies. Larger Magazine Capacity means more P | throw=top_paint | |
| 1001 | **Piercing Flame** | 1501 | single | 5 |  |  |  | hold fire | |
| 1001 | **Porcupine** | 1309 | single | 12 |  |  | Projectiles scatter widely. | hold fire | |
| 1001 | **Prism** | 1509 | auto | 1 |  | Auto / Semi-auto | Resource limit: $num. Select 1 enemy, summon 3 darts and make all darts on the field deal damage to it simultaneously | hold fire | |
| 1001 | **Pupil** | 1305 | auto_charge | 10 | 0.05 s |  |  | hold fire | |
| 1001 | **Purgator** | 1020 | twice_single | 24 |  | Semi-auto / Auto |  | hold fire | |
| 1001 | **Radioactive Gauntlet** | 1414 | continue | 60 |  |  | Activate it at the right timing will fire an Enhanced Laser. Enemies hit by the Enhanced Laser will refract the Laser to 3 additional enemies near the main targ | hold fire | |
| 1001 | **Rainbow Arch** | 1003 | auto | 40 |  |  | Charge Shot. The longer you charge the weapon, the higher DMG the shot will be. | hold fire | |
| 1001 | **Red Prime** | 1521 | auto | 20 |  | Sniper Mode / Cannon Mode | Resources limit: $num. Hits and Critical hits charge Red Prime. When fully charged, merge into Artillery Form: shots prioritize reserve ammo, deal AoE DMG and a | throw=full_charge | |
| 1001 | **Revealer** | 1016 | auto | 40 |  |  | Slightly decrease the RoF when tapping ADS and hitting the enemy multiple times will cause it to enter the state of "Weakspot": any received weapon DMG will tri | hold fire | |
| 1001 | **Scalpel** | 1105 | auto | 36 |  | Single-shot / Two shot |  | hold fire | |
| 1001 | **Shrieker** | 1406 | auto_charge | 4 | 0.45 s |  |  | TODO: weak-spot aim | |
| 1001 | **Star Devourer** | 1101 | auto | 40 |  |  |  | hold fire | |
| 1001 | **Sting** | 1508 | single | 9 |  |  |  | hold fire | |
| 1001 | **Storm Chaser** | 1606 | auto | 80 |  |  |  | hold fire | |
| 1001 | **Talisman** | 1212 | single | 2 |  | Fire / Corrosion / Lightning | Fires multiple talismans consecutively. Fire DMG|Corrosion DMG|Lightning DMG | hold fire | |
| 1001 | **Tiger Cannon** | 1401 | single | 1 |  |  |  | TODO: tiger cannon fire mode | |
| 1001 | **Tracker** | 1017 | auto | 40 |  | Pulling Ability: Medium / Pulling Ability: Strong / Pulling Ability: Slight | Resource Cap:$num. Hold to auto-target marked enemies. Fire rate +50% during this time, and every 5 shots fire an extra projectile that causes slow effect | hold fire | |
| 1001 | **Wheel Saw** | 1310 | single | 5 |  |  | Fire a saw blade that deals continuous DMG and complete reload | hold fire | |
| 1001 | **Wild Hunt** | 1306 | down_up | 2 |  |  |  | hold fire | |
| 1001 | **Wolf Gaze** | 1108 | auto | 40 |  |  | Hitting on enemies applies a stack of "Howl". At 3 stacks, trigger to scatter projectiles in surrounding area which can apply stacks of "Voracity". | hold fire | |
| 1001 | **Woodpecker** | 1504 | single | 20 |  |  |  | hold fire | |
| 1201 | **Aura of Venom** | 1209 | auto | 8 |  |  | Rapid-fire all remaining ammo in the magazine. | hold fire | |
| 1201 | **Clawspray** | 1418 | continue | 60 |  |  |  | hold fire | |
| 1201 | **Fire Dragon** | 1412 | auto | 60 |  |  |  | hold fire | |
| 1201 | **Firefly** | 1421 | auto | 60 | 0.44 s |  | Resources limit: $num. Hits grant Weapon Recharge. When fully charged, activate the Enhanced state: laser DMG increased, and summons 4 Glow Sprites that attack  | hold fire | |
| 1201 | **Foundry** | 1202 | auto | 9 |  |  |  | hold fire | |
| 1201 | **Frenzied Shark** | 1404 | auto | 7 |  |  |  | hold fire | |
| 1201 | **Jet Octopus** | 1312 | continue | 20 |  |  | Resource Cap:$num. Consume energy to shoot water column. | hold fire | |
| 1201 | **Justice** | 1408 | auto | 6 |  |  |  | hold fire | |
| 1201 | **Laser Gloves** | 1402 | continue | 50 |  |  |  | hold fire | |
| 1201 | **Rainbow** | 1411 | continue | 50 |  |  | Launch a mark. The ray will lock onto the mark. | hold fire | |
| 1201 | **Scorching Rounds** | 1205 | single | 6 |  |  |  | hold fire | |
| 1201 | **Star Ring** | 1415 | autofire | 80 |  | Manual / Auto | Star Ring contracts, dealing high DMG to the enemies it hits. | hold fire | |
| 1201 | **Starfly** | 1703 | clickauto | 60 |  |  | Resource Cap:$num. Skill DMG can charge weapon. When fully charged, enter enhanced mode, consuming energy to increase projectile count and RoF | hold fire | |
| 1201 | **Sunder** | 1201 | single | 5 |  |  |  | hold fire | |
| 1201 | **Tempest** | 1417 | auto | 21 |  |  | Resource Cap:$num. Hold to mark enemies, mark duration affected by attack speed. Release to deal massive DMG to the locked target | hold fire | |
| 1201 | **Thunder Storm** | 1211 | auto_charge | 7 | 0.50 s |  |  | hold fire | |
| 1201 | **Thunderclap Gloves** | 1410 | continue | 80 |  |  |  | hold fire | |
| 1201 | **Viper Sight** | 1217 | single | 12 |  | Single-shot | While aiming, reveals weak points of enemies in sight | hold fire | |
| 1213 | **Brick** | 1215 | auto | 1 |  |  |  | hold fire | |
| 1213 | **Icy Spear** | 1213 | auto | 1 |  |  | Retrieve all ice thorns. Returning thorns deal guaranteed crit DMG after piercing an enemy. | hold fire | |
| 1505 | **Golden Bow** | 1505 | auto_charge | 1 |  |  |  | hold fire | |
| 1510 | **Strike Wing** | 1510 | auto_charge | 1 |  |  |  | hold fire | |
| 1516 | **Drift Shard** | 1516 | auto | 4 |  |  |  | hold fire | |
| 1601 | **Armillary Sash** | 1709 | auto | 1 |  | Fire / Corrosion / Lightning | Detonate Ping. More Ping stacks = higher DMG, more hits Fire DMG|Corrosion DMG|Lightning DMG | hold fire | |
| 1601 | **Fire Tower** | 1601 | auto | 1 |  |  | Unleash a fire wheel forward. | TODO: melee range + ranged weapon skill | |
| 1601 | **Phoenix Roar** | 1701 | auto | 1 |  | Manual | Resource Cap:$num. Skill DMG can charge the weapon. When fully charged, expand a domain that auto-marks enemies within | hold fire | |
| 1601 | **Wolfbrush** | 1711 | auto | 1 |  | Manual | Resource cap: $num. Attacks landed trigger Weapon Recharge. Once fully charged, General Wolf deals DMG in a large area. General Wolf is then Enhanced for 10s. D | throw=full_charge | |
| 1602 | **Flowing Light** | 1602 | auto | 18 |  |  | Can be charged up to 3 times, each charge performs 5 forward thrusts | hold fire | |
| 1603 | **Cloud Edge** | 1608 | dualblades | 1 |  |  | Resource capacity: $num. After energy is fully charged, enter Enhanced Status to enhance attacks | hold fire | |
| 1603 | **Crane Chant** | 1704 | auto | 1 |  |  | Resource cap: $num. Releases a shadow crane causing AoE damage | hold fire | |
| 1603 | **Poisonous Ghost** | 1603 | auto | 15 |  |  | Resource Cap:$num. Releases a blade wave that penetrates enemies. The higher the enemy's current total HP, the greater the DMG dealt. | hold fire | |

## Base effect (game text)

- **Angelic Aura** (1102): Full-auto submachine gun with high RoF
- **Arc Light** (1514): Inflict lightning that automatically attacks nearby enemies. Every 4 hits with lightning or daggers grants 1 use of Dagger Fan
- **Argus** (1304): Bullets spread horizontally, and knock close enemies back on hit. If enemies hit any barrier on their way back, they will receive additional DMG.
- **Big Hippo** (1010): The longer the weapon is fired, the higher the RoF will be.
- **Bloody Drill** (1507): Bullets pierce enemies. Shooting deals damage applies Bleed to the enemy, dealing True DMG over time. Critical hit applies Bleed to other enemies within 8m. If the primary target is already Bleeding, immediately deals 3 ticks of Bleed DMG
- **Bone Dragon** (1407): Shoots a gravity orb that pulls in nearby enemies and triggers multiple explosions on hit
- **Cavalry** (1002): 3-round burst. Third shot auto-crits on hit.
- **Cloud Weaver** (1214): Launches 5 controllable spiritual spikes. DMG of the next attack increases with flight distance.
- **Concealed Ammo** (1107): 
- **Crimson Firescale** (1004): Recharges a firescale bomb on a crit hit.
- **Deafening Mortar** (1409): Fire a series of explosive barrages at close range.
- **Demonlore** (1104): Increases weapon DMG on every crit hit. (Resets on reload or weapon switch)
- **Double Caliber** (1502): Each shot consumes 2 ammo. If both shots cause Crit Hit, return 2 ammo to the magazine.
- **Dragon Breath** (1416): Charge to fire a laser that explodes upon hitting enemies. Weapon enters a charging state after firing
- **Dragonchaser** (1006): 
- **Dual Fang** (1103): After a brief charge up, fires full-auto and alternates shots between corrosion and fire.
- **Glimmering** (1512): Fires explosive darts, obtaining resources on hit and exploding after a delay.
- **Goshawk** (1503): After charging, fires a powerful bolt. CritX increases with charge duration.
- **Hell** (1302): Piercing +2; Reload the ammo one by one and can shoot at any time when there is a bullet in the magazine
- **Hexagon** (1007): Consume resources to deploy a shield
- **Illusion** (1303): Holding down fire increases ROF and projectiles.
- **Jackpot** (1314): After every 8 shots, obtain random effect bonus
- **Lightning Blast** (1008): 
- **Lightning Ksana** (1513): After hitting a teammate, grant them a damage reduction Shield. When the Shield is applied or hit, it triggers 1 Lightning Chain
- **Meltpaint** (1110): Shots accumulate paint of different qualities based on hits
- **Piercing Flame** (1501): Bullets can pierce enemies.
- **Porcupine** (1309): 
- **Prism** (1509): Fires darts that pierce enemies and ricochet off obstacles, obtaining resources and applying a tracking Ping on hit. Darts will track Pinged enemies after flying for a period of time.
- **Pupil** (1305): Charging a shot increases accuracy; when fully charged, +50% DMG
- **Purgator** (1020): Store 50% of the current shot's DMG when shooting. After 10 shots, the next shot becomes a Power Shot: consume stored DMG to deal an equal amount of True DMG. If the Power Shot crits, the shot's damage is split equally among enemies within 10m of the target.
- **Radioactive Gauntlet** (1414): Fires a corrosive laser that auto-locks onto a nearby enemy.
- **Rainbow Arch** (1003): 
- **Red Prime** (1521): On Critical hit, Floating Cannon's next shot gains extra Projectiles.
- **Revealer** (1016): 
- **Scalpel** (1105): Increases accuracy gradually when firing. The firing mode can be switched between single-shot and double-shot.
- **Shrieker** (1406): Guarantees Critical explosion DMG after hitting a weakness. Hitting a weakness or barrier causes a massive explosion.
- **Star Devourer** (1101): Replenishes magazine automatically when you stop firing. (The shorter the reload time, the quicker the speed of replenishment.)
- **Sting** (1508): Single shots will break the armor of all enemies within the explosion.
- **Storm Chaser** (1606): Enter the state of "Accelerate" when moving forward: increasing movement speed, weapon DMG and DMG Resistance. Immune to all monster-caused slow effects. In this state, attacks can knock back normal enemies. If not, Weapon DMG will further increase. Deal true DMG equal to 25% Total Max Hp to normal enemies after a certain number of consecutive hits
- **Talisman** (1212): 
- **Tiger Cannon** (1401): Fire shells that cause large-area explosions.
- **Tracker** (1017): 
- **Wheel Saw** (1310): Gain 1 stack of enhancement on hit, enhancing the next Weapon Skill, increasing DMG and Area effect
- **Wild Hunt** (1306): Shoots when pressing and releasing the Fire Button. After defeating an enemy or having 2 bullets from the same Magazine hit an enemy, the next reload's Reload Time is reduced by 50%
- **Wolf Gaze** (1108): Hitting on enemies applies a stack of "Voracity". At 6 stacks, trigger higher damage and apply a stack of "Howl".
- **Woodpecker** (1504): +5% final weapon DMG (up to 50%) in each hit while aiming, the DMG bonus will decays over time. When not aiming, the DMG bonus will not decay, but will not take effect.
- **Aura of Venom** (1209): 
- **Clawspray** (1418): Shoot water jets. Hitting enemies will attach a bubble to them. Continuous hits will cause the bubble to expand until it explodes.
- **Fire Dragon** (1412): Project flames to burn enemies.
- **Firefly** (1421): Charge to fire 1 sustained laser that deals multiple hits, with the last hit dealing the highest DMG
- **Foundry** (1202): Basic weapon with unlimited ammo. Level is adjusted to lowest level of all equipped weapons.
- **Frenzied Shark** (1404): Fires bouncing grenades. Causes a small-area explosion on hitting enemies/cover and continues to bounce. DMG of next bounce will be reduced after hitting enemies
- **Jet Octopus** (1312): Absorb energy from enemies within a cone-shaped area in the front.
- **Justice** (1408): Shoots a fire grenade that generates a burning ground on impact damaging enemies over time.
- **Laser Gloves** (1402): Shoot a laser that deals increasing DMG on the same target.
- **Rainbow** (1411): Fire a ray that auto-locks onto a nearby enemy
- **Scorching Rounds** (1205): Bullets can cause small-area explosions upon hitting enemies
- **Star Ring** (1415): Star Ring expands, dealing DMG to enemies along its path.
- **Starfly** (1703): Auto-lock target area and fire randomly distributed barrage
- **Sunder** (1201): Projectiles will horizontally split for 2 times.
- **Tempest** (1417): Hit cause a small explosion and restore weapon ressources
- **Thunder Storm** (1211): Launch an electric orb that emits lightning arcs upon impact with the surroundings
- **Thunderclap Gloves** (1410): Shoot a Lightning ray that spreads out from one target to another on hit.
- **Viper Sight** (1217): After triggering 3 Critical Hits, next Critical Hit fires a spread shot, dealing Critical DMG to the 3 nearest enemies within 8m of the target
- **Brick** (1215): After a Critical, drops 1 Starlight. Pick up to gain 1 stack of Starlight Enhancement: Attacks are guaranteed to be Critical with higher CritX, dealing Critical DMG to enemies within a certain range upon hit. Higher Starlight Enhancement stacks increase RoF
- **Icy Spear** (1213): Hurl ice thorns that cause continuous AoE DMG.
- **Golden Bow** (1505): Weapon DMG and CritX increase with charge level. Reveal enemies' weak points at certain charge
- **Strike Wing** (1510): After hitting an enemy, 3 additional arrows will be launched at other enemies behind the initial target.
- **Drift Shard** (1516): Resource Cap: $num. Gain energy when hitting. When energy is full, fire tracking arrows
- **Armillary Sash** (1709): Shots chain to up to 3 enemies. On hit: enemy Obtain 1 Ping stack; on Elemental Effect: enemy Obtain 2 Ping stacks (max 8 stacks)
- **Fire Tower** (1601): 
- **Phoenix Roar** (1701): Attacks mark enemies. Targets take AoE DMG when hit by Phoenix Roar or skill DMG
- **Wolfbrush** (1711): Summons General Wolf to assist in battle. General Wolf prioritizes attacking enemies hit by Wolfbrush and applies a Ping. When attacking Pinged enemies, General Wolf unleashes Special attacks, and such enemies take increased DMG.
- **Flowing Light** (1602): 
- **Cloud Edge** (1608): Quickly cleave enemies, hitting enemies restores Weapon Skill resource. Also restores Weapon Skill resource while moving.
- **Crane Chant** (1704): Fires plum blossoms that slightly track enemies. Gains weapon resources when shooting or using Hero Skills
- **Poisonous Ghost** (1603): +1 Blade Wave for every 6 hit on enemies
