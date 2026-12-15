"""Batch foto 6 (15 Des 2026): 6 desain dari 6 foto dekorasi pernikahan kiriman Deni, foto langsung dipakai sebagai latar
cover & semua section (photo_all, seperti batch foto 20). Atas permintaan Deni tanpa versi vektor.
CATATAN LISENSI: foto-foto ini karya vendor/fotografer lain (2 foto bertanda air WEDLUXE, 1 foto memuat nama pasangan asli
yang disamarkan di prep.py). Ganti dengan foto milik sendiri/berlisensi sebelum dijual luas."""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'foto20'))
from motifs4 import (f, g, path, circle, mix, rose, hydrangea, leaf, fern, spike, babys_breath, candle, flame, chandelier, wisteria)
import specs_foto as F20

SPECS = F20.SPECS[:0]
F20.SPECS.clear()
add, pbox = F20.add, F20.pbox
R = random.Random(6)

PAS = [['#c9d8ef', '#b3c7e6', '#dbe6f6'], ['#f4cfd8', '#efb9c6', '#f9e1e7'], ['#f7dcc4', '#f1c6a3', '#fbe8d6']]

# 1 ------------------------------------------------------------------
add('panggung-pastel', 'Panggung Pastel', 'Floral', ['pastel', 'biru muda', 'pink', 'taman', 'lampu bohlam', 'lorong', 'foto'],
    'Pelaminan taman bernuansa pastel: panel putih, lengkung emas, bunga biru-pink-peach, dan lorong putih bertabur lampu.', 1,
    dict(bg='#F7F7F6', alt='#EEF1F6', surface='#FFFFFF', text='#34405A', muted='#6B7690', primary='#7E98BF', on_primary='#FFFFFF', accent='#C98A9C', line='#DCE3EE'),
    ('Cormorant Garamond', 'Great Vibes', 'Montserrat'), 'arch', 'arch', ('arch', '#fbfbfa', '#9fb3d3'),
    (lambda r, k: g(hydrangea(20 * k, PAS[0], r), 0, 0) + g(hydrangea(15 * k, PAS[1], r), 24 * k, 12 * k) + g(rose(11 * k, '#fbe6d4'), -16 * k, 14 * k) + g(babys_breath(r, 26 * k), 8 * k, 20 * k),
     lambda r, k: g(spike(90 * k, '#c9d8ef', 12, '#8fa088', r), 0, 0, -4) + g(spike(70 * k, '#f4cfd8', 10, '#8fa088', r), 12 * k, 0, 8),
     lambda r, k: hydrangea(10 * k, PAS[2], r)),
    lambda: hydrangea(8, PAS[0], R), focus_d=(.5, .44), focus_m=(.5, .5), blur=[(.53, .29, .62, .35)], head='script')

# 2 ------------------------------------------------------------------
WR = ['#ffffff', '#f6f2e6', '#fbf7ee']
add('lengkung-malam', 'Lengkung Malam', 'Elegan', ['malam', 'putih', 'lengkung', 'lilin', 'mawar putih', 'lampu', 'foto'],
    'Lengkung kain putih berhias mawar putih di bawah langit malam berlampu, hangat oleh cahaya lilin.', 2,
    dict(bg='#F7F5F0', alt='#ECEAE4', surface='#FFFFFF', text='#272B3A', muted='#626779', primary='#2F3A57', on_primary='#FFFFFF', accent='#B9965A', line='#DEDBD2'),
    ('Playfair Display', 'Pinyon Script', 'Lato'), 'square', 'rounded', ('arch', '#fbf9f4', '#b9965a'),
    (lambda r, k: g(rose(19 * k, '#ffffff'), 0, 0) + g(rose(14 * k, '#f6f2e6'), 22 * k, 10 * k) + g(babys_breath(r, 30 * k), -14 * k, 10 * k) + g(leaf(28 * k, '#6f8a64'), 26 * k, -6 * k, 60),
     lambda r, k: g(candle(46 * k, 10 * k), 0, 0) + g(flame(5 * k), 0, -46 * k) + g(candle(30 * k, 9 * k), 16 * k, 0) + g(flame(4 * k), 16 * k, -30 * k),
     lambda r, k: babys_breath(r, 26 * k)),
    lambda: rose(8, '#ffffff', '#b9965a'), focus_d=(.5, .42), focus_m=(.5, .45), head='framed', title='head', italic=True)

# 3 ------------------------------------------------------------------
add('kanopi-lampu', 'Kanopi Lampu', 'Rustic', ['taman', 'lampu peri', 'kanopi', 'meja panjang', 'putih', 'hijau', 'foto'],
    'Makan malam di bawah kanopi daun dan lampu peri: lentera bintang, meja kayu panjang, mawar putih, dan lilin.', 3,
    dict(bg='#F6F5EE', alt='#ECEEE2', surface='#FFFFFF', text='#2E3A2B', muted='#667260', primary='#4E6B45', on_primary='#FFFFFF', accent='#BE974F', line='#DCDFCF'),
    ('Cormorant Garamond', 'Great Vibes', 'Jost'), 'rounded', 'arch', ('rect', '#fbfaf4', '#be974f'),
    (lambda r, k: g(rose(18 * k, '#ffffff'), 0, 0) + g(rose(13 * k, '#f7e6b8'), 22 * k, 10 * k) + g(leaf(30 * k, '#5d7a4c'), -22 * k, 6 * k, -60) + g(leaf(26 * k, '#7a9862'), 26 * k, -8 * k, 60),
     lambda r, k: g(wisteria(90 * k, '#f6f1e6', r), 0, -90 * k) + g(fern(70 * k, '#6f8f58'), 8 * k, 0, 8),
     lambda r, k: g(candle(30 * k, 8 * k), 0, 0) + g(flame(4 * k), 0, -30 * k)),
    lambda: rose(8, '#ffffff', '#be974f'), focus_d=(.5, .36), focus_m=(.5, .42), head='script')

