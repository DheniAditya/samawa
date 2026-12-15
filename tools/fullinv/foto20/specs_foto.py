"""Batch foto 20 (12 Des 2026): 20 desain dari 20 foto dekorasi pernikahan (Pexels, lisensi bebas pakai) kiriman Deni.
Foto dipakai sebagai latar cover & semua section (photo_all, seperti White Full of Flowers); ornamen hidup digambar ulang
sebagai vektor. Area foto yang memuat wajah, merek, atau tulisan nama disamarkan di prep.py."""
import random
from motifs4 import (f, g, path, circle, mix, rose, hydrangea, lily, leaf, fern, spike, babys_breath, anthurium, paper_flower,
                     candle, flame, strand, pampas, palm_frond, chandelier, blossom5, berry_sprig, grey_sprig, teal_leaf_branch,
                     chrys, marigold, garland, calla, bird_of_paradise, wisteria, ribbon, goblet)

SPECS = []


def pbox(mw=280, mh=490, dw=540, dh=660, cy=.5):
    def fn(W, H, m):
        w, h = (mw, mh) if m else (dw, dh)
        c = H * (cy + (.01 if m else 0))
        return W / 2 - w / 2, c - h / 2, w, h
    return fn


def make_orn(big, tall, small):
    """Ornamen cover di sekitar panel. big/tall/small: fungsi (rnd, k) -> svg."""
    def fn(rnd, W, H, m, box):
        px, py, pw, ph = box
        k = 1.25 if m else 1.7
        o = [(big(rnd, k), 'breathe', px + 8, py + 12, 0, 1),
             (tall(rnd, k), 'sway-l', px + 16, py + ph + 4, 0, 1),
             (small(rnd, k), 'float', px + pw - 6, py + ph * .3, 0, 1),
             (tall(rnd, k), 'sway-r', px + pw - 16, py + ph + 4, 0, (-1, 1))]
        if not m:
            o.append((big(rnd, k * .8), 'breathe', px + pw - 10, py + ph - 26, 0, 1))
        return o
    return fn


def make_corner(big, tall, small):
    def fn(rnd):
        return g(tall(rnd, .75), 58, -8, 28) + g(big(rnd, .62), 26, -26) + g(small(rnd, .7), 70, -62)
    return fn


def add(slug, name, cat, tags, desc, src, colors, fonts, card, photo, panel, flowers, divider, focus_d=(.5, .5), focus_m=(.5, .5),
        blur=(), head='classic', title='script', italic=False, tc=None, tc_accent=None, box=None, panel_m=None, veil=.74, extra=None):
    big, tall, small = flowers
    sp = dict(slug=slug, name=name, category=cat, tags=tags, desc=desc, src=src, blur=blur, focus_d=focus_d, focus_m=focus_m, veil=veil,
              colors=colors, fonts=dict(zip(('heading', 'script', 'body'), fonts)), title=title, italic=italic, card=card, photo=photo,
              head=head, edge='none', alt_dark=False, divider=divider, panel_box=box or pbox(), panel=(panel[0], panel[1], panel[2], panel[3] if len(panel) > 3 else .92),
              panel_m=panel_m, text_y=.5, tc=tc or colors['text'], tc_accent=tc_accent or colors['accent'],
              cover_orn=make_orn(big, tall, small), corner=make_corner(big, tall, small), corner_size=74, accent_motif=lambda rnd: divider(),
              band_dark=False, band_panel=None, band_acara=False, band_corners=True,
              sec=dict(band='photo', head=head, divider='flower', edge='none', bg='plain', alt_dark=False, photo_all=True),
              pattern=None)
    if extra: sp.update(extra)
    SPECS.append(sp)


R = random.Random(3)
WH = '#ffffff'

# 1 ------------------------------------------------------------------
add('tirai-sage', 'Tirai Sage', 'Elegan', ['sage', 'hijau', 'tirai', 'mawar putih', 'foto'],
    'Pelaminan bertirai hijau sage dengan rangkaian mawar putih dan lampu tumbler yang lembut.', 1,
    dict(bg='#F5F6EF', alt='#ECEEE3', surface='#FFFFFF', text='#3E4A33', muted='#6E7861', primary='#6F7F55', on_primary='#FFFFFF', accent='#B49A6A', line='#DCE0D0'),
    ('Cormorant Garamond', 'Great Vibes', 'Montserrat'), 'arch', 'arch', ('arch', '#f8f9f3', '#8a9a6b'),
    (lambda r, k: g(rose(20 * k, '#fbfaf5'), 0, 0) + g(rose(14 * k, '#f1f0e6'), 24 * k, 12 * k) + g(babys_breath(r, 34 * k), -10 * k, 8 * k) + g(leaf(30 * k, '#7d8c62'), 30 * k, -4 * k, 60),
     lambda r, k: g(fern(90 * k, '#6f7f55'), 0, 0, -6) + g(rose(12 * k, '#ffffff'), 4 * k, -70 * k),
     lambda r, k: babys_breath(r, 30 * k)),
    lambda: rose(8, '#ffffff', '#8a9a6b'), focus_d=(.5, .47), head='script')

