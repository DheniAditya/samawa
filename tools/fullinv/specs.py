"""20 desain undangan lengkap — referensi Deni 12 Des 2026 (batch biru-hijau), hanya sebagai inspirasi."""
import random
from motifs2 import *  # noqa

def mk_cluster(big, leafA, leafB=None, small=None, k=1):
    leafB = leafB or leafA
    def c(rnd):
        o = g(leafA(rnd), 14, 14, 105 + rnd.uniform(-6, 6), k)
        o += g(leafB(rnd), 18, 18, 165 + rnd.uniform(-6, 6), k)
        o += g(leafA(rnd), 16, 16, 138, k * 1.15)
        o += g(big(rnd), 78 * k, 78 * k)
        if small:
            o += g(small(rnd), 172 * k, 34 * k) + g(small(rnd), 36 * k, 170 * k)
        return o
    return c

def mk_hero(big, leaf_, small=None):
    def h(rnd):
        o = g(leaf_(rnd), 0, 0, -55) + g(leaf_(rnd), 0, 0, 55) + g(leaf_(rnd), 0, 0, 180, .8)
        o += big(rnd)
        if small: o += g(small(rnd), 70, -60) + g(small(rnd), -66, 64, 0, .8)
        return o
    return h

SPECS = []
def add(**k): SPECS.append(k)
R = lambda seed: random.Random(seed)

# 1 Navy Doodle — garis zentangle biru di atas navy
def t1():
    r = R(1)
    base = '<rect width="420" height="420" fill="#17243d"/>'
    return tile(r, 420, [lambda q: doodle(q, '#6f8bb8', '#2a3f66', '#121c31', q.uniform(90, 130))], 36, sc=(1, 1.35), base=base) + tile(R(11), 420, [lambda q: doodle(q, '#8fa7cc', '#33507e', '#121c31', q.uniform(50, 70))], 25, base=''), 420
add(slug='navy-doodle', name='Navy Doodle', category='Elegan', tags=['navy', 'biru', 'garis', 'doodle', 'zentangle'],
    desc='Pola garis doodle bertumpuk biru keabu di atas navy gelap, artistik dan elegan.',
    bg='#17243d', tile=t1(), panel=('arch', '#f4f1ea', '#5d7aa8'),
    hero=mk_hero(lambda q: line_flower(62, 6, '#c9d6ea', 2.4, 'round'), lambda q: line_leaf(110, 30, '#8fa7cc', 2)),
    cluster=mk_cluster(lambda q: line_flower(56, 6, '#c9d6ea', 2.4), lambda q: line_leaf(130, 34, '#8fa7cc', 2), small=lambda q: line_flower(20, 5, '#c9d6ea', 1.6, veins=1)),
    mini=lambda: line_flower(40, 6, '#5d7aa8', 3),
    colors=dict(bg='#F4F1EA', alt='#E6EAF2', surface='#FFFFFF', text='#1B2A47', muted='#5B6A86', primary='#24375C', on_primary='#FFFFFF', accent='#5D7AA8', line='#CBD5E6'),
    fonts=dict(heading='Cormorant Garamond', script='Pinyon Script', body='Montserrat'), title='script', card='arch', photo='arch', tc='#1B2A47', credit='#c9d6ea')

# 2 Sekar Biru — batik bunga biru muda & daun cokelat bertitik
def t2():
    r = R(2)
    fl = lambda q: flower(46, 6, 'heart', '#a9c1dc', '#e9b98a', 2.2, '#c7843f', 9, vein='#1f3a5a', dots='#e9b98a')
    sm = lambda q: flower(22, 12, 'pointed', '#d5e3f1', '#8fa8c4', 1, '#c7a06a', 4)
    lf = lambda q: leaf(70, 22, '#9a4d22', '#e9b98a', 1.6) + ''.join(circle(0, -10 - i * 9, 1.8, '#e9b98a') for i in range(6))
    dc = lambda q: dot_cluster(9, '#8aa3bd', 7, 2.2)
    base = '<rect width="380" height="380" fill="#1f3a5a"/>'
    return tile(r, 380, [fl, sm, lf, dc, dc, dc], 25, base=base), 380
add(slug='sekar-biru', name='Blue Blossom', category='Elegan', tags=['batik', 'biru', 'navy', 'cokelat', 'bunga'],
    desc='Bunga batik biru muda dengan daun cokelat bertitik di atas biru tua, klasik Nusantara.',
    bg='#1f3a5a', tile=t2(), panel=('rect', '#fbf4ea', '#c7843f'),
    hero=mk_hero(lambda q: flower(70, 6, 'heart', '#a9c1dc', '#e9b98a', 2.4, '#c7843f', 13, vein='#1f3a5a', dots='#e9b98a'), lambda q: leaf(110, 32, '#9a4d22', '#e9b98a', 1.8)),
    cluster=mk_cluster(lambda q: flower(60, 6, 'heart', '#a9c1dc', '#e9b98a', 2.4, '#c7843f', 11, vein='#1f3a5a', dots='#e9b98a'), lambda q: leaf(120, 34, '#9a4d22', '#e9b98a', 1.8),
                       small=lambda q: flower(22, 12, 'pointed', '#d5e3f1', '#8fa8c4', 1, '#c7a06a', 4)),
    mini=lambda: flower(40, 6, 'heart', '#a9c1dc', '#c7843f', 3, '#c7843f', 8),
    colors=dict(bg='#FBF4EA', alt='#EEF2F7', surface='#FFFFFF', text='#1F3A5A', muted='#5D6F86', primary='#1F3A5A', on_primary='#FFFFFF', accent='#B5672F', line='#E3CDB1'),
    fonts=dict(heading='Marcellus', script='Great Vibes', body='Lato'), title='script', card='square', photo='arch', tc='#1F3A5A', credit='#e9b98a')

# 3 Navy Gold Line — bunga garis emas di atas biru tua
G3 = '#d9b35b'
def t3():
    r = R(3)
    items = [lambda q: line_flower(48, 5, G3, 2.2), lambda q: line_rose(36, G3, 2), lambda q: mimosa(70, G3, 14, q.randint(1, 99)),
             lambda q: line_leaf(70, 22, G3, 1.8, 7), lambda q: flower(12, 5, 'round', G3, None, 1, '#b8913a', 3)]
    base = '<rect width="400" height="400" fill="#132a5e"/>' + dots(r, 400, 40, ['#1d3f86', '#2a52a3'], (2, 5))
    return tile(r, 400, items, 20, base=base), 400
