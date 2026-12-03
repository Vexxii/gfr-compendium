"""Reads the game's own text export (#GF_default.xlsx or .csv) and matches it to the compendium.

How to get the file: in game, Settings > Gameplay > Select Language > Create translation.
It is written to:
  C:/Program Files (x86)/Steam/steamapps/common/Gunfire Reborn/Gunfire Reborn_Data/StreamingAssets/language/#GF_default.xlsx

Run:  python -I notes/import_translation.py [path]
Outputs (nothing in the game folder is changed):
  notes/gametext.json         every row: {key: English text}
  notes/gametext_report.md    key-prefix groups, names we matched, names still missing
Uses only the standard library (an .xlsx file is a zip of XML sheets).
"""
import csv, json, os, re, sys, zipfile, collections
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GAME = r'C:/Program Files (x86)/Steam/steamapps/common/Gunfire Reborn/Gunfire Reborn_Data/StreamingAssets/language'
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def col_index(ref):
    letters = re.match(r'[A-Z]+', ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', NS):
            shared.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))
    rows = []
    sheets = sorted(n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml$', n))
    for sh in sheets:
        for r in ET.fromstring(z.read(sh)).iter('{%s}row' % NS['m']):
            vals = {}
            for c in r.findall('m:c', NS):
                v = c.find('m:v', NS)
                if c.get('t') == 's' and v is not None:
                    txt = shared[int(v.text)]
                elif c.get('t') == 'inlineStr':
                    txt = ''.join(t.text or '' for t in c.iter('{%s}t' % NS['m']))
                else:
                    txt = v.text if v is not None else ''
                vals[col_index(c.get('r'))] = txt
            if vals:
                rows.append([vals.get(i, '') for i in range(max(vals) + 1)])
    return rows


def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))


def norm(s):
    s = re.sub(r'\(.*?\)', '', s)
    s = re.sub(r'\s\d+$', '', s.strip())
    return re.sub(r'[^a-z]', '', s.lower())


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if not path:
        for name in ('#GF_default.xlsx', '#GF_default.csv'):
            p = os.path.join(GAME, name)
            if os.path.exists(p):
                path = p
                break
    if not path or not os.path.exists(path):
        sys.exit('Export not found. In game: Settings > Gameplay > Select Language > Create translation.')
    rows = read_xlsx(path) if path.lower().endswith('.xlsx') else read_csv(path)
    text = {}
    for r in rows:
        if len(r) >= 2 and r[0] and r[1] and r[0].lower() != 'key':
            text[r[0].strip()] = r[1].strip()
    json.dump(text, open(os.path.join(HERE, 'gametext.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # Group keys by prefix so the naming scheme (scrolls, pendants, jades...) is easy to spot.
    groups = collections.Counter(re.split(r'[_\.\d]', k)[0] for k in text)
    by_text = collections.defaultdict(list)
    for k, v in text.items():
        if len(v) <= 40:
            by_text[norm(v)].append(k)

    d = json.load(open(os.path.join(ROOT, 'site', 'builds.json'), encoding='utf-8'))
    ours = set()
    for b in d['builds']:
        for f in ('asc', 'bls', 'scr'):
            ours.update(b.get(f, []))
        if b.get('s8'):
            ours.add(b['s8']['pend'])
    for p in d['s8']['pend']:
        ours.add(p['n'])
    for j in d['s8'].get('jades', []):
        ours.add(j)
    hit = {n: by_text[norm(n)] for n in ours if norm(n) in by_text}
    miss = sorted(n for n in ours if norm(n) not in by_text)
    search = ['pendant', 'soul jade', 'soul seal', 'sigil', 'cloud script', 'monarch', 'gluttony', 'lu wu']
    found = {w: [(k, v[:90]) for k, v in text.items() if w in v.lower()][:15] for w in search}

    with open(os.path.join(HERE, 'gametext_report.md'), 'w', encoding='utf-8') as f:
        f.write(f'# Game text export\nSource: {path}\nRows: {len(text)}\n\n## Key prefixes\n')
        for g, n in groups.most_common(60):
            f.write(f'- {g}: {n}\n')
        f.write(f'\n## Compendium names found in game text ({len(hit)})\n')
        for n in sorted(hit):
            f.write(f'- {n}: {", ".join(hit[n][:3])}\n')
        f.write(f'\n## Not found ({len(miss)})\n')
        for n in miss:
            f.write(f'- {n}\n')
        for w, lst in found.items():
            f.write(f'\n## Text mentioning "{w}"\n')
            for k, v in lst:
                f.write(f'- {k}: {v}\n')
    print(f'{len(text)} rows; matched {len(hit)}, missing {len(miss)}. Report: notes/gametext_report.md')


if __name__ == '__main__':
    main()
