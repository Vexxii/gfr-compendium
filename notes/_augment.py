"""Adds Season 8 focus, icon map, and past-season data to site/builds.json."""
import json
P = 'C:/dev/GFR Compendium/site/'
d = json.load(open(P + 'builds.json', encoding='utf-8'))
d['icons'] = json.load(open(P + 'icons.json'))
d['updated'] = '2026-12-02'

SEC = {15, 16, 19, 20, 24, 28, 29, 43, 44, 45, 56, 59, 64, 67}
ELEM = {0, 1, 2, 4, 5, 24, 40, 41, 42, 63, 69}
PRIM = {3, 10, 30, 31, 32, 33, 49, 50, 51, 52, 53, 54, 57, 60, 62, 71}
LUCK = {47, 70}
DEF = {9, 12}

A = {
 'weapon': dict(pend='Monarch Orb', aff=['True-damage affixes', 'Extra orb shots', 'Auto-cast'],
   pri='Push weapon damage, crit and lucky shot until single hits reach the damage cap. Every capped hit charges the Monarch Orb, which releases the overflow as uncapped true damage.',
   past=['S5 Notch→Unleashed talisman + Unleashed Power gem (same store-overflow-as-true-damage idea)',
         'S1 Thunderous Arcanum (stored excess damage, released as uncapped true damage)',
         'S6 Critical + Quick Reload + Burst Shot dice; S4 Critical Eye / Shadow Strike links']),
 'sec': dict(pend='Wind God', aff=['Secondary-skill affix'],
   pri='Stack secondary capacity and refunds so you can spam the secondary; it feeds Wind God. Discord reported 933M pendant damage with this on Lei Luo.',
   past=['S5 Spirit talisman + Spirit Surge / Spiritual Arcane / Infinite Spirit gems',
         'S4 Swift Adaption core + Dual Spells; S3 Archer legendary (casts your secondary)',
         'S6 Spirit Storm + Celestial Broken + Fair Trade dice']),
 'elem': dict(pend='Corrosion Orb', aff=['Elemental / skill-damage affixes'],
   pri='Keep all three elements on targets and convert skill damage to an element. Discord calls Corrosion Orb "a second smoke grenade" on Crown Prince. Use Monarch Orb instead once you hit the damage cap.',
   past=['S4 Elemental Codex at 6 scrolls (+45% total vs 3 elements)',
         'S6 Element Mastery dice (+50% elemental damage cap) + Element Surge',
         'S1 Elemental Fusion; S5 Element Arcana + Elemental Boost gems']),
 'prim': dict(pend='Monarch Orb', aff=['True-damage affixes', 'Auto-cast'],
   pri='Front-load primary-skill burst and cooldown resets. Huge primary hits overflow the cap and charge the orb.',
   past=['S3 Mage legendary (+50% per pet spell, up to +500%, doubled by Blood Purity)',
         'S4 Arcane Study at 6 scrolls; S6 Extra Energy + Quickcast + Mana Charge dice',
         'S5 Power Strike / Cooldown Reduction gems on a Loop talisman']),
 'luck': dict(pend='Dragon (Lucky Dragon Qian)', aff=['Luck / scroll affixes'],
   pri='Pump luck to pull extra scrolls from the Dragon pendant. If the grand prize misses, keep stacking its damage. Pair with Zi Xiao for scroll control.',
   past=['S5 Dragon Oiam→Qian talisman + Coin Boost (copper scaling)', 'S6 Arcane Box + Bounty Magic dice']),
 'def': dict(pend='Monarch Orb', aff=['Defensive affixes'],
   pri="At R10 the only reliable defense is dash and weapon-swap i-frames plus a max-damage-per-hit cap (Spirit Feline). Still take Monarch Orb for kill speed.",
   past=['S4 Ethereal Feline link (max 25% HP per hit)', 'S6 Crystal Shield + Melee Master dice']),
}
OVR = {
 65: dict(pri='Top Discord pick for Season 8. Xing Zhe reaches the damage cap fastest, so the orb charges quickly; one cast can deal 2B-10B. Build weapon damage, then full crit and lucky shot.'),
 66: dict(pri='The Qi build: each shot spends Qi, and max Qi gives +70 weapon levels. Use Hell or Wild Hunt with Gemini 1-mag reload-luck stacking, then add Monarch Orb on top.',
          past=['S2 Hound hero core (Xing Zhe): +1 temporary weapon level per Hound hit',
                'S6 Burst Shot + Quick Reload dice (+100% lucky after reload)', 'S5 Wild talisman + Burst Shot gem']),
 73: dict(pri='High rate of fire with infinite ammo. Season ammo items help: soul weapon crit refills the magazine, and ammo recovery refills reserve.'),
 74: dict(pend='Monarch Orb', pri='Discord calls Tempest "broken" on Momo. Weapon-skill damage overflows into the orb.'),
}

