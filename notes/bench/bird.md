# Bird (Qing Yan): bench plan

Status: planned; ready for the PC session.

## Kit
- **Leap** (primary, mouse 5): jumps at the target and slams down. Moves Bird.
- **Cleave** (secondary, Q): melee swipe with charges.
- **Armor:** Bird uses Armor instead of a shield. It doesn't regenerate on its own; Leap ascensions refill it.
- Ascensions that matter here:
  - Iron Scud: -60% Leap cooldown, 30% reset chance, +Max Armor.
  - Regen Hit: Armor refilled on a Leap hit.
  - Gigantic Explosion: bigger Leap, +20% per enemy hit.
  - Fully Equipped: +weapon and skill damage after a Leap.
  - Nova Shockwave: an Armor break deals 50x max Armor in damage around Bird.
  - Victory Rush: a bonus for multi-hit shots.
  - Close Combat: +damage within 7 m (12 m at level 3).
  - Death Mark.
  - Fierce Wings: Cleave base damage, and a boost to the next shot.
  - Easy Kill: +5 permanent Cleave base damage per Cleave kill, plus up to +100% against low-HP targets.
  - Cleave Carnival: charges, refunded on kills.
  - Absolute Advantage: Cleave area, +damage per enemy.
  - Hail of Bullets: the first shots after a reload are free; +100% damage and +40% Lucky Shot with a full magazine.
- Blessings:
  - Double Tap: each weapon hit adds a full shot's worth of damage, at most once every 0.3 s.
  - Bladed Cleave: instant kill below 25% HP (bosses below 15%), plus damage per remaining charge.
  - All or Nothing: Leap spends all Armor for +4% Leap damage per point and -1 s cooldown per 10 points.

## Bench settings for Bird
- Fights start about 5 m from the target, not 10 m (Close Combat range, shotguns).
- After every fight, Bird goes back to the arena spot (Leap moves him). The aim follows his position during the fight.
- Armor full at the start of each fight.
- **Easy Kill stacks preloaded per act** (agreed with the user): 50 / 150 / 300 / 500 / 800 Cleave kills for Acts 1-5, which is +250 to +4000 Cleave base damage.
- Limit: the boss is refilled after every hit, so Bladed Cleave's kill and Easy Kill's low-HP bonus only show up on the packs.

## Builds (4, all tested)

### Shotgun + Double Tap
- Weapon. Starting blessing: Double Tap. Ancient Timer: yes.
- Guns to compare: Argus, Hell, Wild Hunt, Jackpot. The user is especially interested in Jackpot.
- Ascensions: Victory Rush, Fully Equipped, Nova Shockwave, Close Combat, Death Mark.
- Rotation: Leap off cooldown (it triggers Fully Equipped); shoot between Leaps.

### Hail of Bullets
- Weapon. Starting blessing: Double Tap. Ancient Timer: yes.
- First a baseline with each gun as dropped: Argus, Hell, Wild Hunt, Jackpot, Tiger Cannon, Shrieker.
- Then the same guns with the one-bullet-magazine Gemini, so every shot is a full-magazine shot followed by a reload.
- Compare both to see which guns and which setup work best.
- Ascensions: Hail of Bullets (max), Fully Equipped, Fierce Wings, Victory Rush.
- Rotation: Leap off cooldown; shoot between Leaps. With the one-bullet Gemini each shot reloads.

### Cleave
- Secondary skill. Starting blessing: Bladed Cleave. Ancient Timer: never.
- Guns: shotguns are fine, and the gun is secondary.
- Ascensions: Easy Kill (first), Cleave Carnival 1, Fierce Wings, Absolute Advantage.
- Rotation: Cleave off cooldown and charges; shoot between Cleaves (Fierce Wings boosts the next shot).

### All or Nothing Leap Chain
- Primary skill. Starting blessing: All or Nothing. Ancient Timer: yes.
- Guns: mostly shotguns; the gun barely matters.
- Ascensions: Regen Hit 2, Iron Scud, Nova Shockwave, Gigantic Explosion.
- Rotation: Leap as soon as it's ready (the chain resets it); shoot between Leaps.
- Log: Leaps per fight, Armor spent per Leap, Nova Shockwave damage as its own source.

## Tuning focus
For the skill builds (Cleave, All or Nothing), sigils and cloud scripts matter far more than the gun (user). Give the sigil and script steps more candidates (higher K) and keep the gun fixed after one quick check.
