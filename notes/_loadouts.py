"""Gives every Season 8 build a full loadout: its pendant, the 3 affixes to pick (in order) and a 12-slot Soul Jade plan.
Also fixes pendant picks that the official text rules out (see FIXES in the printout)."""
import json, shutil
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
shutil.copy(P, R + 'notes/_builds.backup10.json')
d = json.load(open(P, encoding='utf-8'))
PEND = {p['n']: p for p in d['s8']['pend']}
EQ = {j['n']: j['eq'] for j in d['s8']['jadelist']}

POLE, WIND, GLUT, LUWU, GOLEM, JELLY, CORR, SERP, DRAG = (
    'POLE MONARCH Orb', 'WIND GOD Tornado', "GLUTTONY'S Devour", 'LU WU Shield', 'GOLEM Laser',
    'YORUHIME-MARU Jellyfish', 'ICHTHYOSAURUS Corrosion Orb', 'ABYSSAL SERPENT Phantom', 'Lucky Dragon Qian')

# 12-slot jade plans. Counts respect each jade's Equippable limit.
G = {
 'w_crit': [('CritX', 3), ('Firepower Upgrade', 3), ('Lucky Shot', 2), ('Soul Weapon Critical', 1), ('Weakness Reveal', 1), ('Lucky Charge', 1), ('Auto Cast', 1)],
 'w_rof': [('Firepower Upgrade', 3), ('CritX', 3), ('Rapidfire Upgrade', 2), ('Reserve Ammo', 1), ('Soul Weapon Critical', 1), ('Lucky Charge', 1), ('Auto Cast', 1)],
 'w_golem': [('Energy Storage', 3), ('Firepower Upgrade', 3), ('Level Infusion', 2), ('Weakness Reveal', 1), ('Charged Shot', 1), ('Reserve Ammo', 1), ('Auto Cast', 1)],
 'w_skill': [('Weapon Skill', 3), ('Weapon Recharge', 3), ('Quick Charge', 3), ('Firepower Upgrade', 2), ('Energy Storage', 1)],
 'w_jelly': [('Firepower Upgrade', 3), ('Rapidfire Upgrade', 3), ('CritX', 2), ('Reserve Ammo', 1), ('Energy Recovery', 1), ('Focus Regeneration', 1), ('Fire Conversion', 1)],
 'prim': [('Arcane Surge', 3), ('Spirit Boost', 3), ('Mana Reserve', 2), ('Soul Power Haste', 1), ('Mana Haste', 1), ('Mana Focus', 1), ('Mana Charge', 1)],
 'prim_summon': [('Arcane Surge', 3), ('Spirit Boost', 3), ('Mana Reserve', 2), ('Mega Summon', 1), ('Mana Haste', 1), ('Soul Power Haste', 1), ('Mana Charge', 1)],
 'sec': [('Spirit Reserve', 3), ('Spirit Recovery', 3), ('Spirit Boost', 2), ('Soul Flow', 1), ('Soul Echo', 1), ('Spirit Cascade', 1), ('Focus Regeneration', 1)],
 'elem_sec': [('Elemental Effect', 3), ('Spirit Reserve', 3), ('Spirit Boost', 2), ('Element Surge', 1), ('Element Resonance', 1), ('Soul Flow', 1), ('Soul Echo', 1)],
 'elem_wpn': [('Elemental Effect', 3), ('Firepower Upgrade', 3), ('Rapidfire Upgrade', 2), ('Element Expert', 2), ('Element Surge', 1), ('Energy Recovery', 1)],
 'elem_prim': [('Elemental Effect', 3), ('Arcane Surge', 3), ('Spirit Boost', 2), ('Element Surge', 1), ('Element Resonance', 1), ('Mana Haste', 1), ('Mana Charge', 1)],
 'elem_pend': [('Elemental Effect', 3), ('Power Boost', 3), ('Energy Storage', 2), ('Element Expert', 2), ('Element Surge', 1), ('Energy Flow', 1)],
 'pend_pole': [('Energy Storage', 3), ('Power Boost', 3), ('CritX', 3), ('Lucky Charge', 1), ('Energy Flow', 1), ('Auto Cast', 1)],
 'def_hp': [('Life Bloom', 3), ('Health Fodder', 3), ('Energy Storage', 3), ('Power Boost', 2), ('Energy Recovery', 1)],
 'blood': [('Blood Pact', 1), ('Life Bloom', 3), ('Energy Storage', 3), ('Power Boost', 3), ('Mana Charge', 1), ('Energy Recovery', 1)],
 'leap': [('Life Bloom', 3), ('Arcane Surge', 3), ('Spirit Boost', 3), ('Blood Pact', 1), ('Mana Charge', 1), ('Mana Haste', 1)],
 'shield': [('Energy Shield', 3), ('Arcane Surge', 3), ('Spirit Boost', 3), ('Shield Padding', 2), ('Mega Summon', 1)],
 'luck': [('Energy Storage', 3), ('Power Boost', 3), ('Lucky Shot', 3), ('Arcane Echo', 1), ('Energy Recovery', 1), ('Auto Cast', 1)],
 'oppressor': [('Blood Pact', 1), ('Energy Shield', 3), ('Life Bloom', 3), ('Arcane Surge', 3), ('Mana Charge', 1), ('Energy Recovery', 1)],
 'sec_jelly': [('Spirit Reserve', 3), ('Spirit Recovery', 3), ('Spirit Boost', 2), ('Soul Flow', 1), ('Soul Echo', 1), ('Spirit Charge', 1), ('Lightning Conversion', 1)],
}
for k, v in G.items():
    assert sum(n for _, n in v) == 12, k
    for j, n in v:
        assert j in EQ and n <= EQ[j], (k, j, n)

