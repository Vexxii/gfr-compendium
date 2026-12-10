# Cat (Crown Prince): bench plan

Status: planned; ready for the PC session.

## Kit
- **Energy Orb** (primary, mouse 5): starts with 1 charge. A thrown orb that explodes and freezes. Changed by:
  - Chained Duration: longer freeze, -30% cooldown.
  - Power Source: +1/2/5 charges.
  - Energy Bolt: more damage, plus extra explosions.
  - Blinding Sphere: bigger radius, +50% skill damage per target hit.
  - Energy Echo: the orb applies the weapon's element.
  - Energy Blade: the next weapon hit gets +300-500% damage, plus splash.
  - Splinter Orb (blessing): 3 orbs, and -1 s cooldown for every hit.
- **Smoke Grenade** (secondary, Q): a damage-over-time cloud that always applies Decay. Read the grenade count and refill rule from the game code.
- **Element fusions:** Decay then Fire gives Combustion; Decay then Lightning gives Miasma.

## Builds (5)
Support is left out: it doesn't do damage. Corrosion Orb Pendant and Jellyfish Elemental Prince are left out: they are Season 8 only.

Cat is an elemental hero, not a gun hero. When a build lists several guns, they are alternatives, because a good Thunder Storm (for example) isn't guaranteed in a run. Test each one and compare, to see how hard a run should chase the best gun.
The second gun is only there to carry the shared Gemini. It is never fired, and there is no weapon swapping.
Swords: Fire Tower and Poisonous Ghost. Phoenix staff: Phoenix Roar.

| Build | Mode | Starting blessing | Ancient Timer | Guns to compare | Second gun (Gemini carrier) |
|---|---|---|---|---|---|
| Energy Blade | Weapon (orb combo) | Splinter Orb | no (combo) | Red Prime, Thunder Storm, Shrieker, Dragon Breath | as the Gemini test needs |
| Pyrodominance | Secondary skill | Elemental Maestro | no | Setup 1 (expected best): Fire Phoenix Roar + Corrosion sword, with the high-elemental-chance element-share Gemini. Setup 1b: Corrosion staff + Fire sword (expected slightly worse). Setup 2: Fire Phoenix Roar + Corrosion sword with the weapon-resource Gemini. | the sword (or the staff in 1b) |
| Smoke Grenade | Secondary skill | Smogbound Zone | no | Thunder Storm | Fire sword |
| Stunlock | Primary skill | Splinter Orb | yes | Thunder Storm, or Wolfbrush with an element. Guns matter little, so spread the elements. | - |
| Painkiller | Secondary skill | Painkiller | no | Thunder Storm; also Wolfbrush with the element-share Gemini | Fire sword |

Pyrodominance: while Phoenix Roar's weapon skill is active, the Fire + Corrosion pair should set off chained (recursive) explosions. The rotation has to keep that weapon skill active, and the meter should show those explosions as their own source.

Order for Energy Blade: Act 5 fights with each gun first, then Gemini tests on the best guns.

## Lookups to do on the PC (don't ask the user)
- Exact Gemini inscriptions: element share (high elemental chance) and weapon resource.
- Which swords and staffs can roll which element, and how to create each element version.
- Grenade count and refill rule.
- The boss, elite and normal monster IDs for each act, and each one's defense type.

Energy Blade's Ancient Timer was removed from the compendium (combo rule).

## Rotations
The user's rule for every build: throw the build's ability as soon as it comes off cooldown, and shoot gun 1 at the target in between.
The other ability is also thrown off cooldown when the build has ascensions for it.

| Build | Thrown off cooldown | Why the other one too |
|---|---|---|
| Energy Blade | Orb (mouse 5), then the next shot gets the bonus; Smoke (Q) | Hex Smoke is in its picks |
| Pyrodominance | Smoke (Q) for Decay; Orb (mouse 5) | Energy Echo is in its picks |
| Smoke Grenade | Smoke (Q) | - |
| Stunlock | Orb (mouse 5) | - |
| Painkiller | Smoke (Q) | - |

Aim: the orb and the shots go at the target. Smoke goes at the target's feet. For packs, aim at the middle of the pack.

## Checks before the run
1. Freeze test: for each act boss, can it be frozen, and for how long compared with a normal mob?
2. Energy Blade: is the bonus used up by a shot that misses, and does a fast-firing gun waste it on the first bullet? Only if the rotation needs to know.
4. Confirm that the targets carry elemental effects and fusions, and that each target has the right defense type.