add(slug='navy-gold-line', name='Navy Gold Line', category='Elegan', tags=['navy', 'emas', 'garis', 'mewah', 'bunga'],
    desc='Bunga, mawar, dan mimosa bergaris emas di atas biru tua bertekstur, mewah dan anggun.',
    bg='#132a5e', tile=t3(), panel=('oval', '#fbf7ec', G3),
    hero=mk_hero(lambda q: line_flower(66, 5, G3, 2.6), lambda q: line_leaf(110, 32, G3, 2), small=lambda q: flower(12, 5, 'round', G3, None, 1, '#b8913a', 3)),
    cluster=mk_cluster(lambda q: line_rose(50, G3, 2.4), lambda q: line_leaf(120, 34, G3, 2), lambda q: mimosa(120, G3, 18, q.randint(1, 99)), small=lambda q: flower(14, 5, 'round', G3, None, 1, '#b8913a', 3)),
    mini=lambda: line_flower(40, 5, G3, 3.4),
    colors=dict(bg='#FBF7EC', alt='#E9EDF6', surface='#FFFFFF', text='#132A5E', muted='#56658A', primary='#132A5E', on_primary='#FFFFFF', accent='#C49A3C', line='#E6D3A3'),
    fonts=dict(heading='Cinzel', script='Alex Brush', body='Cormorant Garamond'), title='script', card='rounded', photo='circle', tc='#132A5E', credit=G3)

# 4 Royal Lilac — bunga cat air lilac di atas biru royal, garis emas, titik koral
def wc_flower(r=60):
    o = flower(r, 5, 'round', '#dcdcf6', '#ffffff', 2.4, '#c9a24a', r * .15)
    o = f'<g opacity=".93">{o}</g>'
    for i in range(5):
        o += g(path(f'M0 {-r*.2:.1f}Q{r*.1:.1f} {-r*.55:.1f} 0 {-r*.85:.1f}', 'none', '#ffffff', 1.6) + path(f'M{-r*.12:.1f} {-r*.3:.1f}Q{-r*.2:.1f} {-r*.6:.1f} {-r*.1:.1f} {-r*.8:.1f}', 'none', '#c9a24a', 1, op=.8), r=i * 72)
    return o
def t4():
    r = R(4)
    items = [lambda q: wc_flower(58), lambda q: line_rose(32, '#d4af37', 2), lambda q: line_leaf(60, 20, '#d4af37', 1.6, 6),
             lambda q: mimosa(60, '#d4af37', 12, q.randint(1, 99)), lambda q: dot_cluster(10, '#ff7a7a', 5, 2.4)]
    base = '<rect width="420" height="420" fill="#1747a6"/>'
    return tile(r, 420, items, 20, base=base), 420
add(slug='royal-lilac', name='Royal Lilac', category='Floral', tags=['biru', 'royal', 'lilac', 'emas', 'cat air'],
    desc='Bunga cat air lilac bergaris emas dan titik koral di atas biru royal, segar dan berkelas.',
    bg='#1747a6', tile=t4(), panel=('arch', '#ffffff', '#d4af37'),
    hero=mk_hero(lambda q: wc_flower(72), lambda q: line_leaf(110, 32, '#d4af37', 2), small=lambda q: dot_cluster(10, '#ff7a7a', 5, 2.6)),
    cluster=mk_cluster(lambda q: wc_flower(62), lambda q: line_leaf(120, 34, '#d4af37', 2), lambda q: mimosa(120, '#d4af37', 16, q.randint(1, 99)), small=lambda q: line_rose(18, '#d4af37', 1.6)),
    mini=lambda: wc_flower(42),
    colors=dict(bg='#FFFFFF', alt='#EEF2FB', surface='#FFFFFF', text='#16357A', muted='#5A6A92', primary='#1747A6', on_primary='#FFFFFF', accent='#C9A24A', line='#D6DDF0'),
    fonts=dict(heading='Playfair Display', script='Parisienne', body='Jost'), title='script', card='arch', photo='arch', tc='#16357A', credit='#f2dc9a')

# 5 Cosmos Senja — kosmos oranye & daun koral di atas biru denim
def t5():
    r = R(5)
    lines = ''.join(path(f'M{x} 0Q{x+8} 210 {x-4} 420', 'none', '#5a79a6', 1.4, op=.5) for x in range(20, 420, 46))
    items = [lambda q: cosmos(48) + g(cosmos(36), 50, 30) + g(leaf(60, 14, '#2e7a68', None), -40, 30, -120),
             lambda q: sprig(90, '#f0705a', 6), lambda q: leaf(70, 16, '#4c6fa8', '#3a5a90', 1),
             lambda q: bud(12), lambda q: dot_cluster(12, '#f29a3d', 9, 2.4)]
    base = f'<rect width="420" height="420" fill="#2f4b78"/>{lines}'
    return tile(r, 420, items, 16, base=base), 420
add(slug='cosmos-senja', name='Twilight Cosmos', category='Floral', tags=['oranye', 'kosmos', 'denim', 'biru', 'hangat'],
    desc='Rangkaian bunga kosmos oranye dan daun koral di atas biru denim bergaris, hangat seperti senja.',
    bg='#2f4b78', tile=t5(), panel=('rect', '#fff8ef', '#f0705a'),
    hero=mk_hero(lambda q: cosmos(64), lambda q: sprig(120, '#f0705a', 7), small=lambda q: bud(14)),
    cluster=mk_cluster(lambda q: cosmos(56) + g(cosmos(34), 62, 36), lambda q: sprig(130, '#f0705a', 7), lambda q: leaf(120, 26, '#2e7a68', '#1f5c4e', 1.4), small=lambda q: bud(14)),
    mini=lambda: cosmos(40),
    colors=dict(bg='#FFF8EF', alt='#EBF0F7', surface='#FFFFFF', text='#2A4470', muted='#617391', primary='#2F4B78', on_primary='#FFFFFF', accent='#E9773F', line='#F2D2B8'),
    fonts=dict(heading='DM Serif Display', script='Sacramento', body='Poppins'), title='script', card='rounded', photo='rounded', tc='#2A4470', credit='#fbd59c')

