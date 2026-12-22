"""Bangun aset cover/pola/sudut lalu pasang ke public/templates + templates.json.
python3 build.py [slug...]   (tanpa argumen = semua; warna & font lama tiap desain dipertahankan)"""
import json, os, subprocess, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import *
from specs import SPECS, Comp
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{HERE}/../../..'); OUT = f'{HERE}/out'
P = f'{ROOT}/database/seeders/data/templates.json'
CSS = open(f'{HERE}/hidup.css').read()
GRAIN = '<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .35 0 0 0 0 .28 0 0 0 0 .2 0 0 0 .55 -.2"/></filter>'
HERO = {True: (195, 218, 1.0), False: (1030, 462, 2.15)}


def poisson(W, H, items, seed):
    """Sebar motif tanpa saling menimpa: items = [(jari-jari, jumlah maksimal, daftar fungsi)]."""
    q = random.Random(seed); put = []; s = ''
    for rad, tries, fns, rot in items:
        for _ in range(tries):
            x, y = q.uniform(-20, W + 20), q.uniform(-20, H + 20)
            if all((x - a) ** 2 + (y - b) ** 2 > (rad + c) ** 2 for a, b, c in put):
                put.append((x, y, rad)); s += g(q.choice(fns), x, y, q.uniform(*rot))
    return s


def compose(sp, m):
    """-> (base, [(svg, cls, pivot)], pola)"""
    W, H = (390, 844) if m else (1440, 900); c = Comp(); kind = sp['kind']; slug = sp['slug']
    bg = f'<rect width="{W}" height="{H}" fill="{sp["bg"]}"/>'; pat = None
    if kind == 'hero':
        sp['draw'](c); x, y, k = HERO[m]
        base = bg + g(c.bg.replace('id="', f'id="').strip(), x, y, 0, k)
        orn = [(g(s, x, y, 0, k), cl, (x + p[0] * k, y + p[1] * k)) for s, cl, p in c.orn]
        # sapuan kecil di tepi bawah / kiri supaya halaman tidak kosong
    elif kind == 'tepi':
        sp['draw'](c, W, H, m); base = bg + c.bg; orn = c.orn
    else:
        d = sp['draw'](c, W, H, m); k = 1 if m else 1.25; rot = d.get('rot', (0, 360)); z = zlib.crc32(slug.encode())
        # tiga goresan per motif sudah cukup bervariasi; dipakai ulang supaya ringan
        big, small = [f(k) for f in d['big']], [f(k) for f in d['small']]
        rb, rs = (56 * k, 21 * k) if 'mendung' in slug else (42 * k, 21 * k)
        fieldp = poisson(W, H, [(rb * (1.5 if d.get('ntry') else 1), 420, big, rot), (rs * (1.9 if d.get('ntry') else 1), 1500, small, rot), (8 * k, 0, small, rot)], z % 999)
        pat = bg + d['base'] + fieldp; base = pat
        px, py, pw, ph = (46, 168, 298, 536) if m else (450, 118, 540, 664); f_, st = sp['panel']
        base += (f'<rect x="{px+2}" y="{py+10}" width="{pw-4}" height="{ph}" rx="28" fill="#000" opacity=".22"/><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="28" fill="{f_}" stroke="{st}" stroke-width="2.4"/>'
                 f'<rect x="{px+8}" y="{py+8}" width="{pw-16}" height="{ph-16}" rx="21" fill="none" stroke="{st}" stroke-width="1"/>')
        orn = []; hk = 1 if m else 1.35; ho = d.get('hero_off', (0, 0)); hr = d.get('herorot', (0, 0)); cl = d.get('cls', 'breathe')
        for i, (cx, cy, sg) in enumerate([(px + 6, py + 8, 1), (px + pw - 12, py + ph - 10, -1)]):
            fn, a = d['leafs']; lr = d.get('leafrot')
            for j, rr in enumerate((74, 12, -30) if i == 0 else (-76, -14, 26)):
                if lr:
                    if j: continue
                    orn.append((g(art(fn, *a, seed=j, **d['pen']), cx + sg * 84 * hk, cy + sg * -4 * hk + 26, 0, hk), 'float', (cx, cy)))
                else: orn.append((g(art(fn, *a, seed=j, **d['pen']), cx, cy, rr if i else rr + (90 if j == 0 else 0) - (0 if j else 0), hk * (1 if j == 0 else .74)), 'sway-l' if i == 0 else 'sway-r', (cx, cy)))
            fn, a = d['hero'][i]
            orn.append((g(art(fn, *a, seed=i + 3, **d['pen']), cx + sg * ho[0], cy + (ho[1] if i == 0 else 0), hr[i], hk), cl, (cx, cy)))
    if sp.get('grain'): base += f'<defs>{GRAIN}</defs><rect width="{W}" height="{H}" filter="url(#gr)" opacity=".5"/>'
    return W, H, base, orn, pat