# Category: pendant, affix indices (build-type first), jade plan, alt, why, priority.
C = {
 'w_pole': (POLE, [0, 2, 6], 'w_crit', 'GOLEM Laser',
   'POLE MONARCH Orb stores all of your critical damage (and 30% of non-crit weapon damage) and fires it back as true damage; players say it breaks the damage cap.',
   'Push crit rate, CritX and Lucky Shot until most hits crit. Each crit also gives 2 Energy, the orb\'s only energy source (it has no natural restore).'),
 'w_golem': (GOLEM, [0, 3, 5], 'w_golem', POLE,
   'Explosions cannot crit, so POLE MONARCH Orb would store only 30% of their damage. GOLEM Laser\'s weapon affix makes your next shots on a pinged enemy deal 250% true damage, and every launcher shell is one big shot.',
   'Get Energy Storage early: each 30 max Energy adds a laser, and each laser adds one more 250% true-damage shot.'),
 'w_serp': (SERP, [0, 3, 5], 'w_skill', POLE,
   "ABYSSAL SERPENT Phantom's weapon affix fires an extra true-damage homing projectile per stack whenever you deal Weapon Skill damage, and the pendant refunds 5 Energy per 10 Weapon Skill resources spent.",
   'Stack Weapon Skill resource jades so the skill comes back fast; more coordinated attacks mean more stacks per cast.'),
 'prim': (JELLY, [1, 4, 6], 'prim', GOLEM,
   'POLE MONARCH Orb only stores critical damage and non-crit weapon damage, so primary-skill hits barely charge it. The Jellyfish primary-skill affix turns your primary-skill damage into Jellyfish Corrosion that pops as true damage, and its Rare affix repeats the skill 3 times on detonated enemies.',
   'Build primary-skill damage and cooldown first. Fight inside the jellyfish zone so enemies take a detonation before your skill lands.'),
 'sec': (WIND, [1, 2, 4], 'sec', POLE, None,
   'Stack secondary capacity and refunds so you can spam the secondary. Spirit Reserve also feeds the affix that speeds up Tornado hits.'),
 'elem_sec': (CORR, [1, 2, 5], 'elem_sec', WIND, None,
   'Keep all three elements on targets. The secondary-skill affix grows the next orb and makes enemies in the ring take 3 extra secondary-skill hits.'),
 'elem_wpn': (CORR, [0, 6, 4], 'elem_wpn', POLE,
   'The weapon affix drops Elemental Rings that slow enemies by 60%, and the slow affix turns that into +60% damage taken.',
   'Use a high fire-rate elemental weapon so the 0.2s orb trigger fires constantly; Energy is spent per orb, so keep refunds up.'),
 'elem_prim': (CORR, [2, 3, 5], 'elem_prim', JELLY, None,
   'Corrosion Orb has no primary-skill affix, so this takes the pendant-damage line: the ring deals 600% pendant damage while your skill spreads elements. If skill damage matters more, switch to the Jellyfish and its primary-skill affix.'),
 'elem_pend': (CORR, [2, 3, 5], 'elem_pend', JELLY, None,
   'Take the pendant-damage affix: rings deal 600% pendant damage and every extra 5 Energy adds an orb.'),
 'luck': (DRAG, [2, 1, 3], 'luck', None, None,
   'Take the loot affix first for the end-of-level prize draw, then the spell affix. The extra-explosion affix appears only at Legendary.'),
}

