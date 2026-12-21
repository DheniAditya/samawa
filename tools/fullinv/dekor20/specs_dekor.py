"""Batch dekor 20 (12 Des 2026): 20 desain dari 20 foto dekorasi pelaminan kiriman Deni.
Foto hanya inspirasi; latar & ornamen digambar ulang sebagai vektor (keputusan Deni: vektor dulu, foto berlisensi menyusul)."""
import math, random
from motifs3 import (f, g, path, circle, mix, lin, rad, curtain, swag, drape_side, fabric_swirl, paper_flower, hydrangea, rose,
                     bloom_cluster, babys_breath, spike, leaf, fern, floral_mound, lily, line_lily, line_bell, line_leaf, anthurium,
                     banana_leaf, palm_frond, pampas, tree_canopy, mountains, candle, flame, chandelier, balloon, strand, lantern,
                     globe_lamp, arch_panel, janur_fan, janur_cone, mirror_arch, sofa, chair)

SPECS = []


def wall(W, H, c1, c2):
    i, d = lin(c1, c2)
    return d + f'<rect width="{f(W)}" height="{f(H)}" fill="url(#{i})"/>'


def pbox(mw=280, mh=490, dw=540, dh=660, cy=.5):
    def fn(W, H, m):
        w, h = (mw, mh) if m else (dw, dh)
        c = H * (cy + (.01 if m else 0))
        return W / 2 - w / 2, c - h / 2, w, h
    return fn


def sides(m, W):
    """Titik jangkar kiri/kanan di luar panel."""
    return (24, W - 24) if m else (230, W - 230)


def add(slug, name, cat, tags, desc, colors, fonts, card, photo, panel, scene, orn, corner, divider, head='classic', edge='none',
        alt_dark=False, accent_dark=None, title='script', italic=False, tc=None, box=None, sec_bg='plain', text_y=.5, extra=None):
    sp = dict(slug=slug, name=name, category=cat, tags=tags, desc=desc, colors=colors, fonts=dict(zip(('heading', 'script', 'body'), fonts)),
              title=title, italic=italic, card=card, photo=photo, head=head, edge=edge, alt_dark=alt_dark,
              accent_dark=accent_dark or colors['on_primary'], muted_dark=mix(colors['on_primary'], colors['primary'], .22), line_dark=mix(colors['on_primary'], colors['primary'], .55),
              divider=divider, cover_bg=scene, cover_orn=orn, panel_box=box or pbox(), panel=(panel[0], panel[1], panel[2], panel[3] if len(panel) > 3 else .94),
              text_y=text_y, tc=tc or colors['text'], tc_accent=colors['accent'],
              band_bg=lambda rnd, W, H, m: scene(rnd, W, H, m), band_dark=False, band_panel=(panel[0], panel[1], panel[2]), band_acara=False, band_corners=False,
              corner=corner, corner_size=74, accent_motif=lambda rnd: divider(),
              sec=dict(band='art', bands=['ayat', 'terimakasih'], head=head, divider='flower', edge=edge, bg=sec_bg, alt_dark=alt_dark,
                       **({'accent_dark': accent_dark} if alt_dark and accent_dark else {})),
              pattern=None)
    if extra: sp.update(extra)
    SPECS.append(sp)


def mound(rnd, W, H, pal, m, hk=.13, dens=1.0):
    return floral_mound(rnd, -30, W + 30, H + 14, H * hk if m else H * .2, pal, dens * (1.3 if m else 1))


# =================== 1. Biru Kertas — bunga kertas raksasa di tirai biru muda ===================
P1 = dict(hyd=['#8fb3d9', '#a9c5e6', '#7aa0cf', '#c2d6ee'], rose=['#f2a6b4', '#f7c6cf', '#ffffff'], spike=['#7d9fd6', '#b7a4d9', '#ffffff'], leaf=['#6f8f62'], baby='#ffffff')


def s1(rnd, W, H, m):
    s = wall(W, H, '#a9c6de', '#8fb3d2')
    pw = W / 3
    for i, (x, hh) in enumerate([(0, .05), (pw * .9, .0), (pw * 1.95, .08)]):
        s += curtain(rnd, x - 20, H * hh, pw * 1.25, H, ['#9cbcd8', '#a7c4dd', '#93b6d4'][i])
    a, b = sides(m, W)
    k = .7 if m else 1.6
    s += g(paper_flower(110 * k, '#8eb2d4', rnd=rnd, center='#4f7fb8'), a + (10 if m else 0), H * (.86 if m else .72))
    s += g(paper_flower(80 * k, '#9dbddb', rnd=rnd, center='#4f7fb8'), b, H * (.9 if m else .7), 20)
    if not m:
        s += g(paper_flower(150, '#a3c1dd', rnd=rnd, center='#3f6fae'), W / 2, H * .14, 10)
    s += mound(rnd, W, H, P1, m)
    return s


def o1(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(paper_flower(46 * k, '#b7cfe7', rnd=rnd, center='#e48aa0'), 'breathe', px + 6, py + 10, 0, 1),
            (spike(90 * k, '#f2a6b4', 12, '#6f8f62', rnd), 'sway-l', px + 18, py + ph + 4, 0, 1),
            (paper_flower(36 * k, '#c2d6ee', rnd=rnd, center='#4f7fb8'), 'float', px + pw - 8, py + ph * .3, 0, 1),
            (spike(80 * k, '#b7a4d9', 12, '#6f8f62', rnd), 'sway-r', px + pw - 18, py + ph + 4, 0, 1)]


def c1(rnd):
    return g(hydrangea(26, P1['hyd'], rnd), 28, -26) + g(paper_flower(22, '#a9c5e6', rnd=rnd, center='#e48aa0'), 70, -64) + g(spike(60, '#f2a6b4', 10, '#6f8f62', rnd), 60, -10, 25)


add('biru-kertas', 'Blue Paper', 'Floral', ['biru muda', 'bunga kertas', 'tirai', 'hydrangea', 'pastel'],
    'Bunga kertas raksasa biru muda di depan tirai berlipit, dengan gundukan hydrangea dan sentuhan merah muda.',
    dict(bg='#F4F8FC', alt='#E6EEF7', surface='#FFFFFF', text='#22416A', muted='#5D7699', primary='#4F7FB8', on_primary='#FFFFFF', accent='#D9748D', line='#D3E0EE'),
    ('Cormorant Garamond', 'Great Vibes', 'Montserrat'), 'pill', 'pill', ('pill', '#f7fbff', '#6f97c6'), s1, o1, c1,
    lambda: paper_flower(11, '#8eb2d4', center='#d9748d'), head='script', edge='wave', sec_bg='wash')


# =================== 2. Navy Arcade — panel lengkung navy, krem bergaris, lampu bola ===================
P2 = dict(hyd=['#a6b4cc', '#c7d0de', '#8d9bb6', '#e9edf3'], rose=['#ffffff', '#f3efe6'], spike=['#ffffff', '#c7d0de'], leaf=['#46553f', '#5e6d55'], baby='#ffffff', stem='#46553f')


def s2(rnd, W, H, m):
    s = wall(W, H, '#e9edf2', '#d6dde6')
    if m:
        s += arch_panel(-60, H * .06, 330, H * 1.0, '#1f2f52') + arch_panel(230, H * .3, 200, H, '#efe7da', '#d8ccb6') + arch_panel(-30, H * .45, 150, H, '#c9d1dc')
    else:
        s += arch_panel(360, 40, 560, H, '#1f2f52') + arch_panel(880, 170, 260, H, '#efe7da', '#d8ccb6') + arch_panel(760, 300, 300, H, '#c9d1dc') + arch_panel(220, 310, 230, H, '#c9d1dc')
    for i, (x, y) in enumerate([(30, .58), (30, .5), (30, .42)] if m else [(150, .5), (150, .42), (150, .34), (1300, .45)]):
        s += g(globe_lamp(12 if m else 20), x, H * y)
    s += mound(rnd, W, H, P2, m, .1, .9)
    return s


