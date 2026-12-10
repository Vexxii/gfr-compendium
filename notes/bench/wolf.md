# Wolf (Lang Yao): bench plan

Status: planned, with a discovery phase first. Wolf is new in Season 9 and none of his builds have been tested. **Phase 1 reports back to the user before any ranking run.**

## Kit (12/8 patch notes)
- **Ensemble** (primary, mouse 5): Note Bubbles spawn continuously; charged weapons get a buff (double charge speed bonus).
- **Chord Strike** (secondary, Q): charge and fire a note. It gives **Chord**, pierces, deals area damage and makes bubbles. Discord: it builds Chord even when it misses.
- **Note Bubbles:** chase enemies and explode into each other (**Chain Blast**). Discord says the combo caps at 900.
- **Talents** (pick 1): Swift Strings (+50% speed in Ensemble, bubble damage +200), Rhythm Armor, Echoing Decay (bubbles stack Vulnerable, +5% damage taken each, 6 max), Endless Echo (each new bubble explodes; 30% chance of Chord when it disappears), Chosen Note.
- **Chosen Note** (an Act 2 pick, one of 3, once per run): Bass (Rhythm turns into Chord; charged shots that spend Chord apply Vulnerable), Mid Tone (Chord Strike pierces +1; every 2 notes, -0.2 s Ensemble cooldown), High Pitch.
- Blessings:
  - **Presto Rain:** in Ensemble, -40% charge time and +1 charge level (each level fires an extra shot); each charged shot shortens Ensemble by 15%; +2% Lucky Shot per 1% charge speed.
  - **Lingering Echo:** +5% bubble final damage per Chain Blast stack (up to 300%); Chord every 16 stacks; bubbles can respawn.
  - **Unbidden Notes:** +8% note damage per note fired (up to 1000%); count from notes and Chord; at 4+ count, Ensemble becomes **Rhapsody** (he can't shoot; notes fire automatically at the nearest enemy).
  - **Sustained Presto:** Chord's charge-speed bonus +30%; Ensemble duration and cooldown x2; -0.5 s Ensemble cooldown per Chord spent.
- Ascension texts known so far: Note Swell, Wild Chord, Golden Echo (fully charged shots add a true-damage hit and a 4 m explosion). Links: Lucky Fingers, Stacked Accent, Qi Melody, Taut Tuning, Bass Barrage.

## Phase 1: discovery on the PC (before any ranking)
1. Dump Lang Yao's skill, ascension, talent and Chosen Note texts. Fill in the ascensions the compendium names without text: Chord Volley, Chord Rush, Crescendo, Symphonic Cadenza, Layered Chord, Gale Fingers, Unending Melody, Power Chord, Piercing Note, Echo Surge, Chord Cascade, String Surge, Hidden Note, Dynamic Rhythm, Rhythm Tide. Fix any wrong names in the compendium.
2. Map the inputs by hooking the skill calls (Ensemble, Chord Strike charge and release), as was done for Dragon.
3. **Charge timing:** for each charged gun, measure the time to each charge level, with and without Ensemble and Presto Rain. The script releases at the top level reached, not on a fixed timer.
4. Find the Chord, count, Chain Blast and bubble values in the hero state, and how to reset them. Find how to set the talent and the Chosen Note.
5. Check the bubble cap (900) and whether chains hit it on the 10-mob pack.
6. Run a few test fights per build; log Chord, Ensemble uptime, bubbles, Chain Blast and damage by source.
7. **Report to the user:** how each build plays in practice, plus the proposed rotations, for approval.

## Builds (4 runs after Phase 1)

### Presto Charged (merged: Presto Charged Shots and Charged Launcher Bubbles)
- Weapon. Starting blessing: Presto Rain. Ancient Timer: no (Chord Strike is fired on purpose).
- Chosen Note: Bass.
- Guns to compare: Firefly, Golden Bow, Red Prime, Dragon Breath, Deafening Mortar, Meltpaint.
- Ascensions by gun type:
  - Charged shots (Firefly, Golden Bow, Red Prime, Meltpaint): Chord Volley, Chord Rush, Crescendo, Symphonic Cadenza, Layered Chord, Gale Fingers, Unending Melody.
  - Launchers (Dragon Breath, Deafening Mortar): String Surge, Chord Volley, Hidden Note, Layered Chord, Crescendo, Unending Melody (charged shots pop bubbles).
- Rotation: Ensemble off cooldown; charged shots; Chord Strike off cooldown.
- Compare: every shot fully charged against fewer, bigger shots (each charged shot costs 15% of Ensemble's time).

### Note Bubble Chain
- Primary skill. Starting blessing: Lingering Echo. Ancient Timer: yes. Talent: Endless Echo.
- Ascensions: String Surge, Hidden Note, Dynamic Rhythm, Rhythm Tide, Echo Surge, Gale Fingers.
- Rotation: Ensemble off cooldown; shoot any gun; Chord Strike for bubbles.
- The packs carry this build.

### Rhapsody Notes
- Secondary skill. Starting blessing: Unbidden Notes. Ancient Timer: never. Chosen Note: Mid Tone.
- Ascensions: Power Chord, Piercing Note, Echo Surge, Unending Melody, Chord Cascade, Layered Chord.
- Guns: Golden Bow or another charged gun (charge speed makes Rhapsody fire faster).
- Rotation: Chord Strike until count is 4 or more; cast Ensemble for Rhapsody; keep casting Chord Strike.

### Sustained Presto Chord Engine (new, theorized; added to the compendium)
- Weapon. Starting blessing: Sustained Presto. Ancient Timer: no (combo).
- Idea: Sustained Presto doubles Ensemble's duration and cooldown, and each Chord spent takes 0.5 s off the cooldown. Spam Chord Strike for Chord, and spend it on charged shots (Chord's charge-speed bonus is 30% stronger), so Ensemble stays up almost all the time.
- Ascensions: Chord Rush, Chord Volley, Crescendo, Layered Chord, Unending Melody, Gale Fingers. Tune with Golden Echo if offered.
- Links to chase: Taut Tuning (the charge-speed bonus works outside Ensemble), Lucky Fingers.
- Guns: Firefly, Golden Bow, Red Prime, Dragon Breath, Meltpaint.
- Log: Ensemble uptime, Chord gained and spent.
