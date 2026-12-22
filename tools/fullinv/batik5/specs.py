"""Spesifikasi batch batik5 (15 Des 2026): 5 desain dari 5 gambar batik referensi Deni.
Hanya inspirasi motif & warna; semua digambar ulang dengan kode (motifs5.py)."""
import math, random
from motifs5 import (f, g, path, circle, P, bleaf, sekar, sprig, kawung_tile, kawung_field, ring_dot, star8, truntum_field,
                     mega, lotus, parang_strip, paisley, mandala, swirl, feather_leaf, dots_arc, daisy_line)

SPECS = []

# 22 Des 2026: ornamen besar jadi elemen hidup. Saat build.py mengisi LIVE = [], baris motif terdepan
# tidak dicetak ke latar tetapi dikumpulkan di sini: (tepi, baris, x, y, svg).
LIVE = None


def taruh(svg, up, row, rows, x, y):
    if LIVE is not None and row >= rows - (1 if up else 2):
        LIVE.append(('atas' if up else 'bawah', row, x, y, svg)); return ''
    return svg


def add(**k):
    SPECS.append(k)


def scatter(rnd, W, H, items, cell, jitter=.45, rot=(0, 360), scale=(.8, 1.15), y0=0, skip=None):
    out = []
    for r in range(int(H / cell) + 2):
        for c in range(int(W / cell) + 2):
            x = (c + (r % 2) * .5) * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            y = y0 + r * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            if skip and skip(x, y): continue
            out.append(g(rnd.choice(items)(rnd), x, y, rnd.uniform(*rot), rnd.uniform(*scale)))
    return ''.join(out)


def pbox_std(mob_wh=(300, 540), desk_wh=(540, 680), cyk=.5):
    def fn(W, H, m):
        w, h = mob_wh if m else desk_wh
        cy = H * (cyk + (.02 if m else 0))
        return W / 2 - w / 2, cy - h / 2, w, h
    return fn


def hamparan(rnd, W, y, depth, k, items, up=False, ground=None, rows=4, step=36, extras=None):
    """Hamparan motif padat setinggi depth; tepi luar di y. up=True = menggantung dari atas. ground = warna tanah bergelombang."""
    s = ''
    sg = -1 if not up else 1
    if ground:
        pts = ''.join(f'Q{f(W*(i+.5)/8)} {f(y + sg*depth*(.88 if i % 2 else .6))} {f(W*(i+1)/8)} {f(y + sg*depth*.58)}' for i in range(8))
        s += f'<path d="M0 {f(y + sg*depth*.55)}{pts}L{f(float(W))} {f(y - sg*40)}L0 {f(y - sg*40)}Z" fill="{ground}"/>'
    n = int(W / (step * k)) + 3
    for row in range(rows):
        for i in range(n):
            x = i * W / (n - 3) + rnd.uniform(-14, 14) - 30
            dy = row * depth * (.85 / rows) + rnd.uniform(0, depth * .14)
            s += taruh(g(rnd.choice(items)(rnd), x, y + sg * dy, rnd.uniform(0, 360), rnd.uniform(1.0, 1.3) * (1 - row * .1)), up, row, rows, x, y + sg * dy)
    for i in range(int(W / 34)):
        x = rnd.uniform(0, W)
        yy = y + sg * depth * rnd.uniform(.95, 1.3)
        if extras: s += g(rnd.choice(extras)(rnd), x, yy, rnd.uniform(0, 360))
    return s


def pbox_open(W, H, m):
    if m: return W / 2 - 145, H * .46 - 220, 290, 440
    return W / 2 - 280, H * .46 - 260, 560, 520


def clip(id_, d, body):
    return f'<defs><clipPath id="{id_}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{id_})">{body}</g>'


# =====================================================================
# 1. SEKAR SOGAN — sogan hitam-cokelat: rangkaian daun isen cecek & melati, kawung, truntum
# =====================================================================
SG = dict(bg='#17110d', br='#b5713a', br2='#8a4f24', cr='#f3e7d3', dot='#efe2cc')


def sg_leaf(r, l=None):
    l = l or r.uniform(60, 96)
    return bleaf(l, fill=r.choice([SG['bg'], SG['br2']]), line=SG['br'], dot=SG['dot'])


def sg_cluster(rnd, n, cx, cy, spread):
    out = ''
    for i in range(n):
        a = rnd.uniform(0, 360)
        rr = spread * math.sqrt(rnd.random())
        x, y = cx + math.cos(math.radians(a)) * rr, cy + math.sin(math.radians(a)) * rr
        if rnd.random() < .62:
            out += g(sg_leaf(rnd), x, y, rnd.uniform(0, 360))
        else:
            out += g(sekar(rnd.uniform(9, 16), 5, SG['cr'], SG['br'], SG['br2'], dots=SG['bg']), x, y, rnd.uniform(0, 72))
    return out


def sg_pattern(rnd, W, H, m):
    s = truntum_field(W, H, 26 if m else 32, SG['dot'], SG['br'], SG['bg'])
    # pita diagonal rangkaian daun dari kiri atas ke kanan bawah
    k = 1 if m else 1.4
    for i in range(int((W + H) / (70 * k))):
        t = i / max(1, (W + H) / (70 * k) - 1)
        s += sg_cluster(rnd, 5, -40 + (W + 80) * t, -40 + (H + 80) * t, 70 * k)
    return s