# 2 ------------------------------------------------------------------
add('dusty-blue-linen', 'Dusty Blue Linen', 'Minimalis', ['dusty blue', 'biru', 'mawar putih', 'meja', 'foto'],
    'Meja makan berkain kasa dusty blue, mawar putih, dan alstroemeria dalam vas kaca, tenang dan bersih.', 2,
    dict(bg='#F3F7F9', alt='#E5EEF2', surface='#FFFFFF', text='#2F4656', muted='#6A808E', primary='#6E93AB', on_primary='#FFFFFF', accent='#B8A27A', line='#D6E2E8'),
    ('Lora', 'Allura', 'Nunito Sans'), 'rounded', 'rounded', ('oval', '#fbfdfe', '#7d9fb5'),
    (lambda r, k: g(rose(19 * k, '#fbfbf7'), 0, 0) + g(lily(16 * k, '#ffffff', '#c0726a'), 24 * k, 10 * k) + g(hydrangea(12 * k, ['#7d9fc4', '#9ab4d4', '#5f84b0'], r), -18 * k, 12 * k),
     lambda r, k: g(leaf(42 * k, '#6f8f72'), 0, 0, -10) + g(leaf(34 * k, '#86a587'), 4 * k, -10 * k, 30) + g(rose(11 * k, '#f8f8f3'), 0, -44 * k),
     lambda r, k: hydrangea(10 * k, ['#7d9fc4', '#9ab4d4', '#c9d8ea'], r)),
    lambda: hydrangea(8, ['#7d9fc4', '#9ab4d4'], R), focus_d=(.4, .36), focus_m=(.36, .5), blur=[(.56, .5, .82, .74)], title='head', italic=True)

# 3 ------------------------------------------------------------------
add('jingga-renda', 'Jingga Renda', 'Elegan', ['jingga', 'merah', 'anthurium', 'renda emas', 'foto'],
    'Mawar jingga, anthurium merah, dan gerbera putih di atas taplak renda emas, hangat dan dramatis.', 3,
    dict(bg='#FBF5EE', alt='#F4E9DC', surface='#FFFFFF', text='#4A2418', muted='#84604E', primary='#B4401F', on_primary='#FFFFFF', accent='#9E6E1E', line='#EAD9C5'),
    ('Playfair Display', 'Pinyon Script', 'Lato'), 'square', 'square', ('rect', '#2b1712', '#c9973f', .88),
    (lambda r, k: g(rose(19 * k, '#ee8a3a', '#a8401c'), 0, 0) + g(anthurium(16 * k, '#b3201f'), 22 * k, 6 * k, 30) + g(chrys(11 * k, '#fbf7ef', 18, '#e0b23a', r), -18 * k, 12 * k),
     lambda r, k: g(teal_leaf_branch(80 * k, '#3f5f55', '#3f5f55'), 0, 0, -5) + g(rose(12 * k, '#f3a24b'), 2 * k, -70 * k),
     lambda r, k: chrys(10 * k, '#fbf7ef', 18, '#e0b23a', r)),
    lambda: rose(8, '#ee8a3a'), focus_d=(.4, .5), focus_m=(.28, .5), head='framed', title='head', tc='#FBEFE3', tc_accent='#E7B566', veil=.86)

# 4 ------------------------------------------------------------------
add('fuchsia-taman', 'Fuchsia Taman', 'Floral', ['fuchsia', 'merah muda', 'krisan', 'lilac', 'taman', 'foto'],
    'Rangkaian tinggi krisan putih dan fuchsia di taman, kursi emas berselendang lilac.', 4,
    dict(bg='#FBF5F8', alt='#F4E7EF', surface='#FFFFFF', text='#5A1F45', muted='#8C6580', primary='#B0306F', on_primary='#FFFFFF', accent='#C9A24E', line='#EBD6E2'),
    ('Cormorant', 'Alex Brush', 'Josefin Sans'), 'outline', 'circle', ('circle', '#fffafc', '#b0306f'),
    (lambda r, k: g(chrys(18 * k, '#ffffff', 26, '#e7d27a', r), 0, 0) + g(chrys(14 * k, '#d76aa8', 22, '#8a2a60', r), 22 * k, 10 * k) + g(spike(40 * k, '#d0246e', 10, '#5f7a4f', r), -16 * k, 6 * k, -30),
     lambda r, k: g(spike(90 * k, '#d0246e', 14, '#5f7a4f', r), 0, 0, -4) + g(leaf(30 * k, '#4f6f3e'), 2 * k, -16 * k, 40) + g(chrys(10 * k, '#ffffff', 20, '#e7d27a', r), 0, -86 * k),
     lambda r, k: chrys(10 * k, '#e48ec0', 20, '#8a2a60', r)),
    lambda: chrys(8, '#d76aa8', 18, '#8a2a60'), focus_d=(.6, .42), focus_m=(.62, .5), box=pbox(280, 490, 660, 660), panel_m='oval', head='badge')

