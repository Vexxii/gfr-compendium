"""Run after _blessings.py and before _extras.py.
Adds the Season 8 builds read from Bilibili build-sheet videos (notes/bili_sheets.md), all as drafts with an
estimated power tier (pw) taken from the creator's own damage claim, and applies the pendant fixes those sheets
point to. Names are official English via notes/zh_en.json; guesses are marked '(guess)' in the build."""
import json, re
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))
POLE, WIND, LUWU, GLUT, DRAGON, JELLY = 'POLE MONARCH Orb', 'WIND GOD Tornado', 'LU WU Shield', "GLUTTONY'S Devour", 'Lucky Dragon Qian', 'YORUHIME-MARU Jellyfish'
BY = {b['n']: b for b in d['builds']}
copy = lambda n, f: list(BY[n][f])

def build(h, n, m, vid, pw, t_, asc, core, bls, scr, wpn, s8, ascnote=None):
    gems, extra = s8['gems'], s8['extra']
    assert sum(c for _, c in gems) == 12 and sum(c for _, c in extra) == 3, n
    assert all(k in dict(gems) for k in s8['key']), n
    b = {'h': h, 'n': n, 'm': m, 'r': 'draft', 'src': 'Bilibili', 'vid': vid, 'pw': pw, 'unv': True, 'only': 8,
         'core': core, 'asc': asc, 'wpn': wpn, 'scr': scr, 'bls': bls, 't': t_,
         's8': dict({'alt': None, 'ev': 'I', 'past': []}, **s8)}
    if ascnote: b['ascnote'] = ascnote
    return b