# 6 Forget Me Not — gugus bunga biru, daun hijau, di atas abu muda
def fmn_cluster(q, n=7):
    o = ''
    for i in range(n):
        a = q.uniform(0, 6.28); d = q.uniform(0, 40)
        col = q.choice([('#3d9ad4', '#1f5f9e'), ('#2a78c2', '#174d8a'), ('#1f4f9e', '#0f2f66'), ('#5bb3e3', '#2a78c2')])
        o += g(fmn(q.uniform(18, 30), col[0], col[1]), math.cos(a) * d, math.sin(a) * d)
    o += g(daisy2(16, 6, '#ffffff', '#f2c230', '#d6dde3'), 30, -26)
    return o
def t6():
    r = R(6)
    items = [lambda q: g(leaf(90, 40, '#2e9e48', '#1f7a36', 1.6, half='#3cb35a'), 0, 0, q.uniform(-40, 40)) + fmn_cluster(q),
             lambda q: fmn(18), lambda q: sprig(80, '#b9bec4', 5), lambda q: daisy2(14, 6, '#ffffff', '#f2c230', '#cfd6dc')]
    base = '<rect width="440" height="440" fill="#e6e8ea"/>'
    return tile(r, 440, items, 16, base=base), 440
add(slug='forget-me-not', name='Forget Me Not', category='Floral', tags=['biru', 'hijau', 'abu', 'bunga kecil', 'segar'],
    desc='Gugusan bunga forget-me-not biru dan daun hijau segar di atas abu lembut.',
    bg='#e6e8ea', tile=t6(), panel=('arch', '#ffffff', '#2a78c2'),
    hero=mk_hero(lambda q: fmn_cluster(q, 9), lambda q: leaf(100, 44, '#2e9e48', '#1f7a36', 1.6, half='#3cb35a')),
    cluster=mk_cluster(lambda q: fmn_cluster(q, 8), lambda q: leaf(120, 48, '#2e9e48', '#1f7a36', 1.6, half='#3cb35a'), lambda q: sprig(120, '#b9bec4', 6), small=lambda q: fmn(18)),
    mini=lambda: fmn(40),
    colors=dict(bg='#F7F8F9', alt='#EAF3FA', surface='#FFFFFF', text='#1C4A7A', muted='#5E7690', primary='#2A78C2', on_primary='#FFFFFF', accent='#2E9E48', line='#CFE2F1'),
    fonts=dict(heading='Lora', script='Dancing Script', body='Nunito'), title='script', card='rounded', photo='circle', tc='#1C4A7A', credit='#5E7690')

# 7 Kupu Biru — meander biru tua, kupu-kupu & bunga batik
def t7():
    r = R(7)
    base = '<rect width="360" height="360" fill="#203a7a"/>'
    fr = ''.join(g(fret(120, '#3a56a0', 3), x, y) for x in range(0, 360, 120) for y in range(0, 360, 120))
    items = [lambda q: star_flower(14, '#e05a4a', '#fff3dc', '#7a1d1a', 5), lambda q: star_flower(12, '#8a3a2a', '#f4d9b0', '#3a1a10', 6),
             lambda q: sprig(60, '#e8c66a', 5), lambda q: butterfly(34, '#e9b23a', '#d4563f') if q.random() < .5 else star_flower(10, '#f2a65a', '#fff3dc', '#7a1d1a', 5)]
    return base + fr + tile(r, 360, items, 9, base=''), 360
def kupu_border(P, W, H):
    m = P.m; o = ''
    rnd = random.Random(70 + m)
    n = 7 if m else 16
    for i in range(n):
        x = (i + .5) * W / n + rnd.uniform(-20, 20)
        y = H - rnd.uniform(10, 120 if m else 160)
        o += g(sprig(rnd.uniform(90, 160), rnd.choice(['#e8c66a', '#9cc06a', '#d9b45a']), 7), x, H + 10, rnd.uniform(-25, 25), .9 if m else 1.3)
        o += g(star_flower(rnd.uniform(22, 34), rnd.choice(['#d8433c', '#e86a4f']), '#fff3dc', '#7a1d1a', 12), x + rnd.uniform(-30, 30), y, 0, 1 if m else 1.4)
    return o
add(slug='kupu-biru', name='Blue Butterfly', category='Elegan', tags=['batik', 'kupu-kupu', 'biru', 'meander', 'merah'],
    desc='Kupu-kupu dan bunga batik merah-kuning di atas pola meander biru tua, anggun dan khas.',
    bg='#203a7a', tile=t7(), panel=('rect', '#fbf3e4', '#d9a43a'), cover_extra=kupu_border,
    hero=lambda q: butterfly(70, '#e9b23a', '#d4563f', '#3a2a20', '#fff3dc', '#3a5a9c'),
    cluster=mk_cluster(lambda q: star_flower(40, '#d8433c', '#fff3dc', '#7a1d1a', 12), lambda q: sprig(130, '#e8c66a', 7), lambda q: sprig(120, '#9cc06a', 6),
                       small=lambda q: g(butterfly(24), 0, 0, 20)),
    mini=lambda: star_flower(40, '#d8433c', '#fff3dc', '#7a1d1a', 8),
    colors=dict(bg='#FBF3E4', alt='#EAEEF8', surface='#FFFFFF', text='#1D3570', muted='#5A6890', primary='#203A7A', on_primary='#FFFFFF', accent='#D8433C', line='#E8D3A8'),
    fonts=dict(heading='Cinzel Decorative', script='Pinyon Script', body='Cormorant Garamond'), title='script', card='square', photo='arch', tc='#1D3570', credit='#e8c66a')

# 8 Night Garden — taman malam hijau, ngengat
def t8():
    r = R(8)
    items = [lambda q: striped_flower(46, 6, '#9fe0c0', '#2c7a5a', '#1d4f3a'), lambda q: flower(40, 10, 'pointed', '#3ea67a', '#1d5f45', 1.2, '#c9e86a', 8, inner='#7fd1a6'),
             lambda q: moth(34, '#c9d94a', '#f4ecc0'), lambda q: fern(90, '#2f7a52', 9), lambda q: daisy2(12, 10, '#f4ecc0', '#e2b23a'),
             lambda q: leaf(80, 26, '#2a6b4a', '#4f9a6e', 1.4, half='#245c40')]
    base = '<rect width="420" height="420" fill="#0f2a1e"/>' + dots(r, 420, 70, ['#3ea67a', '#c9d94a'], (1, 2.4), .7)
    return tile(r, 420, items, 25, base=base), 420