# 5 ------------------------------------------------------------------
add('wisteria-langit', 'Wisteria Langit', 'Floral', ['wisteria', 'biru', 'langit', 'mawar', 'foto'],
    'Tirai wisteria biru-putih menggantung di bawah langit cerah, dengan buket mawar dan delphinium.', 5,
    dict(bg='#F4F7FC', alt='#E7EEF8', surface='#FFFFFF', text='#2C3A63', muted='#66739A', primary='#5B6FB5', on_primary='#FFFFFF', accent='#B57B98', line='#D7DFEF'),
    ('Marcellus', 'Tangerine', 'Quicksand'), 'rounded', 'arch', ('pill', '#fbfcff', '#6d80bf'),
    (lambda r, k: g(rose(16 * k, '#f6e3d6'), 0, 0) + g(rose(13 * k, '#b0566f'), 20 * k, 8 * k) + g(blossom5(12 * k, '#93a6dc', '#4a5fa8', '#ffffff', 5, False), -18 * k, 10 * k),
     lambda r, k: g(wisteria(96 * k, '#7f93d6', r), 0, -100 * k) + g(wisteria(70 * k, '#ffffff', r, '#dfe6f5'), 12 * k, -90 * k),
     lambda r, k: blossom5(10 * k, '#93a6dc', '#4a5fa8', '#ffffff', 5, False)),
    lambda: blossom5(8, '#93a6dc', '#4a5fa8', '#ffffff', 5, False), focus_d=(.5, .4), focus_m=(.45, .5), head='classic', title='head')

# 6 ------------------------------------------------------------------
add('cascade-lily', 'Cascade Lily', 'Elegan', ['merah', 'lili', 'kue', 'putih', 'emas', 'foto'],
    'Kue putih bertingkat dengan untaian lili merah, mawar, dan bunga putih kecil di atas meja cermin emas.', 6,
    dict(bg='#FCF8F4', alt='#F5ECE4', surface='#FFFFFF', text='#4B1C1F', muted='#85615F', primary='#A3202A', on_primary='#FFFFFF', accent='#B89157', line='#EAD8CC'),
    ('Bodoni Moda', 'Pinyon Script', 'Montserrat'), 'outline', 'rounded', ('rect', '#fffaf5', '#a3202a'),
    (lambda r, k: g(lily(22 * k, '#c8202c', '#6f0f16'), 0, 0, 10) + g(rose(13 * k, '#ffffff'), 22 * k, 14 * k) + g(babys_breath(r, 26 * k), -14 * k, 12 * k),
     lambda r, k: g(fern(86 * k, '#3f6b3a'), 0, 0, -6) + g(lily(14 * k, '#c8202c', '#6f0f16'), 4 * k, -80 * k),
     lambda r, k: blossom5(9 * k, '#ffffff', '#e8d8a0', '#c9a24e', 5, False)),
    lambda: lily(8, '#c8202c'), focus_d=(.55, .4), focus_m=(.55, .5), head='framed', title='head', italic=True)

# 7 ------------------------------------------------------------------
add('lorong-krisan', 'Lorong Krisan', 'Elegan', ['putih', 'krisan', 'lorong', 'kristal', 'taman', 'foto'],
    'Lorong taman berhias gundukan krisan putih, pampas, dan lampu kristal yang menggantung.', 7,
    dict(bg='#F6F6F2', alt='#ECEDE6', surface='#FFFFFF', text='#22281F', muted='#666D62', primary='#2E3A2C', on_primary='#FFFFFF', accent='#A99A72', line='#DADCD2'),
    ('EB Garamond', 'Monsieur La Doulaise', 'Jost'), 'square', 'arch', ('arch', '#fafaf7', '#2e3a2c'),
    (lambda r, k: g(chrys(18 * k, '#fbfbf6', 26, '#e8dc92', r), 0, 0) + g(chrys(13 * k, '#f3f3ea', 22, '#e8dc92', r), 22 * k, 10 * k) + g(leaf(28 * k, '#5d7350'), -18 * k, 6 * k, -50),
     lambda r, k: g(pampas(96 * k), 0, 0, -6) + g(chrys(11 * k, '#ffffff', 20, '#e8dc92', r), 6 * k, -16 * k),
     lambda r, k: chrandel(r, k)),
    lambda: chrys(8, '#ffffff', 18, '#e8dc92'), focus_d=(.5, .45), head='stacked', title='head')

# 8 ------------------------------------------------------------------
add('pohon-merah', 'Pohon Merah', 'Modern', ['merah', 'hijau', 'pohon bunga', 'meja bundar', 'foto'],
    'Pohon bunga merah-hijau raksasa di tengah meja bundar, gelas kristal dan serbet blush.', 8,
    dict(bg='#FAF6F2', alt='#F1E8E0', surface='#FFFFFF', text='#3B1D16', muted='#78594F', primary='#A8261B', on_primary='#FFFFFF', accent='#6E8B4E', line='#E7D8CC'),
    ('DM Serif Display', 'Sacramento', 'DM Sans'), 'rounded', 'circle', ('oval', '#fffaf6', '#a8261b'),
    (lambda r, k: g(berry_sprig(46 * k, '#c0261c', '#7a3a2a'), 0, 8 * k, -20) + g(grey_sprig(50 * k, '#6e8b4e'), 10 * k, 8 * k, 25) + g(berry_sprig(40 * k, '#d8342a', '#7a3a2a'), -12 * k, 8 * k, -50),
     lambda r, k: g(grey_sprig(92 * k, '#6e8b4e'), 0, 0, -4) + g(berry_sprig(70 * k, '#c0261c', '#7a3a2a'), 6 * k, -8 * k, 14),
     lambda r, k: berry_sprig(30 * k, '#c0261c', '#7a3a2a')),
    lambda: berry_sprig(18, '#c0261c', '#7a3a2a'), focus_d=(.62, .3), focus_m=(.64, .42), blur=[(.1, .42, .32, .62)], head='badge', title='head')

