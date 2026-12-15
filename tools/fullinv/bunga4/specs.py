"""Spesifikasi batch 12 Des 2026 (4 desain dari 4 gambar referensi Deni; hanya inspirasi motif & warna)."""
import math, random
from motifs2 import (f, g, path, circle, field_daisy, cup_daisy, bud, stem_to, daisy_stalk, daisy_meadow, big_daisy,
                     daisy_stem, blossom5, teal_leaf_branch, grey_sprig, berry_sprig, retro_flower, starburst)

SPECS = []


def add(**k):
    SPECS.append(k)


def scatter(rnd, W, H, items, cell, jitter=.45, rot=(0, 360), scale=(.8, 1.15), y0=0):
    out = []
    rows, cols = int(H / cell) + 2, int(W / cell) + 2
    for r in range(rows):
        for c in range(cols):
            x = (c + (r % 2) * .5) * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            y = y0 + r * cell + rnd.uniform(-jitter, jitter) * cell - cell * .5
            out.append(g(rnd.choice(items)(rnd), x, y, rnd.uniform(*rot), rnd.uniform(*scale)))
    return ''.join(out)


def pbox_std(mob_wh=(300, 540), desk_wh=(540, 680), cyk=.5):
    def fn(W, H, m):
        w, h = mob_wh if m else desk_wh
        cy = H * (cyk + (.02 if m else 0))
        return W / 2 - w / 2, cy - h / 2, w, h
    return fn


# =====================================================================
# 1. LANGIT KAMOMIL — padang kamomil putih-kuning tumbuh dari bawah, langit kobalt
# =====================================================================
K = dict(petal='#ffffff', shade='#dfe6f3', center='#f2b21c', center2='#d48a0c', bud='#f2b21c', bud_hi='#ffd25e')
KS = '#0f2357'


def k_sky(W, H):
    return (f'<defs><linearGradient id="ksky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a5cbd"/><stop offset="1" stop-color="#1b459b"/></linearGradient></defs>'
            f'<rect width="{W}" height="{f(float(H))}" fill="url(#ksky)"/>')


def k_cover_bg(rnd, W, H, m):
    s = k_sky(W, H)
    if m:
        s += g(daisy_meadow(rnd, 44, H, H + 6, 1.6, K, KS, .32, .62, 14, 21), -6, 0)
        s += g(daisy_meadow(rnd, 44, H, H + 6, 1.6, K, KS, .32, .62, 14, 21), W - 38, 0)
        s += daisy_meadow(rnd, W, H, H + 6, 1.2, K, KS, .05, .3, 12, 20)
    else:
        s += daisy_meadow(rnd, 430, H, H + 6, 1.2, K, KS, .3, .78, 16, 30)
        s += g(daisy_meadow(rnd, 430, H, H + 6, 1.2, K, KS, .3, .78, 16, 30), W - 430, 0)
        s += daisy_meadow(rnd, W, H, H + 6, .9, K, KS, .05, .26, 14, 24)
    return s


def k_cover_orn(rnd, W, H, m, box):
    o = []
    if m:
        o.append((daisy_stalk(250, 22, 'face', 18, KS, 2, rnd, K), 'sway-l', 26, H + 4, 0, 1))
        o.append((daisy_stalk(220, 20, 'cup', -16, KS, 1, rnd, K), 'sway-r', W - 22, H + 4, 0, 1))
        o.append((bud(7, K['bud'], K['bud_hi']), 'float', 36, 150, 0, 1))
        o.append((bud(6, K['bud'], K['bud_hi']), 'float', W - 40, 190, 0, 1))
    else:
        for i, (x, h, r) in enumerate([(120, 560, 30), (300, 470, 26), (W - 300, 520, 28), (W - 120, 600, 32)]):
            o.append((daisy_stalk(h, r, 'face' if i % 2 == 0 else 'cup', rnd.uniform(-20, 20), KS, 2, rnd, K), 'sway-l' if i < 2 else 'sway-r', x, H + 4, 0, 1))
        for x, y in [(220, 160), (W - 240, 220), (360, 300)]:
            o.append((bud(8, K['bud'], K['bud_hi']), 'float', x, y, 0, 1))
    return o


