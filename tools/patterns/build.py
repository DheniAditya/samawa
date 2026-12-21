import random, math, os, re, json, sys, zlib
from motifs import *

OUT = '/home/claude/gen/out'
STYLE = re.search(r'<style>.*?</style>', open('/home/claude/samawa/public/templates/ivory-panel/orn-m.svg').read(), re.S).group(0)

def scatter(rnd, W, H, items, cell, jitter=.45, rot=(0, 360), scale=(.8, 1.15), skip=0):
    out = []
    rows = int(H / cell) + 2; cols = int(W / cell) + 2
    for r in range(rows):
        for c in range(cols):
            if rnd.random() < skip: continue
            x = (c + (r % 2) * .5) * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            y = r * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            fn = rnd.choice(items)
            out.append(g(fn(rnd), x, y, rnd.uniform(*rot), rnd.uniform(*scale)))
    return ''.join(out)

def panel(W, H, mobile, shape, fill, stroke, op=.96, inset=8):
    if mobile: w, h, cy = 300, 520, H * .52
    else: w, h, cy = 540, 660, H * .5
    x0, y0 = W / 2 - w / 2, cy - h / 2
    def sh(dx):
        a, b, ww, hh = x0 + dx, y0 + dx, w - 2 * dx, h - 2 * dx
        if shape == 'pill':
            r = ww / 2
            return f'<path d="M{f(a)} {f(b+r)}A{f(r)} {f(r)} 0 0 1 {f(a+ww)} {f(b+r)}V{f(b+hh-r)}A{f(r)} {f(r)} 0 0 1 {f(a)} {f(b+hh-r)}Z"'
        if shape == 'arch':
            r = ww / 2
            return f'<path d="M{f(a)} {f(b+hh)}V{f(b+r)}A{f(r)} {f(r)} 0 0 1 {f(a+ww)} {f(b+r)}V{f(b+hh)}Z"'
        if shape == 'oval':
            return f'<ellipse cx="{f(W/2)}" cy="{f(cy)}" rx="{f(ww/2)}" ry="{f(hh/2)}"'
        if shape == 'circle':
            rr = min(ww, hh) / 2 + (20 if mobile else 40)
            return f'<circle cx="{f(W/2)}" cy="{f(cy)}" r="{f(rr-dx*0)}"' if dx == 0 else f'<circle cx="{f(W/2)}" cy="{f(cy)}" r="{f(rr-dx)}"'
        return f'<rect x="{f(a)}" y="{f(b)}" width="{f(ww)}" height="{f(hh)}" rx="{f(28 if mobile else 36)}"'
    s = sh(0) + f' fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-width="2.2"/>'
    s += sh(inset) + f' fill="none" stroke="{stroke}" stroke-width="1" opacity=".8"/>'
    return s

def build(spec):
    slug = spec['slug']; os.makedirs(f'{OUT}/{slug}', exist_ok=True)
    for mobile in (True, False):
        W, H = (390, 844) if mobile else (1440, 900)
        rnd = random.Random(zlib.crc32(slug.encode()) % 10000 + (1 if mobile else 2))
        random.seed(zlib.crc32(slug.encode()) % 777)
        base = f'<rect width="{W}" height="{H}" fill="{spec["bg"]}"/>'
        base += spec['pattern'](rnd, W, H, mobile)
        base += panel(W, H, mobile, *spec['panel'])
        orns = spec['orn'](rnd, W, H, mobile)   # list of (svg, cls, x, y, r, s)
        og, stat = [], []
        for i, (svg, cls, x, y, r, s) in enumerate(orns):
            inner = g(svg, x, y, r, s, ' filter="url(#osh)"')
            d1 = .15 * i; d2 = 1.6 + .2 * i
            og.append(f'<g id="orn_{cls}_{i}" class="orn orn-{cls}" style="animation-delay:{d1:.2f}s,{d2:.2f}s">{inner}</g>')
            stat.append(inner)
        hdr = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs><filter id="osh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".28"/></filter></defs>'
        sfx = '-m' if mobile else ''
        open(f'{OUT}/{slug}/bg{sfx}.svg', 'w').write(hdr + base + '</svg>')
        open(f'{OUT}/{slug}/orn{sfx}.svg', 'w').write(hdr + STYLE + ''.join(og) + '</svg>')
        open(f'{OUT}/{slug}/cover{sfx}.svg', 'w').write(hdr + base + ''.join(stat) + '</svg>')
        if mobile:
            c = spec.get('corner') or orns[0][0]
            cs = spec.get('corner_s', .55) * 1.7
            open(f'{OUT}/{slug}/corner-l.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible">{g(c, 70, 230, 20, cs)}</svg>')
            open(f'{OUT}/{slug}/corner-r.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible"><g transform="translate(190 0) scale(-1 1)">{g(c, 70, 230, 20, cs)}</g></svg>')

# posisi orn standar
def pbox(W, H, mobile):
    if mobile: w, h, cy = 300, 520, H * .52
    else: w, h, cy = 540, 660, H * .5
    return W / 2 - w / 2, cy - h / 2, W / 2 + w / 2, cy + h / 2