# 9 ------------------------------------------------------------------
add('rose-speckle', 'Rose Speckle', 'Floral', ['ungu', 'mawar', 'plum', 'biru muda', 'foto'],
    'Mawar krem berhati plum dengan percik ungu, bunga bintang biru, dan lisianthus lilac.', 9,
    dict(bg='#F8F4F6', alt='#EEE6EC', surface='#FFFFFF', text='#3F2240', muted='#7A6278', primary='#7B3B6E', on_primary='#FFFFFF', accent='#7F9CC6', line='#E2D6DF'),
    ('Italiana', 'Parisienne', 'Mulish'), 'arch', 'arch', ('arch', '#fdfbfc', '#7b3b6e'),
    (lambda r, k: g(rose(20 * k, '#f5efe6', '#6e2a5c'), 0, 0) + g(rose(14 * k, '#c79bc4', '#6e2a5c'), 22 * k, 12 * k) + g(blossom5(10 * k, '#9db6dc', '#4f6ea8', '#ffffff', 5, False), -18 * k, 10 * k),
     lambda r, k: g(grey_sprig(80 * k, '#8aa6a0'), 0, 0, -6) + g(blossom5(10 * k, '#9db6dc', '#4f6ea8', '#ffffff', 5, False), 4 * k, -74 * k),
     lambda r, k: blossom5(9 * k, '#9db6dc', '#4f6ea8', '#ffffff', 5, False)),
    lambda: rose(8, '#f5efe6', '#6e2a5c'), focus_d=(.5, .52), focus_m=(.46, .5), head='script')

# 10 -----------------------------------------------------------------
add('pilar-hijau', 'Pilar Hijau', 'Floral', ['hijau', 'putih', 'kuning', 'pilar bunga', 'kebun', 'foto'],
    'Pilar bunga rimbun hijau-putih dengan krisan, mawar blush, dan sentuhan kuning di kebun teduh.', 10,
    dict(bg='#F5F7F1', alt='#E9EEE2', surface='#FFFFFF', text='#2D3B27', muted='#66745E', primary='#4E6B3F', on_primary='#FFFFFF', accent='#D2A93B', line='#D9E0D0'),
    ('Gilda Display', 'Allura', 'Nunito'), 'square', 'square', ('pill', '#fbfcf8', '#4e6b3f'),
    (lambda r, k: g(chrys(16 * k, '#ffffff', 24, '#d8e0a0', r), 0, 0) + g(rose(13 * k, '#f6d9c8'), 20 * k, 10 * k) + g(chrys(11 * k, '#f2d64a', 20, '#c9a400', r), -16 * k, 12 * k),
     lambda r, k: g(fern(90 * k, '#4e6b3f'), 0, 0, -4) + g(leaf(36 * k, '#7a9a5a'), 4 * k, -24 * k, 40) + g(rose(11 * k, '#ffffff'), 2 * k, -82 * k),
     lambda r, k: rose(10 * k, '#f6d9c8')),
    lambda: chrys(8, '#ffffff', 18, '#d8e0a0'), focus_d=(.5, .38), head='classic', title='head')

# 11 -----------------------------------------------------------------
add('calla-magenta', 'Calla Magenta', 'Modern', ['magenta', 'calla lily', 'krisan', 'mawar putih', 'buket', 'foto'],
    'Buket calla lily magenta, krisan pom, dan mawar putih di atas papan kayu abu-abu.', 11,
    dict(bg='#FBF5F8', alt='#F3E5EE', surface='#FFFFFF', text='#4A1236', muted='#7F5A71', primary='#9C1E6B', on_primary='#FFFFFF', accent='#6C8C4E', line='#EAD3E1'),
    ('Prata', 'Alex Brush', 'Raleway'), 'rounded', 'circle', ('circle', '#fffafd', '#9c1e6b'),
    (lambda r, k: g(calla(18 * k, '#9c1e6b'), 0, 4 * k, -20) + g(chrys(13 * k, '#b42a7e', 22, '#e8c040', r), 20 * k, 6 * k) + g(rose(12 * k, '#fbf8f2'), -16 * k, 8 * k),
     lambda r, k: g(calla(30 * k, '#a8287a'), 0, -54 * k, -6) + g(leaf(40 * k, '#4f7a3a'), 2 * k, 0, 30),
     lambda r, k: chrys(9 * k, '#b42a7e', 20, '#e8c040', r)),
    lambda: chrys(8, '#b42a7e', 18, '#e8c040'), focus_d=(.4, .45), focus_m=(.38, .45), box=pbox(280, 490, 660, 660), panel_m='arch', head='stacked', title='head')

# 12 -----------------------------------------------------------------
add('marigold-jingga', 'Marigold Jingga', 'Tradisional', ['marigold', 'jingga', 'kuning', 'untaian', 'bambu', 'foto'],
    'Untaian marigold jingga dan kuning melilit tiang bambu, dengan kain kuning berkilau di belakangnya.', 12,
    dict(bg='#FFF8EC', alt='#FDEED3', surface='#FFFFFF', text='#5A2A07', muted='#8C6440', primary='#D9730D', on_primary='#FFFFFF', accent='#C9940F', line='#F2DDBA'),
    ('Yeseva One', 'Satisfy', 'Poppins'), 'arch', 'arch', ('arch', '#fffaf0', '#d9730d'),
    (lambda r, k: g(marigold(16 * k, '#f28a1c', r), 0, 0) + g(marigold(13 * k, '#f8c21e', r), 22 * k, 8 * k) + g(leaf(26 * k, '#5f7a3a'), -18 * k, 8 * k, -50),
     lambda r, k: g(garland(100 * k, ['#f28a1c', '#f8b21e', '#f8c21e'], 9 * k, r, 6), 0, -104 * k),
     lambda r, k: marigold(10 * k, '#f8c21e', r)),
    lambda: marigold(8, '#f28a1c'), focus_d=(.5, .45), head='badge', title='head')