def k_band(rnd, W, H, m):
    s = k_sky(W, H)
    if m:
        s += g(daisy_meadow(rnd, 40, H, H + 6, 1.6, K, KS, .12, .3, 12, 18), -8, 0)
        s += g(daisy_meadow(rnd, 40, H, H + 6, 1.6, K, KS, .12, .3, 12, 18), W - 32, 0)
    else:
        s += daisy_meadow(rnd, 300, H, H + 6, 1.2, K, KS, .15, .55, 16, 26)
        s += g(daisy_meadow(rnd, 300, H, H + 6, 1.2, K, KS, .15, .55, 16, 26), W - 300, 0)
    for i in range(int(W / 60)):
        x, y = rnd.uniform(0, W), rnd.uniform(.05, .6) * H
        if m and 50 < x < W - 50: continue
        if not m and 300 < x < W - 300: continue
        s += g(bud(rnd.uniform(4, 7), K['bud'], K['bud_hi']), x, y)
    return s


def k_corner(rnd):
    pal = dict(K, petal='#ffffff', shade='#c4d3ee')
    return g(daisy_stalk(88, 13, 'face', 14, '#1f4fa8', 1, rnd, pal), 22, 0) + g(daisy_stalk(62, 10, 'cup', -6, '#1f4fa8', 1, rnd, pal), 48, 0) + \
        stem_to(8, 0, 4, -50, '#1f4fa8', 1) + g(bud(5, K['bud'], K['bud_hi']), 4, -50)


add(slug='langit-kamomil', name='Chamomile Sky', category='Floral', tags=['biru', 'kobalt', 'kamomil', 'daisy', 'padang bunga', 'kuning'],
    desc='Padang kamomil putih berkuncup kuning tumbuh di bawah langit kobalt; sejuk, segar, dan riang.',
    colors=dict(bg='#EEF3FB', alt='#E3EBF8', surface='#FFFFFF', text='#14275A', muted='#55658E', primary='#1F4FA8', on_primary='#FFFFFF', accent='#D9970E', line='#D3DDF0'),
    fonts=dict(heading='Cormorant Garamond', script='Pinyon Script', body='Jost'), title='script', card='rounded', photo='arch',
    head='script', edge='wave', alt_dark=True, accent_dark='#F5C042', muted_dark='#D3DEF5', line_dark='#5379C7',
    divider=lambda: field_daisy(10, 0, '#ffffff', '#c4d3ee', '#f2b21c', '#d48a0c', 12),
    cover_bg=k_cover_bg, cover_orn=k_cover_orn, panel_box=pbox_std((290, 470), (560, 560), .4), panel=('arch', 'none', '#ffffff', .85), text_y=.56,
    tc='#FFFFFF', tc_accent='#F5C042', cover_light=True, btn_cover='#FFFFFF', btn_cover_text='#1F4FA8',
    band_bg=k_band, band_dark=True, band_panel=None, band_acara=False,
    corner=k_corner, corner_size=74, accent_motif=lambda rnd: bud(7, K['bud'], K['bud_hi']),
    sec=dict(band='art', head='script', divider='flower', edge='wave', bg='plain', alt_dark=True, accent_dark='#F5C042'))


# =====================================================================
# 2. MARGUERITE — daisy putih besar bergaya lukisan datar di atas biru cerah
# =====================================================================
M = dict(petal='#ffffff', shade='#cfe0f5', shade2='#9fbde6', center='#f0b429', center2='#cf8a12', stem='#2f6b3e')
MB = '#2e7bda'


def m_pattern(rnd, W, H, m, dens=1.0):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{MB}"/>'
    s += scatter(rnd, W, H, [lambda r: big_daisy(r.uniform(40, 62), M['petal'], M['shade'], M['shade2'], M['center'], M['center2'], tilt=r.uniform(0, .4))],
                 150 / dens if not m else 120 / dens, .32, (0, 360), (.8, 1.1))
    return s


def m_cover_bg(rnd, W, H, m):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{MB}"/>'
    s += f'<circle cx="{f(W*.82)}" cy="{f(H*.18)}" r="{f(W*.35 if m else 260)}" fill="#3b8be6" opacity=".55"/>'
    s += f'<circle cx="{f(W*.12)}" cy="{f(H*.86)}" r="{f(W*.4 if m else 300)}" fill="#256ac2" opacity=".5"/>'
    # rumpun daisy diam (latar)
    for (x, y, r, a) in ([(-10, 120, 70, -20), (W + 10, H - 140, 74, 30), (W - 30, 60, 46, 10), (30, H - 40, 52, -10)] if m else
                         [(80, 140, 120, -20), (260, 80, 80, 10), (W - 120, H - 150, 130, 30), (W - 300, H - 60, 90, -10), (120, H - 80, 90, 0), (W - 90, 110, 80, 20)]):
        s += g(daisy_stem(H * .5, M['stem'], '#1f4d2c', 8 if not m else 6), x, y + r * 3.2, a * .3) + g(big_daisy(r, M['petal'], M['shade'], M['shade2'], M['center'], M['center2'], tilt=.2), x, y, a)
    return s