def corners(W, H, mobile, tl=None, tr=None, bl=None, br=None, floats=(), k=1, leafy=False):
    s = (1.1 if mobile else 1.6) * k
    x0, y0, x1, y1 = pbox(W, H, mobile)
    o = []
    if leafy:
        s *= .85
        if tl: o.append((tl, 'sway-l', x0 - 12, y0 + 4, 105, s))
        if tr: o.append((tr, 'sway-r', x1 + 12, y0 + 4, -105, s))
        if bl: o.append((bl, 'sway-l', x0 - 12, y1 - 4, 75, s))
        if br: o.append((br, 'sway-r', x1 + 12, y1 - 4, -75, s))
    else:
        if tl: o.append((tl, 'sway-l', x0 + 6, y0 + 10, -40, s))
        if tr: o.append((tr, 'sway-r', x1 - 6, y0 + 10, 40, s))
        if bl: o.append((bl, 'grow', x0 + 6, y1 - 6, -140, s))
        if br: o.append((br, 'grow', x1 - 6, y1 - 6, 140, s))
    for i, (fn, fx, fy, fs) in enumerate(floats):
        o.append((fn, 'float', W * fx, H * fy, 0, fs * (1 if mobile else 1.5)))
    return o

SPECS = []
def add(**k): SPECS.append(k)

# 1 Sogan Parang (batik sogan + parang)
def p1(rnd, W, H, m):
    o = scatter(rnd, W, H, [lambda r: flower(26, 8, 'pointed', 'none', '#c7782b', 1.6, '#e3a83f', 4, vein='#c7782b'),
                            lambda r: sprig(46, '#c7782b'), lambda r: kawung(26, '#e3a83f', '#1b120d')], 70)
    o = f'<g opacity=".9">{o}</g>'
    for i in range(-3, 6):
        o += g(parang_band(2600, 56, ('#e3a83f', '#1b120d', '#c7782b'), 64), W * .5 + i * (190 if m else 300), H * .5, -38)
    return o
add(slug='sogan-parang', name='Sogan Parang Batik', category='Elegan', tags=['batik', 'sogan', 'parang', 'cokelat', 'emas'],
    desc='Motif parang berpadu bunga sogan cokelat-emas, klasik dan berwibawa.', bg='#1b120d', pattern=p1,
    panel=('pill', '#f6ead2', '#c7782b'),
    orn=lambda rnd, W, H, m: corners(W, H, m, bl=gunungan(260), br=gunungan(260), floats=[(flower(34, 8, 'pointed', '#c7782b', '#e3a83f', 1.5, '#1b120d', 6, dots='#e3a83f'), .5, .1, .8)]),
    corner=flower(60, 8, 'pointed', '#c7782b', '#e3a83f', 1.5, '#1b120d', 10, dots='#e3a83f'),
    colors=dict(bg='#F6EBD6', alt='#EBD9B6', surface='#FFF8EA', text='#3B2414', muted='#7A5A3E', primary='#8A4B1C', on_primary='#FFFFFF', accent='#C7782B', line='#E2C58F'),
    fonts=dict(heading='Cinzel', script='Pinyon Script', body='Cormorant Garamond'), title='script', tc='#3B2414', card='square', photo='pill')

# 2 Indigo Bloom
def p2(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 120), '#10294d', op=.35) for _ in range(30))
    o += scatter(rnd, W, H, [lambda r: flower(44, 8, 'pointed', '#e0662c', '#e9c46a', 1.4, '#1b2b4a', 7, inner='#f08a4b', vein='#e9c46a'),
                             lambda r: flower(26, 8, 'pointed', '#e9b38a', '#e9c46a', 1.2, '#c96a2c', 5, vein='#a55a2c'),
                             lambda r: leaf(70, 20, '#2f5d94', '#e9c46a', 1.1)], 95)
    return o
add(slug='indigo-bloom', name='Indigo Bloom', category='Floral', tags=['biru', 'navy', 'oranye', 'bunga', 'batik'],
    desc='Bunga oranye bergaris emas di atas biru indigo bertekstur, hangat dan berani.', bg='#173a6b', pattern=p2,
    panel=('rect', '#f8f0e3', '#e0662c'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=g(leaf(150, 40, '#2f5d94', '#e9c46a', 1.4), 0, 0, 0) + flower(70, 8, 'pointed', '#e0662c', '#e9c46a', 1.6, '#1b2b4a', 11, inner='#f08a4b', vein='#e9c46a'),
                                             br=flower(80, 8, 'pointed', '#e0662c', '#e9c46a', 1.6, '#1b2b4a', 12, inner='#f08a4b', vein='#e9c46a') + g(leaf(140, 36, '#2f5d94', '#e9c46a'), 40, 40, 140),
                                             floats=[(flower(26, 8, 'pointed', '#e9b38a', '#e9c46a', 1.2, '#c96a2c', 5), .82, .14, .9)]),
    colors=dict(bg='#F8F0E3', alt='#EAF0F7', surface='#FFFFFF', text='#173A6B', muted='#55657E', primary='#173A6B', on_primary='#FFFFFF', accent='#E0662C', line='#E9C46A'),
    fonts=dict(heading='Playfair Display', script='Great Vibes', body='Lato'), title='script', tc='#173A6B', card='rounded', photo='circle')

# 3 Merak Biru
J = '#2a3474'
def jacob(rnd=None, s=1):
    return flower(40, 6, 'round', J, '#ffffff', 1.4, J, 8, vein='#ffffff', dots='#ffffff')
def p3(rnd, W, H, m):
    return scatter(rnd, W, H, [jacob, lambda r: leaf(70, 26, J, '#ffffff', 1.3), lambda r: sprig(70, J, 5, berry=J),
                               lambda r: flower(22, 5, 'heart', J, '#ffffff', 1.2, '#ffffff', 4)], 110, scale=(.7, 1.1))