def sg_cover_bg(rnd, W, H, m):
    s = truntum_field(W, H, 26 if m else 34, SG['dot'], SG['br'], SG['bg'])
    # blok kawung di kiri bawah, tepi lengkung
    kw = (W * .62, H * .42) if m else (W * .34, H * .62)
    d = f'M0 {f(H - kw[1])}C{f(kw[0]*.55)} {f(H - kw[1]*.92)} {f(kw[0]*.9)} {f(H - kw[1]*.55)} {f(kw[0])} {f(float(H))}L0 {f(float(H))}Z'
    s += clip('kwc' + ('m' if m else 'd'), d, kawung_field(kw[0] + 60, kw[1] + 60, 34 if m else 44, fill=SG['br'], line=SG['cr'], center=SG['cr'], bg=SG['bg']).replace('<g transform="translate(', '<g transform="translate(', 1) if False else
                g(kawung_field(kw[0] + 60, kw[1] + 60, 34 if m else 44, fill=SG['br'], line=SG['cr'], center=SG['cr'], bg=SG['bg']), 0, H - kw[1]))
    s += path(d, 'none', SG['br'], 3)
    # rangkaian daun besar menyilang (kiri atas -> kanan bawah)
    k = 1 if m else 1.5
    for i in range(12 if m else 15):
        t = i / (11 if m else 14)
        s += sg_cluster(rnd, 11, W * (-.05 + 1.1 * t), H * (.0 + 1.0 * t) - (0 if m else 30), 70 * k)
    for (x, y) in ([(W * .92, H * .12), (W * .05, H * .55), (W * .95, H * .4)] if m else [(W * .9, H * .18), (W * .08, H * .35), (W * .75, H * .1)]):
        s += sg_cluster(rnd, 12, x, y, 70 * k)
    return s


def sg_items(k=1):
    return [lambda r: bleaf(r.uniform(60, 90) * k, fill=r.choice([SG['bg'], SG['br2'], SG['br']]), line=SG['br'] if r.random() < .6 else SG['cr'], dot=SG['dot']),
            lambda r: bleaf(r.uniform(50, 76) * k, fill=SG['br'], line=SG['bg'], dot=SG['cr']),
            lambda r: sekar(r.uniform(12, 20) * k, 5, SG['cr'], SG['br'], SG['br2'], dots=SG['bg']),
            lambda r: sekar(r.uniform(10, 16) * k, 5, SG['cr'], SG['br'], SG['br2'], dots=SG['bg']),
            lambda r: g(kawung_tile(r.uniform(30, 40) * k, fill=SG['br'], line=SG['cr'], center=SG['cr'], bg=SG['bg']), 0, 0, 45)]


def sg_extras(k=1):
    return [lambda r: sekar(r.uniform(6, 9) * k, 5, SG['cr'], SG['br'], SG['br2']), lambda r: ring_dot(3 * k, SG['dot']), lambda r: star8(6 * k, SG['br'])]


def sg_open_bg(rnd, W, H, m):
    k = 1 if m else 1.5
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{SG['bg']}"/>'
    for i in range(int(W * H / 5200)):
        s += g(ring_dot(2.2, '#3a2c22'), rnd.uniform(0, W), rnd.uniform(0, H))
    s += hamparan(rnd, W, H + 20, (170 if m else 170) * k, k, sg_items(k), ground=SG['br2'], extras=sg_extras(k))
    s += hamparan(rnd, W, -20, (80 if m else 90) * k, k * .8, sg_items(k * .8), up=True, rows=3, extras=sg_extras(k))
    return s


def sg_cover_orn_old(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(sprig(110 * k, SG['br'], SG['bg'], SG['dot'], 3, fcol=SG['cr']), 'sway-l', px + 10, py + ph * .55, -28, 1),
            (sprig(100 * k, SG['br'], SG['bg'], SG['dot'], 3, fcol=SG['cr']), 'sway-r', px + pw - 10, py + ph * .45, 150, 1),
            (sekar(18 * k, 5, SG['cr'], SG['br'], SG['br2'], dots=SG['bg']), 'breathe', px + pw * .5, py + 4, 0, 1),
            (sekar(12 * k, 5, SG['cr'], SG['br'], SG['br2']), 'float', px + pw * .2, py + ph - 10, 0, 1),
            (sekar(12 * k, 5, SG['cr'], SG['br'], SG['br2']), 'float', px + pw * .8, py + ph - 14, 0, 1)]


def sg_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(sprig(100 * k, SG['br'], SG['bg'], SG['dot'], 3, fcol=SG['cr']), 'sway-l', W * .1, H - 60 * k, -15, 1),
            (sprig(96 * k, SG['br'], SG['bg'], SG['dot'], 3, fcol=SG['cr']), 'sway-r', W * .9, H - 60 * k, 15, 1),
            (sekar(16 * k, 5, SG['cr'], SG['br'], SG['br2'], dots=SG['bg']), 'breathe', W * .5, H - 150 * k, 0, 1),
            (sekar(10 * k, 5, SG['cr'], SG['br'], SG['br2']), 'float', W * .3, H - 200 * k, 0, 1),
            (sekar(10 * k, 5, SG['cr'], SG['br'], SG['br2']), 'float', W * .72, H - 210 * k, 0, 1)]