def m_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    if m:
        return [(big_daisy(54, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}, tilt=.15), 'breathe', px + 8, py + 34, -15, 1),
                (big_daisy(60, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}, tilt=.2), 'sway-r', px + pw - 6, py + ph - 30, 20, 1),
                (big_daisy(26, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}), 'float', px + pw - 10, py + 46, 0, 1)]
    return [(big_daisy(96, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}, tilt=.15), 'breathe', px + 70, py + 90, -15, 1),
            (big_daisy(110, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}, tilt=.2), 'sway-r', px + pw - 60, py + ph - 70, 20, 1),
            (big_daisy(40, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}), 'float', px + pw - 30, py + 120, 0, 1),
            (big_daisy(34, **{k: M[k] for k in ('petal', 'shade', 'shade2', 'center', 'center2')}), 'float', px + 40, py + ph - 110, 0, 1)]


def m_pbox(W, H, m):
    if m: return W / 2 - 155, H * .52 - 275, 310, 550
    return W / 2 - 330, H / 2 - 330, 660, 660


def m_corner(rnd):
    return g(daisy_stem(90, M['stem'], '#1f4d2c', 4, .1), 30, 0) + g(big_daisy(26, M['petal'], '#c3d8f2', '#94b5e3', M['center'], M['center2'], tilt=.2), 34, -88, 10) + \
        g(daisy_stem(60, M['stem'], '#1f4d2c', 3, -.15), 58, 0) + g(big_daisy(18, M['petal'], '#c3d8f2', '#94b5e3', M['center'], M['center2']), 56, -58)


add(slug='marguerite', name='Marguerite', category='Floral', tags=['biru', 'daisy', 'putih', 'cerah', 'lukisan', 'segar'],
    desc='Daisy putih besar bergaya lukisan datar di atas biru cerah, dengan panel bundar putih di tengah.',
    colors=dict(bg='#FFFFFF', alt='#EAF3FD', surface='#FFFFFF', text='#123A6B', muted='#587594', primary='#2E7BDA', on_primary='#FFFFFF', accent='#D9951A', line='#CFE1F6'),
    fonts=dict(heading='Playfair Display', script='Great Vibes', body='Poppins'), title='head', card='arch', photo='circle',
    head='classic', edge='scallop', alt_dark=False,
    divider=lambda: big_daisy(11, '#ffffff', '#cfe0f5', '#7fa9df', '#f0b429', '#cf8a12', 14),
    cover_bg=m_cover_bg, cover_orn=m_cover_orn, panel_box=m_pbox, panel=('circle', '#ffffff', '#2e7bda', .97), panel_m='pill', text_y=.5,
    tc='#123A6B', tc_accent='#2E7BDA',
    band_bg=lambda rnd, W, H, m: m_pattern(rnd, W, H, m), band_dark=False, band_panel=('circle', '#ffffff', '#2E7BDA'), band_acara=True, band_corners=False,
    corner=m_corner, corner_size=78, accent_motif=lambda rnd: big_daisy(16, '#ffffff', '#cfe0f5', '#9fbde6', '#f0b429', '#cf8a12'),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='classic', divider='sun', edge='scallop', bg='soft', alt_dark=False, panel='circle',
             panel_fill='#ffffff', panel_stroke='#2E7BDA'),
    pattern=m_pattern)


# =====================================================================
# 3. DELIMA BLOOM — bunga lima kelopak merah & merah muda, daun teal, ranting kelabu, buah beri
# =====================================================================
D3 = dict(red='#d7262b', pink='#f3a6a0', pink2='#f7c2bc', teal='#2f4a4a', grey='#8fa39d', dot='#e1534f', dot2='#e6c9c4')