# 4 ------------------------------------------------------------------
add('lentera-bintang', 'Lentera Bintang', 'Elegan', ['taman', 'lampu', 'lentera', 'pohon', 'malam', 'emas', 'foto'],
    'Taman malam penuh juntaian lampu, lentera bintang keemasan, dan pohon bercahaya di atas meja bunga.', 4,
    dict(bg='#F6F4EC', alt='#ECEBE0', surface='#FFFFFF', text='#25332A', muted='#5F6E63', primary='#2F4A3A', on_primary='#FFFFFF', accent='#BF9445', line='#DCDACB'),
    ('Cinzel', 'Great Vibes', 'Montserrat'), 'outline', 'circle', ('circle', '#fbfaf4', '#bf9445'),
    (lambda r, k: g(rose(17 * k, '#fff8ea'), 0, 0) + g(rose(12 * k, '#f3c6a8'), 20 * k, 10 * k) + g(babys_breath(r, 26 * k, '#fff6dc'), -14 * k, 10 * k),
     lambda r, k: g(wisteria(100 * k, '#fff1cf', r), 0, -100 * k) + g(wisteria(80 * k, '#f6efe0', r), 14 * k, -84 * k),
     lambda r, k: g(candle(26 * k, 7 * k), 0, 0) + g(flame(4 * k), 0, -26 * k)),
    lambda: rose(8, '#fff8ea', '#bf9445'), focus_d=(.5, .4), focus_m=(.55, .42), panel_m='pill', head='classic', title='script',
    box=pbox(280, 470, 560, 560))

# 5 ------------------------------------------------------------------
add('tong-rustik', 'Tong Rustik', 'Rustic', ['tong kayu', 'hydrangea', 'mawar pink', 'taman', 'siang', 'rustic', 'foto'],
    'Tong kayu tua penuh hydrangea putih, mawar merah muda, dan sulur menjuntai di taman yang cerah.', 5,
    dict(bg='#FAF8F4', alt='#F1EEE6', surface='#FFFFFF', text='#43362B', muted='#7A6B5E', primary='#7C5B42', on_primary='#FFFFFF', accent='#C0808E', line='#E6DED2'),
    ('Lora', 'Allura', 'Nunito Sans'), 'rounded', 'arch', ('arch', '#fffdf9', '#a8876a'),
    (lambda r, k: g(hydrangea(20 * k, ['#ffffff', '#f2f0e8', '#e6e4da'], r), 0, 0) + g(rose(12 * k, '#f2c0c8'), 22 * k, 10 * k) + g(rose(10 * k, '#f6d3d8'), -18 * k, 12 * k) + g(leaf(28 * k, '#8fa585'), 28 * k, -10 * k, 60),
     lambda r, k: g(fern(90 * k, '#a7b89a'), 0, 0, -6) + g(leaf(36 * k, '#8fa585'), 10 * k, -20 * k, 30),
     lambda r, k: rose(10 * k, '#f6d3d8')),
    lambda: rose(8, '#f2c0c8', '#a8876a'), focus_d=(.45, .42), focus_m=(.36, .5), head='script')

# 6 ------------------------------------------------------------------
add('gudang-kristal', 'Gudang Kristal', 'Rustic', ['gudang', 'lampu kristal', 'kain putih', 'meja panjang', 'hijau', 'putih', 'foto'],
    'Gudang berkayu dengan kain putih menjuntai, lampu kristal berbalut daun, dan meja panjang bertaplak putih.', 6,
    dict(bg='#FAF8F3', alt='#F0EEE6', surface='#FFFFFF', text='#34352A', muted='#6E6F60', primary='#5F7050', on_primary='#FFFFFF', accent='#A8824F', line='#E2DED2'),
    ('Cormorant Garamond', 'Pinyon Script', 'Lato'), 'square', 'rounded', ('oval', '#fffefb', '#a8824f'),
    (lambda r, k: g(hydrangea(19 * k, ['#ffffff', '#f2f0e8', '#e6e4da'], r), 0, 0) + g(leaf(30 * k, '#6f8f58'), -22 * k, 6 * k, -60) + g(leaf(26 * k, '#97b07c'), 24 * k, -6 * k, 60) + g(babys_breath(r, 24 * k), 10 * k, 16 * k),
     lambda r, k: g(chandelier(30 * k, 44 * k, '#ffffff', '#c9ac70', r), 0, -60 * k) + g(fern(60 * k, '#6f8f58'), 10 * k, 0, 6),
     lambda r, k: babys_breath(r, 24 * k)),
    lambda: hydrangea(8, ['#ffffff', '#e6e4da'], R), focus_d=(.5, .38), focus_m=(.46, .45), head='classic', title='script')

SPECS = list(F20.SPECS)
