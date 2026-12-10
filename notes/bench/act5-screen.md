# Act V screen: every hero's builds

Status: agreed 2026-12-10; Phase 0 in progress.

**Goal:** a fast first look at every build at its Act V loadout, with no tuning, to decide per build whether to **keep**, **tune** or **drop** it before spending time on full Act 1-5 runs.

## Phase 0: setup
- Merge main (done 2026-12-10).
- Make the ranker work for any hero. Each hero gets a profile: skill IDs, resources, rotation, and what resets between fights.

## Phase 1: shared tooling, tested on Dragon at Act V only
- **Targets** (the rules in README.md): the real Act V boss spawned in its own arena, a pack of 4 elites, and a pack of 10 mobs, all with their real HP and armour or shields. The hero cannot die, and any other monster is cleared.
- **Shared rules:** weak-spot aim with crit rate logged in every fight; B for auto weapon skills; each gun in the mode its build wants; Ancient Timer per the rules; run-long build-ups preloaded where a hero's plan says so.
- **Proof:** the 6 Dragon builds at Act V. Dragon's full Act 1-5 second pass (dragon.md) comes after the screen.

## Phase 2: Act V screen, every hero
- Each build at its Act V loadout, exactly as the compendium lists it.
- Guns: where a plan lists several, one quick check each; the best one is kept.
- Fights: 3 against the boss (median), 1 against the elite pack, 1 against the mob pack.
- Measured: time to kill the Act V boss (about 424M HP at Reincarnation 10, solo), time to clear each pack, crit rate, and warnings (aim misses, a rotation that never fires).
- About 60 builds at about 5 minutes each: 5-6 hours of fights plus setup per hero.
- Lion and Wolf: screened with their plans' best-guess rotations and marked provisional (their discovery phases have not run).

## Phase 3: verdicts
One table per hero and one across all heroes. Each build is marked:
- **Keep:** kills the Act V boss within the target time and clears packs well.
- **Tune:** close to the target, or strong on one target type and weak on the other.
- **Drop:** far behind its hero's best and the target, with nothing obvious to tune.

The user sets the cut-offs after seeing the spread. Starting point: boss kill in 30 s or less = keep, 30-90 s = tune, over 90 s = drop.

## Needed from the user
- A run for each hero (the user starts it, or allows screen control to start it).
- A quick sign-off on each hero's rotation before that hero runs.
