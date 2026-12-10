# Lion (Cang Jue): bench plan

Status: planned, with a discovery phase first. The user has only played Lion once, so the rotations below are a best guess from the game text. **Phase 1 must report back to the user before any ranking run.**

## What we know
- **Rage Morph** (primary, mouse 5): a transformed melee form (strikes and punches).
- **Cloudbind Seal** (secondary, Q): applies **Shadowbind** to enemies. The **Enhanced** Seal is cast at 60+ Vigour (needs the Vigour Immolation blessing).
- **Resources:** Vigour (a pool that regenerates) and Combo (from hits).
- **Stances:** Fist Stance, Guard Stance, Rage Morph.
- **Talents** (pick 1; the bench must set it):
  - Shadow Return: extra dash; Rage Morph costs half the Vigour.
  - Stone Guard.
  - Seal Legacy: the Enhanced Seal is free; Shadowbind jumps on kill.
  - Shadow Break: +50% weapon damage against Shadowbound enemies; +100 Strike attack power in Rage Morph.
  - Arcane Insight.
- Blessings:
  - **Vigour Immolation:** the Enhanced Seal at 60+ Vigour spends all Vigour for +0.5% final weapon damage per point for 12 s, tripled (+200%) against targets Shadowbound by that Seal. If Shadowbind ends early, Vigour comes back.
  - **Shadow Merge:** +6% final skill damage per Shadowbind applied (up to 120%); every 4 s, Shadowbind lands on 3 more enemies. If there aren't enough enemies, it restores 8 Vigour per missing one. Strong in Rage Morph.
  - **Unrivaled Swiftness:** +3 Vigour per second in Rage Morph. Stacks come from Vigour spent and Combo. At 6 stacks, the primary gives a full heal plus 20 s of Unrivaled, which ends with Swift Shadow Style (+50% final damage per stack).
  - **Vigour Surge:** +60 max Vigour, 3% per second regeneration, more after stance changes.

## Phase 1: discovery on the PC (before any ranking)
1. Dump Lion's skill, ascension and talent texts from the game tables. Fill in the ascensions the compendium names but has no text for: Vigour Burn, Vigour Stride, Profound Shadow, Celestial Embodiment, Eternal Cloud, Spirit Flow, Versatile Fighter. Fix the compendium if any names are wrong.
2. Map the inputs by hooking the skill calls and pressing keys, as was done for Dragon: Rage Morph, Fist Stance and Guard Stance switches, the Enhanced Seal, melee strikes in Rage Morph, and the dash.
3. Find the Vigour and Combo values in the hero state, and how to reset them.
4. Find how to set the talent (Shadow Break and Seal Legacy matter here).
5. Play a few manual-style scripted fights per build and log Vigour, Combo, Shadowbind uptime and damage by source.
6. **Report to the user:** a short write-up of how each build works in practice and the proposed rotation for each, for the user to approve.

## Builds (4, all tested after Phase 1)

### Rage Morph Punch
The community's easiest build.
- Primary skill. Starting blessing: Unrivaled Swiftness. Ancient Timer: yes.
- Ascensions: Vigour Burn, Vigour Stride, Eternal Cloud, Celestial Embodiment.
- Proposed rotation: enter Rage Morph and stay in it; punch nonstop; cast the primary at 6 Unrivaled stacks; let Unrivaled run out for Swift Shadow Style.
- Compare: letting Unrivaled run its full 20 s against ending it early with more stacks.

### Shadow Merge Rage
- Primary skill. Starting blessing: Shadow Merge. Ancient Timer: yes.
- Ascensions: Celestial Embodiment, Eternal Cloud, Vigour Burn, Vigour Stride.
- Proposed rotation: Rage Morph; Seal off cooldown; punch.
- The packs matter most (3 extra Shadowbinds every 4 s). On the lone boss, the Vigour refund for missing targets applies.

### Vigour Immolation Gunner
- Weapon. Starting blessing: Vigour Immolation. Ancient Timer: no (the Seal is the core, so it's a combo build).
- Talent: Shadow Break.
- Ascensions: Vigour Burn, Vigour Stride, Profound Shadow, Celestial Embodiment.
- Proposed rotation: build Vigour to max; cast the Enhanced Seal on the target; unload a slow heavy gun into the Shadowbound target for 12 s; repeat.
- Guns: slow heavy hitters (Tiger Cannon, Shrieker, Red Prime, Bloody Drill), plus Meltpaint (weak-spot aim).
- Also compare Vigour Surge as the starting blessing (a bigger pool to spend).

### Shadowbind Shotgun
- Weapon. Starting blessing: Vigour Immolation. Ancient Timer: no (combo).
- Talent: Shadow Break.
- Ascensions: Profound Shadow, Celestial Embodiment, Spirit Flow, Versatile Fighter.
- Shadowbind makes every pellet land.
- Guns: Hell, Argus, plus Bird's other shotguns (Wild Hunt, Jackpot).
- Proposed rotation: Seal off cooldown (Enhanced when Vigour allows); shoot the Shadowbound target at close range.