# 13 -----------------------------------------------------------------
add('kendi-amber', 'Kendi Amber', 'Rustic', ['amber', 'kendi', 'baby breath', 'kayu', 'rustic', 'foto'],
    'Kendi tanah liat berisi baby\'s breath dan krisan lilac, gelas amber, dan pita kuning bertumbai.', 13,
    dict(bg='#FAF5EC', alt='#F2E8D6', surface='#FFFFFF', text='#3F2A16', muted='#7A6550', primary='#A86A2C', on_primary='#FFFFFF', accent='#C98E1F', line='#E7DAC3'),
    ('Libre Baskerville', 'Dancing Script', 'Karla'), 'outline', 'rounded', ('rect', '#fffbf3', '#a86a2c'),
    (lambda r, k: g(babys_breath(r, 40 * k), 0, 8 * k) + g(chrys(12 * k, '#c9a6d6', 22, '#8a6a9a', r), 16 * k, 4 * k) + g(babys_breath(r, 30 * k), -14 * k, 10 * k),
     lambda r, k: g(babys_breath(r, 60 * k), 0, -40 * k) + path(f'M0 0Q{f(4*k)} {f(-30*k)} 0 {f(-60*k)}', 'none', '#7a8f72', 1.2),
     lambda r, k: goblet(30 * k)),
    lambda: babys_breath(R, 14), focus_d=(.6, .55), focus_m=(.62, .5), blur=[(0, 0, .36, .54)], head='script')

# 14 -----------------------------------------------------------------
add('biru-hortensia', 'Biru Hortensia', 'Floral', ['biru', 'hortensia', 'kue', 'daun emas', 'taman', 'foto'],
    'Kue biru muda berdaun emas dengan buket hortensia biru-putih di taman hijau.', 14,
    dict(bg='#F3F8FA', alt='#E3EEF3', surface='#FFFFFF', text='#23485A', muted='#5E7D8B', primary='#4E8AA6', on_primary='#FFFFFF', accent='#B9973F', line='#D2E3EA'),
    ('Cormorant SC', 'Pinyon Script', 'Montserrat'), 'arch', 'circle', ('oval', '#fbfdfe', '#4e8aa6'),
    (lambda r, k: g(hydrangea(20 * k, ['#a9c8dc', '#ffffff', '#cfe0ea', '#8fb6cf'], r), 0, 0) + g(leaf(24 * k, '#c9a24e'), 22 * k, -6 * k, 50) + g(blossom5(8 * k, '#ffffff', '#cfe0ea', '#b9973f', 5, False), -16 * k, 14 * k),
     lambda r, k: g(path(f'M0 0Q{f(8*k)} {f(-45*k)} {f(2*k)} {f(-90*k)}', 'none', '#b9973f', 1.4) + ''.join(g(leaf(16 * k, '#c9a24e'), (-1) ** i * 3 * k, -i * 14 * k - 10 * k, (-1) ** i * 50) for i in range(6)), 0, 0),
     lambda r, k: blossom5(9 * k, '#ffffff', '#cfe0ea', '#b9973f', 5, False)),
    lambda: hydrangea(8, ['#a9c8dc', '#ffffff'], R), focus_d=(.55, .55), focus_m=(.56, .5), head='framed')

# 15 -----------------------------------------------------------------
add('peach-renda', 'Peach Renda', 'Klasik', ['peach', 'renda', 'mawar koral', 'kursi bersarung', 'foto'],
    'Meja bertaplak renda peach, mawar koral, rak kue emas, dan kursi bersarung satin.', 15,
    dict(bg='#FFF7F2', alt='#FCEADF', surface='#FFFFFF', text='#5A2E1F', muted='#8E6A5C', primary='#D96A4E', on_primary='#FFFFFF', accent='#C99B4A', line='#F2DACD'),
    ('Cormorant Infant', 'Mrs Saint Delafield', 'Lato'), 'rounded', 'rounded', ('arch', '#fffaf6', '#d96a4e'),
    (lambda r, k: g(rose(18 * k, '#f2806a'), 0, 0) + g(rose(13 * k, '#f7b49e'), 22 * k, 10 * k) + g(grey_sprig(30 * k, '#8fa59a'), -16 * k, 10 * k, -40),
     lambda r, k: g(grey_sprig(86 * k, '#8fa59a'), 0, 0, -4) + g(rose(11 * k, '#f2806a'), 4 * k, -80 * k),
     lambda r, k: rose(10 * k, '#f7c3b0')),
    lambda: rose(8, '#f2806a'), focus_d=(.5, .6), focus_m=(.46, .6), blur=[(0, 0, 1, .36)], head='script', title='head', italic=True)

