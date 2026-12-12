"""python3 build.py [slug…] → out/<Nama>-Desktop.svg, out/<Nama>-Mobile.svg"""
import sys, os, random
from specs import SPECS
from layout import build_page
OUT = os.environ.get('OUT', '/home/claude/fullinv_out')
os.makedirs(OUT, exist_ok=True)
only = sys.argv[1:]
for S in SPECS:
    if only and S['slug'] not in only: continue
    random.seed(S['slug'])
    fn = S['name'].replace(' ', '_')
    for mob in (False, True):
        svg = build_page(S, mob)
        p = f'{OUT}/{fn}-{"Mobile" if mob else "Desktop"}.svg'
        open(p, 'w').write(svg)
        print(p, round(len(svg) / 1024), 'KB')