def arche(i, b):
    if i in LUCK: return 'luck'
    if i in DEF: return 'def'
    if i in SEC: return 'sec'
    if i in ELEM: return 'elem'
    if i in PRIM: return 'prim'
    return 'weapon'

for i, b in enumerate(d['builds']):
    a = arche(i, b)
    s = dict(A[a]); s['type'] = a
    if b.get('pend'):
        s['pend'] = b['pend'][0].replace(' spirit pendant', '')
    s.update(OVR.get(i, {}))
    b['s8'] = s
    b.pop('pend', None)

# Yoyo drafts: real ascensions now that the wiki lists them
d['builds'][63]['asc'] = ['Mana Convert', 'New Dawn', 'Energy Recall', 'Deep Corrosion', 'Thornfield', 'Forest Domain']
d['builds'][64]['asc'] = ['Vernal Emergence', 'Allies Summon', 'Vitality Surge', 'Spirit Enhancement', 'Lush Foliage', 'Forest Boon', 'Parasite Mastery']

d['s8'] = {
 'name': 'Season 8: Soul Pendants (current)',
 'how': 'Every season reworks the same idea: a slot system that stores or multiplies damage, plus 3 season blessings. Season 8 uses Spirit Pendants, Soul Jades and Soul Seals. Most past "broken" builds carry over by swapping in the pendant that plays the same role.',
 'pend': [
   {'n': 'Monarch Orb', 'r': 'broken', 't': 'Stores damage above the cap and releases it as true damage. Discord: "better at every aspect" than the others, and it reaches 2B-10B on Xing Zhe. Default pick for weapon and burst builds.'},
   {'n': 'Wind God', 'r': 'strong', 't': 'Use with the secondary-skill affix on secondary-spam heroes (933M reported on Lei Luo).'},
   {'n': 'Corrosion Orb', 'r': 'strong', 't': '"Quite busted" on elemental heroes; plays like a second smoke grenade on Crown Prince.'},
   {'n': 'Dragon (Lucky Dragon Qian)', 'r': 'ok', 't': 'Newest. Luck farms scrolls, and a missed grand prize still stacks damage. Pairs with Zi Xiao and with Xing Zhe\'s Qi weapon-level build.'},
 ],
 'gap': "The wiki has no Season 7 or 8 pages. I don't have the Soul Jade or Soul Seal lists or the pendant numbers; screenshots from the game would let me fill them in.",
}
d['seasons'] = [
 {'n': 'S6 Fortune\'s Roll', 'mech': 'Dice (3-6 slots, roll 1-18)', 'top': ['Burst Shot + Quick Reload + Critical dice (1-mag)', 'Spirit Strike: skill damage → weapon true damage', 'Element Mastery raises elemental cap +50%', 'Lethal Dice + Fortune Meteor'], 'now': 'Burst and 1-mag ideas carry over to the Monarch Orb weapon builds.'},
 {'n': 'S5 Arcane Talisman', 'mech': 'Talismans + Conditions + Power Gems', 'top': ['Notch→Unleashed: overflow stored as true damage', 'Loop talisman (no conditions, 0.1s CD) + Power Surge', 'Spirit talisman + Spirit Surge for secondary spam', 'Copy Power / Copy Magic gem doubling'], 'now': 'Unleashed is the ancestor of Monarch Orb, and Spirit Surge plays the role Wind God does now.'},
 {'n': 'S4 Star Link', 'mech': 'Scroll set links (core 2/4/6)', 'top': ['Shadow Strike 6: up to +500% total damage on burst', 'Elemental Codex 6: +45% vs 3 elements', 'Ethereal Feline: max 25% HP per hit', 'More is Better: +20% damage per active link'], 'now': 'Ethereal Feline is the same damage-cap defense used at R10 today.'},
 {'n': 'S3 Demon Vanquishment', 'mech': 'Demon Spirit pets with affixes', 'top': ['Mage legendary + Blood Purity: up to +1000% primary', 'Archer legendary: pet casts your secondary', 'Guardian: 35% crit / +100% crit damage'], 'now': 'Primary-skill nukes map to the Monarch Orb primary builds.'},
 {'n': 'S2 Destiny Mechanism', 'mech': 'Datura / Hound / Matrix + Almighty Cores', 'top': ['Hound Stars Chaser: a second gun that triggers inscriptions', 'Xing Zhe Hound core: +1 weapon level per hit', 'Datura Overflowing Fragrance: max-HP true damage'], 'now': 'Weapon-level stacking is now done by the Dragon pendant\'s weapon-level bonus on Xing Zhe.'},
 {'n': 'S1 Arcane Ascensions', 'mech': 'A special scroll plus Arcane Jades', 'top': ['Thunderous Arcanum: stored uncapped true damage', 'Elemental Fusion: +120% per element', 'Thorn Mastery: spines cast your secondary'], 'now': 'The first "store the overflow" mechanic, and the same core as Monarch Orb.'},
]
json.dump(d, open(P + 'builds.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(d['builds']), len(d['icons']))