# 16 -----------------------------------------------------------------
add('rotan-taman', 'Rotan Taman', 'Rustic', ['rotan', 'tenda', 'putih', 'hijau', 'lampu gantung', 'foto'],
    'Meja bundar putih di bawah tenda pergola, tatakan rotan, gelas hijau, dan untaian bohlam.', 16,
    dict(bg='#F8F5EE', alt='#EFE9DC', surface='#FFFFFF', text='#2F3326', muted='#6C6E5E', primary='#6B5A3A', on_primary='#FFFFFF', accent='#8FA27E', line='#DFD8C6'),
    ('Fraunces', 'Sacramento', 'Work Sans'), 'square', 'square', ('rect', '#fcfaf5', '#6b5a3a'),
    (lambda r, k: g(hydrangea(14 * k, ['#ffffff', '#f2f2ea', '#e4e8dc'], r), 0, 0) + g(grey_sprig(36 * k, '#8fa59a'), 16 * k, 8 * k, 40) + g(blossom5(9 * k, '#ffffff', '#e6e2c8', '#c9b48e', 6, False), -14 * k, 10 * k),
     lambda r, k: g(strand(96 * k, '#fff4cc', 4 * k, 15 * k, '#ffffff'), 0, -96 * k) + g(grey_sprig(50 * k, '#8fa59a'), 0, 0, -8),
     lambda r, k: blossom5(9 * k, '#ffffff', '#e6e2c8', '#c9b48e', 6, False)),
    lambda: grey_sprig(20, '#8fa59a', 5), focus_d=(.5, .58), focus_m=(.5, .56), head='stacked', title='head')

# 17 -----------------------------------------------------------------
add('chiffon-tropis', 'Chiffon Tropis', 'Tropis', ['putih', 'chiffon', 'bambu', 'taman tropis', 'mawar peach', 'foto'],
    'Gazebo bambu bertirai chiffon putih di taman tropis, dengan rangkaian mawar peach dan dedaunan.', 17,
    dict(bg='#F7F8F2', alt='#EDF0E4', surface='#FFFFFF', text='#2C3B2A', muted='#67755F', primary='#5E7B4C', on_primary='#FFFFFF', accent='#D98A6E', line='#DCE2D1'),
    ('Lustria', 'Allison', 'Nunito Sans'), 'arch', 'arch', ('pill', '#fbfcf8', '#5e7b4c'),
    (lambda r, k: g(rose(16 * k, '#ffffff'), 0, 0) + g(rose(12 * k, '#f2b39a'), 20 * k, 10 * k) + g(teal_leaf_branch(40 * k, '#4f7a3a', '#4f7a3a'), -14 * k, 12 * k, -40),
     lambda r, k: g(palm_frond(96 * k, '#5e8a44'), 0, 0, -8) + g(rose(11 * k, '#f8ece2'), 6 * k, -20 * k),
     lambda r, k: babys_breath(r, 26 * k)),
    lambda: rose(8, '#f2b39a'), focus_d=(.5, .45), focus_m=(.6, .5), head='script')

# 18 -----------------------------------------------------------------
add('lavender-candela', 'Lavender Candela', 'Mewah', ['lavender', 'lilac', 'lilin emas', 'lengkung', 'mewah', 'foto'],
    'Lengkung putih dengan cascade mawar lavender, deretan lilin emas tinggi, dan kue putih bergaris emas.', 18,
    dict(bg='#F8F5FB', alt='#EEE7F5', surface='#FFFFFF', text='#3E2A5A', muted='#776A8C', primary='#7A5AA8', on_primary='#FFFFFF', accent='#C9A24E', line='#E2D9EE'),
    ('Cinzel', 'Pinyon Script', 'Raleway'), 'outline', 'arch', ('arch', '#fdfbff', '#7a5aa8'),
    (lambda r, k: g(rose(18 * k, '#c8a8e8', '#6a4a9a'), 0, 0) + g(rose(14 * k, '#9a86d0', '#4e3a8a'), 22 * k, 10 * k) + g(rose(11 * k, '#ecc6dc'), -16 * k, 12 * k),
     lambda r, k: g(candle(70 * k, 9 * k, '#d9b45a'), 0, 0) + g(flame(9 * k), 0, -76 * k) + g(candle(52 * k, 9 * k, '#d9b45a'), 16 * k, 0) + g(flame(8 * k), 16 * k, -58 * k),
     lambda r, k: rose(10 * k, '#c8a8e8', '#6a4a9a')),
    lambda: rose(8, '#c8a8e8', '#6a4a9a'), focus_d=(.45, .45), focus_m=(.4, .5), blur=[(.55, .04, .88, .4)], title='head')

# 19 -----------------------------------------------------------------
add('mawar-pita', 'Mawar Pita', 'Minimalis', ['putih', 'mawar', 'pita', 'hijau tua', 'bangku', 'foto'],
    'Ikatan mawar putih dan pakis di ujung bangku kayu, dengan pita satin menjuntai.', 19,
    dict(bg='#F4F8F6', alt='#E6EFEB', surface='#FFFFFF', text='#1E3A31', muted='#5F776E', primary='#2F5E4E', on_primary='#FFFFFF', accent='#8FAEC2', line='#D3E2DC'),
    ('Bellefair', 'Rouge Script', 'Source Sans 3'), 'rounded', 'rounded', ('rect', '#fbfdfc', '#2f5e4e'),
    (lambda r, k: g(fern(30 * k, '#2f6b45'), -16 * k, 14 * k, -60) + g(rose(15 * k, '#fbfcf8'), 0, 0) + g(rose(13 * k, '#f2f5ee'), 20 * k, 8 * k) + g(babys_breath(r, 22 * k), -8 * k, -10 * k),
     lambda r, k: g(ribbon(90 * k, '#eef2f4'), 0, -94 * k),
     lambda r, k: rose(10 * k, '#ffffff')),
    lambda: rose(8, '#ffffff', '#2f5e4e'), focus_d=(.42, .4), focus_m=(.4, .45), head='classic', title='script')