def quiet(sp, m):
    """Pola tenang untuk section Ayat/Acara/Terima Kasih (desain hero & tepi): motif desain itu sendiri, kecil dan renggang."""
    W, H = (390, 844) if m else (1440, 900); c = Comp()
    if sp['kind'] == 'hero': sp['draw'](c)
    else: sp['draw'](c, 390, 844, True)
    k = 1 if m else 1.3; items = []
    for s, cl, p in c.orn:
        if cl == 'still' or 'M0 0L0' in s[:200] and cl == 'swing': continue
        items.append((s, p))
    # ambil bunga (breathe) + 2 daun
    fl = [g(s, -p[0] * .42 * k, -p[1] * .42 * k, 0, .42 * k) for (s, cl, p) in c.orn if cl in ('breathe', 'float')][:5]
    lf = [g(s, -p[0] * .4 * k, -p[1] * .4 * k + 24 * k, 0, .4 * k) for (s, cl, p) in c.orn if cl in ('sway-l', 'sway-r', 'swing') and p != (2, 118)][:4]
    if sp.get('motif'): fl, lf = sp['motif']()
    if not fl: fl = lf
    if not lf: lf = fl
    s = f'<rect width="{W}" height="{H}" fill="{sp["bg"]}"/>'
    return s + poisson(W, H, [(40 * k, 260, fl, (0, 360) if 'awan' not in sp['slug'] else (-6, 6)), (30 * k, 500, lf, (0, 360) if 'awan' not in sp['slug'] else (-6, 6))], 7)