add(slug='merak-biru', name='Blue Peacock', category='Elegan', tags=['biru', 'merak', 'putih', 'klasik', 'lukis'],
    desc='Burung merak dan bunga bergaya lukis tangan biru tua di atas putih bersih.', bg='#fbfbfd', pattern=p3,
    panel=('oval', '#ffffff', J),
    orn=lambda rnd, W, H, m: [(peacock(1, J), 'sway-l', W * (.16 if m else .2), H * (.66 if m else .5), 0, .55 if m else .95),
                              (g(leaf(110, 34, J, '#ffffff'), 0, 0, -30) + jacob(), 'swing', W * (.86 if m else .82), H * .08, 0, .9 if m else 1.4),
                              (flower(22, 5, 'heart', J, '#ffffff', 1.2, '#ffffff', 4), 'float', W * .8, H * .9, 0, 1.2 if m else 1.8)],
    corner=jacob(), corner_s=1.1,
    colors=dict(bg='#FBFBFD', alt='#EEF0F8', surface='#FFFFFF', text='#222A5C', muted='#5B6185', primary='#2A3474', on_primary='#FFFFFF', accent='#2A3474', line='#C9CDE6'),
    fonts=dict(heading='Cormorant Garamond', script='Alex Brush', body='Jost'), title='script', tc='#222A5C', card='rounded', photo='pill')

# 4 Mega Mendung Biru
def p4(rnd, W, H, m):
    o = ''
    for i in range(int(H / 120) + 2):
        for j in range(int(W / 260) + 2):
            x = j * 260 + (i % 2) * 130 + rnd.uniform(-30, 30); y = i * 120 + rnd.uniform(-15, 15)
            o += g(cloud(220, 80, ('#c9a227', '#1d2f5e', '#3e5d99', '#8ea9d1'), '#c6d5ea', '#c9a227', seed=i * 10 + j, bw=4), x, y, 0, rnd.uniform(.8, 1.05))
    o += ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 6), '#c9a227') for _ in range(60))
    return o
add(slug='mega-mendung-biru', name='Blue Mega Mendung', category='Elegan', tags=['batik', 'mega mendung', 'biru', 'emas', 'awan'],
    desc='Awan mega mendung biru bergaris emas, khas Nusantara dengan sentuhan cat air.', bg='#f6f0e2', pattern=p4,
    panel=('rect', '#fffaf0', '#c9a227'),
    orn=lambda rnd, W, H, m: [(cloud(300, 110, ('#c9a227', '#1d2f5e', '#3e5d99', '#8ea9d1'), '#c6d5ea', '#c9a227', 3, 5), 'soft', W * .2, H * .12, 0, .9 if m else 1.3),
                              (cloud(300, 110, ('#c9a227', '#1d2f5e', '#3e5d99', '#8ea9d1'), '#c6d5ea', '#c9a227', 7, 5), 'soft', W * .82, H * .9, 0, .9 if m else 1.3),
                              (cloud(160, 60, ('#c9a227', '#1d2f5e', '#3e5d99'), '#c6d5ea', '#c9a227', 9, 4), 'float', W * .85, H * .18, 0, .8 if m else 1.2)],
    corner=cloud(200, 80, ('#c9a227', '#1d2f5e', '#3e5d99', '#8ea9d1'), '#c6d5ea', '#c9a227', 5, 4), corner_s=.45,
    colors=dict(bg='#F6F0E2', alt='#E9EEF6', surface='#FFFAF0', text='#1D2F5E', muted='#5A6787', primary='#1D2F5E', on_primary='#FFFFFF', accent='#C9A227', line='#E2D3A2'),
    fonts=dict(heading='Marcellus', script='Parisienne', body='Cormorant Garamond'), title='script', tc='#1D2F5E', card='rounded', photo='pill')

# 5 Awan Emas
def p5(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: swirl_cloud(200, 80, '#e2b76b', '#fbeed3', r.randint(1, 99)), lambda r: swirl_cloud(170, 70, '#f8ecd2', '#d79d4e', r.randint(1, 99)),
                               lambda r: swirl_cloud(150, 60, '#ecc98a', '#fff6e3', r.randint(1, 99))], 140, rot=(-15, 15))
add(slug='awan-emas', name='Golden Clouds', category='Elegan', tags=['emas', 'awan', 'krem', 'oriental', 'mewah'],
    desc='Awan bergulung emas dan krem berlapis, hangat dan mewah.', bg='#f3e4c4', pattern=p5,
    panel=('oval', '#fff8ea', '#c9893b'),
    orn=lambda rnd, W, H, m: [(swirl_cloud(260, 100, '#d9a24f', '#fff3d9', 4), 'float', W * .2, H * .1, 0, .9 if m else 1.3),
                              (swirl_cloud(260, 100, '#e2b76b', '#fff3d9', 8), 'soft', W * .8, H * .92, 0, .9 if m else 1.3),
                              (swirl_cloud(180, 70, '#f8ecd2', '#d79d4e', 12), 'float', W * .82, H * .16, 0, .8 if m else 1.2)],
    corner=swirl_cloud(220, 90, '#d9a24f', '#fff3d9', 4), corner_s=.45,
    colors=dict(bg='#FBF3E2', alt='#F3E4C4', surface='#FFFAF0', text='#6B4416', muted='#8F6E45', primary='#A8691E', on_primary='#FFFFFF', accent='#D9A24F', line='#EBD3A5'),
    fonts=dict(heading='Cinzel', script='Great Vibes', body='Cormorant Garamond'), title='script', tc='#6B4416', card='rounded', photo='circle')

