"""Run after _bilibili.py, before _extras.py. Marks which builds suit Reincarnation 10 only or Endless only.
No mark = good in both. Endless = needs stacking or scaling that only pays off over a long run (or is slow to start).
R10 = clears R10 fine but has no scaling past the damage cap, so it falls off deep in Endless. Our estimates."""
import json
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
FLAT = 'Flat weapon or skill damage with nothing that stacks or breaks the damage cap, so it falls off deep in Endless.'
SURV = 'A survival build: it clears R10 safely but lacks the damage scaling for deep Endless.'
MODE = {
 # Endless: needs time to scale
 'Flying-Sword Tao': ('Endless', 'Weak in stages 1-2 and slow to start; the creator benchmarks it on the Endless bear.'),
 'Flower Sword Tao': ('Endless', 'Same slow-starting orb engine as flying-sword Tao; benchmarked on the Endless bear.'),
 'Swords Out Spam': ('Endless', 'Scales exponentially with cooldown reduction, so it needs a long run to come online.'),
 'Lucky Dragon Farm': ('Endless', 'Lucky Points and Copper pile up over the run; the longer it goes, the stronger it gets.'),
 'Dragon Pendant Scroll Control': ('Endless', 'Luck points and scroll pulls build up over a long run.'),
 'Corrosion Staff (draft)': ('Endless', 'Corrosive Wither stacks permanently, so it keeps growing in a long run.'),
 'Forest Spirit Swarm (draft)': ('Endless', 'Needs 250 summons before Forest Spirits fuse; slow start.'),
 # R10: no late scaling
 'Support': ('R10', 'A co-op support build; it adds little damage in deep Endless.'),
 'Stunlock': ('R10', 'Crowd control, not damage; Endless enemies outscale it.'),
 'High Health': ('R10', SURV), 'Durable Leap': ('R10', SURV), 'Strive to Survive': ('R10', SURV),
 'Ice Blade True Damage': ('R10', 'Percent-HP true damage is capped against elites and bosses, which is what deep Endless is made of.'),
 'Frost Burial': ('R10', 'The simpler all-difficulty version; the Reset build is the one that scales.'),
 'Frozen Grenade': ('R10', 'A stepping stone to Endless Frozen Explosion.'),
 'R10 High-RoF Tao': ('R10', 'Built for Reincarnation 10 clears.'),
 'Tempest Orb Starter': ('R10', 'A beginner build.'),
 'Lu Wu Gunner': ('R10', FLAT), 'Lu Wu Weapon': ('R10', FLAT),
 'Melee': ('R10', FLAT), 'Rapid Sniper': ('R10', FLAT), 'Fierce Charge': ('R10', FLAT), 'Strike Mode': ('R10', FLAT),
 'Mecha Drop': ('R10', FLAT), 'Ink Splash': ('R10', FLAT), 'Spiritual Flame': ('R10', FLAT), 'Essence Chain': ('R10', FLAT),
 'Purgator Weak Spot': ('R10', FLAT), 'Shadowbind Shotgun': ('R10', FLAT), 'Drift Shard Sniper': ('R10', FLAT),
 'Hail of Bullets': ('R10', FLAT), 'Weapon Boosting (Qi)': ('R10', FLAT),
}
have = {b['n'] for b in d['builds']}
# Rating scheme (user, 2026-12-03): 'untested' = community builds (Discord, Reddit, Bilibili...) we have not tested;
# 'draft' = our own theorized builds; wiki builds keep their rating. The community's own claim stays in b['claim'].
for b in d['builds']:
    if b.get('src') and b['r'] != 'untested':
        if b['r'] != 'draft': b['claim'] = b['r']
        b['r'] = 'untested'
# Ratings set by the user (2026-12-03), replacing the draft rating.
RATE = {'Wind God Pendant Secondary Spam': 'strong', 'Tornado Slam': 'broken',
        'Stunlock': 'strong', 'Unkillable Infinite Dual-Wield': 'strong', 'All or Nothing Leap Chain': 'strong', 'Oppressor Blood Pact Leap': 'bad'}
assert set(RATE) <= have, set(RATE) - have
for b in d['builds']:
    if b['n'] in RATE: b['r'] = RATE[b['n']]
assert set(MODE) <= have, set(MODE) - have
for b in d['builds']:
    b.pop('mode', None); b.pop('mnote', None)
    if b['n'] in MODE:
        b['mode'], b['mnote'] = MODE[b['n']]
# Season blessing by mode (Eotidiss's Season 8 guide): Jade Slot Expansion's 3 extra slots stay locked until every other
# slot is open (act 3-4), so it only pays off in long Endless runs. Jade Inlay Master reaches legendary jade packs by act 2.
JIM = ['Jade Inlay Master', "Your damage is not from the pendant. Jade Inlay Master gets you to legendary jade packs by act 2; "
       "Jade Slot Expansion's extra slots stay locked until about act 3-4, so save it for long Endless runs."]
for b in d['builds']:
    s = b.get('s8') or {}
    bl = s.get('bless')
    if not bl or bl[0] != 'Jade Slot Expansion':
        continue
    if b.get('mode') == 'Endless':
        bl[1] = 'It pays off in long Endless runs, once every other slot is open.'
    elif bl[1].startswith('On the sheet'):
        bl[1] += ' For a normal R10 run, Jade Inlay Master is the better opener.'
    else:
        s['bless'] = list(JIM)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print(collections.Counter(b['s8']['bless'][0] for b in d['builds'] if b.get('s8') and b['s8'].get('bless')))
print(collections.Counter(b.get('mode', 'Both') for b in d['builds']))