def head(W, H, extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">{extra}'


def rough(sp, s):
    if not sp.get('rough'): return s
    return f'<defs><filter id="rf" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="3"/><feDisplacementMap in="SourceGraphic" scale="{sp["rough"]*2}"/></filter></defs><g filter="url(#rf)">{s}</g>'


def write(sp):
    s = sp['slug']; d = f'{OUT}/{s}'; os.makedirs(d, exist_ok=True)
    for m in (True, False):
        x = '-m' if m else ''; W, H, base, orn, pat = compose(sp, m)
        open(f'{d}/bg{x}.svg', 'w').write(head(W, H) + base + '</svg>')
        st = ''.join(o[0] for o in orn)
        open(f'{d}/cover{x}.svg', 'w').write(head(W, H) + base + rough(sp, st) + '</svg>')
        og = ''.join(f'<g class="orn orn-{cl}" style="transform-origin:{p[0]:.0f}px {p[1]:.0f}px;animation-delay:{.8*i/len(orn):.2f}s,{-1.3*i:.1f}s">{svg}</g>' for i, (svg, cl, p) in enumerate(orn))
        open(f'{d}/orn{x}.svg', 'w').write(head(W, H, f'<style>{CSS}</style>') + og + '</svg>')
        if not sp.get('grey'): open(f'{d}/pattern{x}.svg', 'w').write(head(W, H) + (pat or quiet(sp, m)) + '</svg>')
        if m:  # sudut section: beberapa ornamen pertama yang cocok
            fl = [o for o in orn if o[1] in ('breathe', 'float')]; lf = [o for o in orn if o[1] in ('sway-l', 'sway-r', 'swing')]
            if sp['slug'] == 'grey-monoline': continue
            bits = ''
            for (o, x_, y_, r, k) in ([(lf[0], 34, 96, 30, .62)] if lf else []) + ([(lf[-1], 34, 96, -20, .55)] if len(lf) > 1 else []) + ([(max(fl, key=lambda o: len(o[0])), 44, 100, 0, .62)] if fl else []):
                bits += g(g(o[0], -o[2][0], -o[2][1]), x_, y_, r, k)
            for side in 'lr':
                b = bits if side == 'l' else f'<g transform="translate(190 0) scale(-1 1)">{bits}</g>'
                open(f'{d}/corner-{side}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="190" viewBox="0 0 190 190" overflow="visible">{b}</svg>')


def render(dpr, pairs): subprocess.run([sys.executable, f'{HERE}/../batik5/render.py', str(dpr)] + [x for p in pairs for x in p], check=True, capture_output=True)


def install(sp, data):
    s = sp['slug']; src, dst = f'{OUT}/{s}', f'{ROOT}/public/templates/{s}'
    pn = [] if sp.get('grey') else ['pattern']
    render(3, [(f'{src}/{n}-m.svg', f'{src}/{n}-m.png') for n in ('cover', 'bg')])
    render(1, [(f'{src}/{n}.svg', f'{src}/{n}.png') for n in ('cover', 'bg')] + [(f'{src}/{n}.svg', f'{src}/{n}.png') for n in pn])
    if pn: render(2, [(f'{src}/pattern-m.svg', f'{src}/pattern-m.png')])
    for n in ['cover-m', 'bg-m', 'cover', 'bg'] + (['pattern-m', 'pattern'] if pn else []):
        Image.open(f'{src}/{n}.png').convert('RGB').save(f'{dst}/{n}.jpg', quality=80 if 'pattern' not in n else 74, optimize=True)
    for n in ('orn', 'orn-m') + (() if sp.get('grey') else ('corner-l', 'corner-r')):
        open(f'{dst}/{n}.svg', 'w').write(open(f'{src}/{n}.svg').read())
    im = Image.open(f'{dst}/cover-m.jpg'); W, H = im.size; ch = round(W * 16 / 9); cy = {'hero': 0, 'tepi': (H - ch) // 2, 'pola': (H - ch) // 2}[sp['kind']]
    im.crop((0, cy, W, cy + ch)).resize((450, 800), Image.LANCZOS).save(f'{dst}/thumb.jpg', quality=84)
    t = next(x for x in data if x['slug'] == s); th = t['theme']; d = f'templates/{s}'
    t.update(cover_path=f'{d}/cover.jpg', bg_path=f'{d}/bg.jpg', orn_path=f'{d}/orn.svg', cover_m_path=f'{d}/cover-m.jpg', bg_m_path=f'{d}/bg-m.jpg', orn_m_path=f'{d}/orn-m.svg', thumb_path=f'{d}/thumb.jpg')
    hero = sp['kind'] == 'hero'; dy, my = sp.get('ty', (50, 74 if hero else 52 if sp['kind'] == 'pola' else 50))
    cv = th['cover']; cv.update(layout='left' if hero else 'center', focus_x=50, text_y=dy, m_text_y=my, m_pos='bottom' if hero else 'center', thumb_text_y=78 if hero else (57 if sp.get('ty') else 51), thumb_y=50, backdrop='', overlay='none', shade=False)
    if sp.get('grey'): return
    t['corners'] = {'l': f'{d}/corner-l.svg', 'r': f'{d}/corner-r.svg'}
    if th['title'] == 'head': th['title'] = 'heading'
    if sp.get('card'): th['card'] = sp['card']
    fil, st = sp.get('panel') or (th['colors']['surface'], th['colors']['accent'])
    th['sec'] = dict(alt_dark=False) | sp['sec'] | dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], panel='rect', panel_fill=fil, panel_stroke=st, img=f'{d}/pattern.jpg', img_m=f'{d}/pattern-m.jpg')


if __name__ == '__main__':
    a = sys.argv[1:]; dry = '--svg' in a; a = [x for x in a if x[0] != '-']
    data = json.load(open(P))
    for s, sp in SPECS.items():
        if a and s not in a: continue
        write(sp)
        if not dry: install(sp, data)
        print('ok', s, flush=True)
    if not dry: open(P, 'w').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