# Build name -> category (default is by build type), plus per-build overrides.
CAT = {
 'Explosive Weapon': 'w_golem', 'Counterviolence Explosive': 'w_golem', 'Launcher Soul Strike': 'w_golem', 'Want Them All Shrieker': 'w_golem',
 'Weapon Skill': 'w_serp', 'Tempest Momo': 'w_serp',
 'Atomic Bomb': 'sec', 'Fatal Bloom': 'sec', 'Endless Frozen Explosion': 'sec',
 'Pyrodominance': 'elem_sec', 'Smoke Grenade': 'elem_sec', 'Painkiller': 'elem_sec',
 'Miasma Spam': 'elem_wpn', 'Fire Weapon': 'elem_wpn',
 'Stunlock': 'elem_prim', 'Spiritual Flame': 'elem_prim', 'Corrosion Staff (draft)': 'elem_prim', 'Forest Spirit Swarm (draft)': 'elem_prim',
 'Support': 'elem_pend', 'Enhanced Scroll': 'luck', 'Dragon Pendant Scroll Control': 'luck',
}
ROF = {'Energy Draining', 'R10 High-RoF Tao', 'Hail of Bullets', 'Strive to Survive', 'Dual-Wield', 'Unkillable Infinite Dual-Wield',
       'Rapid Sniper', 'Warlike Blade', 'Libra Warrior'}
MELEE_ALT = {'qy', 'qs', 'cj'}

# Builds whose pendant is the point of the build, or that need their own loadout.
OWN = {
 'POLE MONARCH Orb Pendant': dict(pend=POLE, pick=[2, 3, 6], g='pend_pole', alt=GOLEM,
   pri='Every 30 max Energy fires one more orb, so stack Energy Storage. Crits fill the orb, so keep CritX too.'),
 'Wind God Pendant Secondary Spam': dict(pend=WIND, pick=[1, 2, 4], g='sec', alt=None),
 'Corrosion Orb Pendant': dict(pend=CORR, pick=[2, 3, 5], g='elem_pend', alt=JELLY),
 'Gluttony Leap': dict(pend=GLUT, pick=[1, 3, 6], g='leap', alt=None),
 'Lu Wu Shield Leaf Spirits': dict(pend=LUWU, pick=[1, 3, 6], g='shield', alt=None),
 'Jellyfish Elemental Prince': dict(pend=JELLY, pick=[2, 6, 5], g='elem_pend', alt=CORR),
 'Jellyfish Chain Lightning': dict(pend=JELLY, pick=[2, 6, 5], g='sec_jelly', alt=WIND,
   pri='The Jellyfish has no secondary-skill affix, so take the pendant-damage line: chain hits keep enemies imprisoned and the jellyfish hits every imprisoned enemy within 20m.'),
 'Corrosion Orb Momo': dict(pend=CORR, pick=[0, 6, 4], g='elem_wpn', alt=SERP),
 'Golem Laser Weak Spot': dict(pend=GOLEM, pick=[0, 3, 5], g='w_golem', alt=POLE),
 'Jellyfish Iron Wing': dict(pend=JELLY, pick=[1, 4, 3], g='prim_summon', alt=None,
   pri='Build Iron Wing first. The primary-skill affix limits you to 1 jellyfish, so take the affix that heals it.'),
 'Ember Tide': dict(pend=JELLY, pick=[0, 6, 5], g='w_jelly', alt=None,
   pri='The weapon affix fires a 200% weapon-damage shell once per detonation, and the detonation-speed affix doubles how often that happens.'),
 'High Health': dict(pend=GLUT, pick=[2, 3, 6], g='def_hp', alt=LUWU,
   why="GLUTTONY'S Devour heals from its damage, turns overhealing into temporary max HP, and its pendant-damage affix fires projectiles that grow with max HP.",
   pri='Stack max HP; every 20 HP healed during the skill fires a projectile.'),
 'Durable Leap': dict(pend=GLUT, pick=[1, 3, 6], g='def_hp', alt=LUWU,
   why="GLUTTONY'S Devour heals from its damage and refunds 12 Energy after each Leap, so it suits a tanky Leap build.",
   pri='Once you are tanky enough, swap Health Fodder for Arcane Surge and Spirit Boost.'),
}