add(slug='night-garden', name='Night Garden', category='Ceria', tags=['hijau', 'gelap', 'ngengat', 'taman', 'folk'],
    desc='Taman malam penuh bunga hijau mint, pakis, dan ngengat kuning di atas hijau gelap.',
    bg='#0f2a1e', tile=t8(), panel=('arch', '#f4f7ea', '#3ea67a'),
    hero=mk_hero(lambda q: striped_flower(64, 6, '#9fe0c0', '#2c7a5a', '#1d4f3a'), lambda q: fern(120, '#3ea67a', 10), small=lambda q: daisy2(14, 10, '#f4ecc0', '#e2b23a')),
    cluster=mk_cluster(lambda q: striped_flower(58, 6, '#9fe0c0', '#2c7a5a', '#1d4f3a'), lambda q: fern(140, '#3ea67a', 11), lambda q: leaf(120, 36, '#2a6b4a', '#4f9a6e', 1.4, half='#245c40'),
                       small=lambda q: g(moth(22), 0, 0, 30)),
    mini=lambda: striped_flower(40, 6, '#9fe0c0', '#2c7a5a', '#1d4f3a'),
    colors=dict(bg='#F4F7EA', alt='#E3EFE2', surface='#FFFFFF', text='#173D2C', muted='#56715F', primary='#1F5C42', on_primary='#FFFFFF', accent='#8DB43A', line='#CFE1C7'),
    fonts=dict(heading='Fraunces', script='Sacramento', body='DM Sans'), title='script', card='rounded', photo='arch', tc='#173D2C', credit='#c9d94a')

# 9 Emerald Bloom — bunga putih mint di atas hijau zamrud
def em_flower(r=60):
    return flower(r, 5, 'round', '#f1f8f2', '#cfe6d4', 1.4, '#e8c24a', r * .2, vein='#cfe6d4', dots='#d9a92a')
def t9():
    r = R(9)
    items = [lambda q: em_flower(52) + g(leaf(70, 28, '#a8d1b0', '#7fb38a', 1.2), 30, 40, 140),
             lambda q: flower(40, 10, 'round', '#d9eedc', '#a8d1b0', 1, '#b9dcbf', 8, inner='#eef7ef', layers=2),
             lambda q: leaf(80, 30, '#a8d1b0', '#7fb38a', 1.3), lambda q: bud(12, '#f1f8f2', '#a8d1b0'),
             lambda q: flower(20, 6, 'pointed', '#ffffff', '#f4c7b8', 1, '#f2a48a', 3)]
    base = '<rect width="420" height="420" fill="#14583f"/>'
    return tile(r, 420, items, 20, base=base), 420
add(slug='emerald-bloom', name='Emerald Bloom', category='Elegan', tags=['hijau', 'zamrud', 'putih', 'bunga', 'mint'],
    desc='Bunga putih mint dan daun hijau pucat di atas hijau zamrud, tenang dan elegan.',
    bg='#14583f', tile=t9(), panel=('oval', '#f6fbf5', '#7fb38a'),
    hero=mk_hero(lambda q: em_flower(70), lambda q: leaf(110, 40, '#a8d1b0', '#7fb38a', 1.4), small=lambda q: bud(14, '#f1f8f2', '#a8d1b0')),
    cluster=mk_cluster(lambda q: em_flower(60), lambda q: leaf(130, 46, '#a8d1b0', '#7fb38a', 1.4), small=lambda q: flower(20, 6, 'pointed', '#ffffff', '#f4c7b8', 1, '#f2a48a', 3)),
    mini=lambda: em_flower(40),
    colors=dict(bg='#F6FBF5', alt='#E4F1E6', surface='#FFFFFF', text='#14513A', muted='#567565', primary='#14583F', on_primary='#FFFFFF', accent='#C9A33A', line='#CBE2D0'),
    fonts=dict(heading='Cormorant Garamond', script='Great Vibes', body='Jost'), title='script', card='rounded', photo='arch', tc='#14513A', credit='#d9eedc')

# 10 Biru Lukis — bunga garis biru di atas putih
def bl_flower(r=55, a='#5b8fd6', b='#1f4e9a', c='#dbe8f7'):
    o = flower(r, 12, 'round', c, b, 1.6, b, r * .22, inner=a, inner_scale=.66)
    for i in range(16):
        ang = i * math.pi / 8
        o += circle(math.cos(ang) * r * .3, math.sin(ang) * r * .3, 1.8, '#ffffff')
    return o
def t10():
    r = R(10)
    items = [lambda q: bl_flower(52), lambda q: flower(46, 8, 'pointed', '#7aa6e0', '#1f4e9a', 1.6, '#1f4e9a', 8, vein='#1f4e9a', dots='#ffffff'),
             lambda q: line_leaf(70, 22, '#1f4e9a', 1.6, 9, fill='#dbe8f7'), lambda q: leaf(70, 20, '#1f4e9a', '#7aa6e0', 1.2),
             lambda q: fern(80, '#1f4e9a', 8), lambda q: flower(18, 8, 'round', '#9cc0ea', '#1f4e9a', 1, '#1f4e9a', 4)]
    base = '<rect width="420" height="420" fill="#ffffff"/>' + dots(r, 420, 60, ['#1f4e9a', '#7aa6e0'], (1.6, 3.6))
    return tile(r, 420, items, 20, base=base), 420
