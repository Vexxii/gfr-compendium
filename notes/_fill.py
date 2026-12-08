"""Run after _sources.py, before _modes.py. Fills short scroll (<3) and ascension (<4) lists and replaces vague
entries ("crit scrolls") with named items. Picks follow each build's stated plan and the hero notes; our estimates (2026-12-03).
The Season 9 hero builds (Lang Yao, Loong) stay empty until the launch data is out."""
import json, re
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
VAGUE = {'crit + cooldown scrolls', 'cooldown scrolls', 'skill damage', 'weapon dmg / lucky', 'movement speed scrolls',
         'skill damage (avoid unenhanced Energy Storage)', 'crit + lucky shot scrolls', 'reload-bonus scrolls', 'crit scrolls',
         'as many scrolls as possible', 'max HP scrolls', 'skill damage scrolls', 'CritX scrolls',
         '(wiki has no ascension list yet)', 'every primary-skill (Rage Morph) ascension', 'weapon / Shadowbind picks'}
CRIT = ['Hawkeye Sight', 'Glazed Sight', 'Penetration Bullet']
MOVE = ['Abnormal Speed', 'Strategic Advantage', 'Spirit Bible']
WSK = ['Bluff', 'Arms Dealer', 'Elemental Magazine']
SCR = {
 'Energy Blade': ['Hawkeye Sight', 'Penetration Bullet'],
 'Pyrodominance': ['Fire Enthusiast', 'Elemental Power', 'Double Exhilaration'],
 'Support': ['Double Exhilaration', 'Elemental Weave', 'Elemental Power'],
 'Explosive Weapon': ['Surprise Bonus'],
 'Shotgun + Double Tap': ['Arms Dealer', 'Hawkeye Sight'],
 'Hail of Bullets': ['Hawkeye Sight', 'Bluff'],
 'Cleave': ['Double Exhilaration', 'Untold Effort', 'Spirit Bible'],
 'All or Nothing Leap Chain': ['Gold Medal'],
 'Rapid Sniper': ['Penetration Bullet'],
 'Thunderbolt': ['Spirit Bible', 'Double Exhilaration'],
 'Counterviolence Explosive': ['Hawkeye Sight', 'Penetration Bullet'],
 'Low-CritX Gradual Improvement': ['Hawkeye Sight', 'Merciless Strike'],
 'Miasma Spam': ['Lightning Enthusiast'],
 'Ice Blade True Damage': ['Spirit Bible', 'Magic Watch'],
 'Sniper Soul Strike': ['Hawkeye Sight', 'Penetration Bullet', 'Flowing Time'],
 'Red Prime Soul Strike': ['Hawkeye Sight', 'Penetration Bullet', 'Flowing Time'],
 'Want Them All Shrieker': ['Flowing Time', 'Hawkeye Sight', 'Penetration Bullet'],
 'Launcher Soul Strike': ['Spirit Bible', 'Surprise Bonus', 'Flowing Time'],
 'Essence Chain': ['Spirit Bible'],
 'Weapon Boosting (Qi)': ['Merciless Combo', 'Arms Dealer', 'Fast-Loader'],
 'Fire Weapon': ['Elemental Power'],
 'Spiritual Flame': ['Spirit Bible'],
 'Twisted Fate (Cards)': ['Double Exhilaration', 'Untold Effort', 'Spirit Bible'],
 'One-Shot (Last Star)': ['Hawkeye Sight', 'Penetration Bullet', 'Bluff'],
 'Strike Mode': MOVE, 'Jellyfish Iron Wing': MOVE,
 'Endless Frozen Explosion': ['Double Exhilaration'],
 'Frost Burial Reset': ['Spirit Bible', 'Surprise Bonus', 'Enduring Caster'],
 'Frozen Grenade': ['Spirit Bible'],
 'Weapon Skill': WSK, 'Tempest Momo': WSK, 'Tempest Orb Starter': WSK,
 'Ink Splash': ['Spirit Bible'], 'Corrosion Orb Momo': ['Spirit Bible'], 'Drawing Come True': ['Spirit Bible'],
 'Vigour Immolation Gunner (draft)': ['Bluff'],
 'Shadow Merge Rage (draft)': ['Enduring Caster'],
 'POLE MONARCH Orb Pendant': ['Hawkeye Sight', 'Merciless Strike', 'Fast-Loader'],
 'Qi Shotgun (1-mag)': ['Fast-Loader', 'Dormant Bullet', 'Arms Dealer'],
 'Drift Shard Sniper': CRIT, 'Purgator Weak Spot': CRIT,
 'Corrosion Orb Pendant': ['Corrosion Enthusiast', 'Elemental Power', 'Double Exhilaration'],
 'Dragon Pendant Scroll Control': ['Curiosity Box', 'Effective Split', 'Take It All'],
 'Rage Morph Punch': ['Spirit Bible', 'Enduring Caster', 'Surprise Bonus'],
 'Shadowbind Shotgun': ['Arms Dealer', 'Bluff'],
 'R10 High-RoF Tao': ['Arms Dealer'],
 'Gluttony Leap': ['Gold Medal'], 'Oppressor Blood Pact Leap': ['Gold Medal'],
 'Lu Wu Shield Leaf Spirits': ['Spirit Bible', 'Paranormality', 'Surprise Bonus'],
 'Meltpaint Reload Bombs': ['Fast-Loader'],
 'Tornado Slam': ['Advanced Joggers', 'Propulsion Device', 'Windrider'],
 'Auto Cards Orb': ['Hawkeye Sight', 'Penetration Bullet', 'Spirit Bible'],
 'Lucky Dragon Farm': ['Corrosion Enthusiast', 'Elemental Power', 'Extra Surprise'],
}
ZXW = ['Lucky Break', 'Bet It All', 'Lucky Day']
ASC = {
 'Unkillable Infinite Dual-Wield': ['Twin Gunner'],
 'Strive to Survive': ['Twin Gunner', 'Sustained Fire', 'Battle-Tested'],
 'Hail of Bullets': ['Victory Rush'],
 'Miasma Spam': ['Eye of the Storm'],
 'Warlike Blade': ['Sword Enthusiast'], 'R10 High-RoF Tao': ['Sword Enthusiast'],
 'Ice Blade True Damage': ['Ice Blade'],
 'Fierce Charge': ['Wave Rider'],
 'Enhanced Scroll': ZXW, 'Dragon Pendant Scroll Control': ZXW,
 'Vigour Immolation Gunner (draft)': ['Vigour Burn', 'Vigour Stride', 'Profound Shadow', 'Celestial Embodiment'],
 'Shadow Merge Rage (draft)': ['Celestial Embodiment', 'Eternal Cloud', 'Vigour Burn', 'Vigour Stride'],
 'Rage Morph Punch': ['Vigour Burn', 'Vigour Stride', 'Eternal Cloud', 'Celestial Embodiment'],
 'Shadowbind Shotgun': ['Profound Shadow', 'Celestial Embodiment', 'Spirit Flow', 'Versatile Fighter'],
 'Tempest Momo': ['Shade Drawing'], 'Tempest Orb Starter': ['Shade Drawing'],
 'Purgator Weak Spot': ['Crippling Torment'],
}
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\(.*?\)|\s\d+$', '', n.lower()))
known = set(d['desc']) | set(d['icons'])
bad = [n for v in list(SCR.values()) + list(ASC.values()) for n in v if key(n) not in known]
assert not bad, bad
have = {b['n'] for b in d['builds']}
assert set(SCR) <= have and set(ASC) <= have, (set(SCR) | set(ASC)) - have
n = 0
for b in d['builds']:
    for f, M in (('scr', SCR), ('asc', ASC)):
        cur = [x for x in b[f] if x not in VAGUE]
        add = [x for x in M.get(b['n'], []) if key(x) not in {key(c) for c in cur}]
        if add or len(cur) != len(b[f]):
            b[f] = cur + add; n += 1
CJN = ("Picked from the Cang Jue ascensions we could read in the game (Vigour Burn, Vigour Stride, Profound Shadow, "
       "Celestial Embodiment, Eternal Cloud, Spirit Flow, Versatile Fighter); not a confirmed order.")
for b in d['builds']:
    if b['h'] == 'cj' and 'no Cang Jue ascension list' in b.get('ascnote', '') + b.get('anote', ''):
        for f in ('ascnote', 'anote'):
            if 'no Cang Jue ascension list' in b.get(f, ''): b[f] = CJN
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
B = d['builds']
print('changed', n, 'scr<3', [b['n'] for b in B if len(b['scr']) < 3], 'asc<4', [b['n'] for b in B if len(b['asc']) < 4])