# 6 Awan Merah
def p6(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(50, 110), '#e86178', op=.5) for _ in range(25))
    o += scatter(rnd, W, H, [lambda r: swirl_cloud(190, 80, '#f07f93', '#ffd6dd', r.randint(1, 99)), lambda r: swirl_cloud(170, 70, '#fbf3ea', '#f0a3b0', r.randint(1, 99))], 140, rot=(-12, 12))
    return o
add(slug='awan-merah', name='Red Clouds', category='Ceria', tags=['merah', 'pink', 'awan', 'oriental', 'imlek'],
    desc='Awan putih dan merah muda bergulung di atas merah cerah, meriah dan penuh suka cita.', bg='#d83a52', pattern=p6,
    panel=('rect', '#fff6f2', '#c22a44'),
    orn=lambda rnd, W, H, m: [(swirl_cloud(260, 100, '#fbf3ea', '#f0a3b0', 5), 'float', W * .22, H * .1, 0, .9 if m else 1.3),
                              (swirl_cloud(260, 100, '#fbf3ea', '#f0a3b0', 9), 'soft', W * .8, H * .92, 0, .9 if m else 1.3),
                              (swirl_cloud(170, 70, '#f07f93', '#ffd6dd', 3), 'float', W * .84, H * .2, 0, .8 if m else 1.2)],
    corner=swirl_cloud(220, 90, '#f07f93', '#ffd6dd', 5), corner_s=.45,
    colors=dict(bg='#FFF6F2', alt='#FBE3E6', surface='#FFFFFF', text='#8C1D33', muted='#A0545F', primary='#C22A44', on_primary='#FFFFFF', accent='#D83A52', line='#F3BCC5'),
    fonts=dict(heading='Playfair Display', script='Pinyon Script', body='Lato'), title='script', tc='#8C1D33', card='rounded', photo='circle')

# 7 Peony Ceria
def p7(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: peony(48), lambda r: dahlia(40), lambda r: flower(30, 5, 'pointed', '#e3434f', '#ffffff', 1.2, '#2fb3a6', 5, dots='#f7c948'),
                               lambda r: flower(34, 8, 'round', '#f0a21a', '#ffffff', 1.2, '#c0392b', 7, inner='#ffd36b'), lambda r: leaf(60, 20, '#2e9e4f', '#ffffff', 1.2)], 92)
add(slug='peony-ceria', name='Cheerful Peony', category='Ceria', tags=['warna-warni', 'peony', 'bunga', 'ceria', 'folk'],
    desc='Peony, dahlia, dan bunga warna-warni bergaris putih di atas krem, riang dan meriah.', bg='#efcdb8', pattern=p7,
    panel=('pill', '#fff7ef', '#d6457a'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=peony(80) + g(leaf(110, 32, '#2e9e4f', '#ffffff'), 30, 30, 150), br=dahlia(70) + g(leaf(110, 32, '#2e9e4f', '#ffffff'), -40, 30, -150),
                                             floats=[(flower(30, 5, 'pointed', '#e3434f', '#ffffff', 1.2, '#2fb3a6', 5), .86, .14, .9)]),
    corner=peony(70),
    colors=dict(bg='#FFF7EF', alt='#FBE8DC', surface='#FFFFFF', text='#6A2341', muted='#8A5A6C', primary='#D6457A', on_primary='#FFFFFF', accent='#2FB3A6', line='#F2C9B4'),
    fonts=dict(heading='DM Serif Display', script='Sacramento', body='Poppins'), title='heading', tc='#6A2341', card='rounded', photo='circle')

# 8 Tropical Blush
def p8(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: monstera(70, '#3f8f6e', '#2b6e52', '#fbeef0'), lambda r: palm(80, '#2f8c6d', '#1f6a50'),
                               lambda r: leaf(80, 26, '#f19a9a', '#d96c6c', 1.3), lambda r: leaf(70, 22, '#9cc98a', '#4f8c5e', 1.2, half='#7fb46f')], 105)
add(slug='tropical-blush', name='Tropical Blush', category='Floral', tags=['tropis', 'daun', 'pink', 'hijau', 'monstera'],
    desc='Daun monstera, palem, dan daun merah muda bernuansa tropis yang segar.', bg='#fbeef0', pattern=p8,
    panel=('pill', '#ffffff', '#3f8f6e'),
    orn=lambda rnd, W, H, m: corners(W, H, m, leafy=True, tl=monstera(120, '#3f8f6e', '#2b6e52', '#fbeef0'), tr=palm(130, '#2f8c6d', '#1f6a50'),
                                             bl=leaf(150, 46, '#f19a9a', '#d96c6c', 1.5), br=monstera(120, '#3f8f6e', '#2b6e52', '#fbeef0')),
    corner=monstera(100, '#3f8f6e', '#2b6e52', '#ffffff'),
    colors=dict(bg='#FDF5F6', alt='#EDF5EF', surface='#FFFFFF', text='#2F5D4C', muted='#6A857A', primary='#3F8F6E', on_primary='#FFFFFF', accent='#E98A8A', line='#F5CFCF'),
    fonts=dict(heading='Cormorant Garamond', script='Great Vibes', body='Jost'), title='script', tc='#2F5D4C', card='rounded', photo='pill')

# 9 Folk Bloom
def p9(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: flower(36, 8, 'pointed', '#f7a823', '#e8553a', 2.2, '#3aa04a', 8, dots='#1f4e9a'),
                               lambda r: flower(34, 6, 'heart', '#3aa3d6', '#1f4e9a', 2.4, '#e8317d', 7, inner='#f7a823'),
                               lambda r: flower(44, 14, 'round', '#e8317d', '#f7a823', 2.2, '#1f4e9a', 8, inner='#3aa3d6'),
                               lambda r: leaf(80, 22, '#4caf50', '#ffffff', 2)], 96)