def o2(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(bloom_cluster(rnd, 46 * k, P2['hyd'], 'hyd') + babys_breath(rnd, 50 * k), 'sway-l', px + 10, py + 30, 0, 1),
            (bloom_cluster(rnd, 34 * k, ['#ffffff', '#f3efe6'], 'rose'), 'breathe', px + pw - 14, py + ph - 20, 0, 1),
            (globe_lamp(10 * k), 'float', px + pw - 6, py + 40, 0, 1)]


def c2(rnd):
    return g(bloom_cluster(rnd, 28, P2['hyd'], 'hyd'), 30, -30) + g(leaf(40, '#46553f'), 70, -10, 50) + g(babys_breath(rnd, 36), 54, -50)


add('navy-arcade', 'Navy Arcade', 'Modern', ['navy', 'lengkung', 'modern', 'krem', 'lampu bola'],
    'Panel lengkung navy, abu, dan krem bergaris dengan lampu bola dan rangkaian bunga putih-biru yang rapi dan modern.',
    dict(bg='#F6F7FA', alt='#E9EDF3', surface='#FFFFFF', text='#1F2F52', muted='#5C6A86', primary='#1F2F52', on_primary='#FFFFFF', accent='#A08A62', line='#D9DEE7'),
    ('Playfair Display', 'Parisienne', 'Raleway'), 'rounded', 'pill', ('pill', '#fbfaf7', '#1f2f52'), s2, o2, c2,
    lambda: globe_lamp(6), head='stacked', edge='arch', alt_dark=True, accent_dark='#D9C9A3', title='head')


# =================== 3. Lily Lineart — lili bergaris biru di atas biru kabut ===================
P3 = dict(hyd=['#7f9ccf', '#9cb3dc', '#b7a8d8', '#6d88c0'], rose=['#f7f0c8', '#ffffff'], spike=['#8aa6d8', '#ffffff'], leaf=['#8aa652', '#c8d36b'], baby='#ffffff')


def s3(rnd, W, H, m):
    s = wall(W, H, '#dfe8f2', '#c8d7e8')
    st = '#5f8fc6'
    s += circle(W / 2, H * .3, (W * .62 if m else 520), '#e9f0f7', op=.9)
    a, b = sides(m, W)
    k = .75 if m else 1.4
    s += g(line_lily(70 * k, st), a + 4, H * .2, 15) + g(line_bell(56 * k, st), b - 4, H * .14, -20) + g(line_leaf(110 * k, st), a - 10, H * .44, -25)
    s += g(line_lily(64 * k, st), b, H * .5, -10) + g(line_bell(50 * k, st), a + 6, H * .62, 30)
    if not m:
        s += g(line_lily(80, st), 420, 120, 0) + g(line_leaf(140, st), 1060, 300, 30) + g(line_bell(60, st), 1000, 110, 15)
    s += mound(rnd, W, H, P3, m)
    return s