IFR = "Inner Force Recovery (up to 3) refills this hero's skill resource; swap it in for the weakest jade if the build runs dry."
NOTE = {h: IFR for h in ('li', 'momo', 'cj', 'tao', 'xz', 'qs')}
GNOTE = {
 'elem_sec': 'If the skill deals non-elemental damage, add the Fire, Corrosion or Lightning Conversion jade (1 max) for your weapon element.',
 'elem_prim': 'If the skill deals non-elemental damage, add the Conversion jade that matches your weapon element.',
 'prim_summon': 'Mega Summon scales with every jade equipped, so slot it early.',
 'shield': 'Mega Summon buffs the Leaf Spirits (summons) for every jade equipped.',
 'leap': 'Blood Pact is the Soul Jade players pair with Gluttony Leap.',
 'luck': 'Arcane Echo adds damage per Occult Scroll owned, three times as much for Enhanced Scrolls.',
 'w_golem': 'Energy Storage adds lasers, and lasers add true-damage shots.',
}

import collections
cnt_why = collections.Counter(b['s8']['why'] for b in d['builds'] if b.get('s8'))
cnt_pri = collections.Counter(b['s8']['pri'] for b in d['builds'] if b.get('s8'))
MOVED_WHY = {
 'sec': "Secondary-skill hits don't crit, so POLE MONARCH Orb would barely charge. WIND GOD's secondary-skill affix fires the secondary at the nearest enemy every 0.2s once its stacks fill.",
}
fixes = []
for b in d['builds']:
    s = b.get('s8')
    if not s:
        continue
    old = s['pend']
    if b['n'] in OWN:
        o = OWN[b['n']]
        pend, pick, g, alt = o['pend'], o['pick'], o['g'], o['alt']
        why, pri = o.get('why', s['why']), o.get('pri', s['pri'])
    else:
        cat = CAT.get(b['n']) or {'Weapon': 'w_pole', 'Primary skill': 'prim', 'Secondary skill': 'sec'}[b['m']]
        pend, pick, g, alt, why, pri = C[cat]
        if cat == 'w_pole' and b['n'] in ROF:
            g = 'w_rof'
        if cat == 'prim' and b['h'] in MELEE_ALT:
            alt = GLUT
        if b['n'] == 'Falling Star (Curse Stack)':
            alt = DRAG
        if b['n'] in ('Weapon Boosting (Qi)', 'Qi Shotgun (1-mag)'):
            alt = DRAG
        if cat == 'elem_sec' and b['n'] == 'Smoke Grenade':
            alt = WIND
        # Keep the old text only when it was written for this build and the pendant did not change.
        if why is None:
            why = s['why'] if old == pend else MOVED_WHY[cat]
        if old == pend and cnt_why[s['why']] == 1:
            why = s['why'].replace('POLE MONARCH Orb for damage', 'POLE MONARCH Orb turns crits into true damage')
        if old == pend and cnt_pri[s['pri']] == 1:
            pri = s['pri']
    s['pend'], s['alt'], s['pick'], s['why'], s['pri'] = pend, alt, pick, why, pri
    s['gems'] = [list(x) for x in G[g]]
    s['gnote'] = ' '.join(x for x in (GNOTE.get(g), NOTE.get(b['h']) if g not in ('luck', 'def_hp') else None) if x)
    s['type'] = {'weapon': 'weapon', 'prim': 'prim', 'sec': 'sec', 'pend': 'pend', 'luck': 'luck'}[PEND[pend]['aff'][pick[0]]['t']]
    s.pop('aff', None)
    if old != pend:
        fixes.append(f"{b['h']}/{b['n']}: {old} -> {pend}")
    for i in pick:
        assert i < len(PEND[pend]['aff']), (b['n'], i)