def sg_corner(rnd):
    return g(sprig(110, SG['br'], '#2a1c12', SG['dot'], 3, fcol='#f3e7d3'), 20, 0, 20) + g(sekar(12, 5, '#f3e7d3', SG['br'], SG['br2']), 70, -30)


add(slug='sekar-sogan', name='Sogan Blossom', category='Tradisional', tags=['batik', 'sogan', 'cokelat', 'hitam', 'kawung', 'jawa', 'klasik'],
    desc='Batik sogan berlatar hitam: hamparan daun berisen cecek, melati, dan kawung tumbuh dari bawah dan menggantung dari atas. Klasik dan khidmat.',
    colors=dict(bg='#FBF6EE', alt='#F2E8DA', surface='#FFFFFF', text='#2A1A10', muted='#6E5643', primary='#7A4320', on_primary='#FFFFFF', accent='#A8642F', line='#E6D6C1'),
    fonts=dict(heading='Cormorant Garamond', script='Pinyon Script', body='Lato'), title='script', card='square', photo='pill',
    head='framed', edge='arch', alt_dark=True, accent_dark='#E3B27A', muted_dark='#E9DCCB', line_dark='#9A6A45',
    divider=lambda: sekar(10, 5, '#f3e7d3', SG['br'], SG['br2']),
    cover_bg=sg_open_bg, cover_orn=sg_cover_orn, panel_box=pbox_open,
    panel=('rect', '#17110d', '#17110d', .0), text_y=.5, tc='#F3E7D3', tc_accent='#E3B27A', cover_light=True,
    btn_cover='#B5713A', btn_cover_text='#FFFFFF',
    band_bg=lambda rnd, W, H, m: sg_pattern(rnd, W, H, m), band_dark=True, band_panel=('pill', '#17110d', '#B5713A'), band_acara=True, band_corners=False,
    corner=sg_corner, corner_size=76, accent_motif=lambda rnd: sekar(12, 5, '#f3e7d3', SG['br'], SG['br2']),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='framed', divider='flower', edge='arch', bg='soft', alt_dark=True, accent_dark='#E3B27A',
             panel='pill', panel_fill='#17110D', panel_stroke='#B5713A'),
    pattern=sg_pattern)


# =====================================================================
# 2. MEGA PESISIR — pesisiran: pita mega teal, parang marun, teratai jingga di atas kelabu krem
# =====================================================================
MP = dict(bg='#ece6e1', isen='#c9bdb6', mar='#7a1f3d', plum='#3e1a2c', teal='#178a7c', teal2='#bfe6dd', org='#e9612f', yel='#f4b63c', cr='#fff4de')


def mp_isen(rnd, W, H, dens=1.0):
    s = ''
    for i in range(int(W * H / 900 * dens)):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        s += g(swirl(rnd.uniform(4, 7), MP['isen'], 1.1, 1.2), x, y, rnd.uniform(0, 360))
    return s


def mp_pattern(rnd, W, H, m):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{MP["bg"]}"/>' + mp_isen(rnd, W, H, .5)
    k = 1 if m else 1.5
    for i in range(-1, int(H / (230 * k)) + 2):
        s += g(parang_strip((W + H) * 1.2, 30 * k, MP['mar'], '#f5eee6', '#c9a77a'), -H * .6, i * 230 * k, -32)
    for i in range(int(H / (160 * k)) + 2):
        s += g(mega(260 * k, MP['teal'], MP['teal2']), rnd.uniform(-80, W - 100), i * 160 * k + 60, rnd.uniform(-15, 15))
    s += scatter(rnd, W, H, [lambda r: lotus(r.uniform(18, 26) * k, MP['org'], MP['yel'], MP['cr'], MP['plum'])], 170 * k, .4, (0, 45), (.9, 1.1))
    return s


def mp_cover_bg(rnd, W, H, m):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{MP["bg"]}"/>' + mp_isen(rnd, W, H)
    k = 1 if m else 1.6
    # blok plum berpola kawung kecil di kiri atas & kanan bawah, tepi bergelombang
    for (x0, y0, sx, sy) in ([(0, 0, 1, 1), (W, H, -1, -1)]):
        w, h = (W * .55, H * .3) if m else (W * .3, H * .5)
        d = f'M{f(x0)} {f(y0)}L{f(x0 + sx*w)} {f(y0)}C{f(x0 + sx*w*.7)} {f(y0 + sy*h*.4)} {f(x0 + sx*w*.45)} {f(y0 + sy*h*.75)} {f(x0)} {f(y0 + sy*h)}Z'
        bx, by = min(x0, x0 + sx * w), min(y0, y0 + sy * h)
        s += clip(f'mpc{int(x0)}{"m" if m else "d"}', d, g(kawung_field(w + 40, h + 40, 22 if m else 28, fill=MP['plum'], line='#a8536f', center=MP['yel'], bg='#5a2340'), bx, by))
        s += path(d, 'none', MP['mar'], 3)
    # dua pita parang diagonal
    s += g(parang_strip(W * 2, 34 * k, MP['mar'], '#f5eee6', '#c9a77a'), -W * .3, H * (.78 if m else .86), -24)
    s += g(parang_strip(W * 2, 34 * k, MP['mar'], '#f5eee6', '#c9a77a'), -W * .3, H * (.2 if m else .12), -24)
    # pita mega teal melengkung
    for (x, y, r) in ([(-30, H * .4, -10), (W * .45, H * .62, 12), (W * .3, H * .1, 8)] if m else [(-40, H * .5, -8), (W * .62, H * .68, 10), (W * .55, H * .08, 6), (60, H * .9, -4)]):
        s += g(mega(300 * k, MP['teal'], MP['teal2']), x, y, r)
    # teratai
    for (x, y, r) in ([(W * .86, H * .1, 26), (W * .1, H * .88, 28), (W * .92, H * .56, 20)] if m else [(W * .9, H * .15, 44), (W * .1, H * .82, 46), (W * .2, H * .3, 30), (W * .8, H * .8, 32)]):
        s += g(lotus(r, MP['org'], MP['yel'], MP['cr'], MP['plum']), x, y, rnd.uniform(0, 30))
    return s