NEW = [
 build('tao', 'Flying-Sword Tao', 'Secondary skill', 'BV1wNec6bESA',
  ['S', '2.4 trillion on the Endless bear at 43,000 layers; 33.26 billion per second'],
  "Every orb hit fires the secondary skill, which summons up to 22 flying swords (30 with Sword Mastery). Weak in stages 1-2 and slow to start, "
  "but the creator calls it the most violent late-season build. Later blessings on the sheet: Blossom Enthusiast, Ice Blade, Endless Assault.",
  ['Sword Enthusiast', 'Swordsman', 'Empathy with Sword', 'Sword Shadow', 'Luminous Heart', 'Furious Wave'], 2,
  ['Ultimate Gambler (start)', 'Sword Mastery (must)', 'Ice Blade'],
  ['Double Exhilaration', 'Penetration Bullet', 'Fish or Bear Paw', 'Elemental Magazine (enhanced)', 'Bloody Ammo'],
  ['Demonlore or Starfly (early)', 'Starfly + Lightning Ksana (late)', 'Starfly + Porcupine (late)'],
  {'pend': POLE, 'type': 'sec', 'pick': [1, 3, 2],
   'gems': [['Spirit Charge', 1], ['Energy Flow', 1], ['Fire Conversion', 1], ['Energy Storage', 3], ['Energy Recovery', 1], ['Spirit Recovery', 3], ['Drain Magic', 1], ['Arcane Surge', 1]],
   'extra': [['Arcane Surge', 2], ['Spirit Boost', 1]], 'key': ['Spirit Charge', 'Energy Flow', 'Fire Conversion'],
   'gnote': 'Swap Fire Conversion for Lightning Conversion against the Endless bear.',
   'why': "POLE MONARCH's secondary affix makes every orb hit fire the secondary skill at 600%; the fire-twice and extra-orb affixes multiply it.",
   'pri': 'Raise max Energy first: every 30 Max Energy adds an orb. Spirit Charge, Energy Flow and Fire Conversion must be gold.',
   'bless': ['Jade Inlay Master', "The creator's pick: it finds the three gold must-have jades faster."]},
  "Guessed: the sheet shows no ascensions, so these are the sword ascensions from the same creator's other Tao sheets."),

 build('tao', 'Feral Hunt Tao', 'Weapon', 'BV1BfjA67Ewx',
  ['S', '2.8 trillion on the Scarecrow; "the only true god of the season"'],
  "Wild Hunt weapon build that keeps the sword ascensions for cooldown and damage. Mana Haste at gold gives a permanent 23% cooldown cut. "
  "Later blessings on the sheet: Counterviolence, Field Proficiency.",
  ['Sword Enthusiast', 'Warlike Blade', 'Sword Shadow', 'Luminous Heart', 'Swordsman', 'Furious Wave'], 2,
  ['Ultimate Gambler (start)', 'Thorny Bloom (must)', 'Sword Mastery'],
  ['Deadly Counter', 'Fish or Bear Paw', 'Elemental Magazine (enhanced)', 'Magic Watch', 'Ancient Timer (guess)', 'Good and Evil (enhanced)'],
  ['Anything (early)', 'Wild Hunt (late)', 'Big Hippo (late)'],
  {'pend': POLE, 'type': 'weapon', 'pick': [0, 3, 2],
   'gems': [['CritX', 3], ['Energy Storage', 3], ['Energy Recovery', 1], ['Lucky Charge', 1], ['Rapidfire Upgrade', 1], ['Fire Conversion', 1], ['Mana Haste', 1], ['Drain Shot', 1]],
   'extra': [['Mana Reserve', 2], ['Drain Magic', 1]], 'key': ['Mana Haste', 'CritX'],
   'gnote': 'The sheet writes the hourglass as just "Timer"; Ancient Timer is the cooldown scroll of that name.',
   'why': 'POLE MONARCH stores crit and weapon damage and releases it as true damage; the sheet uses it for a weapon build.',
   'pri': 'Ascension tiers from the sheet: 1 Sword Enthusiast, Warlike Blade; 2 Sword Shadow, Luminous Heart; 3 Swordsman, Furious Wave. Pendant affixes guessed (weapon, extra orb, fire twice).',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your weapon, so 3 more jades are worth more.']},
  "From the creator's tier sheet: tier 1 first, then 2, then 3."),

 build('tao', 'Flower Sword Tao', 'Secondary skill', 'BV1o5jc6zE9W',
  ['S/A', '1 trillion+ on the Endless bear at 23,000 layers'],
  "Blade of Bloom variant of the flying-sword build with the same orb affixes. Ultimate Gambler is also on the sheet as a later blessing.",
  ['Glowing Bloom', 'Sword Enthusiast', 'Luminous Heart', 'Blade of Bloom', 'Furious Wave', 'Swordsman', 'Empathy with Sword'], 2,
  ['Thorny Bloom (must)', 'Blossom Enthusiast', 'Skill Freak'],
  ['Double Exhilaration', 'Capacity Overdraft', 'Windrider (guess)', 'Advanced Joggers (guess)'],
  ['Concealed Ammo (early)', 'Agile weapon or Expanded Big Hippo (late)'],
  {'pend': POLE, 'type': 'sec', 'pick': [1, 3, 2],
   'gems': [['Spirit Charge', 1], ['Auto Cast', 1], ['Energy Flow', 1], ['Energy Storage', 3], ['Drain Magic', 1], ['Energy Recovery', 1], ['Fire Conversion', 1], ['Spirit Recovery', 3]],
   'extra': [['Spirit Boost', 3]], 'key': ['Spirit Charge', 'Auto Cast', 'Energy Flow'],
   'gnote': 'Spirit Recovery is fine at purple.',
   'why': "Same as flying-sword Tao: the secondary affix turns every orb into a 600% secondary-skill cast.",
   'pri': 'The sheet only says "movement-speed scrolls"; Windrider and Advanced Joggers are our picks for that slot.',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your secondary skill, so 3 more jades are worth more.']},
  "Tiers from the sheet: Glowing Bloom and Sword Enthusiast first, then Luminous Heart and Blade of Bloom, then the rest."),

 build('ll', 'Thunder Tiger', 'Secondary skill', 'BV1ngu26sExE',
  ['S', '"T0 skill build", simple and easy to complete (16.7k views)'],
  "Lightning skill build boosted by the mid-season Arcane Surge jade. Early, Drift Shard and Arc Light share one resource cap as twins. "
  "Later blessings on the sheet: Jade Inlay Master, Jade Slot Expansion.",
  ['Bolt from the blue', 'Fulminous Zap', 'Lightning Governor', 'Heart of Battle', 'Lightning from void', 'Thunder Turbo', 'Voltage Surge', 'Magical Supply'], 2,
  ['Thunder & Glory (must)', 'Lightning Messenger', 'Counterviolence'],
  ['Elemental Power', 'Dual-edge', 'Energy Sandals', 'Spirit Bible', 'Surprise Bonus (enhanced)', 'Lightning Enthusiast (guess)', 'Elemental Magazine (enhanced)',
   'Fire Enthusiast', 'Deadly Counter', 'Fish or Bear Paw', 'Penetration Bullet'],
  ['Drift Shard + Arc Light (early, twin)', 'Phoenix Roar + Lightning Ksana (late)'],
  {'pend': WIND, 'alt': GLUT, 'type': 'sec', 'pick': [1, 2, 4],
   'gems': [['Energy Storage', 3], ['Arcane Surge', 3], ['Element Expert', 2], ['Drain Magic', 1], ['Lightning Conversion', 1], ['Mana Focus', 1], ['Element Resonance', 1]],
   'extra': [['Energy Recovery', 1], ['Spirit Recovery', 2]], 'key': ['Arcane Surge', 'Element Resonance', 'Mana Focus', 'Element Expert'],
   'gnote': "With GLUTTONY'S Devour (Scarecrow, long fights) add Blood Pact and Weapon Recharge.",
   'why': "WIND GOD's secondary affix fires the secondary skill every 0.2s while in Tornado form.",
   'pri': 'Sheet tiers: 1 Bolt from the blue, Fulminous Zap; 2 Lightning Governor, Heart of Battle, Lightning from void; 3 Thunder Turbo, Voltage Surge, Magical Supply.',
   'bless': ['Jade Slot Expansion', 'On the sheet; the gold jades carry this build.']},
  'The sheet writes the first one as 电磁雷引; read as Bolt from the blue (电激雷引). "Element boost" scroll read as Lightning Enthusiast (guess).'),

 build('xz', 'Rubber-band Soul Strike', 'Weapon', 'BV1ym8Y65E87',
  ['A', '1 trillion on the Scarecrow; 12.6 billion per second; 400 billion before Endless'],
  "Auto Soul Strike off the orb. Shrink the explosion radius to 0.8m (Concurrent Cooldown, Bloody Ammo, Sabotaged Magazine) so every blast lands on one target. "
  "Do not open with Primordial Unity. Endless Assault is also on the sheet.",
  ['Wombo Combo'] + [a for a in copy('Sniper Soul Strike', 'asc') if a != 'Wombo Combo'], 1,
  ['Ultimate Gambler (start)', 'Thunder & Glory (must)', 'Endless Assault'],
  ['Double Exhilaration', 'Penetration Bullet', 'Merciless Combo', 'Elemental Magazine (enhanced)', 'Enhancement Lover', 'Concurrent Cooldown', 'Bloody Ammo', 'Sabotaged Magazine'],
  ['Dragon Breath or Tempest + Tiger Cannon (early, twin)', 'Phoenix Roar + Lightning Ksana (late)'],
  {'pend': POLE, 'type': 'weapon', 'pick': [0, 3, 2],
   'gems': [['Spirit Charge', 1], ['Energy Flow', 1], ['Fire Conversion', 1], ['Drain Magic', 1], ['Energy Storage', 3], ['Energy Recovery', 1], ['Mana Recovery', 1], ['Level Infusion', 3]],
   'extra': [['CritX', 2], ['Arcane Surge', 1]], 'key': ['Spirit Charge', 'Energy Flow', 'Fire Conversion'],
   'gnote': 'Spirit Charge, Energy Flow and Fire Conversion gold.',
   'why': 'POLE MONARCH stores the explosion damage and releases it as true damage; a co-developer of the build comments that Wombo Combo level 3 is about 5x level 2.',
   'pri': 'Wombo Combo to level 3 first. Pendant affixes guessed (weapon, extra orb, fire twice).',
   'bless': ['Jade Slot Expansion', 'On the sheet.']},
  'Only Wombo Combo is on the sheet; the rest are guessed from our Sniper Soul Strike build.'),

 build('nona', 'Star Ring Crit', 'Weapon', 'BV1fdjA6JEt9',
  ['A', '1 trillion in random matchmaking'],
  'Star Ring weapon build on POLE MONARCH Orb.',
  copy('Pistol Crit', 'asc'), 1,
  ['First Strike (must)', 'Counterviolence', 'Field Proficiency'],
  ['Deadly Counter', 'Fish or Bear Paw', 'Elemental Magazine (enhanced)', 'Against the Flow', 'Skateboarder', 'Genesis'],
  ['Viper Sight or Star Ring (early)', 'Expanded Star Ring or Expanded Big Hippo (late)'],
  {'pend': POLE, 'type': 'weapon', 'pick': [0, 3, 2],
   'gems': [['Lucky Shot', 3], ['Energy Storage', 3], ['Fire Conversion', 1], ['Damage Boost', 1], ['Drain Shot', 1], ['Energy Recovery', 1], ['Rapidfire Upgrade', 1], ['Soul Weapon Critical', 1]],
   'extra': [['Rapidfire Upgrade', 2], ['CritX', 1]], 'key': ['Lucky Shot', 'Fire Conversion'],
   'gnote': '',
   'why': 'POLE MONARCH stores crit and Lucky Shot damage and releases it as true damage.',
   'pri': 'Pendant affixes guessed (weapon, extra orb, fire twice).',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your weapon, so 3 more jades are worth more.']},
  'Guessed: the sheet shows no ascensions, so these are from our Pistol Crit build.'),

 build('qs', 'Tornado Slam', 'Primary skill', 'BV1dVTr6FEE7',
  ['A', 'on par with door-panel Momo; "this season\'s strongest skill build"'],
  "Dash through enemies in Tornado form. Cast the primary skill, then the pendant, then dash. "
  "Later blessings on the sheet: Power of the Ocean, Jade Inlay Master, Painkiller.",
  ['Mighty Stream', 'Unfathomable Ocean', 'Unbearable Hurtle', 'Irrepressible Surge', 'Wave Rider', 'Gradual Progression', 'Tidal Rhythm'], 4,
  ['Overwhelming Abyss (must)', 'Field Proficiency', 'Copycat'],
  [],
  ['Starfly + Aura of Venom'],
  {'pend': WIND, 'type': 'prim', 'pick': [2, 4, 0],
   'gems': [['Fire Conversion', 1], ['Focus Regeneration', 1], ['Mana Charge', 1], ['Swiftstep', 3], ['Mana Recovery', 1], ['Energy Storage', 3], ['Energy Flow', 1], ['Drain Shot', 1]],
   'extra': [['Mana Focus', 1], ['Soul Power Boost', 1], ['Mana Infusion', 1]], 'key': ['Fire Conversion', 'Focus Regeneration', 'Mana Charge'],
   'gnote': 'Swiftstep speeds the dash. The sheet\'s "魔法增幅" is read as Soul Power Boost (guess). The creator says Energy Storage can replace Mana Infusion.',
   'why': "WIND GOD's pendant affix makes each dash deal 600% of the pendant skill's damage along its path.",
   'pri': "Affix 1 is the dash affix; the creator's comment swaps picks 2 and 3, which is the order shown. Picks 2 and 3 are our guess.",
   'bless': ['Jade Slot Expansion', 'On the sheet.']}),

 build('cj', 'Lu Wu Gunner', 'Weapon', 'BV1DDMt6nEHd',
  ['B+', 'one-shots all the way through'],
  '"No skill, only numbers" weapon build on LU WU Shield. Put Level Infusion in on stage 1.',
  ['Profound Shadow', 'Versatile Fighter', 'Eternal Cloud', 'Vigour Stride', 'Spirit Flow', 'Vigour Burn', 'Celestial Embodiment'], 2,
  ['Vigour Immolation (must)', 'First Strike', 'Counterviolence'],
  ['Deadly Counter', 'Bloody Ammo', 'Fire Enthusiast', 'Merciless Combo', 'Fish or Bear Paw', 'Penetration Bullet', 'Elemental Magazine (enhanced)',
   'Hawkeye Sight', 'Reasonable Exclusive (enhanced, guess)', 'Against the Flow', 'Terminal Lucidity (guess)'],
  ['Demonlore or Wild Hunt + a 160-round off-hand twin (early)', 'Demonlore + Scalpel, or a lightning Wild Hunt (late)'],
  {'pend': LUWU, 'alt': POLE, 'type': 'weapon', 'pick': [0, 3, 4],
   'gems': [['CritX', 3], ['Energy Storage', 3], ['Energy Flow', 1], ['Drain Shot', 1], ['Fire Conversion', 1], ['Auto Cast', 1], ['Lucky Shot', 1], ['Rapidfire Upgrade', 1]],
   'extra': [['Soul Weapon Critical', 1], ['Lucky Shot', 2]], 'key': ['Energy Flow', 'Drain Shot', 'Fire Conversion'],
   'gnote': 'Level Infusion on stage 1, then swap it out.',
   'why': 'LU WU turns excess Shield into auto-tracking shots at 80% weapon damage and gives +40% final damage at full Shield.',
   'pri': 'Pendant affixes guessed (weapon, full-Shield damage, Energy on Shield loss).',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your weapon, so 3 more jades are worth more.']},
  'Unclear scroll names: 合理变招 read as Reasonable Exclusive (enhanced lets you move a level between ascensions); 清醒 read as Terminal Lucidity.'),

 build('li', 'Lu Wu Weapon', 'Weapon', 'BV1nUgz6uEcF',
  ['B', '570k Shield'],
  'Weapon build on LU WU Shield with a huge Shield pool. Aura link: Energized Defence. Flame Dance is also on the sheet.',
  copy('Fire Weapon', 'asc'), 1,
  ['Energy Draining (must)', 'First Strike', 'Counterviolence'],
  ['Deadly Counter', 'Bloody Ammo', 'Fire Enthusiast', 'Merciless Combo', 'Fish or Bear Paw', 'Penetration Bullet', 'Elemental Magazine (enhanced)', 'Hawkeye Sight', 'Against the Flow'],
  ['Demonlore + a 160-round off-hand twin (early)', 'Demonlore + Scalpel (late)'],
  {'pend': LUWU, 'alt': POLE, 'type': 'weapon', 'pick': [0, 3, 4],
   'gems': [['Rapidfire Upgrade', 3], ['CritX', 3], ['Lucky Shot', 2], ['Drain Shot', 1], ['Energy Flow', 1], ['Fire Conversion', 1], ['Level Infusion', 1]],
   'extra': [['Energy Storage', 3]], 'key': ['Drain Shot', 'Energy Flow', 'Fire Conversion'],
   'gnote': '',
   'why': 'LU WU turns excess Shield into auto-tracking shots at 80% weapon damage; Li stacks Shield to feed it.',
   'pri': 'Pendant affixes guessed (weapon, full-Shield damage, Energy on Shield loss).',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your weapon, so 3 more jades are worth more.']},
  'Guessed: the sheet shows no ascensions, so these are from our Fire Weapon build.'),

 build('momo', 'Tempest Orb Starter', 'Weapon', 'BV1HMJW69EyY',
  ['B', '"100+ billion casually" (beginner build, 25k views)'],
  "Hold Tempest's right-click to lock onto more enemies and release at 3 stacks; the twin Tiger Cannon adds an extra explosion. Cast the pendant at full Energy.",
  copy('Tempest Momo', 'asc'), 1,
  ['Counterviolence (must)', 'Overconsumption', 'Field Proficiency'],
  [],
  ['Agile Tempest + Tiger Cannon (twin)'],
  {'pend': POLE, 'type': 'weapon', 'pick': [0, 3, 2],
   'gems': [['Power Boost', 3], ['Energy Storage', 3], ['CritX', 2], ['Energy Recovery', 1], ['Energy Flow', 1], ['Drain Shot', 1], ['Lucky Charge', 1]],
   'extra': [['Lucky Shot', 3]], 'key': ['Power Boost', 'Energy Storage'],
   'gnote': 'CritX is our filler; the sheet lists only 6 jades.',
   'why': 'POLE MONARCH releases the stored Tempest damage; casting at full Energy fires the most orbs.',
   'pri': 'Pendant affixes guessed (weapon, extra orb, fire twice).',
   'bless': ['Demon Soul Surge', 'On the sheet.']},
  'Guessed: the sheet shows no ascensions, so these are from our Tempest Momo build.'),

 build('zx', 'Auto Cards Orb', 'Secondary skill', 'BV1wxHd6JEBb',
  ['B', 'no damage number given'],
  'Orb hits deal cards automatically through the secondary affix. Energy and element jades should be gold.',
  copy('Twisted Fate (Cards)', 'asc'), 2,
  copy('Twisted Fate (Cards)', 'bls'),
  [],
  ['Any crit weapon'],
  {'pend': POLE, 'alt': WIND, 'type': 'sec', 'pick': [1, 3, 2],
   'gems': [['CritX', 3], ['Energy Storage', 3], ['Fire Conversion', 1], ['Level Infusion', 1], ['Lucky Shot', 1], ['Rapidfire Upgrade', 1], ['Spirit Charge', 1], ['Energy Flow', 1]],
   'extra': [['Energy Recovery', 1], ['Spirit Recovery', 2]], 'key': ['Fire Conversion', 'Spirit Charge', 'Energy Flow'],
   'gnote': 'Rapidfire Upgrade is optional.',
   'why': "POLE MONARCH's secondary affix casts the cards from every orb hit.",
   'pri': 'Pendant affixes guessed from the sword Tao sheets (secondary trigger, extra orb, fire twice).',
   'bless': ['Jade Slot Expansion', 'Your damage comes from your secondary skill, so 3 more jades are worth more.']},
  'Guessed: the description lists jades only, so ascensions and blessings are from our Twisted Fate (Cards) build.'),

 build('yoyo', 'Lucky Dragon Farm', 'Season skill', 'BV15S1Gz4Ekr',
  ['B', 'farming build (Copper and Lucky Points)'],
  'Start with the Overdraft Soul Seal and Mana Recovery to stack the blessing to 250 quickly. Gold Corrosion Conversion and Element Resonance are required.',
  copy('Corrosion Staff (draft)', 'asc'), 0,
  copy('Corrosion Staff (draft)', 'bls'),
  [],
  ['Any Corrosion weapon'],
  {'pend': DRAGON, 'type': 'pend', 'pick': [1, 2, 3],
   'gems': [['Energy Storage', 3], ['Power Boost', 3], ['Corrosion Conversion', 1], ['Element Resonance', 1], ['Mana Recovery', 1], ['Energy Flow', 1], ['Energy Recovery', 1], ['Elemental Effect', 1]],
   'extra': [['Elemental Effect', 2], ['Lucky Charge', 1]], 'key': ['Corrosion Conversion', 'Element Resonance'],
   'gnote': 'Energy Flow and Energy Recovery are the jades the official Lucky Dragon guide recommends.',
   'why': 'Lucky Dragon Qian turns Lucky Points into extra Dragon Qians and spells, and Copper Bombs make enemies take +50% damage.',
   'pri': 'Pendant affixes guessed (spells, Copper drops, +50% damage taken).',
   'bless': ['Demon Soul Surge', 'Your pendant skill is the damage, and every jade you inlay adds to it.']},
  'Guessed: the video gives the opener only, so ascensions and blessings are from our Corrosion Staff draft.'),
]
names = {b['n'] for b in NEW}
d['builds'] = [b for b in d['builds'] if b['n'] not in names] + NEW

# Pendant fixes from the Bilibili sheets; the old pendant stays as the alternative.
FIX = {
 'Blade of Bloom': (POLE, [1, 3, 2], "Bilibili's top sword-Tao sheets use POLE MONARCH: its secondary affix fires the secondary skill at 600% on every orb hit."),
 'Twisted Fate (Cards)': (POLE, [1, 3, 2], "The Bilibili auto-cards sheet uses POLE MONARCH: its secondary affix deals cards from every orb hit."),
 'Vigour Immolation Gunner (draft)': (LUWU, [0, 3, 4], 'The Bilibili Cang Jue weapon sheet uses LU WU: excess Shield becomes auto-tracking shots, +40% final damage at full Shield.'),
 'Fierce Charge': (WIND, [0, 2, 4], "Bilibili's top Qian Sui skill build uses WIND GOD: the dash affix deals 600% of the pendant's damage along the path."),
}
for b in d['builds']:
    s = b.get('s8')
    if b['n'] in FIX and s:
        p, pick, why = FIX[b['n']]
        if s['pend'] != p:
            s['alt'], s['pend'], s['pick'], s['why'] = s['pend'], p, pick, why
            if p == POLE and b['m'] != 'Weapon':
                s['bless'] = ['Demon Soul Surge', "Untested: the orb's release is pendant skill damage, so this should multiply what it stores. If it does not, take Jade Slot Expansion."]
    if b['n'] == 'Fire Weapon' and s:
        s['alt'] = LUWU
    if b['n'] in ('Ice Blade True Damage', 'Swords Out', 'Swords Out Spam') and s:
        s['alt'] = POLE
    if b['n'] == 'Smoke Grenade' and 'BV1eaeN6xEG5' not in b['t']:
        b['t'] += ' A Bilibili Reincarnation 8 video (BV1eaeN6xEG5) runs the same build with ICHTHYOSAURUS.'

# Hover text for new names, from the game's own text.
M = {p: v for k, v in t.items() for p in k.split('|')}
inv = {}
for p, v in M.items():
    m = re.match(r'(talent|relic|benediction)_name_(\d+)$', p)
    if m: inv.setdefault(v.strip().lower(), (m.group(1), m.group(2)))
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\s\d+$', '', re.sub(r'\(.*?\)', '', n).strip()).lower())
def desc(n):
    base = re.sub(r'\s*\(.*?\)', '', n).strip().lower()
    if base not in inv: return None
    kind, i = inv[base]
    if kind == 'relic':
        enh = 'enhanced' in n
        x = M.get(f'relic_desc_{i}_2' if enh else f'relic_desc_{i}_1') or M.get(f'relic_desc_{i}_1')
        return clean(x) + (' (Enhanced.)' if enh else '') if x else None
    if kind == 'talent':
        lv = sorted((p for p in M if re.match(rf'talent_desc_{i}(_\d+)?$', p)), key=lambda p: int(p.rsplit('_', 1)[-1]) if p.count('_') > 2 else 0)
        return clean(M[lv[-1]]) + (' (Max level.)' if len(lv) > 1 else '') if lv else None
    x = M.get(f'benediction_desc_{i}')
    return clean(x) if x else None
miss = []
for b in NEW:
    for n in b['asc'] + b['bls'] + b['scr']:
        k = key(n)
        if k and k not in d['desc']:
            x = desc(n)
            if x: d['desc'][k] = x
            else: miss.append(n)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(NEW), 'Bilibili builds; no hover text for:', sorted(set(miss)))
