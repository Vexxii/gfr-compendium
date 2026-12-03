"""Adds official Season 8 facts, player verdicts and new community builds to site/builds.json."""
import json, copy
P = 'C:/dev/GFR Compendium/site/builds.json'
d = json.load(open(P, encoding='utf-8')); B = d['builds']
REN = {'Wind God': 'WIND GOD Tornado', 'Corrosion Orb': 'ICHTHYOSAURUS Corrosion Orb', 'Dragon (Lucky Dragon Qian)': 'Lucky Dragon Qian'}
for b in B:
    s = b['s8']
    s['pend'] = REN.get(s['pend'], s['pend'])
    if s.get('alt'): s['alt'] = REN.get(s['alt'], s['alt'])
    if not s.get('alt'):
        if s['pend'] == 'Monarch Orb' and s.get('type') in ('weapon', 'prim'): s['alt'] = 'GOLEM Laser'
        elif s['pend'].startswith('ICHTHYOSAURUS'): s['alt'] = 'YORUHIME-MARU Jellyfish'

def nb(base, **kw):
    b = copy.deepcopy(B[base]); b.update(kw); b['r'] = 'draft'; b['unv'] = True; b.setdefault('src', 'Discord'); return b

def s8(p, why, pri, alt=None):
    return {'pend': p, 'alt': alt, 'aff': [], 'pri': pri, 'past': [], 'type': 'season', 'why': why, 'ev': 'D'}

new = [
 nb(16, n='Gluttony Leap', m='Primary skill', src='Discord',
    t="A Discord regular's top Season 8 pick (Oct 29): Qing Yan's Leap build plus the Gluttony pendant and Blood Pact, called 'super OP'. Gluttony works up close, which suits Leap.",
    s8=s8('Gluttony', 'Gluttony is a close-range pendant, and Leap keeps you in melee range. A player also reports Gluttony granting invincibility.', 'Build the Leap chain first (Regen Hit 2 + Iron Scud), then add Blood Pact.')),
 nb(64, n='Lu Wu Shield Leaf Spirits', m='Primary skill', src='Discord', asc=['Allies Summon', 'Forest Boon', 'Vitality Surge', 'Spirit Enhancement'], core=0,
    wpn=['Phoenix Roar (Corrosion or Lightning)', 'Fire Tower (or any Fire weapon)'], scr=[],
    t="Discord recipe for Yoyo: take every Leaf Spirit ascension, especially range and HP. Use Lu Wu's pendant with the 'more skill damage the more Shield you have' affix plus the Crystal Shield affix, stack Shield, and put skill-damage jades on the pendant. Add Element Share via a Gemini inscription.",
    s8=s8('Lu Wu (shield)', 'The affix turns Shield into skill damage, and Crystal Shield keeps you alive. Players call Lu Wu weak for raw damage, so this is a defensive pick.', 'Stack max Shield, then skill-damage Soul Jades.')),
 nb(2, n='Jellyfish Elemental Prince', m='Season skill', src='Reddit',
    t="A Reddit post (Jul 31) called the Jellyfish pendant 'completely busted' and said it melts R10 runs on elemental Crown Prince; the jellyfish deal Corrosion damage. Discord players agree it fits almost any build.",
    s8=s8('YORUHIME-MARU Jellyfish', 'Officially a firepower-and-corrosion pendant. Players say it gets energy back from any damage source, so smoke spam keeps it running.', 'Keep smoke and Decay up everywhere and let the jellyfish clean up.', alt='ICHTHYOSAURUS Corrosion Orb')),
 nb(20, n='Jellyfish Chain Lightning', m='Secondary skill', src='Reddit',
    t="The same Reddit post says Lei Luo's secondary 'now deals absurd damage' with the Jellyfish pendant.",
    s8=s8('YORUHIME-MARU Jellyfish', 'Players report the jellyfish refund pendant energy from any damage, and Chain Lightning hits many targets.', 'Spam Chain Lightning; Hyper Current first.', alt='WIND GOD Tornado')),
 nb(59, n='Corrosion Orb Momo', m='Season skill', src='Discord',
    t="A Discord player (Sep 11) found the Ichthyosaurus Corrosion Orb 'basically Prince's ultimate' and 'very broken with Momo', stronger than the Serpent pendant.",
    s8=s8('ICHTHYOSAURUS Corrosion Orb', "The pendant plays like Crown Prince's Smoke Grenade, spreading Decay for Momo's Ink damage. One player said its affix only worked once they had an elemental weapon.", 'Get an elemental weapon early so the pendant affix procs.', alt='ABYSSAL SERPENT Phantom')),
]
B.extend(new)

