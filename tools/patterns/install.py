import json, os, shutil, sys
sys.path.insert(0, '/home/claude/gen')
from build import SPECS
from PIL import Image
R = '/home/claude/samawa'
P = f'{R}/database/seeders/data/templates.json'
data = json.load(open(P)); slugs = {t['slug'] for t in data}
sort = max(t['sort'] for t in data)
for sp in SPECS:
    s = sp['slug']; src = f'out/{s}'; dst = f'{R}/public/templates/{s}'
    os.makedirs(dst, exist_ok=True)
    for fn in ['cover.jpg', 'bg.jpg', 'cover-m.jpg', 'bg-m.jpg', 'orn.svg', 'orn-m.svg', 'corner-l.svg', 'corner-r.svg']:
        shutil.copy(f'{src}/{fn}', f'{dst}/{fn}')
    im = Image.open(f'{src}/cover-m.jpg'); W, H = im.size; ch = round(W * 16 / 9); cy = (H - ch) // 2
    im.crop((0, cy, W, cy + ch)).resize((450, 800), Image.LANCZOS).save(f'{dst}/thumb.jpg', quality=84)
    c = im.crop((int(W * .4), int(H * .45), int(W * .6), int(H * .55))).resize((1, 1)).getpixel((0, 0))
    cc = '#%02X%02X%02X' % c
    d = f'templates/{s}'
    if s in slugs:
        t = next(x for x in data if x['slug'] == s); srt = t['sort']
    else:
        sort += 1; srt = sort
    t = dict(slug=s, name=sp['name'], category=sp['category'], description=sp['desc'], sort=srt, tags=sp['tags'],
             cover_path=f'{d}/cover.jpg', thumb_path=f'{d}/thumb.jpg', tile_path=None, bg_path=f'{d}/bg.jpg', orn_path=f'{d}/orn.svg',
             corners={'l': f'{d}/corner-l.svg', 'r': f'{d}/corner-r.svg'},
             cover_m_path=f'{d}/cover-m.jpg', bg_m_path=f'{d}/bg-m.jpg', orn_m_path=f'{d}/orn-m.svg',
             theme=dict(dark=False, colors=sp['colors'], fonts=sp['fonts'], title=sp['title'], title_italic=sp.get('italic', False), card=sp['card'], photo=sp['photo'],
                        cover=dict(layout='center', focus_x=50, text_y=50, overlay='none', text_color=sp['tc'], backdrop='', shade=False,
                                   m_text_y=52, m_pos='center', thumb_text_y=52, thumb_y=50)),
             detected=dict(palette=[], fonts=list(dict.fromkeys(sp['fonts'].values())), width=1440, height=900, cover_height=900, ornaments=0, center_color=cc, center_color_m=cc))
    data = [x for x in data if x['slug'] != s] + [t]
json.dump(data, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(data))