add(slug='biru-lukis', name='Painted Blue', category='Floral', tags=['biru', 'putih', 'lukis', 'bunga', 'bersih'],
    desc='Bunga dan daun bergaris lukis biru di atas putih bersih bertitik, segar dan anggun.',
    bg='#ffffff', tile=t10(), panel=('rect', '#ffffff', '#1f4e9a'),
    hero=mk_hero(lambda q: bl_flower(70), lambda q: line_leaf(110, 32, '#1f4e9a', 1.8, 10, fill='#dbe8f7'), small=lambda q: flower(18, 8, 'round', '#9cc0ea', '#1f4e9a', 1, '#1f4e9a', 4)),
    cluster=mk_cluster(lambda q: bl_flower(60), lambda q: line_leaf(130, 36, '#1f4e9a', 1.8, 11, fill='#dbe8f7'), lambda q: fern(130, '#1f4e9a', 10), small=lambda q: flower(20, 8, 'round', '#9cc0ea', '#1f4e9a', 1, '#1f4e9a', 4)),
    mini=lambda: bl_flower(40),
    colors=dict(bg='#FFFFFF', alt='#EEF4FC', surface='#FFFFFF', text='#173F80', muted='#5A7096', primary='#1F4E9A', on_primary='#FFFFFF', accent='#5B8FD6', line='#CCDCF1'),
    fonts=dict(heading='Libre Baskerville', script='Allura', body='Montserrat'), title='script', card='outline', photo='circle', tc='#173F80', credit='#1F4E9A', faint=.12)

# 11 Sage Leaf Line — daun garis hijau/putih di atas sage
def t11():
    r = R(11)
    cols = ['#5aa05a', '#8cc47a', '#3f7a3f', '#b7cf5a', '#ffffff']
    items = [lambda q: line_leaf(q.uniform(80, 130), q.uniform(26, 40), q.choice(cols), 1.8, 12, curve=q.uniform(-.1, .1)),
             lambda q: line_leaf(q.uniform(80, 110), q.uniform(26, 36), '#ffffff', 2, 12, fill='#ffffff' if q.random() < .3 else 'none'),
             lambda q: palm(70, q.choice(['#3f7a3f', '#b7cf5a']), '#2a5a2a', 11, 120), lambda q: leaf(80, 26, q.choice(cols[:4]), '#2a5a2a', 1.2)]
    base = '<rect width="420" height="420" fill="#e7ebdc"/>'
    return tile(r, 420, items, 25, base=base), 420
add(slug='sage-leaf-line', name='Sage Leaf Line', category='Minimalis', tags=['hijau', 'sage', 'daun', 'garis', 'alam'],
    desc='Daun bergaris hijau dan putih bertumpuk di atas sage lembut, natural dan menenangkan.',
    bg='#e7ebdc', tile=t11(), panel=('arch', '#fbfcf7', '#5aa05a'),
    hero=mk_hero(lambda q: line_leaf(120, 44, '#3f7a3f', 2, 13, fill='#d8e8c8'), lambda q: line_leaf(110, 36, '#5aa05a', 1.8, 12)),
    cluster=mk_cluster(lambda q: palm(90, '#3f7a3f', '#2a5a2a', 13, 140), lambda q: line_leaf(140, 44, '#5aa05a', 2, 13), lambda q: line_leaf(130, 40, '#8cc47a', 2, 12, fill='#ffffff')),
    mini=lambda: g(line_leaf(80, 30, '#5aa05a', 3, 8), 0, 40),
    colors=dict(bg='#FBFCF7', alt='#EEF2E4', surface='#FFFFFF', text='#2F5A33', muted='#66806A', primary='#3F7A3F', on_primary='#FFFFFF', accent='#8CB04A', line='#D5E2C4'),
    fonts=dict(heading='Josefin Sans', script='Sacramento', body='Josefin Sans'), title='script', card='arch', photo='arch', tc='#2F5A33', credit='#3F7A3F')

# 12 Mint Vine — sulur daun hijau mint di atas krem
def t12():
    r = R(12)
    items = [lambda q: vine(220, '#4d9a80', ('#7fbfa0', '#4d9a80', '#a8d5bd', '#2f7a62'), 9, q.randint(1, 99)),
             lambda q: veined_leaf(70, 34, '#2f7a62', '#d7efe4'), lambda q: fern(90, '#5aa88a', 9),
             lambda q: circle(0, 0, 5, '#cfe6da') + circle(14, 8, 3, '#cfe6da')]
    base = '<rect width="440" height="440" fill="#f6f4ec"/>'
    return tile(r, 440, items, 16, base=base), 440
add(slug='mint-vine', name='Mint Vine', category='Minimalis', tags=['mint', 'hijau', 'sulur', 'krem', 'daun'],
    desc='Sulur daun hijau mint berlapis dengan pusaran halus di atas krem, lembut dan segar.',
    bg='#f6f4ec', tile=t12(), panel=('oval', '#ffffff', '#4d9a80'),
    hero=mk_hero(lambda q: veined_leaf(90, 44, '#2f7a62', '#d7efe4'), lambda q: vine(150, '#4d9a80', ('#7fbfa0', '#a8d5bd'), 6, 5, False)),
    cluster=mk_cluster(lambda q: veined_leaf(100, 48, '#2f7a62', '#d7efe4'), lambda q: vine(170, '#4d9a80', ('#7fbfa0', '#4d9a80', '#a8d5bd'), 7, q.randint(1, 99)), lambda q: fern(140, '#5aa88a', 11)),
    mini=lambda: g(veined_leaf(70, 34, '#4d9a80', '#ffffff'), 0, 35),
    colors=dict(bg='#FBFAF5', alt='#EAF4EE', surface='#FFFFFF', text='#25594A', muted='#5F7C72', primary='#2F7A62', on_primary='#FFFFFF', accent='#5AA88A', line='#CFE6DA'),
    fonts=dict(heading='Cormorant Garamond', script='Pinyon Script', body='Lato'), title='script', card='rounded', photo='arch', tc='#25594A', credit='#2F7A62')

# 13 Teal Panel — bunga krem bersulur di atas teal, panel bergaris
def teal_star(r=40, a='#f6f0dc', c='#2f8e94'):
    o = flower(r, 8, 'pointed', a, None, 1, c, r * .14)
    for i in range(8):
        o += g(path(f'M0 {-r*.2:.1f}L0 {-r*.7:.1f}', 'none', '#8fc4c4', 1.6), r=i * 45)
    return o + circle(0, 0, r * .07, '#f6f0dc')
