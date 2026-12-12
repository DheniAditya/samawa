import random, zlib, os, sys, json
sys.argv=[sys.argv[0]]
import build as B
os.makedirs('pat', exist_ok=True)
info={}
for spec in B.SPECS:
    slug=spec['slug']
    for mobile in (True, False):
        W, H = (390, 844) if mobile else (1440, 900)
        rnd = random.Random(zlib.crc32(slug.encode()) % 10000 + (1 if mobile else 2))
        random.seed(zlib.crc32(slug.encode()) % 777)
        base = f'<rect width="{W}" height="{H}" fill="{spec["bg"]}"/>' + spec['pattern'](rnd, W, H, mobile)
        sfx='-m' if mobile else ''
        open(f'pat/{slug}{sfx}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{base}</svg>')
    info[slug]=dict(panel=spec['panel'][0], fill=spec['panel'][1], stroke=spec['panel'][2], bg=spec['bg'])
json.dump(info, open('pat/info.json','w'), indent=1)
print(len(info))
