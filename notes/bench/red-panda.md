# Red Panda (Nona): bench plan

Status: planned; ready for the PC session.

## Kit
- **Iron Wing:** her mech.
  - Strike Mode (melee / tank) and Fire Mode (turret).
  - **Mecha Drop is the primary (mouse 5).**
  - **Strike Mode is probably middle mouse** (user).
  - Fire Mode and Redeployment inputs: find them on the PC by hooking the skill calls and pressing keys, as was done for Dragon.
- **Hardwood Missile** (secondary, Q).
- Ascensions that matter here:
  - Mastery: mech attack power and speed, plus a melee attack.
  - Energy Overload: +weapon and skill damage after the primary.
  - Kinetic Enhancement: Mecha Drop 825% base, -3 s cooldown, **+1 charge**.
  - Wood Armor.
  - Charging Crush: a Strike Mode shockwave; +1 temporary use after each Mecha Drop.
  - Heat Core.
  - Missile Storm: alternating Nona and mech missiles stack damage.
  - Shoulder Cannon Upgrade: Fire Mode barrage; -1 s per missile; +1 use after Redeployment.
  - Eagle Eye: pistol crits make the next non-weak-spot hit crit.
  - Lucky Break.
  - Battle Pace: +weapon damage per % movement speed.
- Blessings:
  - Same Boat: +3x crit multiplier and +150% weapon damage for Nona on enemies the mech hit within 5 s.
  - Fire Coverage: +40% missile damage per missile hit, 20 stacks; Redeployment gives 4.
  - Mecha Crash: +50% Mecha Drop; the next 3 pistol shots after a drop are stored into the next drop; -0.5 s cooldown per pistol hit.
  - Suicide Device: each drop costs 35% of the mech's max HP for +200% final damage. The mech can't heal; on lethal damage it self-destructs for 300% Mecha Drop damage in 15 m, then reassembles in about 5 s.

## Mechanics to handle (the user flagged one)
- **Mecha Crash:** after each drop, land exactly 3 pistol shots on the target; their damage is stored into the next drop, and each hit cuts the cooldown.
- **Suicide Device:** the drop cost drains the mech, and the drop that would kill it triggers the self-destruct. That makes a cycle of drop, drop, self-destruct, reassemble. Passive monsters never hurt the mech, so this matches a real run where the drop cost is the main drain. Log self-destructs and their damage.
- **Kinetic Enhancement:** gives 2 drop charges. Test spending both at once against spacing them out.
- **Charging Crush:** a free shockwave after each drop (Strike Mode); use it.

## Bench settings for Red Panda
- The meter credits the mech's hits to the build, on their own line. Check that the mech actually attacks the target.
- Same Boat: the mech must hit the target before Nona shoots it. Nona's pistol shots use the weak-spot aim.
- Mech HP full and the mech deployed at the start of each fight.

## Builds (4, all tested)

### Pistol Crit
- Weapon. Starting blessing: Same Boat. Ancient Timer: yes.
- Guns to compare: Viper Sight, Meltpaint.
- Ascensions: Eagle Eye, Energy Overload, Lucky Break, Charged Magazine, Battle Pace.
- Rotation: the mech on the target (Strike Mode), Mecha Drop off cooldown (Energy Overload); shoot the weak spot.

### Hardwood Missile
- Secondary skill. Starting blessing: Fire Coverage. Ancient Timer: never.
- Ascensions: Heat Core, Energy Overload, Missile Storm, Shoulder Cannon Upgrade.
- Rotation: the mech in Fire Mode; missiles off cooldown; Redeployment off cooldown (+4 Fire Coverage stacks, plus a shoulder cannon use); shoot between.
- Gun: one quick check; then sigils and scripts get the tuning time.

### Strike Mode
- Primary skill. Starting blessing: Overconsumption. Ancient Timer: yes.
- Ascensions: Mastery, Energy Overload, Kinetic Enhancement, Wood Armor, Charging Crush.
- Rotation: the mech in Strike Mode on the target; Mecha Drop off cooldown; Charging Crush after each drop; shoot between.

### Mecha Drop
- Primary skill. Starting blessing: Mecha Crash. Ancient Timer: yes.
- Ascensions: Mastery, Kinetic Enhancement, Suicide Device, Wood Armor.
- Guns: pistols (Viper Sight, Meltpaint) for Mecha Crash.
- Rotation: drop roughly on cooldown; 3 pistol shots on the target after every drop; drop again. Compare spending both charges at once with spacing them.