def t13():
    r = R(13)
    stem = ''.join(path(f'M{x} 0V420', 'none', '#7fb0b0', 1.4, op=.7) for x in (105, 315))
    items = [lambda q: teal_star(36) + g(leaf(36, 12, '#8fc4c4', None), 0, 30, 140) + g(leaf(36, 12, '#8fc4c4', None), 0, 30, -140),
             lambda q: leaf(46, 16, '#5d9ea0', None), lambda q: leaf(40, 14, '#a8d0cc', None), lambda q: teal_star(22)]
    base = f'<rect width="420" height="420" fill="#123f4f"/>{stem}'
    return tile(r, 420, items, 20, rot=(-30, 30), base=base), 420
def teal_strip(P, W, H):
    w = 70 if P.m else 220
    o = f'<rect x="{W-w}" y="0" width="{w}" height="{H}" fill="#f4efe2"/><rect x="0" y="0" width="{w*.6:.0f}" height="{H}" fill="#0c2f3b" opacity=".55"/>'
    for i in range(int(H / 90) + 1):
        o += g(vine(90, '#6aa3a3', ('#3f8a8f', '#6aa3a3'), 4, i, False), W - w / 2, i * 90 + 90, 0, .8 if P.m else 1.2)
    return o
add(slug='teal-panel', name='Teal Panel', category='Elegan', tags=['teal', 'krem', 'bunga', 'sulur', 'panel'],
    desc='Bunga krem bersulur di atas teal tua dengan panel sulur krem di sisi, rapi dan anggun.',
    bg='#123f4f', tile=t13(), panel=('rect', '#f8f4e8', '#2f8e94'), cover_extra=teal_strip,
    hero=mk_hero(lambda q: teal_star(66), lambda q: leaf(100, 30, '#8fc4c4', '#5d9ea0', 1.2)),
    cluster=mk_cluster(lambda q: teal_star(56), lambda q: leaf(120, 34, '#8fc4c4', '#5d9ea0', 1.2), lambda q: vine(160, '#5d9ea0', ('#8fc4c4', '#5d9ea0'), 6, 4, False), small=lambda q: teal_star(20)),
    mini=lambda: teal_star(42, '#2f8e94', '#123f4f'),
    colors=dict(bg='#F8F4E8', alt='#E5EFEF', surface='#FFFFFF', text='#123F4F', muted='#557580', primary='#1E5E6B', on_primary='#FFFFFF', accent='#2F8E94', line='#CFE0DF'),
    fonts=dict(heading='Marcellus', script='Tangerine', body='Montserrat'), title='script', card='square', photo='arch', tc='#123F4F', credit='#f6f0dc')

# 14 Damask Biru — garis damask putih di atas biru denim
def t14():
    T = 240
    o = f'<rect width="{T}" height="{T}" fill="#28508f"/>'
    for i in range(10): o += path(f'M{i*24+6} 0V{T}', 'none', '#2f5ba0', 6, op=.6)
    o += f'<rect x="150" y="0" width="64" height="{T}" fill="#1f4280"/>'
    o += path(f'M152 0V{T}M212 0V{T}', 'none', '#e8edf5', 2) + path(f'M157 0V{T}M207 0V{T}', 'none', '#e8edf5', .8)
    o += g(damask(26, '#eef2f8'), 182, 60) + g(damask(26, '#eef2f8'), 182, 180)
    o += path(f'M18 0V{T}M42 0V{T}', 'none', '#e8edf5', 1.2) + g(scroll_border(T, '#e8edf5'), 30, 0)
    return o, T
add(slug='damask-biru', name='Blue Damask', category='Elegan', tags=['damask', 'biru', 'putih', 'klasik', 'garis'],
    desc='Garis damask dan sulur putih di atas biru denim bertekstur, klasik bergaya Eropa.',
    bg='#28508f', tile=t14(), panel=('arch', '#f7f9fc', '#28508f'),
    hero=lambda q: damask(80, '#9db4dc') + g(damask(40, '#d6e1f2'), 0, 0, 90),
    cluster=mk_cluster(lambda q: damask(56, '#28508f'), lambda q: line_leaf(120, 30, '#7f9cc8', 1.8, 10), small=lambda q: circle(0, 0, 5, '#7f9cc8')),
    mini=lambda: damask(44, '#28508f'),
    colors=dict(bg='#F7F9FC', alt='#E8EEF7', surface='#FFFFFF', text='#1F3F78', muted='#5B6E92', primary='#28508F', on_primary='#FFFFFF', accent='#7F9CC8', line='#CED9EA'),
    fonts=dict(heading='Cinzel', script='Italianno', body='Cormorant Garamond'), title='script', card='square', photo='arch', tc='#1F3F78', credit='#e8edf5', ck=.9)

# 15 Sky Blossom — bunga putih di atas biru langit
def t15():
    r = R(15)
    items = [lambda q: daisy2(50, 8, '#ffffff', '#d9b13a', '#d6e6f7', '#9a7a1a'), lambda q: flower(28, 5, 'round', '#ffffff', '#dbe9f8', 1, '#e8c24a', 6),
             lambda q: sprig(80, '#2563c8', 5), lambda q: sprig(70, '#8cbf6a', 5), lambda q: dot_cluster(11, '#ffffff', 8, 2.2)]
    base = '<rect width="420" height="420" fill="#a9cbee"/>' + dots(r, 420, 30, ['#ffffff'], (3, 6))
    return tile(r, 420, items, 25, base=base), 420
add(slug='sky-blossom', name='Sky Blossom', category='Floral', tags=['biru langit', 'putih', 'bunga', 'segar', 'lembut'],
    desc='Bunga putih berputik kuning dan daun biru di atas biru langit, cerah dan lembut.',
    bg='#a9cbee', tile=t15(), panel=('arch', '#ffffff', '#2563c8'),
    hero=mk_hero(lambda q: daisy2(70, 8, '#ffffff', '#d9b13a', '#d6e6f7', '#9a7a1a'), lambda q: sprig(120, '#2563c8', 6), small=lambda q: flower(22, 5, 'round', '#ffffff', '#dbe9f8', 1, '#e8c24a', 5)),
    cluster=mk_cluster(lambda q: daisy2(60, 8, '#ffffff', '#d9b13a', '#d6e6f7', '#9a7a1a'), lambda q: sprig(130, '#2563c8', 7), lambda q: sprig(120, '#8cbf6a', 6), small=lambda q: flower(22, 5, 'round', '#ffffff', '#dbe9f8', 1, '#e8c24a', 5)),
    mini=lambda: daisy2(40, 8, '#ffffff', '#d9b13a', '#9fbfe6', '#9a7a1a'),
    colors=dict(bg='#F5F9FE', alt='#E3EEFA', surface='#FFFFFF', text='#1E4F9A', muted='#5D79A0', primary='#2563C8', on_primary='#FFFFFF', accent='#D9B13A', line='#CBDDF3'),
    fonts=dict(heading='Playfair Display', script='Dancing Script', body='Nunito'), title='script', card='rounded', photo='circle', tc='#1E4F9A', credit='#ffffff')

