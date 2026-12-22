"""Pasang 20 desain batch biru-hijau ke katalog shafwah.
python3 install.py → public/templates/<slug>/ + templates.json (theme.sec = pola + panel)."""
import json, os, re, sys, asyncio
from PIL import Image
from playwright.async_api import async_playwright
from specs import SPECS
from layout import cover_layers
R = '/home/claude/samawa'
TMP = '/home/claude/fi_assets'
STYLE = re.search(r'<style>.*?</style>', open(f'{R}/public/templates/daisy-samudra/orn-m.svg').read(), re.S).group(0)

# gaya isi section per desain: head, divider, edge, alt_dark, accent_dark
SEC = {
    'navy-doodle': ('framed', 'flower', 'arch', True, '#C9D6EA'),
    'sekar-biru': ('framed', 'flower', 'scallop', True, '#E9B98A'),
    'navy-gold-line': ('script', 'star', 'arch', True, '#D9B35B'),
    'royal-lilac': ('script', 'flower', 'wave', True, '#F2DC9A'),
    'cosmos-senja': ('badge', 'sun', 'wave', True, '#FBD59C'),
    'forget-me-not': ('classic', 'flower', 'scallop', False, None),
    'kupu-biru': ('framed', 'star', 'zigzag', True, '#E8C66A'),
    'night-garden': ('script', 'leaf', 'hill', True, '#C9D94A'),
    'emerald-bloom': ('script', 'flower', 'arch', True, '#E8C24A'),
    'biru-lukis': ('classic', 'flower', 'scallop', False, None),
    'sage-leaf-line': ('stacked', 'leaf', 'hill', False, None),
    'mint-vine': ('script', 'leaf', 'wave', False, None),
    'teal-panel': ('stacked', 'flower', 'arch', True, '#F6F0DC'),
    'damask-biru': ('framed', 'diamond', 'scallop', True, '#E8EDF5'),
    'sky-blossom': ('badge', 'sun', 'cloud', False, None),
    'autumn-branch': ('script', 'leaf', 'torn', False, None),
    'teal-cream': ('script', 'flower', 'arch', True, '#F7ECC8'),
    'leaf-mosaic': ('stacked', 'leaf', 'none', False, None),
    'mint-wildflower': ('badge', 'sun', 'wave', False, None),
    'pink-meadow': ('badge', 'flower', 'scallop', False, None),
}

async def render(jobs):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for src, out, dpr in jobs:
            s = open(src).read(400); w, h = [float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]
            pg = await b.new_page(viewport={'width': int(w), 'height': int(h)}, device_scale_factor=dpr)
            hp = src + '.html'
            open(hp, 'w').write(f'<html><body style="margin:0"><img src="{os.path.basename(src)}" style="display:block;width:{w}px;height:{h}px"></body></html>')
            await pg.goto('file://' + hp); await pg.wait_for_timeout(400)
            await pg.screenshot(path=out, type='jpeg', quality=84); await pg.close(); os.remove(hp)
        await b.close()

def main(only):
    P = f'{R}/database/seeders/data/templates.json'
    data = json.load(open(P)); sort = max(t['sort'] for t in data)
    jobs = []
    for S in SPECS:
        if only and S['slug'] not in only: continue
        slug = S['slug']; src = f'{TMP}/{slug}'; dst = f'{R}/public/templates/{slug}'
        os.makedirs(src, exist_ok=True); os.makedirs(dst, exist_ok=True)
        for mob in (False, True):
            sfx = '-m' if mob else ''
            L = cover_layers(S, mob, STYLE)
            for k in ('bg', 'cover', 'pattern'):
                open(f'{src}/{k}{sfx}.svg', 'w').write(L[k])
                jobs.append((f'{src}/{k}{sfx}.svg', f'{dst}/{k}{sfx}.jpg', (2 if k == 'pattern' else 3) if mob else 1))
            open(f'{dst}/orn{sfx}.svg', 'w').write(L['orn'])
            if not mob:
                open(f'{dst}/corner-l.svg', 'w').write(L['corner_l']); open(f'{dst}/corner-r.svg', 'w').write(L['corner_r'])
    asyncio.run(render(jobs))
    for S in SPECS:
        if only and S['slug'] not in only: continue
        slug = S['slug']; dst = f'{R}/public/templates/{slug}'; d = f'templates/{slug}'
        im = Image.open(f'{dst}/cover-m.jpg'); W, H = im.size; ch = round(W * 16 / 9); cy = (H - ch) // 2
        im.crop((0, cy, W, cy + ch)).resize((450, 800), Image.LANCZOS).save(f'{dst}/thumb.jpg', quality=84)
        c = im.crop((int(W * .4), int(H * .45), int(W * .6), int(H * .55))).resize((1, 1)).getpixel((0, 0))
        cc = '#%02X%02X%02X' % c
        old = next((x for x in data if x['slug'] == slug), None)
        if old: srt = old['sort']
        else: sort += 1; srt = sort
        head, div, edge, altd, accd = SEC[slug]
        shape, pf, ps = S['panel']
        sec = dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head=head, divider=div, edge=edge, bg='soft', alt_dark=altd,
                   panel=shape, panel_fill=pf, panel_stroke=ps, img=f'{d}/pattern.jpg', img_m=f'{d}/pattern-m.jpg')
        if accd: sec['accent_dark'] = accd
        t = dict(slug=slug, name=S['name'], category=S['category'], description=S['desc'], sort=srt, tags=S['tags'],
                 cover_path=f'{d}/cover.jpg', thumb_path=f'{d}/thumb.jpg', tile_path=None, bg_path=f'{d}/bg.jpg', orn_path=f'{d}/orn.svg',
                 corners={'l': f'{d}/corner-l.svg', 'r': f'{d}/corner-r.svg'},
                 cover_m_path=f'{d}/cover-m.jpg', bg_m_path=f'{d}/bg-m.jpg', orn_m_path=f'{d}/orn-m.svg',
                 theme=dict(dark=False, colors=S['colors'], fonts=S['fonts'], title=S.get('title', 'script'), title_italic=False, card=S['card'], photo=S['photo'],
                            cover=dict(layout='center', focus_x=50, text_y=50, overlay='none', text_color=S['tc'], backdrop='', shade=False,
                                       m_text_y=52, m_pos='center', thumb_text_y=52, thumb_y=50), sec=sec),
                 detected=dict(palette=[], fonts=list(dict.fromkeys(S['fonts'].values())), width=1440, height=900, cover_height=900, ornaments=7, center_color=cc, center_color_m=cc))
        data = [x for x in data if x['slug'] != slug] + [t]
        print('ok', slug)
    json.dump(data, open(P, 'w'), indent=1, ensure_ascii=False)
    print(len(data), 'desain')

if __name__ == '__main__':
    main(sys.argv[1:])
