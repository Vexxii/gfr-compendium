"""Animal aliases for each hero (what the user calls them), stored as heroes[].a in site/builds.json."""
import json
P = 'site/builds.json'
A = {'cp': 'Cat', 'ab': 'Dog', 'qy': 'Bird', 'll': 'Tiger', 'tao': 'Bunny', 'qs': 'Turtle',
     'xz': 'Monkey', 'li': 'Fox', 'zx': 'Owl', 'nona': 'Red Panda', 'lyn': 'Ram',
     'momo': 'Squirrel', 'cj': 'Lion', 'yoyo': 'Deer', 'ly': 'Wolf', 'loong': 'Dragon'}
d = json.load(open(P, encoding='utf-8'))
for h in d['heroes']:
    a = A.get(h['id'])
    if a: h['a'] = a
    else: h.pop('a', None)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