add(slug='folk-bloom', name='Folk Bloom', category='Ceria', tags=['warna-warni', 'folk', 'bunga', 'ceria', 'cerah'],
    desc='Bunga folk warna-warni bergaris tegas di atas putih gading, ceria dan muda.', bg='#fdfbf3', pattern=p9,
    panel=('rect', '#ffffff', '#e8317d'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=flower(70, 14, 'round', '#e8317d', '#f7a823', 2.4, '#1f4e9a', 14, inner='#3aa3d6') + g(leaf(120, 32, '#4caf50', '#ffffff', 2), 50, 40, 140),
                                             br=flower(64, 6, 'heart', '#3aa3d6', '#1f4e9a', 2.6, '#e8317d', 12, inner='#f7a823') + g(leaf(120, 32, '#4caf50', '#ffffff', 2), -50, 40, -140),
                                             floats=[(flower(30, 8, 'pointed', '#f7a823', '#e8553a', 2, '#3aa04a', 7), .84, .14, .9)]),
    corner=flower(60, 14, 'round', '#e8317d', '#f7a823', 2.4, '#1f4e9a', 12, inner='#3aa3d6'),
    colors=dict(bg='#FDFBF3', alt='#FFF1F6', surface='#FFFFFF', text='#1F3F7A', muted='#5D6B8A', primary='#E8317D', on_primary='#FFFFFF', accent='#F7A823', line='#F6C9DA'),
    fonts=dict(heading='Fraunces', script='Pacifico', body='DM Sans'), title='script', tc='#1F3F7A', card='rounded', photo='circle')

# 10 Teal Garden
def p10(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.2, 3), '#6cc4c4', op=.6) for _ in range(int(W * H / 2500)))
    o += scatter(rnd, W, H, [lambda r: flower(44, 6, 'pointed', '#b6327f', '#ffffff', 2, '#bfe9ea', 6, vein='#8a1f5e', dots='#2a9c9c'),
                             lambda r: flower(40, 6, 'pointed', '#f29a1f', '#ffffff', 2, '#bfe9ea', 6, vein='#d4581b'),
                             lambda r: flower(18, 10, 'round', '#e3456f', '#ffffff', 1.2, '#f7c948', 4),
                             lambda r: leaf(70, 22, 'none', '#bfe9ea', 1.4, stroke='#bfe9ea')], 98)
    return o
add(slug='teal-garden', name='Teal Garden', category='Ceria', tags=['teal', 'tosca', 'bunga', 'magenta', 'oranye'],
    desc='Bunga magenta dan oranye bergaris putih di atas hijau tosca berbintik, segar dan modern.', bg='#1f8b8b', pattern=p10,
    panel=('rect', '#fdf8ef', '#b6327f'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=flower(74, 6, 'pointed', '#b6327f', '#ffffff', 2.2, '#bfe9ea', 10, vein='#8a1f5e', dots='#2a9c9c'),
                                             br=flower(70, 6, 'pointed', '#f29a1f', '#ffffff', 2.2, '#bfe9ea', 10, vein='#d4581b'),
                                             floats=[(flower(22, 10, 'round', '#e3456f', '#ffffff', 1.2, '#f7c948', 5), .84, .14, .9)]),
    corner=flower(60, 6, 'pointed', '#b6327f', '#ffffff', 2, '#bfe9ea', 9, vein='#8a1f5e'),
    colors=dict(bg='#FDF8EF', alt='#E4F4F3', surface='#FFFFFF', text='#12595A', muted='#4F7C7C', primary='#1F8B8B', on_primary='#FFFFFF', accent='#B6327F', line='#BFE3E1'),
    fonts=dict(heading='Playfair Display', script='Dancing Script', body='Poppins'), title='script', tc='#12595A', card='rounded', photo='circle')

# 11 Blue Floral
B1, B2, B3 = '#1f4e9a', '#6f9bd6', '#dfe9f7'
def p11(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 4), rnd.choice([B1, B2]), op=.8) for _ in range(int(W * H / 3000)))
    o += scatter(rnd, W, H, [lambda r: flower(42, 12, 'round', B3, B1, 1.6, B1, 9, dots='#ffffff'), lambda r: flower(40, 8, 'pointed', B2, B1, 1.6, B1, 7, vein=B1, dots='#ffffff'),
                             lambda r: flower(24, 12, 'round', B2, B1, 1.2, B1, 5), lambda r: leaf(70, 20, B3, B1, 1.2), lambda r: sprig(70, B1)], 96)
    return o
add(slug='blue-floral', name='Blue Floral', category='Floral', tags=['biru', 'putih', 'bunga', 'segar', 'lineart'],
    desc='Rangkaian bunga dan daun berbagai rona biru di atas putih, bersih dan segar.', bg='#ffffff', pattern=p11,
    panel=('oval', '#ffffff', B1),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=flower(70, 12, 'round', B2, B1, 1.8, B1, 14, dots='#ffffff') + g(leaf(110, 30, B3, B1, 1.4), 40, 40, 140),
                                             br=flower(70, 8, 'pointed', B2, B1, 1.8, B1, 12, vein=B1, dots='#ffffff') + g(sprig(110, B1), -30, 30, -150),
                                             floats=[(flower(24, 12, 'round', B2, B1, 1.2, B1, 5), .84, .15, .9)]),
    corner=flower(60, 12, 'round', B2, B1, 1.6, B1, 11, dots='#ffffff'),
    colors=dict(bg='#FFFFFF', alt='#EEF3FB', surface='#FFFFFF', text='#1F3F7A', muted='#5E7194', primary='#1F4E9A', on_primary='#FFFFFF', accent='#6F9BD6', line='#C9D8EF'),
    fonts=dict(heading='Cormorant Garamond', script='Parisienne', body='Montserrat'), title='script', tc='#1F3F7A', card='rounded', photo='circle')