def mp_items(k=1):
    return [lambda r: lotus(r.uniform(24, 36) * k, MP['org'], MP['yel'], MP['cr'], MP['plum']),
            lambda r: lotus(r.uniform(18, 26) * k, MP['yel'], MP['org'], MP['cr'], MP['plum']),
            lambda r: mega(r.uniform(90, 130) * k, MP['teal'], MP['teal2'], r.uniform(7, 10) * k),
            lambda r: g(kawung_tile(r.uniform(28, 38) * k, fill=MP['plum'], line='#a8536f', center=MP['yel'], bg='#5a2340'), 0, 0, 45),
            lambda r: bleaf(r.uniform(50, 70) * k, fill=MP['teal'], line=MP['plum'], dot=MP['cr']),
            lambda r: lotus(r.uniform(22, 30) * k, MP['org'], MP['yel'], MP['cr'], MP['plum'])]


def mp_extras(k=1):
    return [lambda r: swirl(r.uniform(6, 9) * k, MP['mar'], 1.4 * k, 1.2), lambda r: circle(0, 0, 2.6 * k, r.choice([MP['org'], MP['teal'], MP['mar']])),
            lambda r: lotus(7 * k, MP['org'], MP['yel'], MP['cr'], MP['plum'])]


def mp_open_bg(rnd, W, H, m):
    k = 1 if m else 1.5
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{MP['bg']}"/>' + mp_isen(rnd, W, H, .22)
    s += hamparan(rnd, W, H + 20, 170 * k, k, mp_items(k), ground=MP['mar'], extras=mp_extras(k))
    s += hamparan(rnd, W, -20, 85 * k, k * .8, mp_items(k * .8), up=True, rows=3, extras=mp_extras(k))
    return s