# 20 -----------------------------------------------------------------
add('cendrawasih-jingga', 'Cendrawasih Jingga', 'Tropis', ['jingga', 'bird of paradise', 'lili', 'peach', 'tropis', 'foto'],
    'Meja panjang bertaplak peach dengan rangkaian bunga cendrawasih (bird of paradise), lili jingga, dan gerbera.', 20,
    dict(bg='#FFF6F0', alt='#FDE8DC', surface='#FFFFFF', text='#4E2410', muted='#8A6450', primary='#E0661C', on_primary='#FFFFFF', accent='#3C7A6A', line='#F3D8C8'),
    ('Rozha One', 'Parisienne', 'Rubik'), 'arch', 'circle', ('oval', '#fffaf6', '#e0661c'),
    (lambda r, k: g(lily(17 * k, '#f28a2c', '#b8501a'), 0, 0) + g(chrys(12 * k, '#f6a03a', 18, '#c05a10', r), 22 * k, 10 * k) + g(leaf(28 * k, '#3c7a4a'), -16 * k, 8 * k, -50),
     lambda r, k: g(bird_of_paradise(70 * k), 0, -60 * k, -10) + g(leaf(44 * k, '#3c7a4a'), -4 * k, 0, -14),
     lambda r, k: lily(10 * k, '#f28a2c', '#b8501a')),
    lambda: lily(8, '#f28a2c'), focus_d=(.3, .55), focus_m=(.18, .5), blur=[(.44, .04, .84, .5), (.54, .4, .78, .64)], head='badge', title='head')


def chrandel(r, k):
    return chandelier(34 * k, 40 * k, '#ffffff', '#c9b48e', r)


# =====================================================================
# Revisi 15 Des 2026 (permintaan Deni): cover meniru desain favoritnya —
#   veil = White Full of Flowers / Velvet Rosé: foto penuh digelapkan, bingkai garis ganda tipis, teks terang;
#   fade = Beach Sunset: foto di atas memudar ke warna latar, teks gelap di bawah tanpa panel;
#   low  = Terracotta: foto digelapkan ke bawah, teks terang di sepertiga bawah tanpa panel.
# Nama desain juga diganti ke bahasa Inggris (slug tetap).
# =====================================================================
def box_veil(W, H, m):
    if m: return 30, H * .06, W - 60, H * .88
    return W / 2 - 280, H * .05, 560, H * .90


def box_low(cy):
    def fn(W, H, m):
        w, h = (300, 360) if m else (620, 380)
        c = H * cy
        return W / 2 - w / 2, c - h / 2, w, h
    return fn


# blue-purple-garden (desain lama dari file Deni): dibangun ulang di generator ini dari bg-m.jpg (HP) & bg.jpg (laptop)
add('garden-cream', 'Garden Cream', 'Floral', ['garden', 'krem', 'foto', 'tenda', 'bunga putih'],
    'Tenda taman putih dengan pilar bunga putih dan meja-meja berlinen krem, kini tampil penuh tanpa panel.', 0,
    dict(bg='#F5F1E8', alt='#EFE9DC', surface='#FFFFFF', text='#2F3A2F', muted='#6B6B5E', primary='#2F4A33', on_primary='#FFFFFF', accent='#C8A050', line='#DCD5C4'),
    ('Gelasio', 'Sacramento', 'Gelasio'), 'arch', 'arch', ('arch', '#ffffff', '#ffffff'),
    (lambda r, k: g(rose(18 * k, '#fbfaf5'), 0, 0) + g(babys_breath(r, 30 * k), -14 * k, 8 * k) + g(leaf(30 * k, '#6d7e5e'), 26 * k, -4 * k, 60),
     lambda r, k: g(fern(90 * k, '#5d6e4e'), 0, 0, -6) + g(rose(12 * k, '#ffffff'), 4 * k, -70 * k),
     lambda r, k: babys_breath(r, 28 * k)),
    lambda: rose(8, '#ffffff', '#7d8c62'), focus_d=(.5, .5), focus_m=(.5, .5), head='framed', title='heading')