# 12 Daun Hijau
G = ['#7cbf3f', '#a6d65a', '#3f8a4f', '#2f6b4a', '#5aa04a']
def p12(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: leaf(r.uniform(70, 100), r.uniform(26, 36), r.choice(G), '#173b2a', 1.4, half=r.choice(G))], 52, scale=(.85, 1.2), jitter=.4)
add(slug='daun-hijau', name='Green Leaves', category='Minimalis', tags=['hijau', 'daun', 'gelap', 'alam', 'segar'],
    desc='Daun hijau berlapis di atas latar gelap, segar dan menenangkan.', bg='#102522', pattern=p12,
    panel=('rect', '#f3f7ea', '#3f8a4f'),
    orn=lambda rnd, W, H, m: corners(W, H, m, leafy=True, tl=leaf(150, 50, '#a6d65a', '#173b2a', 1.8, half='#7cbf3f'), tr=leaf(140, 46, '#5aa04a', '#173b2a', 1.8, half='#3f8a4f'),
                                             bl=leaf(150, 50, '#7cbf3f', '#173b2a', 1.8, half='#a6d65a'), br=leaf(150, 50, '#3f8a4f', '#173b2a', 1.8, half='#5aa04a')),
    corner=leaf(150, 50, '#7cbf3f', '#173b2a', 1.8, half='#a6d65a'),
    colors=dict(bg='#F3F7EA', alt='#E2EDD6', surface='#FFFFFF', text='#1D3B2A', muted='#55705E', primary='#2F6B4A', on_primary='#FFFFFF', accent='#7CBF3F', line='#CFE0BE'),
    fonts=dict(heading='Lora', script='Alex Brush', body='Jost'), title='script', tc='#1D3B2A', card='rounded', photo='pill')

# 13 Retro Bloom
def p13(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 5), '#c8361f') for _ in range(int(W * H / 6000)))
    o += scatter(rnd, W, H, [lambda r: flower(44, 8, 'round', '#c8361f', None, 1, '#f2d16b', 10, inner='#e36a3a', vein='#f08a5b'),
                             lambda r: flower(40, 8, 'round', '#f0a91f', None, 1, '#13294b', 9, vein='#f7c96b'),
                             lambda r: flower(36, 8, 'round', '#13294b', None, 1, '#f2d16b', 8, vein='#5a7ba8'),
                             lambda r: flower(30, 6, 'round', '#3f78a8', None, 1, '#f2d16b', 7, inner='#7aa6cc'),
                             lambda r: leaf(40, 12, '#13294b', '#5a7ba8', 1)], 100)
    return o
add(slug='retro-bloom', name='Retro Bloom', category='Ceria', tags=['retro', 'bunga', 'merah', 'kuning', 'navy'],
    desc='Bunga retro merah, kuning, dan biru tua di atas krem, hangat dan vintage.', bg='#fbf6e6', pattern=p13,
    panel=('circle', '#fffdf5', '#c8361f'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=flower(80, 8, 'round', '#f0a91f', None, 1, '#13294b', 16, vein='#f7c96b'),
                                             br=flower(80, 8, 'round', '#c8361f', None, 1, '#f2d16b', 18, inner='#e36a3a', vein='#f08a5b'),
                                             floats=[(flower(30, 8, 'round', '#13294b', None, 1, '#f2d16b', 7), .85, .14, .9), (flower(26, 6, 'round', '#3f78a8', None, 1, '#f2d16b', 6), .14, .86, .9)]),
    corner=flower(60, 8, 'round', '#c8361f', None, 1, '#f2d16b', 13, inner='#e36a3a'),
    colors=dict(bg='#FBF6E6', alt='#F6EACB', surface='#FFFDF5', text='#13294B', muted='#5A6680', primary='#C8361F', on_primary='#FFFFFF', accent='#F0A91F', line='#EBD9AA'),
    fonts=dict(heading='Fraunces', script='Fraunces', body='DM Sans'), title='heading', italic=True, tc='#13294B', card='rounded', photo='circle')

# 14 Blue Leaves
BL = ['#1d4f91', '#2f6db5', '#7fb3e6', '#a9cdf0']
def p14(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 5), '#1d4f91', op=.8) for _ in range(int(W * H / 5000)))
    o += scatter(rnd, W, H, [lambda r: leaf(r.uniform(70, 100), 32, r.choice(BL), '#cfe3f7', 1.4), lambda r: sprig(80, r.choice(BL[2:])),
                             lambda r: leaf(60, 22, '#e8b84a', '#1d4f91', 1.4), lambda r: leaf(50, 16, '#8fae4a', '#3e5a1f', 1.2), lambda r: fern(80, '#7fb3e6', 7)], 100)
    return o