def mp_cover_orn_old(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(lotus(26 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'breathe', px + pw * .5, py + 6, 0, 1),
            (mega(120 * k, MP['teal'], MP['teal2']), 'sway-l', px - 20 * k, py + ph * .7, -70, 1),
            (mega(120 * k, MP['teal'], MP['teal2']), 'sway-r', px + pw + 20 * k, py + ph * .3, 110, 1),
            (lotus(16 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'float', px + pw * .2, py + ph - 8, 0, 1),
            (lotus(16 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'float', px + pw * .8, py + ph - 8, 0, 1)]


def mp_cover_orn(rnd, W, H, m, box):
    k = 1 if m else 1.6
    return [(lotus(28 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'breathe', W * .16, H - 120 * k, 0, 1),
            (mega(120 * k, MP['teal'], MP['teal2'], 9 * k), 'sway-r', W * .62, H - 150 * k, -12, 1),
            (lotus(22 * k, MP['yel'], MP['org'], MP['cr'], MP['plum']), 'breathe', W * .86, H - 130 * k, 0, 1),
            (lotus(9 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'float', W * .34, H - 220 * k, 0, 1),
            (lotus(9 * k, MP['org'], MP['yel'], MP['cr'], MP['plum']), 'float', W * .7, 100 * k, 0, 1)]


def mp_corner(rnd):
    return g(mega(110, MP['teal'], MP['teal2']), 0, -10, -55) + g(lotus(20, MP['org'], MP['yel'], MP['cr'], MP['plum']), 44, -44)


add(slug='mega-pesisir', name='Coastal Clouds', category='Tradisional', tags=['batik', 'pesisir', 'marun', 'teal', 'jingga', 'mega mendung', 'parang', 'berwarna'],
    desc='Batik pesisiran yang ceria: hamparan teratai jingga, pita mega teal, daun, dan kawung ungu di atas kelabu krem berisen ukel.',
    colors=dict(bg='#FBF8F5', alt='#F1ECE8', surface='#FFFFFF', text='#3A1424', muted='#6F5560', primary='#7A1F3D', on_primary='#FFFFFF', accent='#178A7C', line='#E8D9DE'),
    fonts=dict(heading='Playfair Display', script='Great Vibes', body='Lato'), title='head', italic=True, card='rounded', photo='rounded',
    head='badge', edge='wave', alt_dark=False,
    divider=lambda: lotus(10, MP['org'], MP['yel'], MP['cr'], MP['plum']),
    cover_bg=mp_open_bg, cover_orn=mp_cover_orn, panel_box=pbox_open,
    panel=('rect', '#ece6e1', '#ece6e1', .0), text_y=.5, tc='#3A1424', tc_accent='#178A7C',
    band_bg=lambda rnd, W, H, m: mp_pattern(rnd, W, H, m), band_dark=False, band_panel=('pill', '#ffffff', '#7A1F3D'), band_acara=True, band_corners=False,
    corner=mp_corner, corner_size=74, accent_motif=lambda rnd: lotus(12, MP['org'], MP['yel'], MP['cr'], MP['plum']),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='badge', divider='flower', edge='wave', bg='soft', alt_dark=False, panel='pill',
             panel_fill='#ffffff', panel_stroke='#7A1F3D'),
    pattern=mp_pattern)


# =====================================================================
# 3. BUKETAN KORAL — buketan putih: paisley, mandala, ulir & daun bergaris navy-teal-peach (bingkai atas & bawah)
# =====================================================================
BK = dict(navy='#1f4e6b', teal='#2ba8a0', peach='#f4bca6', coral='#e46f58', sky='#8fc6d6', bg='#ffffff')


def bk_items(k=1):
    return [lambda r: mandala(r.uniform(26, 40) * k, (BK['navy'], BK['teal'], BK['peach'], BK['coral'])),
            lambda r: mandala(r.uniform(20, 32) * k, (BK['peach'], BK['coral'], BK['teal'], BK['navy'])),
            lambda r: paisley(r.uniform(22, 32) * k, BK['navy'], BK['teal'], BK['peach']),
            lambda r: paisley(r.uniform(20, 28) * k, BK['teal'], BK['peach'], BK['coral'], '#ffffff', BK['navy']),
            lambda r: feather_leaf(r.uniform(56, 80) * k, BK['teal'], BK['navy']),
            lambda r: feather_leaf(r.uniform(50, 70) * k, BK['sky'], BK['navy']),
            lambda r: swirl(r.uniform(16, 24) * k, BK['navy'], None, 1.4),
            lambda r: daisy_line(r.uniform(8, 12) * k, BK['navy'], '#ffffff')]


def bk_border(rnd, W, y, depth, k, up=False):
    """Hamparan padat setinggi depth, tepi luar di y; up=True = menggantung dari atas."""
    s = ''
    n = int(W / (34 * k)) + 3
    for row in range(4):
        for i in range(n):
            x = i * W / (n - 3) + rnd.uniform(-14, 14) - 30
            dy = row * depth * .26 + rnd.uniform(0, depth * .16)
            yy = y - dy if not up else y + dy
            s += taruh(g(rnd.choice(bk_items(k))(rnd), x, yy, rnd.uniform(0, 360), rnd.uniform(1.0, 1.35) * (1 - row * .12)), up, row, 4, x, yy)
    # percikan titik & daisy di tepi dalam
    for i in range(int(W / 30)):
        x = rnd.uniform(0, W)
        yy = (y - depth * rnd.uniform(.95, 1.35)) if not up else (y + depth * rnd.uniform(.95, 1.35))
        s += g(rnd.choice([lambda: daisy_line(rnd.uniform(5, 8) * k, BK['navy'], '#ffffff'), lambda: circle(0, 0, rnd.uniform(2, 3.5) * k, rnd.choice([BK['teal'], BK['coral'], BK['navy']])),
                           lambda: swirl(rnd.uniform(8, 12) * k, BK['navy'], None, 1.1)])(), x, yy, rnd.uniform(0, 360))
    return s


def bk_pattern(rnd, W, H, m):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="#ffffff"/>'
    s += scatter(rnd, W, H, bk_items(.9 if m else 1.1), 78 if m else 96, .4, (0, 360), (.85, 1.1))
    return s


def bk_cover_bg(rnd, W, H, m):
    k = 1 if m else 1.5
    s = f'<rect width="{W}" height="{f(float(H))}" fill="#ffffff"/>'
    s += bk_border(rnd, W, H + 20, (150 if m else 170) * k, k)
    s += bk_border(rnd, W, -20, (80 if m else 90) * k, k * .8, up=True)
    return s


def bk_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(mandala(30 * k, (BK['navy'], BK['teal'], BK['peach'], BK['coral'])), 'breathe', px + 6, py + ph - 20 * k, 0, 1),
            (paisley(26 * k, BK['navy'], BK['teal'], BK['peach']), 'sway-r', px + pw - 6, py + ph - 30 * k, 30, 1),
            (feather_leaf(70 * k, BK['teal'], BK['navy']), 'sway-l', px + 30 * k, py + ph - 30 * k, -40, 1),
            (swirl(16 * k, BK['navy'], None, 1.4), 'float', px + pw * .82, py + 30 * k, 0, 1),
            (daisy_line(9 * k, BK['navy'], '#ffffff'), 'float', px + pw * .16, py + 40 * k, 0, 1)]


def bk_corner(rnd):
    return g(feather_leaf(80, BK['teal'], BK['navy']), 30, 0, 25) + g(mandala(22, (BK['navy'], BK['teal'], BK['peach'], BK['coral'])), 30, -30) + \
        g(paisley(16, BK['teal'], BK['peach'], BK['coral'], '#ffffff', BK['navy']), 70, -10, 40)


add(slug='buketan-koral', name='Coral Bouquet', category='Ceria', tags=['batik', 'buketan', 'paisley', 'navy', 'teal', 'peach', 'koral', 'putih'],
    desc='Batik buketan modern: hamparan paisley, bunga mandala, ulir, dan daun bergaris navy-teal-peach membingkai cover putih yang lapang.',
    colors=dict(bg='#FFFFFF', alt='#EFF7F7', surface='#FFFFFF', text='#173A52', muted='#557386', primary='#1F4E6B', on_primary='#FFFFFF', accent='#D95F47', line='#D5E7EA'),
    fonts=dict(heading='DM Serif Display', script='Allura', body='Nunito'), title='script', card='pill', photo='pill',
    head='classic', edge='scallop', alt_dark=True, accent_dark='#F4BCA6', muted_dark='#D6E6EE', line_dark='#3C6B88',
    divider=lambda: mandala(10, (BK['navy'], BK['teal'], BK['peach'], BK['coral'])),
    cover_bg=bk_cover_bg, cover_orn=bk_cover_orn, panel_box=pbox_std((290, 440), (560, 520), .44),
    panel=('rect', '#ffffff', '#ffffff', .0), text_y=.5, tc='#173A52', tc_accent='#D95F47',
    band_bg=lambda rnd, W, H, m: bk_pattern(rnd, W, H, m), band_dark=False, band_panel=('pill', '#ffffff', '#1F4E6B'), band_acara=True, band_corners=False,
    corner=bk_corner, corner_size=74, accent_motif=lambda rnd: daisy_line(9, BK['navy'], '#ffffff'),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='classic', divider='flower', edge='scallop', bg='soft', alt_dark=True, accent_dark='#F4BCA6',
             panel='pill', panel_fill='#ffffff', panel_stroke='#1F4E6B'),
    pattern=bk_pattern)


# =====================================================================
# 4. SULUR NILA EMAS — taburan bunga nila & emas, sulur dan daun, di atas putih
# =====================================================================
NE = dict(navy='#1b2a55', gold='#d9a046', gold2='#f0cf92', bg='#ffffff')


def ne_flower(r, col, fill, center):
    n = 6
    pd = f'M0 0C{f(r*.5)} {f(-r*.25)} {f(r*.42)} {f(-r*.95)} 0 {f(-r)}C{f(-r*.42)} {f(-r*.95)} {f(-r*.5)} {f(-r*.25)} 0 0Z'
    s = ''.join(g(path(pd, fill, col, max(1, r / 14)) + path(f'M0 {f(-r*.2)}L0 {f(-r*.75)}', 'none', col if fill != col else '#ffffff', max(.8, r / 22)), r=i * 60) for i in range(n))
    return s + circle(0, 0, r * .26, center) + circle(0, 0, r * .12, '#ffffff')


def ne_branch(l, col):
    s = path(f'M0 0Q{f(l*.2)} {f(-l*.5)} 0 {f(-l)}', 'none', col, max(1.2, l / 60))
    for i in range(1, 7):
        t = i / 7
        x, y = l * .2 * 2 * t * (1 - t), -l * t
        for sgn in (1, -1):
            s += g(path(f'M0 0C{f(l*.03)} {f(-l*.04)} {f(l*.03)} {f(-l*.1)} 0 {f(-l*.12)}C{f(-l*.03)} {f(-l*.1)} {f(-l*.03)} {f(-l*.04)} 0 0Z', col), x, y, sgn * 55)
    return s


def ne_berry(l, col):
    s = path(f'M0 0Q{f(l*.3)} {f(-l*.5)} {f(l*.1)} {f(-l)}', 'none', col, max(1, l / 50))
    for i in range(5):
        a = math.radians(-100 + i * 40)
        s += circle(l * .1 + math.cos(a) * l * .12, -l + math.sin(a) * l * .12, l * .07, col)
    return s


def ne_items(k=1):
    return [lambda r: ne_flower(r.uniform(20, 30) * k, NE['navy'], NE['navy'], NE['gold']),
            lambda r: ne_flower(r.uniform(18, 26) * k, NE['navy'], '#ffffff', NE['navy']),
            lambda r: ne_flower(r.uniform(18, 26) * k, NE['gold'], NE['gold2'], NE['navy']),
            lambda r: feather_leaf(r.uniform(40, 56) * k, NE['navy'], NE['navy'], '#ffffff'),
            lambda r: ne_branch(r.uniform(50, 70) * k, NE['gold']),
            lambda r: ne_berry(r.uniform(30, 40) * k, NE['navy']),
            lambda r: sekar(r.uniform(8, 12) * k, 5, '#ffffff', NE['navy'], NE['gold'])]


def ne_pattern(rnd, W, H, m, skip=None):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="#ffffff"/>'
    s += scatter(rnd, W, H, ne_items(1 if m else 1.25), 70 if m else 88, .38, (0, 360), (.85, 1.1), skip=skip)
    return s


def ne_extras(k=1):
    return [lambda r: sekar(r.uniform(6, 9) * k, 5, '#ffffff', NE['navy'], NE['gold']), lambda r: circle(0, 0, 2.6 * k, r.choice([NE['navy'], NE['gold']])),
            lambda r: ne_berry(r.uniform(22, 30) * k, NE['navy'])]


def ne_cover_bg(rnd, W, H, m):
    k = 1 if m else 1.5
    s = '<rect width="%d" height="%s" fill="#ffffff"/>' % (W, f(float(H)))
    s += hamparan(rnd, W, H + 20, 170 * k, k, ne_items(k * 1.15), ground='#f3e9d4', extras=ne_extras(k))
    s += hamparan(rnd, W, -20, 85 * k, k * .8, ne_items(k * .9), up=True, rows=3, extras=ne_extras(k))
    return s


def ne_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(ne_flower(26 * k, NE['navy'], NE['navy'], NE['gold']), 'breathe', W * .14, H - 120 * k, 0, 1),
            (ne_branch(80 * k, NE['gold']), 'sway-r', W * .62, H - 90 * k, 10, 1),
            (ne_flower(22 * k, NE['gold'], NE['gold2'], NE['navy']), 'breathe', W * .86, H - 130 * k, 0, 1),
            (feather_leaf(56 * k, NE['navy'], NE['navy'], '#ffffff'), 'sway-l', W * .38, H - 110 * k, -20, 1),
            (sekar(10 * k, 5, '#ffffff', NE['navy'], NE['gold']), 'float', W * .5, H - 230 * k, 0, 1)]
    return [(ne_flower(24 * k, NE['navy'], NE['navy'], NE['gold']), 'breathe', px + pw * .12, py + ph * .1, 0, 1),
            (ne_branch(80 * k, NE['gold']), 'sway-r', px + pw * .96, py + ph * .3, 40, 1),
            (ne_flower(22 * k, NE['gold'], NE['gold2'], NE['navy']), 'breathe', px + pw * .88, py + ph * .9, 0, 1),
            (feather_leaf(56 * k, NE['navy'], NE['navy'], '#ffffff'), 'sway-l', px + pw * .02, py + ph * .72, -130, 1),
            (sekar(10 * k, 5, '#ffffff', NE['navy'], NE['gold']), 'float', px + pw * .5, py - 14 * k, 0, 1)]


def ne_pbox(W, H, m):
    if m: return W / 2 - 160, H * .52 - 260, 320, 520
    return W / 2 - 300, H / 2 - 300, 600, 600


def ne_corner(rnd):
    return g(ne_branch(80, NE['gold']), 30, 0, 20) + g(ne_flower(18, NE['navy'], NE['navy'], NE['gold']), 30, -40) + g(feather_leaf(50, NE['navy'], NE['navy'], '#ffffff'), 64, -6, 60)


add(slug='sulur-nila-emas', name='Indigo Gold Vines', category='Elegan', tags=['batik', 'nila', 'navy', 'emas', 'bunga', 'sulur', 'putih', 'elegan'],
    desc='Hamparan bunga nila dan emas berpadu sulur, daun bergaris, dan buah beri, tumbuh dari bawah dan menggantung dari atas cover putih.',
    colors=dict(bg='#FFFFFF', alt='#F4F1EA', surface='#FFFFFF', text='#1B2A55', muted='#55618A', primary='#1B2A55', on_primary='#FFFFFF', accent='#B9822C', line='#E2DCCD'),
    fonts=dict(heading='Cormorant Garamond', script='Great Vibes', body='Jost'), title='script', card='outline', photo='circle',
    head='classic', edge='arch', alt_dark=True, accent_dark='#F0CF92', muted_dark='#D9DEEF', line_dark='#3A4B80',
    divider=lambda: ne_flower(10, NE['navy'], NE['navy'], NE['gold']),
    cover_bg=ne_cover_bg, cover_orn=ne_cover_orn, panel_box=pbox_open, panel=('rect', '#ffffff', '#ffffff', .0), text_y=.5,
    tc='#1B2A55', tc_accent='#B9822C',
    band_bg=lambda rnd, W, H, m: ne_pattern(rnd, W, H, m), band_dark=False, band_panel=('pill', '#ffffff', '#1B2A55'), band_acara=True, band_corners=False,
    corner=ne_corner, corner_size=74, accent_motif=lambda rnd: sekar(10, 5, '#ffffff', NE['navy'], NE['gold']),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='classic', divider='flower', edge='arch', bg='soft', alt_dark=True, accent_dark='#F0CF92',
             panel='pill', panel_fill='#ffffff', panel_stroke='#1B2A55'),
    pattern=ne_pattern)


