# Bench test plans

These are per-hero plans for the build ranker (`C:\dev\gfr-mod\bench\ranker`). Each one is agreed here before its session runs on the PC.
Heroes are referred to by their animal names (Cat, Dragon, ...); `notes/_aliases.py` has the full list.

## Rules for every hero

- **Ancient Timer:** secondary-skill builds and combo builds never take it. Primary-skill builds take it.
  It also must not interfere with any other skill. On Dragon (Loong) it blocked pivot explosions; check each new hero for the same thing.
- **Targets for every act (1-5):**
  - the real act boss, spawned in its own arena, with its real HP and defense type;
  - a pack of 4 elites from that act;
  - a pack of 10 normal mobs from that act.
  The boss shows single-target damage; the two packs show how far the build reaches.
- **Freezing bosses:** freeze and crowd control go through a test phase per boss first. Some bosses can be frozen, some can't, and some are frozen for less time.
- **Reset before each fight:** cooldowns cleared with `DelColdTime`, hero resources refilled (charges, grenades, energy), stored damage cleared, fresh targets, at least 8 s between fights.
- **Guns:** when a build lists several guns, they are alternatives (the best one isn't guaranteed in a run). Test each one and compare. A second gun that only carries a shared Gemini is never fired.
- **Lookups:** look up game details (inscription text, IDs, counts) on the PC instead of asking the user.
- **Key bindings:** primary is on mouse 5, secondary is on Q, for every hero.
- **Rotations:** before any rotation is scripted, the user explains how they actually play the build.
- The per-act levers (sigils, cloud scripts, ascension points, exclusives) are unchanged from the Dragon run.
- **Skill builds:** sigils and cloud scripts matter far more than the gun. Give those tuning steps more candidates, and settle the gun with one quick check.
- **Weapon builds:** compare the listed guns first, then try Geminis on the best ones.
- **Weak-spot aim:** crits come from weak-spot hits, so every crit build aims at the target's weak spot, measured per monster type. Log the crit rate in every fight.
- **Meltpaint builds need crits:** crits make the thrown magazine do more damage. This applies to every Meltpaint build (Dog, and Dragon's Meltpaint Crit Flight). Dragon's earlier Meltpaint results used body aim, so rerun them once the weak-spot aim works.
- **Gun modes:** some guns have a mode switch that helps a build. Scalpel's double-shot mode fires 2 shots at once, which builds Bunny's Blade Heart much faster. For every gun tested, look up its modes on the PC, and test in the mode the build wants (or both, when it isn't clear).
- **Ancient Timer exceptions:** Fox (Li) never takes it. Her primary has no cooldown, so it only adds the 3 s secondary lock.
- **Weapon skills:** right click casts the weapon skill. Most builds press **B** to switch to auto mode, which casts it automatically. Default to auto mode for every hero. Use a manual right click only where a gun needs timing.