# 16 Autumn Branch — ranting daun warna musim gugur di atas putih
def t16():
    r = R(16)
    cols = ('#9b2f4a', '#b8862f', '#6b7a3a', '#e8a07f', '#c96a5a')
    items = [lambda q: branch(q.uniform(100, 140), cols, q.randint(1, 999), 7),
             lambda q: branch(q.uniform(90, 120), ('#f2d5c0', '#f4e0cc', '#e9c9b0'), q.randint(1, 999), 7)]
    base = '<rect width="420" height="420" fill="#fdfbf8"/>'
    return tile(r, 420, items, 20, base=base), 420
add(slug='autumn-branch', name='Autumn Branch', category='Minimalis', tags=['daun', 'gugur', 'merah', 'cokelat', 'putih'],
    desc='Ranting daun merah anggur, cokelat, dan zaitun di atas putih, hangat bernuansa musim gugur.',
    bg='#fdfbf8', tile=t16(), panel=('rect', '#ffffff', '#9b2f4a'),
    hero=lambda q: g(branch(140, ('#9b2f4a',), 3), 0, 60, -30) + g(branch(120, ('#b8862f',), 5), 0, 60, 30) + g(branch(100, ('#6b7a3a',), 9), 0, 60, 0),
    cluster=mk_cluster(lambda q: g(branch(110, ('#9b2f4a',), 4), 0, 0, 135), lambda q: branch(140, ('#b8862f', '#6b7a3a'), q.randint(1, 99)), lambda q: branch(130, ('#e8a07f', '#c96a5a'), q.randint(1, 99))),
    mini=lambda: g(leaf(60, 24, '#9b2f4a', '#6e1f33', 2), 0, 30),
    colors=dict(bg='#FDFBF8', alt='#F6EEE6', surface='#FFFFFF', text='#5A2632', muted='#86656B', primary='#9B2F4A', on_primary='#FFFFFF', accent='#B8862F', line='#EBD9CC'),
    fonts=dict(heading='Cormorant Garamond', script='Great Vibes', body='Lato'), title='script', card='rounded', photo='rounded', tc='#5A2632', credit='#9B2F4A')

# 17 Teal Cream — bunga krem bermahkota mint di atas teal gelap
def tc_flower(r=60):
    o = flower(r, 8, 'pointed', '#f7ecc8', None, 1, '#8fc9b0', r * .14, w=r * .42)
    for i in range(8):
        o += g(path(petal_d(r * .55, r * .14, 'lance'), '#8fc9b0') + path(f'M0 {-r*.1:.1f}L0 {-r*.42:.1f}', 'none', '#2b6b5e', 1.2), r=i * 45)
    return o + circle(0, 0, r * .1, '#f7ecc8') + circle(0, 0, r * .05, '#2b6b5e')
def t17():
    r = R(17)
    items = [lambda q: tc_flower(q.uniform(40, 58)), lambda q: g(leaf(60, 20, '#5fae96', None), 0, 0, 0) + g(leaf(50, 16, '#5fae96', None), 10, -30, 40),
             lambda q: path('M0 0C20 -30 40 -30 60 -10', 'none', '#5fae96', 2) + g(leaf(30, 10, '#5fae96', None), 60, -10, 80)]
    base = '<rect width="420" height="420" fill="#103d3d"/>'
    return tile(r, 420, items, 20, base=base), 420
add(slug='teal-cream', name='Teal Cream', category='Elegan', tags=['teal', 'krem', 'bunga', 'vintage', 'gelap'],
    desc='Bunga krem bermahkota mint di atas teal gelap, vintage dan menawan.',
    bg='#103d3d', tile=t17(), panel=('arch', '#fbf6e6', '#5fae96'),
    hero=mk_hero(lambda q: tc_flower(74), lambda q: leaf(100, 32, '#5fae96', '#2b6b5e', 1.2)),
    cluster=mk_cluster(lambda q: tc_flower(62), lambda q: leaf(120, 36, '#5fae96', '#2b6b5e', 1.2), small=lambda q: tc_flower(22)),
    mini=lambda: tc_flower(42),
    colors=dict(bg='#FBF6E6', alt='#E6F0EC', surface='#FFFFFF', text='#103D3D', muted='#557571', primary='#155252', on_primary='#FFFFFF', accent='#3E9A80', line='#D7E5DD'),
    fonts=dict(heading='DM Serif Display', script='Alex Brush', body='Jost'), title='script', card='arch', photo='arch', tc='#103D3D', credit='#f7ecc8')

# 18 Leaf Mosaic — daun teal-abu & taupe di atas beige dengan jaring urat putih
def t18():
    r = R(18)
    net = ''
    for _ in range(26):
        x, y = r.uniform(0, 420), r.uniform(0, 420)
        net += path(f'M{x:.0f} {y:.0f}l{r.uniform(-90,90):.0f} {r.uniform(-90,90):.0f}', 'none', '#fbf7f0', 1.2, op=.85)
    items = [lambda q: veined_leaf(q.uniform(60, 90), q.uniform(30, 42), q.choice(['#173c3c', '#5c7d78', '#7d9893', '#b9a58e']), '#efe6d8', 1),
             lambda q: branch(110, ('#173c3c', '#5c7d78'), q.randint(1, 99), 5),
             lambda q: path('M0 0L30 -60M0 0L-20 -50M10 -20L40 -30', 'none', '#2a3a3a', 1.2)]
    base = f'<rect width="420" height="420" fill="#d8ccbb"/>{net}'
    return tile(r, 420, items, 25, base=base), 420