# =====================================================================
# 5. KEMBANG SENJA — hamparan bunga bergaris hitam: koral, teal, peach (gaya henna) di bawah krem
# =====================================================================
KS = dict(coral='#ec6f55', teal='#1c5c6b', teal2='#2e8c93', peach='#f3c3a4', cream='#fff8f1', ink='#2a2422', olive='#9a9a3a')


def ks_items(k=1):
    L = KS['ink']
    return [lambda r: mandala(r.uniform(30, 44) * k, (KS['teal'], KS['coral'], KS['peach'], KS['teal2']), KS['cream'], L),
            lambda r: mandala(r.uniform(24, 36) * k, (KS['peach'], KS['teal'], KS['coral'], KS['peach']), L, L),
            lambda r: paisley(r.uniform(24, 34) * k, KS['peach'], KS['coral'], KS['teal'], L, L),
            lambda r: paisley(r.uniform(22, 30) * k, KS['teal'], KS['peach'], KS['coral'], KS['cream'], L),
            lambda r: feather_leaf(r.uniform(60, 84) * k, KS['coral'], L, KS['peach']),
            lambda r: feather_leaf(r.uniform(56, 76) * k, KS['peach'], L, KS['coral']),
            lambda r: swirl(r.uniform(18, 26) * k, KS['peach'], r.uniform(5, 7) * k, 1.3) + swirl(r.uniform(18, 26) * k, L, 1.4 * k, 1.3)]