s = d['s8']
s['name'] = 'Season 8: Myriad Souls'
s['how'] = ("Official (Steam): each Soul Pendant holds an active skill taken from a Great Demon boss, and you pair it with Soul Jades bought from the Soul Pendant Merchant with Soul Sand. "
            "Pendant effects and numbers are only shown in game. Player verdicts below come from Discord and Reddit posts and are unverified.")
s['pend'] = [
 {'n': 'Monarch Orb', 'o': 0, 't': 'Launch pendant (name from players). Players: stores damage above the cap and fires it as true damage that ignores defense types. "Monarch or Golem to break the damage cap." Top pick on Xing Zhe weapon builds.'},
 {'n': 'WIND GOD Tornado', 'o': 1, 't': 'Launch pendant (named in the 6/17 patch). Players: Lei Luo with the secondary-skill affix did 933M pendant damage.'},
 {'n': 'Gluttony', 'o': 0, 't': 'Launch-era (name from players). Close range; players report invincibility. Top pick with Qing Yan Leap + Blood Pact.'},
 {'n': 'Lu Wu (shield)', 'o': 0, 't': 'Launch-era (name from players). Crystal Shield affix and a Shield-to-skill-damage affix. Weak damage, good defense.'},
 {'n': 'GOLEM Laser', 'o': 1, 't': 'Added 7/30. Official: "dominion over lasers". Players: tracking true-damage AoE lasers that break the damage cap.'},
 {'n': 'YORUHIME-MARU Jellyfish', 'o': 1, 't': 'Added 7/30. Official: "firepower and corrosion". Players: "completely busted", fits almost any build, refunds energy from any damage.'},
 {'n': 'ICHTHYOSAURUS Corrosion Orb', 'o': 1, 't': "Added 9/10. Players: Crown Prince's smoke grenade as a pendant; very strong on Momo and elemental heroes."},
 {'n': 'ABYSSAL SERPENT Phantom', 'o': 1, 't': 'Added 9/10. Players: summons extra Starflys; build for auto-cast and recharge from lucky, crit and elemental procs.'},
 {'n': 'Lucky Dragon Qian', 'o': 1, 't': 'Added 10/30. Official: picks up Copper and attacks enemies. Players: "Arcane Box 2.0", luck farms scrolls; pairs with Zi Xiao.'},
]
s['seals'] = [
 ['Fortune', 'Fewer Soul Jades at the merchant, but you get refresh charges and each refresh makes one item free.'],
 ['Overdraft', 'Starting Soul Sand; your first pendant affix and pendant selection pack are upgraded, but you get fewer Soul Jade slots.'],
 ['Artisan', 'Merchant Soul Jades are lower quality, but you can spend Soul Sand to forge and upgrade jades.'],
 ['Tempered', 'Lots of discounted filler items; their bonus grows as you swap them, and swapping (not Soul Sand) charges the jade selection pack.'],
]
s['jades'] = ['Arcane Surge', 'Element Resonance', 'Binding Art', 'Element Expert', 'Weapon Skill', 'Skill Fodder', 'Weapon Fodder', 'Burn Spirit Fusion', 'Health Fodder', 'Movement Speed Fodder', 'Mega Summon', 'Element Surge', 'Shield Padding', 'Element Padding', 'Arcane Echo']
s['gap'] = "Still needed from in-game screenshots: each pendant's real skill text and affixes, the launch Soul Jades, and what every jade does. Players note that pendants with no cast duration cancel Element Expert jades, and that pendant combos are limited by cost."
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B))
