"""Adds Season 8 Spiritual Blessings (from notes/gametext.json) and, per build, the blessing to take and the
3 extra jades for Jade Slot Expansion (15 slots). Run after _loadouts.py."""
import json, re
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))
src = open(R + 'notes/_loadouts.py', encoding='utf-8').read()
G = {}
exec(src[src.index('G = {'):src.index('}', src.index('G = {')) + 1], G)
G = G['G']


def txt(k):
    return next(v for kk, v in t.items() if k in kk.split('|'))


BL = [('13736', 'Demon Soul Surge', 'unlocked by a season talent'),
      ('13737', 'Jade Slot Expansion', 'unlocked by a season talent'),
      ('13738', 'Jade Inlay Master', 'unlocked by a season talent')]
d['s8']['bless'] = [[n, re.sub(r'\s+', ' ', txt(f'benediction_desc_{i}')).strip(), u] for i, n, u in BL]
for n, x, _ in d['s8']['bless']:
    d['desc'][re.sub(r'[^a-z]', '', n.lower())] = x + ' (Season 8 Spiritual Blessing.)'
d['s8']['blessnote'] = ("Season 8 adds three Spiritual Blessings, unlocked through season talents. Demon Soul Surge is the damage pick when your "
                        "pendant skill does the damage: a full 12 jades gives +292% (Normal) to +400% (Legendary) pendant skill damage. "
                        "Otherwise take Jade Slot Expansion: up to 15 jades, so the 3 extra jades on each card. Jade Inlay Master only helps you find jades faster.")

EQ = {j['n']: j['eq'] for j in d['s8']['jadelist']}
EXTRA = {
 'w_crit': [('Lucky Shot', 1), ('Rapidfire Upgrade', 2)],
 'w_rof': [('Rapidfire Upgrade', 1), ('Lucky Shot', 2)],
 'w_golem': [('Level Infusion', 1), ('Power Boost', 2)],
 'w_skill': [('Firepower Upgrade', 1), ('Energy Storage', 2)],
 'w_jelly': [('CritX', 1), ('Lucky Shot', 2)],
 'prim': [('Mana Infusion', 1), ('Soul Power Boost', 1), ('Mana Recovery', 1)],
 'prim_summon': [('Mana Infusion', 1), ('Soul Power Boost', 1), ('Mana Recovery', 1)],
 'sec': [('Spirit Surge', 3)],
 'elem_sec': [('Spirit Recovery', 3)],
 'elem_wpn': [('Rapidfire Upgrade', 1), ('CritX', 2)],
 'elem_prim': [('Mana Reserve', 2), ('Soul Power Haste', 1)],
 'elem_pend': [('Energy Storage', 1), ('Energy Recovery', 1), ('Element Resonance', 1)],
 'pend_pole': [('Lucky Shot', 3)],
 'def_hp': [('Power Boost', 1), ('Focus Regeneration', 1), ('Swiftstep', 1)],
 'blood': [('Health Fodder', 1), ('Energy Flow', 1), ('Focus Regeneration', 1)],
 'leap': [('Mana Reserve', 2), ('Soul Power Haste', 1)],
 'shield': [('Shield Padding', 1), ('Mana Reserve', 2)],
 'luck': [('Lucky Charge', 1), ('Energy Flow', 1), ('Focus Regeneration', 1)],
 'sec_jelly': [('Spirit Surge', 3)],
 'oppressor': [('Health Fodder', 1), ('Focus Regeneration', 1), ('Energy Flow', 1)],
}
KEY = {  # build-defining jades, shown first with a gold outline
 'w_crit': ['CritX', 'Soul Weapon Critical'], 'w_rof': ['CritX', 'Rapidfire Upgrade'], 'w_golem': ['Auto Cast', 'Energy Storage'],
 'w_skill': ['Weapon Skill'], 'w_jelly': ['Rapidfire Upgrade'], 'prim': ['Arcane Surge', 'Mana Haste'], 'prim_summon': ['Mega Summon', 'Arcane Surge'],
 'sec': ['Spirit Reserve', 'Soul Flow'], 'elem_sec': ['Element Surge', 'Elemental Effect'], 'elem_wpn': ['Element Surge', 'Elemental Effect'],
 'elem_prim': ['Element Surge', 'Elemental Effect'], 'elem_pend': ['Element Surge', 'Power Boost'], 'pend_pole': ['Power Boost', 'Energy Storage'],
 'def_hp': ['Life Bloom'], 'blood': ['Blood Pact'], 'leap': ['Blood Pact'], 'shield': ['Mega Summon', 'Energy Shield'],
 'luck': ['Arcane Echo', 'Lucky Shot'], 'sec_jelly': ['Spirit Reserve', 'Spirit Charge'], 'oppressor': ['Blood Pact'],
}
PEND_DMG = {'pend_pole', 'elem_pend', 'blood', 'def_hp', 'luck', 'w_golem'}
seen = {}
for b in d['builds']:
    s = b.get('s8')
    if not s or not s.get('gems'):
        continue
    key = next(k for k, v in G.items() if [list(x) for x in v] == s['gems'])
    ex = EXTRA[key]
    have = {g: c for g, c in s['gems']}
    assert sum(c for _, c in ex) == 3, key
    for g, c in ex:
        assert have.get(g, 0) + c <= EQ[g], (key, g)
    s['extra'] = [list(x) for x in ex]
    s['key'] = KEY[key]
    assert all(k in have for k in s['key']), (key, s['key'])
    if s['type'] == 'pend' and key not in PEND_DMG and b['m'] != 'Season skill':
        s['bless'] = ['Demon Soul Surge', 'Your first affix is a pendant-damage one, so the pendant does a real share of the damage and this multiplies it.']
    elif key in PEND_DMG or b['m'] == 'Season skill':
        s['bless'] = ['Demon Soul Surge', 'Your pendant skill is the damage, and every jade you inlay adds to it (+292% to +400% with 12).']
    elif s['pend'] == 'POLE MONARCH Orb':
        s['bless'] = ['Demon Soul Surge', "Untested: the orb's release is pendant skill damage, so this should multiply what it stores. If it does not, take Jade Slot Expansion."]
    else:
        s['bless'] = ['Jade Slot Expansion', 'Your damage comes from your build type, not the pendant, so 3 more jades are worth more.']
    seen[key] = seen.get(key, 0) + 1