def o3(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    st = '#5f8fc6'
    return [(line_lily(34 * k, st), 'breathe', px + 8, py + 30, 10, 1), (line_bell(30 * k, st), 'swing', px + pw - 10, py + 12, 0, 1),
            (line_leaf(60 * k, st), 'sway-l', px + 6, py + ph - 10, -20, 1), (hydrangea(30 * k, P3['hyd'], rnd), 'grow', px + pw - 10, py + ph, 0, 1)]


def c3(rnd):
    return g(line_lily(26, '#5f8fc6'), 34, -40) + g(line_leaf(56, '#5f8fc6'), 66, -4, 40)


add('lily-lineart', 'Lily Lineart', 'Floral', ['biru', 'line art', 'lili', 'hydrangea', 'putih'],
    'Lili dan bunga lonceng bergaya garis biru di atas latar biru kabut, berpadu hydrangea biru dan kuning lembut.',
    dict(bg='#F5F8FC', alt='#E8EFF7', surface='#FFFFFF', text='#274A78', muted='#5F7699', primary='#3F6FAE', on_primary='#FFFFFF', accent='#7FA14A', line='#D5E1EF'),
    ('Lora', 'Dancing Script', 'Mulish'), 'outline', 'rounded', ('pill', '#ffffff', '#5f8fc6'), s3, o3, c3,
    lambda: line_lily(10, '#5f8fc6'), head='framed', edge='scallop')


# =================== 4. Cermin Mawar — cermin lengkung emas, mawar marun & peach ===================
P4 = dict(hyd=['#7a1726', '#8e2232', '#f3f0ea'], rose=['#f4b896', '#f7cdb2', '#8e1d2c', '#ffffff'], spike=['#e8743a', '#ffffff'], leaf=['#46613b', '#6d8b4e'], baby='#ffffff', stem='#46613b')


def s4(rnd, W, H, m):
    s = wall(W, H, '#eeeae4', '#dcd6cc')
    s += f'<rect x="0" y="0" width="{f(W)}" height="{f(H*.08)}" fill="#8a3a2a" opacity=".85"/>'
    a, b = sides(m, W)
    k = .8 if m else 1.5
    for x, sd in ((a, 1), (b, -1)):
        s += g(fern(140 * k, '#46613b'), x, H * .75, sd * 25) + g(fern(120 * k, '#6d8b4e'), x, H * .55, -sd * 30)
        for j in range(5 if m else 6):
            y = H * (.22 + j * .14)
            s += g(bloom_cluster(rnd, rnd.uniform(30, 44) * k, P4['rose'], 'rose'), x + sd * rnd.uniform(-10, 30) * k, y)
            s += g(babys_breath(rnd, 40 * k), x + sd * 30 * k, y - 10)
        s += g(spike(130 * k, '#e8743a', 10, '#46613b', rnd), x + sd * 26 * k, H * .3, sd * -12) + g(spike(110 * k, '#e8743a', 10, '#46613b', rnd), x - sd * 10 * k, H * .25, sd * 10)
    s += mound(rnd, W, H, P4, m)
    return s


def o4(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(bloom_cluster(rnd, 40 * k, ['#8e1d2c', '#f4b896', '#ffffff'], 'rose'), 'breathe', px + 8, py + 50, 0, 1),
            (spike(80 * k, '#e8743a', 10, '#46613b', rnd), 'sway-r', px + pw - 14, py + ph * .35, 0, 1),
            (bloom_cluster(rnd, 44 * k, ['#7a1726', '#f7cdb2', '#ffffff'], 'rose'), 'breathe', px + pw - 10, py + ph - 30, 0, 1)]


def c4(rnd):
    return g(rose(18, '#8e1d2c'), 30, -30) + g(rose(14, '#f4b896'), 62, -20) + g(fern(70, '#46613b'), 20, -6, 40) + g(babys_breath(rnd, 30), 50, -56)


def box4(W, H, m):
    w, h = (276, 530) if m else (500, 720)
    return W / 2 - w / 2, H * .53 - h / 2, w, h


add('cermin-mawar', 'Rose Mirror', 'Elegan', ['marun', 'peach', 'cermin', 'emas', 'mawar'],
    'Cermin lengkung berbingkai emas sebagai panel sambutan, diapit mawar marun dan peach, bunga jingga, dan pakis.',
    dict(bg='#FBF8F4', alt='#F3ECE5', surface='#FFFFFF', text='#4A1D22', muted='#7D5A5C', primary='#8E1D2C', on_primary='#FFFFFF', accent='#B8873A', line='#EAD9D2'),
    ('Cinzel', 'Pinyon Script', 'Lato'), 'square', 'pill', ('pill', '#f2f5f7', '#c99b45', .96), s4, o4, c4,
    lambda: rose(8, '#8e1d2c'), head='framed', edge='none', alt_dark=True, accent_dark='#E8C38A', box=box4, title='script')


# =================== 5. Janur Mawar — janur gading dengan mawar merah ===================
P5 = dict(hyd=['#ffffff', '#f4f1ea', '#ece6da'], rose=['#c4142a', '#a10f22', '#d6283c'], spike=['#ffffff'], leaf=['#3f5a33', '#6a2a3a'], baby='#ffffff', stem='#3f5a33')


def s5(rnd, W, H, m):
    s = wall(W, H, '#2f3a2a', '#1f281c')
    for i in range(int(W / 30) + 4):
        x = rnd.uniform(0, W); y = rnd.uniform(0, H)
        s += g(hydrangea(rnd.uniform(18, 34), ['#ffffff', '#f2eee6'] if rnd.random() < .5 else ['#9e1424', '#c4142a', '#7a0d1b'], rnd), x, y)
    a, b = sides(m, W)
    k = .62 if m else 1.25
    for x, sz in ((a, 1), (b, .92)):
        s += g(janur_cone(230 * k * sz, 150 * k * sz), x, H * (.94 if m else .92)) + g(janur_fan(110 * k * sz), x, H * (.94 if m else .92) - 230 * k * sz)
        s += g(bloom_cluster(rnd, 34 * k, P5['rose'], 'rose'), x, H * (.94 if m else .92) - 230 * k * sz)
    return s


def o5(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(janur_fan(46 * k) + bloom_cluster(rnd, 18 * k, P5['rose'], 'rose'), 'breathe', px + 6, py + 6, 0, 1),
            (strand(110 * k, '#f3e6c4', 4 * k), 'swing', px + pw - 18, py - 6, 0, 1),
            (bloom_cluster(rnd, 40 * k, P5['rose'], 'rose') + babys_breath(rnd, 46 * k), 'breathe', px + pw - 8, py + ph - 20, 0, 1)]


def c5(rnd):
    return g(janur_fan(34), 40, -44) + g(rose(12, '#c4142a'), 40, -44) + g(leaf(40, '#3f5a33'), 72, -8, 50)


add('janur-mawar', 'Palm Leaf Roses', 'Tradisional', ['janur', 'merah', 'gading', 'mawar', 'adat'],
    'Hiasan janur gading berbentuk kipas dan kerucut anyaman, berhias mawar merah di antara rimbun bunga putih dan merah.',
    dict(bg='#FBF7EF', alt='#F2EBDD', surface='#FFFFFF', text='#3B2A1E', muted='#76624E', primary='#A10F22', on_primary='#FFFFFF', accent='#B8964E', line='#E8DCC4'),
    ('Marcellus', 'Alex Brush', 'Nunito Sans'), 'pill', 'pill', ('pill', '#fbf7ef', '#b8964e', .97), s5, o5, c5,
    lambda: janur_fan(11), head='badge', edge='scallop', title='head')


# =================== 6. Untai Kuning — kain putih di pepohonan, untaian bola kuning ===================
P6 = dict(hyd=['#f6d24a', '#f9e27c', '#ffffff'], rose=['#fbe9a0', '#ffffff', '#f6d24a'], spike=['#f2c230', '#ffffff'], leaf=['#7f9a5a', '#5f7e45'], baby='#ffffff', stem='#5f7e45')


def s6(rnd, W, H, m):
    s = wall(W, H, '#9fb98a', '#5e7d4a') + tree_canopy(rnd, W, -40, H * .35, '#56743f')
    s += drape_side(W * .08, 0, H * .95, W * .14, '#f7f5f0', 1) + drape_side(W * .92, 0, H * .95, W * .14, '#f7f5f0', -1)
    s += swag(-20, W + 20, -10, H * .05, 60 if m else 90, '#f7f5f0', 5)
    s += f'<rect y="{f(H*.88)}" width="{f(W)}" height="{f(H*.12)}" fill="#86a564"/>'
    for i in range(6 if m else 16):
        x = rnd.uniform(0, W)
        if m and 40 < x < W - 40: continue
        s += g(strand(H * rnd.uniform(.3, .6), rnd.choice(['#f6d24a', '#ffffff']), 4 if m else 6), x, H * .06)
    s += mound(rnd, W, H, P6, m, .08, .7)
    return s


def o6(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    top = bloom_cluster(rnd, 44 * k, ['#fbe9a0', '#ffffff', '#f6d24a'], 'rose') + spike(70 * k, '#f2c230', 10, '#5f7e45', rnd)
    return [(top, 'sway-l', px + pw * .2, py + 4, 0, 1), (strand(120 * k, '#f6d24a', 5 * k), 'swing', px + 10, py + 30, 0, 1),
            (strand(150 * k, '#ffffff', 4 * k), 'swing', px + pw - 12, py + 20, 0, 1), (top, 'sway-r', px + pw * .8, py + 4, 0, (-1, 1))]


def c6(rnd):
    return g(strand(70, '#f6d24a', 4), 20, -96) + g(strand(50, '#ffffff', 3.4), 34, -96) + g(bloom_cluster(rnd, 26, ['#fbe9a0', '#ffffff', '#f6d24a'], 'rose'), 50, -70)


add('untai-kuning', 'Yellow Strands', 'Garden', ['kuning', 'putih', 'taman', 'untaian', 'outdoor'],
    'Kain putih menjuntai di antara pepohonan, rangkaian bunga kuning-putih, dan untaian bola kuning serta mutiara yang berayun.',
    dict(bg='#FFFDF6', alt='#FBF4DC', surface='#FFFFFF', text='#3E4A2C', muted='#6F7A5C', primary='#C79A12', on_primary='#FFFFFF', accent='#7F9A5A', line='#EFE6C4'),
    ('Libre Baskerville', 'Sacramento', 'Work Sans'), 'rounded', 'circle', ('pill', '#fffdf6', '#c79a12'), s6, o6, c6,
    lambda: circle(0, 0, 6, '#f6d24a') + circle(-2, -2, 2, '#ffffff'), head='script', edge='wave', sec_bg='dots')


# =================== 7. Lemon Drapery — tirai kuning melengkung + kehijauan ===================
P7 = dict(hyd=['#ffffff', '#f6f1dc'], rose=['#f8e27a', '#ffffff', '#f2d14c'], spike=['#ffffff', '#f2d14c', '#f8e27a'], leaf=['#3f6b3a', '#5c8a4c', '#2f5530'], baby='#ffffff', stem='#3f6b3a')


def s7(rnd, W, H, m):
    s = fabric_swirl(rnd, W, H, '#f6eec4')
    x0 = -20; x1 = 70 if m else 360
    for y in range(-20, int(H) + 40, 16 if m else 20):
        xx = x0
        edge = x1 + 30 * math.sin(y / 90)
        while xx < edge:
            s += g(leaf(rnd.uniform(26, 44), rnd.choice(P7['leaf'])), xx, y, rnd.uniform(-70, 70))
            xx += rnd.uniform(14, 22)
    for i in range(int(H / 34)):
        y = rnd.uniform(0, H); x = rnd.uniform(x0, x1 + 24)
        s += g(spike(rnd.uniform(60, 110), rnd.choice(P7['spike']), 12, '#3f6b3a', rnd), x, y, rnd.uniform(-25, 25))
    for i in range(int(H / 60)):
        s += g(fern(rnd.uniform(70, 120), rnd.choice(P7['leaf'])), x1 + rnd.uniform(0, 40), rnd.uniform(0, H), rnd.uniform(20, 80))
    if not m:
        s += floral_mound(rnd, 1080, 1460, H + 10, 140, P7, 1.2, ('rose', 'spike', 'leaf', 'baby'))
    return s


def o7(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(spike(100 * k, '#f2d14c', 12, '#3f6b3a', rnd) + g(fern(80 * k, '#3f6b3a'), 6, 0, 20), 'sway-l', px + 4, py + ph * .4, 0, 1),
            (bloom_cluster(rnd, 30 * k, P7['rose'], 'rose'), 'breathe', px + 10, py + 30, 0, 1),
            (spike(90 * k, '#ffffff', 12, '#3f6b3a', rnd), 'sway-r', px + pw - 6, py + ph - 10, 0, 1)]


def c7(rnd):
    return g(fern(80, '#3f6b3a'), 16, 0, 30) + g(spike(70, '#f2d14c', 10, '#3f6b3a', rnd), 44, 0) + g(spike(60, '#ffffff', 10, '#3f6b3a', rnd), 66, 0, 15)


add('lemon-drapery', 'Lemon Drapery', 'Garden', ['kuning lemon', 'tirai', 'hijau', 'putih', 'segar'],
    'Tirai kuning lembut melengkung berlapis dengan dinding kehijauan, snapdragon putih dan kuning, serta pakis.',
    dict(bg='#FFFDF3', alt='#FAF4D6', surface='#FFFFFF', text='#324A2E', muted='#667A5E', primary='#3F6B3A', on_primary='#FFFFFF', accent='#C9A41E', line='#ECE3BE'),
    ('Prata', 'Great Vibes', 'Karla'), 'square', 'rounded', ('rect', '#fffdf3', '#c9a41e'), s7, o7, c7,
    lambda: spike(16, '#f2d14c', 6, '#3f6b3a'), head='classic', edge='none', alt_dark=True, accent_dark='#F2D97A', title='head')


# =================== 8. Bukit Kuning — lorong taman, bunga kuning-putih, pegunungan ===================
P8 = dict(hyd=['#ffffff', '#f4f0e6', '#f7f3ea'], rose=['#f7c21f', '#f5d24a', '#f29b1f'], spike=['#f7c21f', '#ffffff'], leaf=['#5f8a3e', '#7aa24f'], baby='#ffffff', stem='#5f8a3e')


def s8(rnd, W, H, m):
    i, d = lin('#c9cdd2', '#e8eaec')
    s = d + f'<rect width="{f(W)}" height="{f(H)}" fill="url(#{i})"/>'
    s += mountains(W, H * .36, '#5b6b55', '#7e8a7a')
    s += f'<rect y="{f(H*.38)}" width="{f(W)}" height="{f(H*.62)}" fill="#6f9a46"/>'
    s += floral_mound(rnd, -20, W + 20, H * .4, 30, dict(P8, hyd=['#ffffff', '#f4f0e6']), .35, ('baby',))
    a, b = sides(m, W)
    for j in range(4 if m else 6):
        y = H * (.5 + j * .1)
        s += g(chair(40 + j * 10, '#7a4a2a'), a + (j * 6 if m else -j * 30), y + 40 + j * 10) + g(chair(40 + j * 10, '#7a4a2a'), b - (j * 6 if m else -j * 30), y + 40 + j * 10)
    s += mound(rnd, W, H, P8, m, .12, 1)
    return s


def o8(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(bloom_cluster(rnd, 36 * k, P8['rose'], 'rose'), 'breathe', px + 8, py + ph - 30, 0, 1),
            (spike(90 * k, '#f7c21f', 12, '#5f8a3e', rnd), 'sway-r', px + pw - 10, py + ph, 0, 1),
            (hydrangea(28 * k, P8['hyd'], rnd), 'grow', px + pw - 16, py + 30, 0, 1)]


def c8(rnd):
    return g(rose(14, '#f7c21f'), 30, -24) + g(rose(11, '#f29b1f'), 56, -16) + g(hydrangea(20, P8['hyd'], rnd), 50, -54) + g(leaf(36, '#5f8a3e'), 16, -4, -40)


add('bukit-kuning', 'Yellow Hills', 'Garden', ['kuning', 'putih', 'pegunungan', 'taman', 'outdoor'],
    'Lorong taman berumput dengan gundukan bunga kuning dan putih, kursi kayu, dan pegunungan berkabut di kejauhan.',
    dict(bg='#FFFDF5', alt='#F4F6EC', surface='#FFFFFF', text='#33452A', muted='#66755C', primary='#5F8A3E', on_primary='#FFFFFF', accent='#E0A91A', line='#E6E8D4'),
    ('Cormorant', 'Allura', 'Josefin Sans'), 'rounded', 'pill', ('pill', '#fffdf5', '#5f8a3e'), s8, o8, c8,
    lambda: rose(8, '#f7c21f'), head='script', edge='hill', sec_bg='paper')


# =================== 9. Lilac Chandelier — swag ungu, lampu kristal, lilin ===================
P9 = dict(hyd=['#9b7cc0', '#b9a0d6', '#c98fb6', '#7d5fa6'], rose=['#e8a3b8', '#d97b8f', '#f2c6d2'], spike=['#7d5fa6', '#b9a0d6'], leaf=['#6a7d4c'], baby='#ffffff')


def s9(rnd, W, H, m):
    s = wall(W, H, '#f1e6dd', '#e3d3c7') + curtain(rnd, 0, 0, W, H, '#efe2d6', None, None, .6)
    for x0, x1 in ([(-40, W * .6), (W * .4, W + 40)] if m else [(-60, 520), (440, 1000), (920, 1500)]):
        s += swag(x0, x1, H * .04, H * .04, 34 if m else 50, '#a989c4', 4)
    a, b = sides(m, W)
    k = .7 if m else 1.3
    s += g(chandelier(90 * k, 170 * k), a + (6 if m else 0), H * .1) + g(chandelier(90 * k, 170 * k), b - (6 if m else 0), H * .1)
    for x in ([12, 30, W - 30, W - 12] if m else [120, 160, 200, 1240, 1280, 1320]):
        s += g(candle(rnd.uniform(30, 60), 14, '#fffaf0', True) + g(flame(5), 0, -rnd.uniform(30, 60)), x, H * .97)
    s += mound(rnd, W, H, P9, m, .14)
    return s


def o9(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(bloom_cluster(rnd, 44 * k, P9['hyd'], 'hyd') + g(spike(70 * k, '#7d5fa6', 10, '#6a7d4c', rnd), 10, -10), 'sway-l', px + 10, py + ph - 20, 0, 1),
            (flame(6 * k), 'breathe', px + pw - 20, py + ph - 70 * k, 0, 1), (flame(6 * k), 'breathe', px + 20, py + 60 * k, 0, 1),
            (bloom_cluster(rnd, 30 * k, P9['rose'], 'rose'), 'breathe', px + pw - 10, py + 40, 0, 1)]


def c9(rnd):
    return g(hydrangea(24, P9['hyd'], rnd), 30, -28) + g(rose(12, '#e8a3b8'), 60, -18) + g(spike(60, '#7d5fa6', 10, '#6a7d4c', rnd), 50, -40, 20)


add('lilac-chandelier', 'Lilac Chandelier', 'Elegan', ['lilac', 'ungu', 'lampu kristal', 'lilin', 'mewah'],
    'Kain lilac menjuntai, lampu gantung kristal, lilin dalam gelas, dan rangkaian hydrangea ungu-merah muda yang mewah.',
    dict(bg='#FBF7F4', alt='#F2EAF4', surface='#FFFFFF', text='#4A3360', muted='#7A6688', primary='#7D5FA6', on_primary='#FFFFFF', accent='#C98FB6', line='#E7DCEB'),
    ('Bodoni Moda', 'Pinyon Script', 'Quicksand'), 'pill', 'pill', ('pill', '#fbf7f4', '#a989c4'), s9, o9, c9,
    lambda: flame(5), head='script', edge='scallop', sec_bg='wash')


# =================== 10. Plum Velvet — tirai plum gelap, bunga ungu-merah muda, tiang emas ===================
P10 = dict(hyd=['#6b2f6e', '#8a4b8e', '#b579b2', '#d79ab8'], rose=['#c94f7a', '#e88fb0', '#7a2a4f'], spike=['#8a6bbd', '#b9a0d6'], leaf=['#4f5f3a'], baby='#f4e6f0')


def s10(rnd, W, H, m):
    s = wall(W, H, '#2a1530', '#3a1d40') + curtain(rnd, W * .05 if m else 300, 0, W * .9 if m else 840, H * .8, '#3d1a47', 'straight')
    s += f'<rect y="{f(H*.8)}" width="{f(W)}" height="{f(H*.2)}" fill="#efe6ea"/>'
    a, b = sides(m, W)
    k = .7 if m else 1.3
    for x in (a, b):
        s += path(f'M{f(x-6*k)} {f(H*.86)}L{f(x-3*k)} {f(H*.4)}H{f(x+3*k)}L{f(x+6*k)} {f(H*.86)}Z', '#c9a24e')
        s += g(bloom_cluster(rnd, 50 * k, P10['hyd'], 'hyd') + g(spike(80 * k, '#8a6bbd', 12, '#4f5f3a', rnd), 0, -10), x, H * .38)
    s += mound(rnd, W, H, P10, m, .1, 1.1)
    return s


def o10(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(spike(90 * k, '#b9a0d6', 12, '#4f5f3a', rnd), 'sway-l', px + 10, py + ph + 4, 0, 1),
            (bloom_cluster(rnd, 36 * k, P10['rose'], 'rose'), 'breathe', px + pw - 8, py + ph - 26, 0, 1),
            (bloom_cluster(rnd, 30 * k, P10['hyd'], 'hyd'), 'breathe', px + 10, py + 26, 0, 1)]


def c10(rnd):
    return g(hydrangea(24, P10['hyd'], rnd), 30, -28) + g(rose(12, '#c94f7a'), 60, -20) + g(spike(64, '#8a6bbd', 10, '#4f5f3a', rnd), 52, -36, 25)


add('plum-velvet', 'Plum Velvet', 'Elegan', ['plum', 'ungu tua', 'velvet', 'emas', 'malam'],
    'Tirai plum gelap dengan lorong bunga ungu dan merah muda, tiang emas berhias rangkaian hydrangea.',
    dict(bg='#FAF6F9', alt='#F1E7EF', surface='#FFFFFF', text='#3D1A47', muted='#76607D', primary='#5A2464', on_primary='#FFFFFF', accent='#C9A24E', line='#E6D8E5'),
    ('Gilda Display', 'Italianno', 'Jost'), 'square', 'pill', ('pill', '#faf6f9', '#c9a24e'), s10, o10, c10,
    lambda: rose(7, '#c94f7a'), head='framed', edge='none', alt_dark=True, accent_dark='#E2C27A', title='script')


# =================== 11. Balon Plum — balon ungu, bunga peony, lentera ===================
P11 = dict(hyd=['#5b2a7a', '#7b3f9a', '#9a5fb8'], rose=['#f3b8a0', '#f6cdb8', '#7a2a5f'], spike=['#6b3f8f', '#9a7cc0'], leaf=['#5f7a54', '#7f9a6c'], baby='#ffffff')


def s11(rnd, W, H, m):
    s = wall(W, H, '#f6f1f3', '#efe4ea')
    for i in range(6):
        s += circle(rnd.uniform(W * .2, W * .8), rnd.uniform(H * .3, H * .7), rnd.uniform(60, 160), rnd.choice(['#c9a6d6', '#e7c8d8', '#a77fc2']), op=.18)
    pos = [(30, .1, 34), (W - 30, .14, 40), (60, .03, 26), (W - 70, .04, 30)] if m else [(250, 150, 70), (380, 90, 50), (1150, 140, 80), (1020, 70, 54), (320, 260, 40), (1100, 280, 44)]
    for x, y, r in pos:
        s += g(balloon(r, rnd.choice(['#6b2f7a', '#7b3f8a', '#5a2468'])), x, y * H if m else y)
    a, b = sides(m, W)
    s += g(lantern(70 if m else 110), b, H * .97) + g(lantern(52 if m else 80), b - (30 if m else 90), H * .98)
    s += mound(rnd, W, H, P11, m, .12, 1)
    return s


def o11(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(balloon(26 * k, '#7b3f8a'), 'float', px + 8, py + 20, 0, 1), (balloon(20 * k, '#5a2468'), 'float', px + pw - 10, py + 40, 0, 1),
            (bloom_cluster(rnd, 34 * k, P11['rose'], 'rose') + bloom_cluster(rnd, 26 * k, P11['hyd'], 'hyd'), 'breathe', px + 10, py + ph - 20, 0, 1)]


def c11(rnd):
    return g(balloon(16, '#7b3f8a'), 30, -64) + g(balloon(11, '#5a2468'), 58, -80) + g(rose(12, '#f3b8a0'), 40, -24) + g(leaf(36, '#5f7a54'), 66, -6, 50)


add('balon-plum', 'Plum Balloons', 'Ceria', ['ungu', 'balon', 'peach', 'lentera', 'ceria'],
    'Balon ungu mengkilap di antara peony ungu dan mawar peach, sapuan cat air lavender, dan lentera tembaga.',
    dict(bg='#FBF7FA', alt='#F2E8F1', surface='#FFFFFF', text='#4A2160', muted='#7C6488', primary='#6B2F7A', on_primary='#FFFFFF', accent='#D98D6E', line='#E8DAE8'),
    ('Fraunces', 'Dancing Script', 'Nunito'), 'rounded', 'circle', ('pill', '#fffafd', '#6b2f7a'), s11, o11, c11,
    lambda: balloon(6, '#7b3f8a'), head='badge', edge='scallop', sec_bg='wash', extra=dict(panel_m='pill'))


# =================== 12. Ivory Arches — lengkung putih, bunga putih, sofa ===================
P12 = dict(hyd=['#ffffff', '#f6f1e8', '#efe7da'], rose=['#f3ddd2', '#ffffff', '#efe2c9'], spike=['#ffffff'], leaf=['#6f7d5c', '#8a967a'], baby='#ffffff', stem='#6f7d5c')


def s12(rnd, W, H, m):
    s = wall(W, H, '#efebe5', '#e2ddd5') + curtain(rnd, 0, 0, W, H, '#ece6dd', None, None, .7)
    if m:
        s += arch_panel(-40, H * .5, 120, H, '#fbfaf7') + arch_panel(290, H * .22, 150, H, '#fbfaf7') + arch_panel(320, H * .42, 120, H, '#f6f3ee')
    else:
        s += arch_panel(160, 300, 240, H, '#fbfaf7') + arch_panel(1000, 200, 260, H, '#fbfaf7') + arch_panel(1140, 340, 220, H, '#f6f3ee') + arch_panel(60, 520, 160, H, '#f6f3ee')
    s += mound(rnd, W, H, P12, m, .16, 1.2)
    return s


def o12(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    br = bloom_cluster(rnd, 40 * k, P12['rose'], 'rose') + babys_breath(rnd, 50 * k, '#ffffff', '#6f7d5c')
    return [(br, 'sway-l', px + 10, py + 40, 0, 1), (br, 'sway-r', px + pw - 10, py + ph - 40, 0, 1), (hydrangea(26 * k, P12['hyd'], rnd), 'grow', px + pw - 14, py + 30, 0, 1)]


def c12(rnd):
    return g(bloom_cluster(rnd, 28, P12['rose'], 'rose'), 30, -30) + g(babys_breath(rnd, 40, '#d9d2c5', '#6f7d5c'), 60, -40) + g(leaf(34, '#6f7d5c'), 70, -6, 50)


add('ivory-arches', 'Ivory Arches', 'Elegan', ['putih', 'gading', 'lengkung', 'minimalis', 'bunga putih'],
    'Panel lengkung putih bertumpuk di depan tirai gading, berlimpah bunga putih, mawar blush, dan baby’s breath.',
    dict(bg='#FBFAF7', alt='#F3F0EA', surface='#FFFFFF', text='#4A4237', muted='#7F7668', primary='#8A7A5E', on_primary='#FFFFFF', accent='#B59C73', line='#E8E2D6'),
    ('Cormorant Garamond', 'Monsieur La Doulaise', 'Jost'), 'pill', 'pill', ('pill', '#fffefb', '#b59c73'), s12, o12, c12,
    lambda: rose(7, '#efe2c9'), head='stacked', edge='arch', sec_bg='paper', title='script')


# =================== 13. Cream Grandeur — bunga kertas krem raksasa, kristal, lilin ===================
P13 = dict(hyd=['#fbf6e4', '#f4ecd0', '#ffffff'], rose=['#f6e7a6', '#fbf0c4', '#ffffff'], spike=['#ffffff'], leaf=['#8a9a6c'], baby='#ffffff')


def s13(rnd, W, H, m):
    s = wall(W, H, '#f4eee2', '#ebe3d2') + curtain(rnd, 0, 0, W, H * .8, '#f3ecdf', 'wave', None, .9)
    a, b = sides(m, W)
    k = .7 if m else 1.3
    s += g(chandelier(120 * k, 220 * k, '#ffffff', '#d8c8a2', rnd), W * .25, 0) + g(chandelier(120 * k, 220 * k, '#ffffff', '#d8c8a2', rnd), W * .75, 0)
    s += g(paper_flower(90 * k, '#fbf3df', rnd=rnd, center='#efe0a8'), a + 10, H * .5, 10) + g(paper_flower(110 * k, '#fff8e8', rnd=rnd, center='#efe0a8'), b - 6, H * .72, -20)
    for x in ([14, W - 14] if m else [300, 340, 1100, 1140]):
        s += g(candle(80 if m else 140, 8) + g(flame(4), 0, -(80 if m else 140)), x, H * .78)
    s += mound(rnd, W, H, P13, m, .16, 1.2)
    return s


def o13(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(paper_flower(44 * k, '#fff8e8', rnd=rnd, center='#efe0a8'), 'breathe', px + 4, py + ph * .55, 0, 1),
            (paper_flower(36 * k, '#fbf3df', rnd=rnd, center='#efe0a8'), 'float', px + pw - 6, py + 30, 0, 1),
            (bloom_cluster(rnd, 34 * k, P13['rose'], 'rose'), 'breathe', px + pw - 10, py + ph - 20, 0, 1)]


def c13(rnd):
    return g(paper_flower(28, '#fbf3df', center='#efe0a8'), 34, -40) + g(rose(11, '#f6e7a6'), 66, -16)


add('cream-grandeur', 'Cream Grandeur', 'Elegan', ['krem', 'putih', 'bunga kertas', 'kristal', 'mewah'],
    'Bunga kertas krem raksasa, lampu kristal berjuntai, lilin tinggi, dan lautan mawar kuning pucat yang megah.',
    dict(bg='#FDFBF5', alt='#F6F0E2', surface='#FFFFFF', text='#5A4A2E', muted='#8A7A5E', primary='#A88A4C', on_primary='#FFFFFF', accent='#C9B072', line='#EDE3CC'),
    ('Playfair Display', 'Pinyon Script', 'Lato'), 'outline', 'circle', ('pill', '#fffdf7', '#c9b072'), s13, o13, c13,
    lambda: paper_flower(10, '#f6e7a6', center='#c9b072'), head='script', edge='wave', sec_bg='paper', extra=dict(panel_m='pill'))


# =================== 14. Tropis Putih — panel putih bergaris, daun pisang, bunga pastel ===================
P14 = dict(hyd=['#ffffff', '#f7f3f6', '#e9d6e4', '#c8d4ec'], rose=['#f2c4d4', '#ffffff', '#f6e4b8'], spike=['#ffffff', '#f2c4d4'], leaf=['#3f6e3a', '#5c8a4c'], baby='#ffffff', stem='#3f6e3a')


def s14(rnd, W, H, m):
    s = wall(W, H, '#dfe6e3', '#cfd9d4')
    for x, l, r in ([(W * .5, H * .5, -10), (W * .35, H * .45, -30), (W * .65, H * .48, 25)] if m else [(620, 600, -15), (760, 640, 10), (540, 520, -35), (880, 540, 30)]):
        s += g(banana_leaf(l, '#4f8a45'), x, H * .75, r)
    if m:
        s += arch_panel(-80, H * .2, 160, H, '#fbfbf9', '#e4e4e0') + arch_panel(310, H * .26, 160, H, '#fbfbf9', '#e4e4e0')
    else:
        s += arch_panel(120, 160, 300, H, '#fbfbf9', '#e4e4e0') + arch_panel(1020, 160, 300, H, '#fbfbf9', '#e4e4e0') + arch_panel(0, 330, 200, H, '#f4f4f1', '#e4e4e0') + arch_panel(1240, 330, 200, H, '#f4f4f1', '#e4e4e0')
    s += mound(rnd, W, H, P14, m, .16, 1.2)
    return s


def o14(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(banana_leaf(90 * k, '#4f8a45'), 'sway-l', px + 8, py + 70 * k, -30, 1),
            (bloom_cluster(rnd, 32 * k, P14['rose'], 'rose') + babys_breath(rnd, 40 * k), 'breathe', px + pw - 10, py + ph * .45, 0, 1),
            (bloom_cluster(rnd, 34 * k, P14['hyd'], 'hyd'), 'breathe', px + 10, py + ph - 20, 0, 1)]


def c14(rnd):
    return g(banana_leaf(70, '#4f8a45'), 26, 0, 25) + g(rose(11, '#f2c4d4'), 58, -26) + g(babys_breath(rnd, 30), 70, -44)


add('tropis-putih', 'White Tropics', 'Garden', ['putih', 'tropis', 'daun pisang', 'pastel', 'outdoor'],
    'Panel putih bergaris dan lengkung, daun pisang hijau segar, serta gundukan bunga pastel putih, merah muda, dan biru.',
    dict(bg='#FAFBFA', alt='#EEF3EF', surface='#FFFFFF', text='#2F4A32', muted='#62786A', primary='#3F6E3A', on_primary='#FFFFFF', accent='#D98FA8', line='#DFE7E1'),
    ('DM Serif Display', 'Sacramento', 'Poppins'), 'rounded', 'rounded', ('rect', '#ffffff', '#3f6e3a'), s14, o14, c14,
    lambda: leaf(14, '#4f8a45'), head='classic', edge='wave', sec_bg='dots', title='head')


# =================== 15. Rose Crescent — lengkung mawar merah raksasa, tirai putih, emas ===================
def s15(rnd, W, H, m):
    s = wall(W, H, '#fbf7f2', '#efe6dc') + curtain(rnd, 0, 0, W, H, '#f8f3ec', 'wave', None, .9)
    for i in range(int(W / 60)):
        s += path(f'M{f(rnd.uniform(0, W))} 0v{f(H*.6)}', 'none', '#e8d6a8', 1, op=.5)
    a, b = sides(m, W)
    for cx, sd in ((a, 1), (b, -1)):
        R = (H * .32) if m else 300
        for j in range(9 if m else 11):
            t = math.pi * (.15 + .7 * j / (8 if m else 10))
            x = cx + sd * math.sin(t) * R * (.35 if m else .5); y = H * .55 - math.cos(t) * R
            s += g(rose(rnd.uniform(18, 26) * (1 if m else 1.6), rnd.choice(['#b5121f', '#c8202b', '#9c0e19'])), x, y, rnd.uniform(0, 90))
    s += f'<rect y="{f(H*.9)}" width="{f(W)}" height="{f(H*.1)}" fill="#f1ebe3"/>'
    for j in range(8 if m else 16):
        s += g(rose(rnd.uniform(14, 22) * (1 if m else 1.5), rnd.choice(['#b5121f', '#c8202b'])), rnd.uniform(0, W), H * rnd.uniform(.9, .98))
    return s


def o15(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(rose(26 * k, '#c8202b'), 'breathe', px + 6, py + 40, 0, 1), (rose(22 * k, '#b5121f'), 'breathe', px + pw - 6, py + ph - 40, 0, 1),
            (strand(90 * k, '#ffffff', 3 * k), 'swing', px + pw - 24, py + 8, 0, 1), (strand(70 * k, '#ffffff', 3 * k), 'swing', px + 24, py + ph - 140 * k, 0, 1)]


def c15(rnd):
    return g(rose(20, '#c8202b'), 30, -30) + g(rose(14, '#9c0e19'), 64, -20) + g(leaf(34, '#5d7a4a'), 16, -6, -40)


add('rose-crescent', 'Rose Crescent', 'Elegan', ['merah', 'mawar raksasa', 'putih', 'emas', 'romantis'],
    'Lengkung bulan sabit dari mawar merah raksasa di depan tirai putih berlampu, dengan untaian bunga putih menjuntai.',
    dict(bg='#FFFBF8', alt='#F8EEEA', surface='#FFFFFF', text='#4A1418', muted='#7E5A5C', primary='#B5121F', on_primary='#FFFFFF', accent='#C9A24E', line='#EFDCD8'),
    ('Bodoni Moda', 'Great Vibes', 'Montserrat'), 'pill', 'circle', ('pill', '#fffbf8', '#c9a24e'), s15, o15, c15,
    lambda: rose(8, '#c8202b'), head='script', edge='scallop', alt_dark=True, accent_dark='#F0CF8A')


# =================== 16. Anthurium Jingga — rangkaian jingga di tiang emas, daun palem ===================
P16 = dict(hyd=['#f2a07a', '#f6c3a6', '#ffffff'], rose=['#e2672e', '#f08a4b', '#fbe4cf', '#c9542a'], spike=['#f3b07a', '#ffffff'], leaf=['#3f6b3a', '#5c8a4c'], baby='#fbe4cf', stem='#3f6b3a')


def s16(rnd, W, H, m):
    s = wall(W, H, '#f7ebdf', '#efd9c4') + curtain(rnd, 0, 0, W, H, '#f6e6d6', None, None, .6)
    a, b = sides(m, W)
    k = .62 if m else 1.25
    ty = H * (.84 if m else .55)
    for x in ((a + 26, b - 26) if m else (a, b)):
        s += f'<rect x="{f(x-26*k)}" y="{f(ty)}" width="{f(52*k)}" height="{f(H-ty)}" fill="none" stroke="#c9a24e" stroke-width="{f(3*k)}"/>'
        s += g(palm_frond(150 * k, '#3f6b3a'), x, ty, -40) + g(palm_frond(150 * k, '#3f6b3a'), x, ty, 40)
        s += g(bloom_cluster(rnd, 54 * k, P16['rose'], 'rose'), x, ty - 2) + g(anthurium(22 * k, '#f08a5b'), x - 30 * k, ty - 10 * k - 30, -20) + g(anthurium(20 * k, '#f3a07a'), x + 30 * k, ty - 14 * k - 30, 20)
        s += g(spike(130 * k, '#fbe4cf', 14, '#3f6b3a', rnd), x + 30 * k, ty, 160)
    s += f'<rect y="{f(H*.97)}" width="{f(W)}" height="{f(H*.03)}" fill="#e9d2bc"/>'
    return s


def o16(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(anthurium(22 * k, '#f08a5b'), 'sway-l', px + 10, py + 40, -15, 1), (palm_frond(90 * k, '#3f6b3a'), 'sway-r', px + pw - 6, py + ph - 10, 30, 1),
            (bloom_cluster(rnd, 34 * k, P16['rose'], 'rose'), 'breathe', px + 10, py + ph - 26, 0, 1)]


def c16(rnd):
    return g(palm_frond(70, '#3f6b3a'), 20, 0, 30) + g(rose(13, '#e2672e'), 52, -34) + g(anthurium(14, '#f08a5b'), 70, -60, 20)


add('anthurium-jingga', 'Orange Anthurium', 'Tropis', ['jingga', 'oranye', 'anthurium', 'palem', 'emas'],
    'Rangkaian mawar jingga, anthurium, dan bunga krem bertangkai emas, dengan daun palem dan latar tirai peach hangat.',
    dict(bg='#FFFAF5', alt='#FBEDE1', surface='#FFFFFF', text='#5A2C18', muted='#87644F', primary='#D2602A', on_primary='#FFFFFF', accent='#3F6B3A', line='#F1DDCB'),
    ('Libre Caslon Display', 'Allura', 'Raleway'), 'square', 'pill', ('rect', '#fffaf5', '#d2602a'), s16, o16, c16,
    lambda: anthurium(8, '#f08a5b'), head='badge', edge='none', sec_bg='wash', title='script')


# =================== 17. Gapura Oranye — gapura penuh mawar & lili jingga di taman ===================
def s17(rnd, W, H, m):
    i, d = lin('#3b4a33', '#6f7f52')
    s = d + f'<rect width="{f(W)}" height="{f(H)}" fill="url(#{i})"/>' + tree_canopy(rnd, W, -30, H * .4, '#33452c')
    s += f'<rect y="{f(H*.78)}" width="{f(W)}" height="{f(H*.22)}" fill="#5f7d3e"/>'
    px, py, pw, ph = pbox()(W, H, m)
    ex = 26 if m else 60
    cx, R = W / 2, pw / 2 + ex
    for j in range(80 if m else 120):
        t = rnd.uniform(0, 1)
        if t < .25: x, y = cx - R + rnd.uniform(-14, 14), py + R + (H - py - R) * (1 - t / .25)
        elif t > .75: x, y = cx + R + rnd.uniform(-14, 14), py + R + (H - py - R) * ((t - .75) / .25)
        else:
            a = math.pi * (1 - (t - .25) / .5); x, y = cx + math.cos(a) * R, py + R - math.sin(a) * R
            x += rnd.uniform(-12, 12); y += rnd.uniform(-12, 12)
        k = rnd.random()
        s += g(rose(rnd.uniform(10, 18) * (1 if m else 1.5), rnd.choice(['#e2672e', '#f08a4b', '#d2502a', '#fbe4cf'])), x, y) if k < .75 else g(lily(rnd.uniform(14, 22) * (1 if m else 1.5), '#f6b07a'), x, y, rnd.uniform(0, 60))
    return s


def o17(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(lily(22 * k, '#f6b07a'), 'breathe', px + 6, py + 90 * k, 0, 1), (lily(20 * k, '#f8c49a'), 'breathe', px + pw - 6, py + 70 * k, 20, 1),
            (bloom_cluster(rnd, 30 * k, ['#e2672e', '#f08a4b', '#fbe4cf'], 'rose'), 'grow', px + pw / 2, py + 2, 0, 1)]


def c17(rnd):
    return g(rose(14, '#e2672e'), 28, -26) + g(lily(18, '#f6b07a'), 60, -44) + g(leaf(32, '#4f6b3a'), 70, -6, 50)


add('gapura-oranye', 'Orange Gateway', 'Garden', ['oranye', 'jingga', 'gapura bunga', 'lili', 'taman'],
    'Gapura lengkung penuh mawar dan lili jingga di tengah taman yang teduh, hangat dan meriah.',
    dict(bg='#FFF9F3', alt='#FBEDE0', surface='#FFFFFF', text='#4F2A16', muted='#83624E', primary='#D2502A', on_primary='#FFFFFF', accent='#5F7D3E', line='#F1DCCB'),
    ('Lora', 'Parisienne', 'Work Sans'), 'pill', 'pill', ('pill', '#fff9f3', '#d2502a'), s17, o17, c17,
    lambda: lily(9, '#f6b07a'), head='script', edge='hill', sec_bg='paper')


# =================== 18. Pampas Senja — kain karat & krem, pampas, mawar terakota, matahari terbenam ===================
def s18(rnd, W, H, m):
    i, d = lin('#f6d2a8', '#f9ead6', False)
    i2, d2 = lin('#f8e2c4', '#e9b98a')
    s = d2 + f'<rect width="{f(W)}" height="{f(H)}" fill="url(#{i2})"/>'
    s += circle(W * .62, H * .5, (90 if m else 180), '#fff3d6', op=.7)
    s += f'<rect y="{f(H*.6)}" width="{f(W)}" height="{f(H*.4)}" fill="#a6a06a" opacity=".7"/>'
    a, b = sides(m, W)
    k = .7 if m else 1.3
    for x, sd in ((a, 1), (b, -1)):
        s += path(f'M{f(x)} 0V{f(H)}', 'none', '#8a5a34', 10 * k)
        s += drape_side(x, H * .05, H * .95, 50 * k, '#f3e7d6', sd) + drape_side(x + sd * 8, H * .08, H * .92, 40 * k, '#a8522a', sd)
        py0 = H * (.13 if m else .3)
        for j in range(4):
            s += g(pampas(130 * k, '#efe2c8'), x, py0 + j * 4, sd * (15 + j * 28))
        s += g(bloom_cluster(rnd, 44 * k, ['#b8562a', '#d9824f', '#f3e7d6', '#8a3a1e'], 'rose'), x, py0)
        if m:
            s += g(bloom_cluster(rnd, 40 * k, ['#b8562a', '#d9824f', '#f3e7d6', '#8a3a1e'], 'rose'), x, H * .9) + g(pampas(120 * k, '#efe2c8'), x, H * .9, sd * 30)
    s += swag(a, b, H * .04, H * .05, 30 if m else 50, '#a8522a', 4)
    return s


def o18(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    return [(pampas(90 * k), 'sway-l', px + 8, py + ph * .4, -20, 1), (pampas(80 * k), 'sway-r', px + pw - 8, py + ph * .6, 20, 1),
            (bloom_cluster(rnd, 32 * k, ['#b8562a', '#d9824f', '#f3e7d6'], 'rose'), 'breathe', px + pw - 10, py + 30, 0, 1)]


def c18(rnd):
    return g(pampas(80), 22, 0, 25) + g(pampas(70), 34, 0, 50) + g(rose(13, '#b8562a'), 40, -18) + g(rose(10, '#f3e7d6'), 62, -12)


add('pampas-senja', 'Sunset Pampas', 'Boho', ['terakota', 'karat', 'pampas', 'boho', 'senja'],
    'Gapura kayu berkain karat dan krem, pampas, serta mawar terakota dan dahlia, bermandikan cahaya senja.',
    dict(bg='#FDF8F2', alt='#F6EADD', surface='#FFFFFF', text='#4F2A18', muted='#84624E', primary='#A8522A', on_primary='#FFFFFF', accent='#C9A36E', line='#EEDCCB'),
    ('Marcellus', 'Italianno', 'Karla'), 'outline', 'pill', ('pill', '#fdf8f2', '#a8522a'), s18, o18, c18,
    lambda: rose(7, '#b8562a'), head='stacked', edge='hill', alt_dark=True, accent_dark='#F1CFA0', sec_bg='paper', title='script')


# =================== 19. Sage Canopy — kanopi kain sage & putih, lentera rotan, bunga putih ===================
P19 = dict(hyd=['#ffffff', '#f2f5ee', '#e7ede0'], rose=['#ffffff', '#f6f1e6'], spike=['#ffffff'], leaf=['#5f7a54', '#7f9a6c'], baby='#ffffff', stem='#5f7a54')


def s19(rnd, W, H, m):
    s = wall(W, H, '#3a4a33', '#56684a') + tree_canopy(rnd, W, H * .1, H * .4, '#43573a')
    for x0, x1, c in ([(-40, W + 40, '#f4f2ec'), (-40, W + 40, '#8fa587')] if m else [(-60, 760, '#f4f2ec'), (680, 1500, '#f4f2ec'), (-60, 760, '#8fa587'), (680, 1500, '#8fa587')]):
        s += swag(x0, x1, -10 if c == '#f4f2ec' else 30, H * .05, 40 if m else 60, c, 4)
    a, b = sides(m, W)
    for x in ([W * .3, W * .7] if m else [520, 620, 820, 920]):
        s += path(f'M{f(x)} 0V{f(H*.12)}', 'none', '#5a4a30', 1) + g(lantern(40 if m else 60, '#b08a5a', '#ffe2a6'), x, H * .12 + (40 if m else 60), 180)
    s += f'<rect y="{f(H*.85)}" width="{f(W)}" height="{f(H*.15)}" fill="#8fa587"/>'
    s += mound(rnd, W, H, P19, m, .16, 1.3)
    return s


def o19(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    br = bloom_cluster(rnd, 36 * k, P19['rose'], 'rose') + g(leaf(40 * k, '#5f7a54'), -20, 0, -50) + g(leaf(36 * k, '#7f9a6c'), 20, 0, 50)
    return [(br, 'sway-l', px + 10, py + 30, 0, 1), (br, 'sway-r', px + pw - 10, py + ph - 30, 0, 1), (flame(6 * k), 'breathe', px + pw - 26, py + 40, 0, 1)]


def c19(rnd):
    return g(rose(14, '#ffffff'), 30, -28) + g(rose(11, '#f6f1e6'), 56, -18) + g(leaf(40, '#5f7a54'), 16, -4, -40) + g(leaf(36, '#7f9a6c'), 72, -8, 50)


add('sage-canopy', 'Sage Canopy', 'Garden', ['sage', 'hijau', 'putih', 'kanopi', 'lentera'],
    'Kanopi kain sage dan putih di taman malam, lentera rotan menyala, dan lorong bunga putih yang rimbun.',
    dict(bg='#F9FAF6', alt='#EDF1E8', surface='#FFFFFF', text='#33452E', muted='#66755E', primary='#5F7A54', on_primary='#FFFFFF', accent='#B08A5A', line='#DFE6D8'),
    ('Cormorant Garamond', 'Alex Brush', 'Quicksand'), 'rounded', 'pill', ('pill', '#fbfcf8', '#5f7a54'), s19, o19, c19,
    lambda: leaf(13, '#5f7a54'), head='script', edge='wave', alt_dark=True, accent_dark='#E9D5B0', sec_bg='wash')


# =================== 20. Zaitun Velvet — tirai velvet zaitun, gapura bunga putih bundar, lilin ===================
P20 = dict(hyd=['#ffffff', '#f1efe4'], rose=['#ffffff', '#f4f1e6'], spike=['#ffffff'], leaf=['#4f6140', '#6c7f55'], baby='#ffffff', stem='#4f6140')


def pill_pt(cx, cy, hw, hh, a):
    """Titik di tepi kapsul (setengah lebar hw, setengah tinggi hh) pada arah sudut a dari pusat."""
    r = hw; L = max(hh - r, 0)
    def inside(x, y):
        y = abs(y)
        return abs(x) <= r and (y <= L or x * x + (y - L) ** 2 <= r * r)
    dx, dy = math.cos(a), math.sin(a)
    lo, hi = 0.0, hh + hw
    for _ in range(30):
        t = (lo + hi) / 2
        if inside(dx * t, dy * t): lo = t
        else: hi = t
    return cx + dx * lo, cy + dy * lo


def s20(rnd, W, H, m):
    s = wall(W, H, '#c9cec4', '#a9b1a0') + tree_canopy(rnd, W, H * .2, H * .5, '#4f6140')
    s += curtain(rnd, 0, H * .06, W, H * .74, '#55663f', 'straight', None, 1)
    s += swag(-20, W / 2, H * .06, H * .04, 40 if m else 70, '#5f7046', 4) + swag(W / 2, W + 20, H * .06, H * .04, 40 if m else 70, '#5f7046', 4)
    s += f'<rect y="{f(H*.8)}" width="{f(W)}" height="{f(H*.2)}" fill="#cfd2c6"/>'
    px, py, pw, ph = pbox()(W, H, m)
    cx, cy, R = W / 2, py + ph / 2, max(pw, ph) / 2 + (20 if m else 40)
    for j in range(70 if m else 110):
        a = rnd.uniform(0, 2 * math.pi)
        x, y = pill_pt(cx, cy, pw / 2 * 1.12, ph / 2 + pw / 2 * .06, a)   # gapura bunga mengikuti bentuk kapsul
        s += g(rose(rnd.uniform(8, 13) * (1 if m else 1.5), rnd.choice(P20['rose'])), x, y) if rnd.random() < .6 else g(leaf(rnd.uniform(16, 26) * (1 if m else 1.5), rnd.choice(P20['leaf'])), x, y, math.degrees(a) + 90)
    a2, b2 = sides(m, W)
    for x in (a2, b2):
        for j, dx in enumerate((-12, 0, 12)):
            s += g(candle(40 if m else 70, 6) + g(flame(3.5), 0, -(40 if m else 70)), x + dx, H * .8 - (10 if j == 1 else 0))
    return s


def o20(rnd, W, H, m, box):
    px, py, pw, ph = box
    k = 1 if m else 1.6
    a, b = sides(m, W)
    return [(flame(4 * k), 'breathe', a, H * .8 - (50 if m else 80), 0, 1), (flame(4 * k), 'breathe', b, H * .8 - (50 if m else 80), 0, 1),
            (bloom_cluster(rnd, 30 * k, P20['rose'], 'rose') + g(leaf(30 * k, '#4f6140'), 20, 0, 50), 'breathe', px + pw / 2, py - 6, 0, 1)]


def c20(rnd):
    return g(rose(13, '#ffffff'), 30, -28) + g(rose(10, '#f4f1e6'), 54, -16) + g(leaf(38, '#4f6140'), 14, -4, -40) + g(leaf(34, '#6c7f55'), 70, -6, 50)


add('zaitun-velvet', 'Olive Velvet', 'Elegan', ['zaitun', 'olive', 'velvet', 'putih', 'lilin'],
    'Tirai velvet hijau zaitun, gapura bundar dari bunga putih dan dedaunan, serta tempat lilin di kedua sisi.',
    dict(bg='#F8F8F4', alt='#ECEEE6', surface='#FFFFFF', text='#33402A', muted='#66705C', primary='#4F6140', on_primary='#FFFFFF', accent='#B59A5A', line='#DEE2D6'),
    ('Cinzel', 'Monsieur La Doulaise', 'Lato'), 'outline', 'circle', ('pill', '#fbfbf8', '#4f6140'), s20, o20, c20,
    lambda: leaf(12, '#4f6140'), head='framed', edge='none', alt_dark=True, accent_dark='#E2CE98', title='script')