def ks_spray(rnd, k):
    """Percikan titik melengkung seperti henna."""
    s = ''
    for j in range(5):
        a0 = -90 + (j - 2) * 22
        for i in range(6):
            rr = (14 + i * 9) * k
            s += circle(math.cos(math.radians(a0)) * rr, math.sin(math.radians(a0)) * rr, (2.4 - i * .3) * k, KS['ink'])
    return s


def ks_border(rnd, W, y, depth, k):
    s = f'<path d="M0 {f(y - depth*.55)}' + ''.join(f'Q{f(W*(i+.5)/8)} {f(y - depth*(.9 if i%2 else .62))} {f(W*(i+1)/8)} {f(y - depth*.6)}' for i in range(8)) + \
        f'L{f(float(W))} {f(y + 40)}L0 {f(y + 40)}Z" fill="{KS["coral"]}"/>'
    n = int(W / (44 * k)) + 3
    for row in range(4):
        for i in range(n):
            x = i * W / (n - 3) + rnd.uniform(-16, 16) - 30
            yy = y - row * depth * .26 - rnd.uniform(0, depth * .14)
            s += taruh(g(rnd.choice(ks_items(k))(rnd), x, yy, rnd.uniform(0, 360), rnd.uniform(.9, 1.2) * (1 - row * .12)), False, row, 4, x, yy)
    for i in range(int(W / (90 * k)) + 1):
        x = i * 90 * k + rnd.uniform(0, 40)
        s += g(ks_spray(rnd, k * .9), x, y - depth * rnd.uniform(.95, 1.15), rnd.uniform(-20, 20))
        s += g(daisy_line(rnd.uniform(5, 8) * k, KS['ink'], KS['coral']), x + 30 * k, y - depth * rnd.uniform(1.05, 1.3))
    return s