add(slug='leaf-mosaic', name='Leaf Mosaic', category='Minimalis', tags=['daun', 'beige', 'teal', 'abu', 'modern'],
    desc='Daun teal tua, abu kehijauan, dan taupe dengan jaring urat putih di atas beige, modern dan kalem.',
    bg='#d8ccbb', tile=t18(), panel=('rect', '#faf6ef', '#173c3c'),
    hero=mk_hero(lambda q: veined_leaf(110, 52, '#173c3c', '#efe6d8', 1.4), lambda q: veined_leaf(90, 40, '#5c7d78', '#efe6d8', 1.2)),
    cluster=mk_cluster(lambda q: veined_leaf(110, 50, '#173c3c', '#efe6d8', 1.4), lambda q: veined_leaf(120, 48, '#5c7d78', '#efe6d8', 1.2), lambda q: veined_leaf(110, 44, '#b9a58e', '#efe6d8', 1.2)),
    mini=lambda: g(veined_leaf(70, 34, '#173c3c', '#efe6d8'), 0, 35),
    colors=dict(bg='#FAF6EF', alt='#EFE8DD', surface='#FFFFFF', text='#173C3C', muted='#5F706D', primary='#173C3C', on_primary='#FFFFFF', accent='#7D9893', line='#DED3C3'),
    fonts=dict(heading='Lora', script='Allura', body='Jost'), title='head', card='square', photo='square', tc='#173C3C', credit='#173C3C')

# 19 Mint Wildflower — daisy putih & daun gelap di atas aqua
def t19():
    r = R(19)
    items = [lambda q: wild_daisy(q.uniform(36, 50)), lambda q: flower(30, 7, 'round', '#2e9e85', '#1f6b5c', 1, '#1d2a2a', 6),
             lambda q: leaf(60, 26, '#2d2f36', None) if q.random() < .6 else leaf(56, 24, '#5f6b70', None),
             lambda q: sprig(80, '#2d2f36', 6), lambda q: flower(14, 6, 'round', '#ffffff', None, 1, '#2e9e85', 3),
             lambda q: dot_cluster(8, '#1d2a2a', 9, 1.8)]
    base = '<rect width="420" height="420" fill="#a9d8d0"/>' + ''.join(circle(r.uniform(0, 420), r.uniform(0, 420), r.uniform(40, 90), '#94cbc2', op=.5) for _ in range(10))
    return tile(r, 420, items, 25, base=base), 420
add(slug='mint-wildflower', name='Mint Wildflower', category='Ceria', tags=['mint', 'aqua', 'daisy', 'bunga liar', 'modern'],
    desc='Daisy putih liar, bunga tosca, dan daun gelap di atas aqua bercat air, segar dan modern.',
    bg='#a9d8d0', tile=t19(), panel=('oval', '#ffffff', '#2d2f36'),
    hero=mk_hero(lambda q: wild_daisy(64), lambda q: leaf(90, 38, '#2d2f36', None), small=lambda q: flower(20, 7, 'round', '#2e9e85', '#1f6b5c', 1, '#1d2a2a', 4)),
    cluster=mk_cluster(lambda q: wild_daisy(56), lambda q: sprig(130, '#2d2f36', 7), lambda q: leaf(110, 44, '#5f6b70', None), small=lambda q: flower(22, 7, 'round', '#2e9e85', '#1f6b5c', 1, '#1d2a2a', 4)),
    mini=lambda: wild_daisy(40),
    colors=dict(bg='#F4FBF9', alt='#E2F3EF', surface='#FFFFFF', text='#1D3A38', muted='#5C7774', primary='#1F6B5C', on_primary='#FFFFFF', accent='#2E9E85', line='#C8E6E0'),
    fonts=dict(heading='Fraunces', script='Caveat', body='DM Sans'), title='head', card='rounded', photo='circle', tc='#1D3A38', credit='#1D3A38')

# 20 Pink Meadow — bunga ungu, kuning, pink & daun teal di atas krem
def t20():
    r = R(20)
    items = [lambda q: big_purple(q.uniform(52, 66)), lambda q: flower(26, 5, 'round', '#f4c430', '#e3a21a', 1, '#f08a2a', 6),
             lambda q: flower(24, 5, 'heart', '#f2a7c6', '#d9608f', 1, '#f4c430', 5), lambda q: flower(22, 5, 'round', '#e0517a', None, 1, '#f4c430', 5),
             lambda q: leaf(90, 26, '#2a8a82', '#1f6b65', 1.3), lambda q: leaf(70, 20, '#8fd1c6', '#5aaea2', 1.2),
             lambda q: mimosa(70, '#f4c430', 12, q.randint(1, 99))]
    base = '<rect width="440" height="440" fill="#fbeee6"/>' + dots(r, 440, 50, ['#f4c430', '#f2b74a'], (3, 6))
    return tile(r, 440, items, 25, base=base), 440
add(slug='pink-meadow', name='Pink Meadow', category='Ceria', tags=['ungu', 'pink', 'kuning', 'teal', 'ceria'],
    desc='Bunga ungu besar, kuning, dan merah muda dengan daun teal di atas krem, riang dan penuh warna.',
    bg='#fbeee6', tile=t20(), panel=('arch', '#ffffff', '#8e3f9c'),
    hero=mk_hero(lambda q: big_purple(72), lambda q: leaf(110, 32, '#2a8a82', '#1f6b65', 1.4), small=lambda q: flower(22, 5, 'round', '#f4c430', '#e3a21a', 1, '#f08a2a', 5)),
    cluster=mk_cluster(lambda q: big_purple(60), lambda q: leaf(130, 36, '#2a8a82', '#1f6b65', 1.4), lambda q: mimosa(120, '#f4c430', 16, q.randint(1, 99)), small=lambda q: flower(24, 5, 'heart', '#f2a7c6', '#d9608f', 1, '#f4c430', 5)),
    mini=lambda: big_purple(42),
    colors=dict(bg='#FFF9F5', alt='#F9ECF3', surface='#FFFFFF', text='#5B2466', muted='#86658C', primary='#8E3F9C', on_primary='#FFFFFF', accent='#2A8A82', line='#EED3E3'),
    fonts=dict(heading='DM Serif Display', script='Sacramento', body='Poppins'), title='script', card='arch', photo='arch', tc='#5B2466', credit='#8E3F9C')