add(slug='blue-leaves', name='Blue Leaves', category='Minimalis', tags=['biru', 'daun', 'putih', 'kuning', 'cat air'],
    desc='Daun-daun biru bergaya cat air dengan aksen kuning dan hijau di atas putih.', bg='#ffffff', pattern=p14,
    panel=('rect', '#ffffff', '#1d4f91'),
    orn=lambda rnd, W, H, m: corners(W, H, m, leafy=True, tl=leaf(160, 54, '#2f6db5', '#cfe3f7', 1.8), tr=leaf(120, 40, '#e8b84a', '#1d4f91', 1.6),
                                             bl=fern(170, '#7fb3e6', 9), br=leaf(160, 54, '#1d4f91', '#cfe3f7', 1.8)),
    corner=leaf(140, 48, '#2f6db5', '#cfe3f7', 1.8),
    colors=dict(bg='#FFFFFF', alt='#EEF5FC', surface='#FFFFFF', text='#1D4F91', muted='#5B7699', primary='#1D4F91', on_primary='#FFFFFF', accent='#E8B84A', line='#CADDF2'),
    fonts=dict(heading='Josefin Sans', script='Sacramento', body='Josefin Sans'), title='script', tc='#1D4F91', card='rounded', photo='pill')

# 15 Autumn Pastel
AP = ['#f26b4f', '#f7c548', '#f4a582', '#7fc8b8', '#b9d36c', '#f08e8e', '#2fae9b']
def p15(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(60, 130), '#dcebcf', op=.6) for _ in range(18))
    o += scatter(rnd, W, H, [lambda r: leaf(r.uniform(60, 90), 26, r.choice(AP), '#4a2a1f', 1.2, curve=r.uniform(-.1, .1)),
                             lambda r: sprig(80, '#c0392b', 4, berry=r.choice(['#e74c3c', '#f1c40f', '#2fae9b']))], 92)
    return o
add(slug='autumn-pastel', name='Autumn Pastel', category='Ceria', tags=['daun', 'pastel', 'warna-warni', 'musim gugur', 'segar'],
    desc='Daun pastel warna-warni bergaris halus dengan buah beri kecil, lembut dan ceria.', bg='#f6f8ee', pattern=p15,
    panel=('pill', '#fffdf6', '#f26b4f'),
    orn=lambda rnd, W, H, m: corners(W, H, m, leafy=True, tl=leaf(150, 48, '#f26b4f', '#4a2a1f', 1.6), tr=leaf(130, 42, '#7fc8b8', '#4a2a1f', 1.6),
                                             bl=leaf(140, 46, '#f7c548', '#4a2a1f', 1.6), br=leaf(150, 48, '#2fae9b', '#4a2a1f', 1.6)),
    corner=leaf(140, 46, '#f26b4f', '#4a2a1f', 1.6),
    colors=dict(bg='#FBFCF5', alt='#EEF5E4', surface='#FFFFFF', text='#8A3324', muted='#8C6A5E', primary='#E25A3F', on_primary='#FFFFFF', accent='#2FAE9B', line='#F4D2C2'),
    fonts=dict(heading='Lora', script='Dancing Script', body='Quicksand'), title='script', tc='#8A3324', card='rounded', photo='pill')

# 16 Botanical Cream
BC = ['#9ccc3d', '#3f9b5a', '#1f6f9c', '#5a5bb5', '#f2b33d', '#2fb5a0']
def p16(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 4), rnd.choice(['#7a6a8a', '#e09b3d', '#2fb5a0'])) for _ in range(int(W * H / 4000)))
    o += scatter(rnd, W, H, [lambda r: leaf(80, 26, r.choice(BC), '#ffffff', 1.2), lambda r: fern(90, r.choice(BC), 8),
                             lambda r: flower(20, 5, 'round', '#f28a4b', '#c4612a', 1, '#f7c948', 4), lambda r: flower(14, 5, 'round', '#4a90d9', None, 1, '#ffffff', 3)], 98)
    return o
add(slug='botanical-cream', name='Botanical Cream', category='Floral', tags=['daun', 'botanikal', 'krem', 'warna-warni', 'alam'],
    desc='Ragam daun dan pakis warna-warni dengan bunga mungil di atas krem lembut.', bg='#f8f2d4', pattern=p16,
    panel=('rect', '#fffcef', '#3f9b5a'),
    orn=lambda rnd, W, H, m: corners(W, H, m, leafy=True, tl=fern(180, '#3f9b5a', 10), tr=leaf(130, 42, '#5a5bb5', '#ffffff', 1.6),
                                             bl=leaf(140, 46, '#9ccc3d', '#ffffff', 1.6), br=fern(180, '#1f6f9c', 10),
                                             floats=[(flower(22, 5, 'round', '#f28a4b', '#c4612a', 1, '#f7c948', 5), .84, .16, .9)]),
    corner=fern(160, '#3f9b5a', 10),
    colors=dict(bg='#FCF8E6', alt='#F2EED2', surface='#FFFFFF', text='#2F4A2C', muted='#677561', primary='#3F9B5A', on_primary='#FFFFFF', accent='#F28A4B', line='#E3DDB4'),
    fonts=dict(heading='Cormorant Garamond', script='Great Vibes', body='Quicksand'), title='script', tc='#2F4A2C', card='rounded', photo='pill')

# 17 Paisley Navy
def p17(rnd, W, H, m):
    o = ''.join(circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 120), '#0d1d47', op=.4) for _ in range(20))
    o += scatter(rnd, W, H, [lambda r: paisley(70), lambda r: fern(90, '#4cb5c9', 8), lambda r: flower(22, 6, 'round', '#4cb5c9', '#e9e3d4', 1.2, '#c39a5a', 5),
                             lambda r: leaf(70, 20, '#e9e3d4', '#c39a5a', 1.2)], 108)
    return o