def d_items():
    return [lambda r: blossom5(r.uniform(30, 40), D3['red'], '#9c0f17', '#fff4ef'),
            lambda r: blossom5(r.uniform(28, 36), D3['pink'], D3['red'], '#fff4ef'),
            lambda r: teal_leaf_branch(r.uniform(70, 100), D3['teal'], D3['teal'], 2),
            lambda r: grey_sprig(r.uniform(70, 95), D3['grey']),
            lambda r: berry_sprig(r.uniform(45, 60), D3['red'], '#a33a3a'),
            lambda r: blossom5(r.uniform(10, 14), D3['red'], '#9c0f17', '#ffffff', 5, False)]


def d_pattern(rnd, W, H, m, bg='#fbf7f4'):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{bg}"/>'
    s += scatter(rnd, W, H, d_items(), 92 if m else 110, .4, (0, 360), (.85, 1.1))
    for i in range(int(W * H / 2600)):
        s += circle(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 4), rnd.choice([D3['dot'], D3['dot2'], '#9fb3ad']))
    return s


def d_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(blossom5(36 * k, D3['red'], '#9c0f17', '#fff4ef'), 'breathe', px + 16 * k, py + 70 * k, 0, 1),
            (teal_leaf_branch(90 * k, D3['teal'], D3['teal'], 2), 'sway-l', px - 4, py + ph * .5, 20, 1),
            (blossom5(30 * k, D3['pink'], D3['red'], '#fff4ef'), 'float', px + pw - 18 * k, py + 90 * k, 0, 1),
            (grey_sprig(90 * k, D3['grey']), 'sway-r', px + pw + 4, py + ph * .55, -25, 1),
            (blossom5(38 * k, D3['red'], '#9c0f17', '#fff4ef'), 'breathe', px + pw - 24 * k, py + ph - 70 * k, 20, 1),
            (berry_sprig(56 * k, D3['red'], '#a33a3a'), 'sway-l', px + 26 * k, py + ph - 20 * k, -20, 1)]


def d_corner(rnd):
    return g(teal_leaf_branch(80, D3['teal'], D3['teal'], 2), 18, 0, 25) + g(blossom5(20, D3['red'], '#9c0f17', '#fff4ef'), 30, -64) + \
        g(blossom5(14, D3['pink'], D3['red'], '#fff4ef'), 66, -22) + g(berry_sprig(40, D3['red'], '#a33a3a'), 8, 0, -15)


add(slug='delima-bloom', name='Pomegranate Bloom', category='Floral', tags=['merah', 'merah muda', 'bunga', 'daun teal', 'putih', 'manis'],
    desc='Bunga lima kelopak merah delima dan merah muda bertabur daun teal, ranting kelabu, dan buah beri di atas putih hangat.',
    colors=dict(bg='#FFFFFF', alt='#FBF0EE', surface='#FFFFFF', text='#3A2328', muted='#7A5F63', primary='#C8202B', on_primary='#FFFFFF', accent='#2F4A4A', line='#F0D4D0'),
    fonts=dict(heading='DM Serif Display', script='Allura', body='Lato'), title='script', card='square', photo='rounded',
    head='framed', edge='wave', alt_dark=False,
    divider=lambda: blossom5(10, D3['red'], '#9c0f17', '#fff4ef'),
    cover_bg=lambda rnd, W, H, m: d_pattern(rnd, W, H, m), cover_orn=d_cover_orn, panel_box=pbox_std((300, 560), (540, 720), .5),
    panel=('oval', '#ffffff', '#c8202b', .97), text_y=.5, tc='#3A2328', tc_accent='#C8202B',
    band_bg=lambda rnd, W, H, m: d_pattern(rnd, W, H, m), band_dark=False, band_panel=('oval', '#ffffff', '#C8202B'), band_acara=True, band_corners=False,
    corner=d_corner, corner_size=74, accent_motif=lambda rnd: blossom5(14, D3['pink'], D3['red'], '#fff4ef'),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='framed', divider='flower', edge='wave', bg='soft', alt_dark=False, panel='oval',
             panel_fill='#ffffff', panel_stroke='#C8202B'),
    pattern=d_pattern)


# =====================================================================
# 4. VIOLETA — bunga retro ungu bertumpuk di atas krem
# =====================================================================
V = dict(deep='#2c1b5c', mid='#5e449b', soft='#9d8bc8', cream='#f7f0e1', bg='#efe6d3')