def ks_pattern(rnd, W, H, m):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{KS["coral"]}"/>'
    s += scatter(rnd, W, H, ks_items(.9 if m else 1.1), 70 if m else 86, .38, (0, 360), (.9, 1.15))
    return s


def ks_cover_bg(rnd, W, H, m):
    k = 1 if m else 1.5
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{KS["cream"]}"/>'
    s += ks_border(rnd, W, H + 10, (240 if m else 200) * k, k)
    # sedikit hiasan menggantung di atas
    for i in range(int(W / (120 * k)) + 1):
        x = 40 + i * 120 * k
        s += g(ks_spray(rnd, k * .7), x, 10, 180)
    return s


def ks_pbox(W, H, m):
    if m: return W / 2 - 150, 90, 300, 400
    return W / 2 - 300, 70, 600, 420


def ks_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.5
    L = KS['ink']
    return [(mandala(34 * k, (KS['teal'], KS['coral'], KS['peach'], KS['teal2']), KS['cream'], L), 'breathe', W * .14, H - 110 * k, 0, 1),
            (paisley(30 * k, KS['peach'], KS['coral'], KS['teal'], L, L), 'sway-r', W * .84, H - 130 * k, 20, 1),
            (feather_leaf(80 * k, KS['coral'], L, KS['peach']), 'sway-l', W * .5, H - 160 * k, -10, 1),
            (ks_spray(rnd, k), 'float', W * .3, H - 250 * k, 0, 1),
            (ks_spray(rnd, k), 'float', W * .7, H - 260 * k, 0, 1)]


def ks_corner(rnd):
    L = KS['ink']
    return g(feather_leaf(80, KS['coral'], L, KS['peach']), 30, 0, 25) + g(mandala(22, (KS['teal'], KS['coral'], KS['peach'], KS['teal2']), KS['cream'], L), 34, -30) + \
        g(ks_spray(rnd, .7), 70, -40)


add(slug='kembang-senja', name='Dusk Blossom', category='Ceria', tags=['batik', 'henna', 'koral', 'teal', 'peach', 'krem', 'hangat', 'boho'],
    desc='Hamparan bunga bergaris hitam bergaya henna, koral, teal, dan peach tumbuh dari bawah cover krem, dihiasi percikan titik.',
    colors=dict(bg='#FFF8F1', alt='#FCEDE4', surface='#FFFFFF', text='#2A2422', muted='#6E5F58', primary='#1C5C6B', on_primary='#FFFFFF', accent='#D9563C', line='#F1DCCF'),
    fonts=dict(heading='Fraunces', script='Sacramento', body='Nunito'), title='script', card='rounded', photo='pill',
    head='stacked', head_w=500, edge='wave', alt_dark=True, accent_dark='#F3C3A4', muted_dark='#D6E7EA', line_dark='#3E7A87',
    divider=lambda: daisy_line(9, KS['ink'], KS['coral']),
    cover_bg=ks_cover_bg, cover_orn=ks_cover_orn, panel_box=ks_pbox, panel=('rect', '#fff8f1', '#fff8f1', .0), text_y=.5,
    tc='#2A2422', tc_accent='#D9563C',
    band_bg=lambda rnd, W, H, m: ks_pattern(rnd, W, H, m), band_dark=False, band_panel=('pill', '#fff8f1', '#2A2422'), band_acara=True, band_corners=False,
    corner=ks_corner, corner_size=74, accent_motif=lambda rnd: daisy_line(9, KS['ink'], KS['coral']),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='stacked', divider='flower', edge='wave', bg='soft', alt_dark=True, accent_dark='#F3C3A4',
             panel='pill', panel_fill='#FFF8F1', panel_stroke='#2A2422'),
    pattern=ks_pattern)