def _strip(x):
    if isinstance(x, str):
        return re.sub(r'\s+([,.;:)])', r'\1', re.sub(r'  +', ' ', re.sub(r'</?(link|u|b|i|color|size)\b[^>]*>', '', x)))
    if isinstance(x, list): return [_strip(v) for v in x]
    if isinstance(x, dict): return {k: _strip(v) for k, v in x.items()}
    return x
d = _strip(d)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print(seen)
print(collections.Counter(b['s8']['bless'][0] for b in d['builds'] if b.get('s8')))

# ---- Every build gets 3 blessings: hero-specific where one fits, otherwise a general one
# (Overconsumption / Field Proficiency for weapon & primary, Skill Freak / Endless Assault for secondary,
# Painkiller for elemental). Overconsumption shrinks per Occult Scroll held, so scroll-heavy builds skip it.
d = json.load(open(P, encoding='utf-8'))
OC, FP, SF, EA, PK = 'Overconsumption', 'Field Proficiency', 'Skill Freak', 'Endless Assault', 'Painkiller'
FILL = {
 'Energy Blade': [OC], 'Smoke Grenade': [EA], 'Support': ['Elemental Maestro'], 'Painkiller': ['Elemental Maestro'],
 'Dual-Wield': [OC], 'Explosive Weapon': ['Combat Elite', 'Weapon Genius', OC], 'High Health': ['Fake Death'], 'Strive to Survive': ['Battle Scarred'],
 'Durable Leap': [OC, FP, 'Fake Death'], 'Shotgun + Double Tap': [OC, FP], 'Hail of Bullets': ['Double Tap', OC, FP], 'Cleave': [SF, EA],
 'All or Nothing Leap Chain': [FP], 'Rapid Sniper': ['Gradual Improvement', OC], 'Thunderbolt': [SF, EA], 'Chain Lightning': [EA],
 'Melee': ['Lightning Messenger', FP], 'Low-CritX Gradual Improvement': [OC], 'Miasma Spam': [OC, FP],
 'Warlike Blade': [OC, FP], 'Fatal Bloom': [EA], 'Swords Out': [OC], 'Blade of Bloom': ['Blossom Enthusiast'], 'Ice Blade True Damage': [OC],
 'Aspis Slam': [FP], 'Striking Punch': ['Libra Warrior', SF], 'Fierce Charge': [OC, FP],
 'Want Them All Shrieker': [OC], 'Launcher Soul Strike': [OC], 'Essence Chain': [SF, EA], 'Weapon Boosting (Qi)': ['Want Them All', OC],
 'Energy Draining': [OC], 'Fire Weapon': [OC, FP], 'Blazing Meteor': [EA], 'Spiritual Flame': ['Flame Dance', OC],
 'Falling Star (Curse Stack)': [OC, FP], 'One-Shot (Last Star)': [FP], 'Enhanced Scroll': ['Steady Profit'],
 'Hardwood Missile': [SF, EA], 'Strike Mode': ['Same Boat', FP], 'Mecha Drop': [OC, FP],
 'Endless Frozen Explosion': ['Shiver in Bone'], 'Frost Burial': ['Shiver in Bone', OC], 'Weapon Weak Spot': ['Crippling Torment', OC], 'Frozen Grenade': [EA],
 'Ink Domain + Speed': [OC], 'Weapon Skill': [OC], 'Ink Splash': [FP], 'Drawing Come True': [SF, EA],
 'Vigour Immolation Gunner (draft)': [OC], 'Shadow Merge Rage (draft)': [OC], 'Corrosion Staff (draft)': [PK], 'Forest Spirit Swarm (draft)': [FP],
 'POLE MONARCH Orb Pendant': [OC], 'Qi Shotgun (1-mag)': ['Want Them All', OC], 'Wind God Pendant Secondary Spam': [SF, EA],
 'Corrosion Orb Pendant': [PK], 'Dragon Pendant Scroll Control': ['Steady Profit'], 'Rage Morph Punch': [OC], 'Shadowbind Shotgun': ['Vigour Surge', OC],
 'R10 High-RoF Tao': [OC, FP], 'Tempest Momo': [OC], 'Purgator Weak Spot': ['Crippling Torment', OC], 'Gluttony Leap': [FP],
 'Lu Wu Shield Leaf Spirits': [FP], 'Jellyfish Elemental Prince': [PK], 'Jellyfish Chain Lightning': [EA], 'Corrosion Orb Momo': [FP],
 'Golem Laser Weak Spot': ['Crippling Torment', OC], 'Jellyfish Iron Wing': ['Mecha Crash', FP], 'Wolfbrush Summon Army': [FP],
 'Meltpaint Reload Bombs': ['Combat Elite', 'Weapon Genius', OC], 'Firefly Charged Melody': [OC, FP, 'Fake Death'], 'Swords Out Spam': ['Sword Mastery'], 'Meteor Caster': [SF, EA, OC],
 'Ember Tide': [OC], 'Blood Pact Devourer': ['Fake Death'], 'Oppressor Blood Pact Leap': [FP],
}
base = lambda n: re.sub(r'\s*\(.*?\)', '', n).strip().lower()
for b in d['builds']:
    bl = [x for x in b.get('bls', []) if not x.startswith('Field Proficiency or Overconsumption')]
    if len(bl) != len(b.get('bls', [])):
        bl = ['Overconsumption (must)', 'Field Proficiency'] + bl
    for n in FILL.get(b['n'], []):
        if base(n) not in {base(x) for x in bl}:
            bl.append(n)
    b['bls'] = bl[:3] if len(bl) > 3 and b['n'] in FILL else bl
# Official hover text for any blessing still missing one.
bn = {}
for k, v in t.items():
    for part in k.split('|'):
        m = re.match(r'benediction_name_(\d+)$', part)
        if m: bn.setdefault(v.strip().lower(), m.group(1))
for b in d['builds']:
    for n in b.get('bls', []):
        key = re.sub(r'[^a-z]', '', base(n))
        if key not in d['desc'] and base(n) in bn:
            d['desc'][key] = txt(f'benediction_desc_{bn[base(n)]}')
# Drafts are marked by their tag; no authorship text.
for b in d['builds']:
    if b.get('src') == 'Claude':
        b.pop('src')
    b['t'] = re.sub(r"^Claude's (theorycraft|draft)( from the wiki's basic recipe)?, untested\.\s*", '', b['t'])
d = _strip(d)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections as _c
print('blessing counts:', _c.Counter(len(b.get('bls', [])) for b in d['builds']))
print('missing desc:', sorted({n for b in d['builds'] for n in b.get('bls', []) if re.sub(r'[^a-z]', '', base(n)) not in d['desc']}))
