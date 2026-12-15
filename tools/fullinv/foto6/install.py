"""Batch foto 20 — render aset cover (bg, cover, orn, pola, sudut, thumb) lalu pasang ke public/templates + templates.json.
Jalankan setelah build.py:  python3 install.py"""
import json, os, shutil, subprocess, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bunga4'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE if 'HERE' in dir() else os.path.dirname(os.path.abspath(__file__)))
from specs_foto6 import SPECS
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
P = f'{R}/database/seeders/data/templates.json'
data = json.load(open(P)); slugs = {t['slug'] for t in data}; sort = max(t['sort'] for t in data)


def render(dpr, pairs):
    a = [sys.executable, f'{HERE}/render.py', str(dpr)]
    for s, o in pairs: a += [s, o]
    subprocess.run(a, check=True, capture_output=True)


for sp in SPECS:
    s = sp['slug']; src = f'{HERE}/out/{s}'; dst = f'{R}/public/templates/{s}'; os.makedirs(dst, exist_ok=True)
    render(3, [(f'{src}/cover-m.svg', f'{src}/cover-m.png'), (f'{src}/bg-m.svg', f'{src}/bg-m.png')])
    render(1, [(f'{src}/cover.svg', f'{src}/cover.png'), (f'{src}/bg.svg', f'{src}/bg.png')])
    if sp.get('pattern'):
        render(2, [(f'{src}/pattern-m.svg', f'{src}/pattern-m.png')]); render(1, [(f'{src}/pattern.svg', f'{src}/pattern.png')])
    for n in ['cover-m', 'bg-m', 'cover', 'bg'] + (['pattern-m', 'pattern'] if sp.get('pattern') else []):
        Image.open(f'{src}/{n}.png').convert('RGB').save(f'{dst}/{n}.jpg', quality=82 if 'pattern' not in n else 76, optimize=True)
    for n in ['orn.svg', 'orn-m.svg', 'corner-l.svg', 'corner-r.svg']:
        shutil.copy(f'{src}/{n}', f'{dst}/{n}')
    for n in ['photo.jpg', 'photo-m.jpg']:
        shutil.copy(f'{src}/{n}', f'{dst}/{n}')
    im = Image.open(f'{dst}/cover-m.jpg'); W, H = im.size; ch = round(W * 16 / 9); cy = (H - ch) // 2
    im.crop((0, cy, W, cy + ch)).resize((450, 800), Image.LANCZOS).save(f'{dst}/thumb.jpg', quality=84)
    c = im.crop((int(W * .4), int(H * .45), int(W * .6), int(H * .55))).resize((1, 1)).getpixel((0, 0)); cc = '#%02X%02X%02X' % c
    # posisi teks cover (persen tinggi) dari kotak panel
    from layout import Doc
    ty = {}
    for mob in (True, False):
        d = Doc(sp, mob); px, py, pw, ph = sp['panel_box'](d.W, d.H0, mob)
        ty[mob] = round((py + ph * sp.get('text_y', .5)) / d.H0 * 100)
    d = f'templates/{s}'
    sec = dict(sp['sec'])
    sec.update(photo=f'{d}/photo.jpg', photo_m=f'{d}/photo-m.jpg')
    if sp.get('pattern'):
        sec.update(img=f'{d}/pattern.jpg', img_m=f'{d}/pattern-m.jpg')
    if s in slugs:
        srt = next(x for x in data if x['slug'] == s)['sort']
    else:
        sort += 1; srt = sort
    t = dict(slug=s, name=sp['name'], category=sp['category'], description=sp['desc'], sort=srt, tags=sp['tags'],
             cover_path=f'{d}/cover.jpg', thumb_path=f'{d}/thumb.jpg', tile_path=None, bg_path=f'{d}/bg.jpg', orn_path=f'{d}/orn.svg',
             corners={'l': f'{d}/corner-l.svg', 'r': f'{d}/corner-r.svg'},
             cover_m_path=f'{d}/cover-m.jpg', bg_m_path=f'{d}/bg-m.jpg', orn_m_path=f'{d}/orn-m.svg',
             theme=dict(dark=False, colors=sp['colors'], fonts=sp['fonts'], title=sp['title'], title_italic=sp.get('italic', False), card=sp['card'], photo=sp['photo'],
                        cover=dict(layout='center', focus_x=50, text_y=ty[False], overlay='none', text_color=sp['tc'], backdrop='', shade=False,
                                   m_text_y=ty[True], m_pos='center', thumb_text_y=ty[True], thumb_y=50, **({'light': True} if sp.get('cover_light') else {})),
                        sec=sec),
             detected=dict(palette=[], fonts=list(dict.fromkeys(sp['fonts'].values())), width=1440, height=900, cover_height=900, ornaments=0, center_color=cc, center_color_m=cc))
    data = [x for x in data if x['slug'] != s] + [t]
    print('ok', s, ty)
open(P, 'w').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
print(len(data))
