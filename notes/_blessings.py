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
