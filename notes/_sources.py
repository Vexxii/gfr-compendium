"""Run after _bilibili.py, before _modes.py. Applies findings from the YouTube and Steam guides read 2026-12-03
(notes/other-sources-season8.md)."""
import json
R = 'C:/dev/GFR Compendium/'
P = R + 'site/builds.json'
d = json.load(open(P, encoding='utf-8'))
n = {'golem': 0, 'orb': 0}
for b in d['builds']:
    s = b.get('s8') or {}
    # GOLEM Laser: official guide's affix order and top jade.
    if s.get('pend') == 'GOLEM Laser' and s.get('pick') == [0, 3, 5]:
        s['pick'] = [0, 6, 3]
        s['gems'] = [['Ricochet Shot', 1] if g == 'Charged Shot' else [g, c] for g, c in s['gems']]
        s['key'] = ['Ricochet Shot'] + [k for k in s['key'] if k != 'Ricochet Shot']
        s['gnote'] = (s.get('gnote', '') + ' The official GOLEM guide picks Ricochet Shot first and takes the weapon, Energy-on-kill and extra-laser affixes, in that order.').strip()
        n['golem'] += 1
    # ICHTHYOSAURUS Corrosion Orb pendant builds: official guide's jades.
    if s.get('pend') == 'ICHTHYOSAURUS Corrosion Orb' and s.get('type') == 'pend' and dict(s['gems']).get('Power Boost'):
        s['gems'] = [['Elemental Effect', 3], ['Power Boost', 3], ['Energy Storage', 2], ['Element Expert', 1], ['Focus Regeneration', 1], ['Element Resonance', 1], ['Energy Flow', 1]]
        s['extra'] = [['Energy Storage', 1], ['Energy Recovery', 1], ['Element Surge', 1]]
        s['key'] = ['Focus Regeneration', 'Energy Flow', 'Element Resonance']
        s['gnote'] = 'From the official Corrosion Orb guide: Focus Regeneration first, then Energy Flow (refunds the throw) and Element Resonance (the orb shares every element\'s counter effect). Save Energy and throw one big orb.'
        n['orb'] += 1
    if b['n'] == 'Frost Burial Reset' and s:
        s['gnote'] = (s.get('gnote', '') + ' A Season 8 video runs this on GOLEM Laser (the alternative) with Mana Reserve and Energy Storage for extra ultimates.').strip()
    if b['n'] == 'Powerful Weapon (Sniper)':
        for a in ['Super Charge', 'Lightning from Void', 'Lightning Governor']:
            if a not in b['asc']: b['asc'].append(a)
        b['ascnote'] = ("A Lei Luo main's R10 guide calls these 7 must-haves; Super Charge with Lightning from Void is the main survival tool. "
                        "It rates Voltage Surge, Fulminous Zap, Eye of the Storm and Shadow Knight low for snipers. Best sniper: Bloody Drill (bleed spreads on crit).")
# One scroll per entry, so each gets its icon and hover text: "A + B" -> A, B; "Enh. X" -> "X (enhanced)".
import re
for b in d['builds']:
    out = []
    for x in b.get('scr', []):
        x = re.sub(r'^Enh\.\s*(.+)$', r'\1 (enhanced)', x)
        out += [p.strip() for p in x.split(' + ')] if re.match(r'^[A-Z][\w\'-]*( [\w\'-]+)* \+ [A-Z]', x) else [x]
    b['scr'] = out
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n)
