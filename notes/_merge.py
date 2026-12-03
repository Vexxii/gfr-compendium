import json,sys
p='C:/dev/GFR Compendium/site/icons.json'
m=json.load(open(p)); m.update(json.loads(sys.stdin.read())); json.dump(m,open(p,'w'),indent=0); print(len(m))
