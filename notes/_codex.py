"""Adds what the in-game Soul Pendant Logbook shows (read 2026-12-02 via screenshots) to site/builds.json:
pendant Energy stats and tags, affix rarity tiers, and every Soul Jade's category, tags and Equippable limit."""
import json, re
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))

PEND = {  # cap, restore, cost, tags (same at every rarity)
 'LU WU Shield': (60, 1, 30, ['Soul Pendant DMG', 'Duration', 'Shield']),
 'WIND GOD Tornado': (60, 1, 5, ['Soul Pendant DMG', 'Duration', 'Melee']),
 "GLUTTONY'S Devour": (60, 1, 15, ['Soul Pendant DMG', 'Duration', 'HP']),
 'POLE MONARCH Orb': (60, 0, 10, ['Soul Pendant DMG', 'Weapon', 'Range']),
 'YORUHIME-MARU Jellyfish': (60, 1, 15, ['Soul Pendant DMG', 'Weapon', 'Summon']),
 'GOLEM Laser': (60, 1, 20, ['Soul Pendant DMG', 'Weapon', 'Primary Skill']),
 'ABYSSAL SERPENT Phantom': (60, 1, 15, ['Soul Pendant DMG', 'Weapon', 'Range']),
 'ICHTHYOSAURUS Corrosion Orb': (60, 1, 20, ['Soul Pendant DMG', 'Weapon', 'Element']),
 'Lucky Dragon Qian': (60, 1, 15, ['Soul Pendant DMG', 'Weapon', 'Others']),
}
for p in d['s8']['pend']:
    c, r, k, tags = PEND[p['n']]
    p['cap'], p['restore'], p['cost'], p['tags'] = c, r, k, tags
    for a in p['aff']:
        # Logbook: Normal rarity lists only the build-type affixes; the rest unlock at Rare/Legendary.
        a['r'] = 'Normal' if a['t'] != 'any' else 'Rare+'

JADES = {  # category: [(name, tags after the category tag, equippable)]
 'Weapon': [('Quick Charge', 'Energy', 3), ('Reserve Ammo', 'Release', 3), ('Weapon Recharge', 'Energy', 3), ('Soul Weapon Critical', 'Release', 1),
            ('CritX', 'Energy', 3), ('Lucky Shot', 'Energy', 3), ('Firepower Upgrade', 'Energy', 3), ('Rapidfire Upgrade', 'Energy', 3),
            ('Weakness Reveal', 'Energy', 1), ('Charged Shot', 'Energy', 1), ('Level Infusion', 'Energy', 3), ('Ricochet Shot', 'Energy', 1),
            ('Weapon Fodder', '', 99), ('Weapon Skill', '', 3)],
 'Primary skill': [('Soul Power Boost', 'Duration', 1), ('Soul Power Haste', 'Energy', 1), ('Mana Reserve', 'Energy', 2), ('Inner Force Recovery', 'Energy', 3),
                   ('Mana Recovery', 'Energy', 1), ('Mana Focus', 'Energy', 1), ('Mana Infusion', 'Energy', 1), ('Mana Haste', 'Energy', 1), ('Arcane Surge', '', 3)],
 'Secondary skill': [('Spirit Recovery', 'Energy', 3), ('Spirit Surge', 'Energy', 3), ('Spirit Cascade', 'Energy', 1), ('Soul Flow', 'Energy', 1),
                     ('Spirit Reserve', 'Energy', 3), ('Soul Echo', 'Energy', 1), ('Burn Spirit Fusion', '', 3)],
 'General': [('Fire Conversion', 'Element', 1), ('Corrosion Conversion', 'Element', 1), ('Lightning Conversion', 'Element', 1), ('Elemental Effect', 'Energy, Element', 3),
             ('Life Bloom', 'Energy, HP', 3), ('Spirit Boost', 'Energy', 3), ('Energy Shield', 'Shield', 3), ('Blood Pact', '', 1), ('Damage Boost', 'Energy', 1),
             ('Swiftstep', '', 3), ('Skill Fodder', '', 99), ('Element Resonance', 'Element', 1), ('Element Expert', 'Element', 2), ('Binding Art', '', 3),
             ('Health Fodder', '', 99), ('Movement Speed Fodder', '', 99), ('Mega Summon', '', 1), ('Element Surge', 'Element', 1), ('Shield Padding', '', 99),
             ('Element Padding', 'Element', 99), ('Arcane Echo', '', 1)],
 'Soul Pendant DMG': [('Energy Storage', 'Energy', 3), ('Energy Recovery', 'Energy', 1), ('Power Boost', '', 3), ('Lucky Charge', 'Weapon', 1), ('Auto Cast', '', 1),
                      ('Energy Flow', '', 1), ('Focus Regeneration', '', 1), ('Mana Charge', 'Primary Skill', 1), ('Spirit Charge', 'Secondary Skill', 1),
                      ('Drain Magic', 'Primary Skill', 1), ('Drain Shot', 'Weapon', 1)],
}
# Descriptions: map gem item names to ability ids (s8gemitem_name_20xx -> s8ability 517xx/518xx).
desc = dict(d['s8'].get('jadedesc', {}))
name_to_ab = {}
for k, v in t.items():
    ids = [m.group(1) for m in re.finditer(r's8ability_name_(\d+)', k)]
    gem = re.search(r's8gemitem_name_(\d+)', k)
    if gem and not ids:
        ids = [str(51700 + int(gem.group(1)) - 2000)]
    for i in ids:
        name_to_ab.setdefault(v, i)
intro = {}
for k, v in t.items():
    for part in k.split('|'):
        m = re.match(r's8ability_intro_(\d+)_(\d+)$', part)
        if m:
            i, lv = m.group(1), int(m.group(2))
            if lv >= intro.get(i, (0, ''))[0]:
                intro[i] = (lv, v)
jades, missing = [], []
for cat, lst in JADES.items():
    for n, tg, eq in lst:
        x = desc.get(n)
        if not x and n in name_to_ab and name_to_ab[n] in intro:
            x = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', intro[name_to_ab[n]][1])).strip()
        if not x:
            missing.append(n)
        jades.append({'n': n, 'c': cat, 'tags': [s.strip() for s in tg.split(',') if s.strip()], 'eq': eq, 'x': x or ''})
d['s8']['jadelist'] = jades
d['s8']['jadedesc'] = {j['n']: j['x'] for j in jades if j['x']}
d['s8']['jades'] = [j['n'] for j in jades]
for j in jades:
    if j['x']:
        d['desc'][re.sub(r'[^a-z]', '', j['n'].lower())] = j['x'] + (f" Equippable: {j['eq']}." if j['eq'] != 99 else ' No stack limit.')
d['s8']['custom'] = 'In-game Custom tab: save a template per hero with 1 pendant, up to 3 tag affixes and 12 Soul Jade slots.'
d['s8']['rarity'] = ('Pendant rarity (Normal, Rare, Legendary) does not change Energy Cap, Restore or Cost. It raises affix numbers and unlocks more affixes: '
                     'at Normal only the build-type affixes (weapon, primary, secondary, pendant damage) are available; the plain stat affixes unlock at Rare and Legendary.')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(jades), 'jades; missing text:', missing)