def v_items():
    return [lambda r: retro_flower(r.uniform(38, 56), V['deep'], 10, V['cream'], None, None, 'lance'),
            lambda r: retro_flower(r.uniform(36, 52), V['mid'], 12, V['cream'], None, V['cream'], 'round'),
            lambda r: retro_flower(r.uniform(40, 58), V['soft'], 14, V['cream'], None, V['cream'], 'lance'),
            lambda r: retro_flower(r.uniform(40, 56), V['cream'], 10, V['deep'], None, V['deep'], 'round'),
            lambda r: retro_flower(r.uniform(14, 22), V['mid'], 8, V['cream'], None, None, 'round'),
            lambda r: starburst(r.uniform(16, 24), V['deep'])]


def v_pattern(rnd, W, H, m, bg=None):
    s = f'<rect width="{W}" height="{f(float(H))}" fill="{bg or V["bg"]}"/>'
    s += scatter(rnd, W, H, v_items(), 70 if m else 86, .38, (0, 360), (.85, 1.15))
    return s


def v_cover_orn(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.5
    return [(retro_flower(48 * k, V['deep'], 10, V['cream'], None, V['cream'], 'lance'), 'breathe', px + 6, py + 6, 0, 1),
            (retro_flower(40 * k, V['soft'], 14, V['cream'], None, V['cream'], 'lance'), 'float', px + pw - 4, py + 30 * k, 0, 1),
            (retro_flower(52 * k, V['mid'], 12, V['cream'], None, V['cream'], 'round'), 'breathe', px + pw - 6, py + ph - 6, 0, 1),
            (retro_flower(36 * k, V['cream'], 10, V['deep'], None, V['deep'], 'round'), 'float', px + 10, py + ph - 26 * k, 0, 1),
            (starburst(20 * k, V['deep']), 'breathe', px + pw * .16, py + ph * .5, 0, 1)]


def v_corner(rnd):
    return g(retro_flower(30, V['deep'], 10, V['cream'], None, V['cream'], 'lance'), 30, -30) + g(retro_flower(20, V['soft'], 12, V['cream'], None, V['cream'], 'lance'), 70, -18) + \
        g(retro_flower(16, V['mid'], 8, V['cream'], None, None, 'round'), 18, -76) + g(starburst(12, V['deep']), 62, -62)


add(slug='violeta', name='Violeta', category='Ceria', tags=['ungu', 'lavender', 'retro', 'bunga', 'krem', 'groovy'],
    desc='Bunga retro ungu tua, ungu, dan lavender bertumpuk di atas krem, dengan panel kotak berbingkai ganda.',
    colors=dict(bg='#FBF7EE', alt='#EEE8F6', surface='#FFFFFF', text='#2C1B5C', muted='#685B88', primary='#4A3289', on_primary='#FFFFFF', accent='#7E63B8', line='#DCD3EC'),
    fonts=dict(heading='Fraunces', script='Sacramento', body='Nunito'), title='head', italic=True, card='outline', photo='arch',
    head='stacked', head_w=500, edge='arch', alt_dark=True, accent_dark='#D9CCF5', muted_dark='#DCD3F0', line_dark='#7C67B5',
    divider=lambda: retro_flower(11, '#7e63b8', 10, '#fbf7ee', None, None, 'lance'),
    cover_bg=lambda rnd, W, H, m: v_pattern(rnd, W, H, m), cover_orn=v_cover_orn, panel_box=pbox_std((300, 540), (540, 680), .5),
    panel=('rect', '#fbf7ee', '#4a3289', .97), text_y=.5, tc='#2C1B5C', tc_accent='#7E63B8',
    band_bg=lambda rnd, W, H, m: v_pattern(rnd, W, H, m), band_dark=False, band_panel=('rect', '#fbf7ee', '#4A3289'), band_acara=True, band_corners=False,
    corner=v_corner, corner_size=72, accent_motif=lambda rnd: retro_flower(14, V['mid'], 8, V['cream'], None, None, 'round'),
    sec=dict(band='pattern', bands=['ayat', 'acara', 'terimakasih'], head='stacked', divider='flower', edge='arch', bg='soft', alt_dark=True, accent_dark='#D9CCF5',
             panel='rect', panel_fill='#FBF7EE', panel_stroke='#4A3289'),
    pattern=v_pattern)

# pola untuk section band desain 1 (artwork, bukan pola)
for _s in SPECS:
    _s.setdefault('pattern', None)