d['s8']['loadout'] = ('Each run you pick up to 3 affixes for your pendant (a boss kill gives one more pick or swap) and inlay up to 12 Soul Jades. '
                      'A Normal pendant only offers build-type affixes (weapon, primary, secondary, pendant damage), so pick 1 is always one of those; you can take two build-type affixes on one pendant. The plain affixes unlock at Rare. '
                      'Fodder and Padding jades have no limit and leave a permanent bonus when switched out, so use them to fill early slots, then replace them with the plan below.')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(fixes), 'pendant changes:'); print('\n'.join(fixes))

# Text fixes that follow from the official pendant text.
d = json.load(open(P, encoding='utf-8'))
UNL = 'S5 Notch→Unleashed talisman + Unleashed Power gem (same store-overflow-as-true-damage idea)'
for b in d['builds']:
    s = b.get('s8')
    if not s:
        continue
    if UNL in s['past']:
        if s['pend'] == POLE:
            s['past'][s['past'].index(UNL)] = 'S5 Notch→Unleashed talisman + Unleashed Power gem (same store-damage, release-as-true-damage idea)'
        else:
            s['past'].remove(UNL)
    if b['n'] == 'POLE MONARCH Orb Pendant':
        s['why'] = 'The build is the orb: Xing Zhe crits constantly, POLE MONARCH Orb stores every crit, and each orb releases it as true damage (players report 2B to 10B per cast).'
    if b['n'] == 'Corrosion Orb Pendant':
        s['pri'] = s['pri'].replace(' Use POLE MONARCH Orb instead once you hit the damage cap.', '')
    if b['n'] == 'Golem Laser Weak Spot':
        s['pri'] = 'Get the Weak Spot chain first, then the Auto Cast Soul Jade; players call Golem a meme without auto-cast. Energy Storage adds lasers, and each laser adds a 250% true-damage shot.'
    if s['pend'] == DRAG:
        s['pri'] = 'Take the loot affix first for the end-of-level prize draw, then the spell affix. The extra-explosion affix appears only at Legendary; the Overdraft Soul Seal makes affixes Legendary from the start.'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('text fixes done')

# Theorycraft: a build around the Blood Pact Soul Jade (HP drain for Final DMG).
d = json.load(open(P, encoding='utf-8'))
d['builds'] = [b for b in d['builds'] if b['n'] != 'Blood Pact Devourer']
d['builds'].append({
 'h': 'ab', 'n': 'Blood Pact Devourer', 'm': 'Season skill', 'r': 'draft', 'src': 'Claude', 'unv': True, 'only': 8, 'core': 3,
 'asc': ['Survival Instinct', 'Battle-Tested', 'Close Call', 'Ammo Expert', 'Twin Gunner (with ammo sustain)', 'Golden Comeback'],
 'wpn': ['Big Hippo', 'Cavalry'],
 'scr': ['Sanguine Relic', 'Spirit Feline', 'Arms Dealer', 'Merciless Combo'],
 'bls': ['Battle Scarred', 'Weapon Genius'],
 'ascnote': 'Avoid the Life Power blessing: it removes 2% Weapon DMG per HP lost, so every Blood Pact drain wipes it.',
 't': ("Claude's theorycraft, untested. Blood Pact drains 50% of your HP every 30 Energy restored and gives +4.5% Final DMG per 100 HP drained, "
       "so it scales with max HP, and Ao Bai has the biggest HP pool. GLUTTONY'S Devour closes the loop: its pendant-damage affix fires a projectile "
       "for every 20 HP you heal during the skill, each +4% damage per 50 max HP. Blood Pact empties the bar, and Sanguine Relic, Survival Instinct "
       "and the pendant's own lifesteal refill it as a stream of projectiles."),
 's8': {
  'pend': GLUT, 'alt': None, 'type': 'pend', 'ev': 'I', 'pick': [2, 4, 3],
  'gems': [list(x) for x in G['blood']],
  'gnote': ('Blood Pact (1 max) is the engine. Life Bloom scales with max Energy, so Energy Storage doubles it. '
            'Use Health Fodder as early filler, then swap it out for the permanent +12 Max HP each time.'),
  'why': ("Blood Pact needs Energy restored and HP to burn; GLUTTONY'S Devour gives both. Its Rare affix triples Energy recovery outside the skill, "
          "so you trigger Blood Pact far more often, and its pendant-damage affix turns all the healing back into damage."),
  'pri': ('Order: max HP first (Survival Instinct, Sanguine Relic, Life Bloom), then Blood Pact, then Energy sources. '
          'Test early whether the drain is 50% of current or max HP, whether repeat drains stack the buff, and whether the Close Call immunity triggers on each drain.'),
  'past': ['S4 Ethereal Feline link (max 25% HP per hit)'],
 },
})
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
d['s8']['rarity'] = d['s8']['rarity'].replace('Normal offers only the build-type affixes (weapon, primary, secondary, pendant damage).', 'Normal offers only the build-type affixes (weapon, primary, secondary, pendant damage), and two of them can be taken together.')
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added Blood Pact Devourer')