add('blue-purple-garden', 'Blue & Purple Garden', 'Floral', ['garden', 'ungu', 'pastel', 'tenda', 'foto'],
    'Tenda taman berbingkai lengkung hijau pucat dengan rangkaian bunga merah muda, ungu, dan putih di setiap meja.', 0,
    dict(bg='#FBF7F2', alt='#F0EBE3', surface='#FBF7F2', text='#3B4A40', muted='#8D8177', primary='#4C5F4F', on_primary='#FFFFFF', accent='#C98A9E', line='#DDD6C8'),
    ('Cormorant Garamond', 'Pinyon Script', 'Montserrat'), 'arch', 'arch', ('arch', '#ffffff', '#ffffff'),
    (lambda r, k: g(hydrangea(18 * k, ['#9fb3dc', '#b8c6e6', '#7f97cc'], r), 0, 0) + g(rose(12 * k, '#f3c9d9'), 22 * k, 10 * k) + g(hydrangea(12 * k, ['#c5a8d9', '#d9c4e8'], r), -16 * k, 12 * k),
     lambda r, k: g(spike(90 * k, '#b49ad6', 12, '#8fa088', r), 0, 0, -4) + g(leaf(36 * k, '#8fa585'), 10 * k, -20 * k, 30),
     lambda r, k: rose(10 * k, '#f3c9d9')),
    lambda: hydrangea(8, ['#9fb3dc', '#c5a8d9'], R), focus_d=(.5, .5), focus_m=(.5, .55), head='framed', title='heading')

add('garden-lilac', 'Garden Lilac', 'Floral', ['lilac', 'ungu', 'elegan', 'taman', 'foto'],
    'Taman resepsi di depan gedung klasik dengan kursi berpita lilac dan rangkaian bunga merah muda.', 0,
    dict(bg='#FFFFFF', alt='#F6F1FA', surface='#FFFFFF', text='#4A3B5A', muted='#7A6E85', primary='#8A63B8', on_primary='#FFFFFF', accent='#C9A24B', line='#DDD6E8'),
    ('Cormorant Garamond', 'Pinyon Script', 'Montserrat'), 'arch', 'arch', ('arch', '#ffffff', '#ffffff'),
    (lambda r, k: g(hydrangea(16 * k, ['#c5a8d9', '#d9c4e8', '#a985c8'], r), 0, 0) + g(rose(12 * k, '#f3c9d9'), 20 * k, 10 * k) + g(leaf(30 * k, '#8fa585'), -24 * k, -6 * k, -40),
     lambda r, k: g(spike(90 * k, '#b49ad6', 12, '#8fa088', r), 0, 0, -4),
     lambda r, k: rose(10 * k, '#e9d5ef')),
    lambda: hydrangea(8, ['#c5a8d9', '#d9c4e8'], R), focus_d=(.5, .5), focus_m=(.5, .5), head='script', title='heading')

STYLE = {
    'veil': ['tirai-sage', 'jingga-renda', 'cascade-lily', 'pohon-merah', 'rose-speckle', 'calla-magenta', 'marigold-jingga',
             'kendi-amber', 'lavender-candela', 'mawar-pita', 'blue-purple-garden', 'garden-cream'],
    'fade': ['fuchsia-taman', 'wisteria-langit', 'lorong-krisan', 'biru-hortensia', 'peach-renda', 'rotan-taman', 'chiffon-tropis', 'cendrawasih-jingga'],
    'low': ['dusty-blue-linen', 'pilar-hijau', 'garden-lilac'],
}
EN = {'tirai-sage': 'Sage Drapery', 'jingga-renda': 'Orange Lace', 'fuchsia-taman': 'Fuchsia Garden', 'wisteria-langit': 'Wisteria Sky',
      'lorong-krisan': 'Chrysanthemum Aisle', 'pohon-merah': 'Red Blossom Tree', 'pilar-hijau': 'Green Pillars', 'marigold-jingga': 'Orange Marigold',
      'kendi-amber': 'Amber Jug', 'biru-hortensia': 'Blue Hortensia', 'peach-renda': 'Peach Lace', 'rotan-taman': 'Rattan Garden',
      'chiffon-tropis': 'Tropical Chiffon', 'lavender-candela': 'Lavender Candlelight', 'mawar-pita': 'Ribbon Roses', 'cendrawasih-jingga': 'Orange Bird of Paradise'}

for sp in SPECS:
    st = next(k for k, v in STYLE.items() if sp['slug'] in v)
    sp['cover_style'] = st
    sp['name'] = EN.get(sp['slug'], sp['name'])
    kind = sp['panel'][0]
    if st == 'veil':
        sp['panel'] = ('pill', 'none', '#F4EEE4', 1)   # lengkung atas-bawah (permintaan Deni 15 Des malam)
        sp['panel_m'] = None
        sp['panel_box'] = box_veil
        sp['tc'], sp['tc_accent'], sp['cover_light'] = '#FFFFFF', '#EBD9B4', True
    else:
        sp['panel'] = ('none', 'none', 'none', 0)
        sp['panel_m'] = None
        sp['panel_box'] = box_low(.76 if st == 'fade' else .74)
        if st == 'low':
            sp['tc'], sp['tc_accent'], sp['cover_light'] = '#FFFFFF', '#EBD9B4', True

# Bagian isi undangan mengikuti desain favorit: veil -> seperti White Full of Flowers, fade -> Beach Sunset, low -> Terracotta
SEC = {'veil': dict(head='framed', divider='diamond'),
       'fade': dict(head='script', divider='wave', edge='wave', bg='wash'),
       'low': dict(head='classic', divider='leaf', alt_dark=True)}
for sp in SPECS:
    sp['sec'] = dict(sp['sec'], **SEC[sp['cover_style']])
    sp['cover_orn'] = lambda rnd, W, H, m, box: []   # tanpa ornamen tempel: foto yang jadi hiasannya
    if sp['cover_style'] == 'veil':
        sp['text_y'] = .56
    if sp['slug'] == 'garden-cream':
        sp['veil_k'] = .78
