# Dragon (Loong): second-pass bench plan

Status: planned; ready for the PC session.

The first run (Dec 9-10) used a single health dummy, body aim and the old test pool. This pass reruns every build under the rules in README.md:
- real boss, 4 elites and 10 mobs per act;
- weak-spot aim;
- user-chosen guns;
- Ancient Timer rules.

## Kit (confirmed in the first run)
- **Wind Rider** (primary, mouse 5): fly about 5 m up for 20 s.
  - While flying: mouse 5 charges Moonburst for 0.75 s, then a left click fires it (50 Moon Radiance; 1200 damage in 6 m).
  - With Moonfall: mouse 5 in flight enters Moonfall instead.
- **Star Toss** (secondary, Q): 300 damage in 4 m; activates the Star Pivots on the ground. About 2.4 s cooldown.
- **Moon Radiance:** her Energy; refilled at reset.
- Blessings:
  - **Moon Detonation:** flight +50%, Moonburst and Phantom Moon +150% final damage, stacks for range, Burn zones at 5 stacks.
  - **Moonfall:** in flight with more than 50 Radiance, the primary enters Moonfall. It spends 15 Radiance per second (more per stack) for +1 Phantom Moon projectile, +100% attack speed and 3 m splash. Every 4 s adds a stack (4 max): +100% Phantom Moon final damage, +1 projectile. Casting again exits.
  - **Phantom Stars:** +1 pivot cap (+1 more after 200 total activations); activated pivots leave a 3 s re-activation zone; +20% per activation, up to 200%.
  - **Clear Shadow Radiance:** in flight, Scattered Radiance shots +100% final damage, 20% chance of +50% projectiles.

## Fixes from the first run that stay
- The dummy stays on the ground, and she aims down from flight height.
- Cooldowns reset with `DelColdTime`; Radiance refilled; at least 8 s between fights; Esc unpause; input guard.
- Ancient Timer is excluded from Star Pivot Toss (it blocked pivot explosions).
- Every fight starts from the arena spot, facing open floor.

## New in this pass
- **Targets:** real boss, 4 elites and 10 mobs per act, with real HP and defense types.
- **Weak-spot aim from the air:** Meltpaint Crit Flight needs crits; aim at weak spots from about 5 m up.
- **Run-long effects:**
  - **Phantom Moon Gleam:** the store carries across rooms in a real run (half is cleared when a flight ends). Proposal: run 3 fights back to back without clearing the store, and score the third.
  - **Phantom Stars:** the extra pivot after 200 activations. Proposal: on from Act 3.
- **Star Toss rate:** the first run was limited to about 1 toss per second by bench call latency. Move the toss timing into a game-side loop, so it throws as soon as the cooldown ends.
- **Moonlit Launcher:** it came out weak in the first run. Check its rotation in Phase 1 before ranking.

## Ancient Timer
- Moonburst Flight, Moonfall, and the weapon builds (they live in flight): yes.
- Star Pivot Toss: never.

## Builds (6)
Guns matter little for the three skill builds (Moonburst Flight, Moonfall, Star Pivot Toss): one quick check each, then sigils and cloud scripts get the tuning time.


| Build | Blessing | Guns (confirmed by the user) |
|---|---|---|
| Moonburst Flight | Moon Detonation | Cavalry (won the first run), Dragon Breath, Red Prime |
| Moonfall (new) | Moonfall | same as Moonburst |
| Star Pivot Toss | Phantom Stars | Cavalry (won the first run) |
| Moonlit Launcher | Clear Shadow Radiance | Dragon Breath, Tiger Cannon, Red Prime, Shrieker, Fire Tower |
| Meltpaint Crit Flight | Clear Shadow Radiance | Meltpaint (+ Red Prime as the second gun) |
| Wolfbrush Thunder Storm | Painkiller | Wolfbrush, Thunder Storm |

### Moonfall (new; the 4th blessing, untested)
- Primary skill.
- Ascensions: Phantom Moon Cycle, Phantom Moon Gleam, Moonlit Ascent, Moonwind Cycle, Star Confluence, plus Radiance-regeneration picks (Moonfall's cost rises every 4 s).
- Rotation: fly; enter Moonfall with Radiance above 50; hold fire; leave Moonfall before Radiance runs dry if leaving early is better (compare).
- Log: Moonfall stacks reached and Radiance over time.