add(slug='paisley-navy', name='Paisley Navy', category='Elegan', tags=['paisley', 'navy', 'tosca', 'klasik', 'mewah'],
    desc='Paisley gading dan tosca dengan sulur daun di atas biru tua, klasik dan mewah.', bg='#13265a', pattern=p17,
    panel=('pill', '#f7f2e6', '#c39a5a'),
    orn=lambda rnd, W, H, m: corners(W, H, m, bl=paisley(170), br=g(paisley(170), 0, 0, 0, (-1, 1)), tl=fern(160, '#4cb5c9', 10),
                                             floats=[(flower(26, 6, 'round', '#4cb5c9', '#e9e3d4', 1.2, '#c39a5a', 6), .84, .14, .9)]),
    corner=paisley(150),
    colors=dict(bg='#F7F2E6', alt='#E8EEF6', surface='#FFFFFF', text='#13265A', muted='#56638A', primary='#13265A', on_primary='#FFFFFF', accent='#C39A5A', line='#DCCBA6'),
    fonts=dict(heading='Cinzel', script='Pinyon Script', body='Cormorant Garamond'), title='script', tc='#13265A', card='square', photo='pill')

# 18 Seigaiha Biru
def p18(rnd, W, H, m):
    o = ''; r = 34
    for row in range(int(H / (r * .55)) + 3):
        for col in range(int(W / (r * 2)) + 2):
            x = col * r * 2 + (row % 2) * r; y = row * r * .55
            o += g(seigaiha(r), x, y)
    return o
add(slug='seigaiha-biru', name='Blue Seigaiha', category='Minimalis', tags=['biru', 'ombak', 'pola', 'jepang', 'klasik'],
    desc='Pola sisik ombak bertingkat biru dan gading dengan kipas perak, rapi dan klasik.', bg='#1d4f91', pattern=p18,
    panel=('circle', '#fbf6ec', '#1d4f91'),
    orn=lambda rnd, W, H, m: [(sprig(150, '#d9b766', 7), 'sway-l', W * .5 - (150 if m else 290), H * .5, -20, .9 if m else 1.3),
                              (g(sprig(150, '#d9b766', 7), 0, 0, 0, (-1, 1)), 'sway-r', W * .5 + (150 if m else 290), H * .5, 20, .9 if m else 1.3)],
    corner=seigaiha(60),
    colors=dict(bg='#FBF6EC', alt='#E8EFF8', surface='#FFFFFF', text='#1D4F91', muted='#5A7195', primary='#1D4F91', on_primary='#FFFFFF', accent='#5B85BF', line='#C8D6EA'),
    fonts=dict(heading='Marcellus', script='Tangerine', body='Montserrat'), title='script', tc='#1D4F91', card='rounded', photo='circle')

# 19 Navy Blossom
def nb(r=70):
    return flower(r, 8, 'round', '#1f3a6e', '#8fa98a', 2, '#e3a93c', r * .22, inner='#28487f', vein='#8fa98a', dots='#e3a93c')
def p19(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: nb(r.uniform(55, 75))], 120, scale=(.9, 1.1), jitter=.3)
add(slug='navy-blossom', name='Navy Blossom', category='Elegan', tags=['navy', 'bunga', 'emas', 'gelap', 'mewah'],
    desc='Bunga besar biru tua bergaris hijau sage dengan putik emas, anggun dan dramatis.', bg='#0e1a33', pattern=p19,
    panel=('rect', '#f5efe0', '#e3a93c'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=nb(90), br=nb(90), floats=[(nb(40), .86, .12, .9)]),
    corner=nb(70),
    colors=dict(bg='#F5EFE0', alt='#E6EAF2', surface='#FFFFFF', text='#13264A', muted='#566381', primary='#1F3A6E', on_primary='#FFFFFF', accent='#E3A93C', line='#D9CBA8'),
    fonts=dict(heading='Playfair Display', script='Alex Brush', body='Lato'), title='script', tc='#13264A', card='rounded', photo='circle')

# 20 Daisy Samudra
def p20(rnd, W, H, m):
    return scatter(rnd, W, H, [lambda r: daisy(r.uniform(52, 66), 20, '#f6dcbc', '#2b2b2b', '#e08a2a', '#b35a12')], 128, scale=(.9, 1.1), jitter=.25)
add(slug='daisy-samudra', name='Ocean Daisy', category='Ceria', tags=['daisy', 'biru', 'krem', 'oranye', 'retro'],
    desc='Bunga daisy krem bergaris tangan di atas biru samudra, hangat dan retro.', bg='#13567a', pattern=p20,
    panel=('oval', '#fdf3e3', '#e08a2a'),
    orn=lambda rnd, W, H, m: corners(W, H, m, tl=daisy(90, 22, '#f6dcbc', '#2b2b2b', '#e08a2a', '#b35a12'), br=daisy(90, 22, '#f6dcbc', '#2b2b2b', '#e08a2a', '#b35a12'),
                                             floats=[(daisy(36, 18, '#f6dcbc', '#2b2b2b', '#e08a2a', '#b35a12'), .86, .14, .9)]),
    corner=daisy(70, 20, '#f6dcbc', '#2b2b2b', '#e08a2a', '#b35a12'),
    colors=dict(bg='#FDF3E3', alt='#E3EEF4', surface='#FFFFFF', text='#13567A', muted='#557A8D', primary='#13567A', on_primary='#FFFFFF', accent='#E08A2A', line='#EBCFA5'),
    fonts=dict(heading='DM Serif Display', script='Sacramento', body='Poppins'), title='script', tc='#13567A', card='rounded', photo='circle')

if __name__ == '__main__':
    only = sys.argv[1:]
    for s in SPECS:
        if only and s['slug'] not in only: continue
        build(s); print('ok', s['slug'])
