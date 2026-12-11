# Dog (Ao Bai): bench plan

Status: Act V screen run 2026-12-11 (results below).

## Kit
- **Dual-Wield** (primary, mouse 5): fires both guns at once for a while. Weapon skills are disabled while it is on. Ammo-hungry.
  Changed by:
  - Twin Gunner: +100-150% weapon damage while dual-wielding; may use double ammo.
  - Battle-Tested: +50-100% duration, and +2 s for every 20 ammo used.
  - Ammo Expert: ammo regeneration, plus a chance not to use ammo.
  - Sharpshooter: +30% fire rate; ending it early takes 1 s off the cooldown per second left.
  - Golden Comeback: survives lethal hits.
  - Weapon Genius (blessing): -50% cooldown, +75% Lucky Shot, both guns use the higher weapon level.
- **Explosive Grenade** (secondary, Q). Changed by:
  - Grenade Master: more damage, free throws, +1 grenade every 10 s.
  - Double Explosions: throws 2 grenades.
  - Mad Bomber: more damage per enemy in the blast.
  - Precise Explosion: bonus when the blast hits 1 enemy (3 or fewer at level 3).
  - Atomic Bomb (blessing): 40% chance to throw every grenade for free; each grenade hit adds +50% grenade damage (multiplicative, up to 1000%).
- **Kill-triggered:** Sustained Fire gives +50-100% weapon and explosion damage after a kill. Only the packs can trigger it, because the boss is refilled and never dies.
- **Combat Elite** (blessing): +25% explosion damage per metre of blast radius while dual-wielding. Explosion damage shortens Dual-Wield; reloads and grenades cut its cooldown while it is off.
- **Life Power** (blessing): +2% weapon damage per HP healed, even at full HP; taking damage removes it.

Unlike Cat's Gemini carrier, Dog's second gun is fired during Dual-Wield. Both guns count, and a Gemini on both is real damage.

## Builds (2)
The user chose these two only.

### Atomic Bomb
- Secondary skill. Starting blessing: Atomic Bomb. Ancient Timer: never.
- The gun doesn't matter; the goal is grenades and more grenades. Use any gun, and also try Frenzied Shark.
- Ascensions: grenade count and grenade damage first.
  - Grenade Master: free throws, +1 grenade every 10 s.
  - Double Explosions: 2 per throw.
  - Explosion Enhancement, Mad Bomber, Sustained Fire.
- When tuning, favour anything that adds grenades or refunds them (scrolls, sigils, cloud scripts).
- Rotation: throw a grenade whenever one is available; shoot between throws.
- Log: how often the free throw of every grenade fires, the peak damage stack, and grenades thrown per fight.
- Reset: grenades refilled to full before each fight.

### Meltpaint Reload Bombs
- Weapon. Starting blessing: Combat Elite. Ancient Timer: yes (the build runs through Dual-Wield).
- Guns: Meltpaint + Meltpaint (both fire during Dual-Wield, so both throw a magazine).
- How it works: Meltpaint's weapon skill throws the magazine to reload. The magazine explodes into tracking paint projectiles. A bigger magazine makes more projectiles; a faster reload makes them stronger.
- First check on the PC: that the reload throw works while dual-wielding, and that the ascension names and texts are Ao Bai's real ones. Fix the compendium if they aren't.
- Ascension sets to compare (the same scrolls, sigils and scripts for each):

| Set | Focus | Ascensions |
|---|---|---|
| A | Explosion | Explosion Enhancement, Mad Bomber, Precise Explosion, Overloading, Sustained Fire |
| B | Half explosion, half Dual-Wield / fire rate | Explosion Enhancement, Mad Bomber, Overloading, Battle-Tested, Sharpshooter, Twin Gunner |
| C | Dual-Wield / fire rate | Twin Gunner, Battle-Tested, Sharpshooter, Ammo Expert, Overloading, Lucky Ammo |

  Overloading is in every set because reload speed feeds the paint projectiles. Add more sets if one of these clearly wins and a variation on it looks promising.
- Rotation: Dual-Wield as soon as it's ready; fire until the magazines empty so they get thrown; grenades off cooldown (Combat Elite cuts Dual-Wield's cooldown).
- **Crits matter:** crits make the thrown magazine do more damage (user). Aim at the weak spot, log the crit rate, and give the tuner crit scrolls, sigils and scripts as candidates.
- Log: paint-projectile damage as its own source; reloads per fight.

## Dog-specific checks
- Fights must be long enough to cover full Dual-Wield cycles. Ammo is not refilled during a fight.
- Packs: Sustained Fire, Mad Bomber and the Atomic Bomb stacks gain from several targets and from kills. The boss alone undersells them.

## Act V screen results (2026-12-11)
| Build | Boss kill (430M) | Elites (4) | Mobs (10) | Dual-Wield uptime | Grenades / boss fight | Verdict |
|---|---|---|---|---|---|---|
| Atomic Bomb (2× Frenzied Shark) | 18 s | 10.5 s | 1.4 s | 91% | 15 | keep |
| Meltpaint Reload Bombs | - | - | - | - | - | **dud** |

- **Atomic Bomb:** run before the off-hand fix, so only the main gun fired during Dual-Wield. It's a grenade build, so the user didn't need a rerun. Ammo top-ups were off (Dog fights start full and get no refills).
- **Meltpaint Reload Bombs: dud.** The weapon skill (the magazine throw) doesn't activate during Dual-Wield (user, in game). Running Meltpaint outside Dual-Wield drops the reason to play it on Dog.
- **Controls (user):** during Dual-Wield, left click fires the main gun and right mouse held fires the off-hand gun. The weapon skill moves to R (reload). Weapon builds throw no grenades.

