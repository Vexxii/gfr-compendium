"""Downloads the wiki icons listed in icons.json into site/icons/<key>.webp."""
import json, os, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
icons = json.load(open(os.path.join(HERE, 'icons.json')))
os.makedirs(os.path.join(HERE, 'icons'), exist_ok=True)
ok, bad = 0, []
for key, path in icons.items():
    out = os.path.join(HERE, 'icons', key + '.webp')
    if os.path.exists(out) and os.path.getsize(out) > 0:
        ok += 1
        continue
    if path.startswith('game:'):  # captured from the running game's menus; no wiki file exists
        bad.append(f'{key}: game capture missing, re-capture from the in-game menu')
        continue
    if path.startswith('@'):
        url = 'https://gunfirereborn.fandom.com/wiki/Special:FilePath/' + path[1:]
    else:
        url = 'https://static.wikia.nocookie.net/gunfire_reborn/images/' + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        for attempt in range(4):
            try:
                data = urllib.request.urlopen(req, timeout=20).read()
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(1.5)
        if data[8:12] != b'WEBP' and data[:4] != b'\x89PNG':
            raise ValueError('not an image')
        open(out, 'wb').write(data)
        ok += 1
    except Exception as e:
        bad.append(f'{key}: {e}')
    time.sleep(0.05)
print(f'{ok} downloaded, {len(bad)} failed')
for b in bad:
    print('  ', b)