# Theorycraft: Qing Yan's Oppressor blessing fed by Blood Pact HP swings.
d = json.load(open(P, encoding='utf-8'))
d['builds'] = [b for b in d['builds'] if b['n'] != 'Oppressor Blood Pact Leap']
d['builds'].append({
 'h': 'qy', 'n': 'Oppressor Blood Pact Leap', 'm': 'Primary skill', 'r': 'draft', 'src': 'Claude', 'unv': True, 'only': 8, 'core': 2,
 'asc': ['Regen Hit 2', 'Iron Scud', 'Last Stand', 'Steel Armor', 'Nova Shockwave', 'Gigantic Explosion'],
 'wpn': ['Any shotgun or multi-hit weapon (Sunder, Crimson Firescale)'],
 'scr': ['Fight for Immortality (enhanced)', 'Sanguine Relic'],
 'bls': ['Oppressor (must)', 'All or Nothing'],
 'ascnote': 'Avoid the Life Power blessing (every Blood Pact drain wipes it) and Flesh and Bones (it turns your Armor into HP).',
 't': ("Claude's theorycraft, untested. Oppressor turns every HP change in the last 10s into extra Max Armor, and every Armor change into the same % of weapon and skill damage. "
       "Blood Pact drains 50% HP every 30 Energy restored, GLUTTONY'S Devour heals it back, Regen Hit refills Armor on each Leap and All or Nothing empties it, "
       "so both bars swing constantly. Blood Pact's own bonus is small on Qing Yan's HP; here it is mainly an Oppressor trigger."),
 's8': {
  'pend': GLUT, 'alt': None, 'type': 'prim', 'ev': 'I', 'pick': [1, 4, 3],
  'gems': [list(x) for x in G['oppressor']],
  'gnote': ('Blood Pact makes the HP swings; Energy Shield and Life Bloom raise max Armor and HP, which raises how big each swing (and the Oppressor bonus) can get. '
            'If a Blood Shield jade ever shows up (in the game files, not in the Logbook), take it: it turns the HP lost into Armor.'),
  'why': ("GLUTTONY'S Devour restores Energy fast (more Blood Pact drains) and heals off its own damage (more HP swings), and it is a close-range pendant that suits Leap."),
  'pri': ('Order: Regen Hit 2 and Iron Scud first, then Oppressor, then Blood Pact. The test: with Oppressor, Regen Hit 2 and Blood Pact equipped, watch the Oppressor buff when Blood Pact fires. '
          'If the weapon and skill damage bonus reaches the hundreds of %, the build works; if it stays in the tens, drop it.'),
  'past': ['Infinite HP Oppressor (archived, patched Nov 2023): same HP-to-Armor loop'],
 },
})
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
t = json.load(open(R + 'notes/gametext.json', encoding='utf-8'))
gt = lambda k: next(v for kk, v in t.items() if k in kk.split('|'))
d['desc']['oppressor'] = gt('benediction_desc_13514')
d['desc']['laststand'] = gt('talent_desc_2224_3') + ' (Max level.)'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added Oppressor Blood Pact Leap')
