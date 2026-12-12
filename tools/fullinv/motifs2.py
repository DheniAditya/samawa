"""Motif tambahan untuk batch undangan lengkap (12 Des 2026, referensi biru-hijau).
Semua digambar dengan kode; gambar referensi hanya inspirasi motif dan warna."""
import math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'patterns'))
from motifs import *  # noqa

def tile(rnd, T, items, n, rot=(0, 360), sc=(.85, 1.15), base=''):
    """ubin pola mulus (motif di tepi diulang di sisi seberang)."""
    k = max(2, int(round(math.sqrt(n))))
    cell = T / k
    out = [base] if base else []
    R = cell * 1.1
    for i in range(k):
        for j in range(k):
            x = ((j + .5 + (i % 2) * .5 + rnd.uniform(-.3, .3)) * cell) % T
            y = (i + .5 + rnd.uniform(-.3, .3)) * cell
            it = g(rnd.choice(items)(rnd), 0, 0, rnd.uniform(*rot), rnd.uniform(*sc))
            for dx in (-T, 0, T):
                for dy in (-T, 0, T):
                    px, py = x + dx, y + dy
                    if -R < px < T + R and -R < py < T + R:
                        out.append(g(it, px, py))
    return ''.join(out)

def dots(rnd, T, n, cols, r=(1.5, 3.5), op=None):
    return ''.join(circle(rnd.uniform(0, T), rnd.uniform(0, T), rnd.uniform(*r), rnd.choice(cols), op=op) for _ in range(n))

def dot_cluster(r=10, col='#ccc', n=7, dr=2):
    o = circle(0, 0, dr, col)
    for i in range(n):
        a = i * 2 * math.pi / n
        o += circle(math.cos(a) * r, math.sin(a) * r, dr, col)
    return o

# ---------- garis/doodle ----------
def doodle(rnd, line='#7d97c2', fill='#2b416a', edge='#15223b', s=90):
    kind = rnd.choice(['rings', 'petal', 'box', 'fan', 'crystal'])
    o = ''
    if kind == 'rings':
        o += circle(0, 0, s * .5, fill, edge, 6)
        for k in range(1, 6): o += circle(0, 0, s * .5 * (1 - k * .16), 'none', line, 2.2)
    elif kind == 'petal':
        d = petal_d(s, s * .38, 'round')
        o += path(d, fill, edge, 6)
        for k in range(1, 5): o += g(path(d, 'none', line, 2.2), 0, -s * k * .08, 0, 1 - k * .19)
        for k in range(7): o += path(f'M0 {-s*.1:.1f}L{(k-3)*s*.09:.1f} {-s*.8:.1f}', 'none', line, 1.4, op=.6)
    elif kind == 'box':
        w = s * .9
        o += f'<rect x="{-w/2:.1f}" y="{-w/2:.1f}" width="{w:.1f}" height="{w:.1f}" rx="10" fill="{fill}" stroke="{edge}" stroke-width="6"/>'
        for k in range(1, 9):
            yy = -w / 2 + k * w / 9
            o += path(f'M{-w/2+6:.1f} {yy:.1f}Q0 {yy-8:.1f} {w/2-6:.1f} {yy:.1f}', 'none', line, 2)
    elif kind == 'fan':
        o += path(f'M{-s*.6:.1f} 0A{s*.6:.1f} {s*.6:.1f} 0 0 1 {s*.6:.1f} 0Z', fill, edge, 6)
        for k in range(11):
            a = math.pi + k * math.pi / 10
            o += path(f'M0 0L{math.cos(a)*s*.56:.1f} {math.sin(a)*s*.56:.1f}', 'none', line, 2)
        for k in range(1, 4): o += path(f'M{-s*.6*k/4:.1f} 0A{s*.6*k/4:.1f} {s*.6*k/4:.1f} 0 0 1 {s*.6*k/4:.1f} 0', 'none', line, 2)
    else:
        h = s * 1.1
        d = f'M0 {-h/2:.1f}L{s*.3:.1f} {-h*.3:.1f}L{s*.3:.1f} {h*.4:.1f}L0 {h/2:.1f}L{-s*.3:.1f} {h*.4:.1f}L{-s*.3:.1f} {-h*.3:.1f}Z'
        o += path(d, fill, edge, 6)
        for k in range(1, 9):
            yy = -h * .3 + k * h * .7 / 9
            o += path(f'M{-s*.28:.1f} {yy:.1f}L0 {yy+6:.1f}L{s*.28:.1f} {yy:.1f}', 'none', line, 1.8)
        o += path(f'M0 {-h/2:.1f}V{h/2:.1f}', 'none', edge, 3)
    return o

def line_flower(r=60, n=5, col='#d4af37', sw=2.4, kind='round', veins=3):
    o = ''
    for i in range(n):
        p = path(petal_d(r, r * (math.pi / n) * 1.0, kind), 'none', col, sw)
        for v in range(veins):
            dx = (v - (veins - 1) / 2) * r * .12
            p += path(f'M0 {-r*.15:.1f}Q{dx*1.6:.1f} {-r*.5:.1f} {dx:.1f} {-r*.8:.1f}', 'none', col, sw * .55)
        o += g(p, r=i * 360 / n)
    for i in range(6):
        a = i * math.pi / 3
        o += circle(math.cos(a) * r * .12, math.sin(a) * r * .12, r * .04, col)
    return o

def line_rose(r=55, col='#d4af37', sw=2.2):
    pts = []
    for i in range(80):
        t = i / 79 * 5.2 * math.pi
        rad = r * (.12 + .88 * i / 79) * (1 + .08 * math.sin(t * 2.5))
        pts.append(f'{math.cos(t)*rad:.1f} {math.sin(t)*rad:.1f}')
    o = path('M' + 'L'.join(pts), 'none', col, sw)
    for i in range(7):
        a = i * 2 * math.pi / 7
        o += path(f'M{math.cos(a)*r*.82:.1f} {math.sin(a)*r*.82:.1f}Q{math.cos(a+.45)*r*1.15:.1f} {math.sin(a+.45)*r*1.15:.1f} {math.cos(a+.9)*r*.86:.1f} {math.sin(a+.9)*r*.86:.1f}', 'none', col, sw)
    return o

def mimosa(l=80, col='#d4af37', n=16, seed=1):
    rnd = random.Random(seed)
    o = path(f'M0 0Q{l*.15:.1f} {-l*.5:.1f} 0 {-l:.1f}', 'none', col, 1.4)
    for i in range(n):
        t = rnd.uniform(.15, 1); y = -l * t; x = l * .15 * 2 * t * (1 - t) + rnd.uniform(-10, 10)
        o += circle(x, y, rnd.uniform(3, 6), col)
    return o

def line_leaf(l=100, w=30, col='#2f6b4a', sw=1.8, veins=10, fill='none', curve=0):
    c = curve * l
    d = f'M0 0C{w+c:.1f} {-l*.25:.1f} {w*.9+c:.1f} {-l*.75:.1f} {c*.6:.1f} {-l:.1f}C{-w*.9+c:.1f} {-l*.75:.1f} {-w+c:.1f} {-l*.25:.1f} 0 0Z'
    o = path(d, fill, col, sw)
    o += path(f'M0 {l*.1:.1f}Q{c*.4:.1f} {-l*.5:.1f} {c*.6:.1f} {-l*.97:.1f}', 'none', col, sw * .8)
    for i in range(1, veins + 1):
        y = -l * i / (veins + 1.2); xo = c * (i / veins) * .5
        ww = w * math.sin(math.pi * i / (veins + 1.2)) * .9
        o += path(f'M{xo:.1f} {y:.1f}L{xo+ww:.1f} {y-l*.07:.1f}M{xo:.1f} {y:.1f}L{xo-ww:.1f} {y-l*.07:.1f}', 'none', col, sw * .55)
    return o

def star_flower(r=30, fill='#d8433c', stroke='#fff3dc', center='#7a1d1a', n=8, dots_c='#fff3dc'):
    o = flower(r, n, 'pointed', fill, stroke, 1.4, center, r * .28, vein=stroke)
    for i in range(n):
        a = math.radians(i * 360 / n + 180 / n)
        o += circle(math.cos(a) * r * .5, math.sin(a) * r * .5, 1.6, dots_c)
    return o

def butterfly(s=60, w1='#e9b23a', w2='#d4563f', body='#3a2a20', line='#fff3dc', spots='#3a5a9c'):
    o = ''
    for sd in (1, -1):
        up = f'M0 -4C{sd*s*.2:.1f} {-s*.75:.1f} {sd*s*1.05:.1f} {-s*.85:.1f} {sd*s*.95:.1f} {-s*.3:.1f}C{sd*s*.9:.1f} {-s*.05:.1f} {sd*s*.4:.1f} 0 0 0Z'
        lo = f'M0 2C{sd*s*.55:.1f} {s*.05:.1f} {sd*s*.75:.1f} {s*.5:.1f} {sd*s*.45:.1f} {s*.62:.1f}C{sd*s*.22:.1f} {s*.7:.1f} {sd*s*.08:.1f} {s*.35:.1f} 0 4Z'
        o += path(up, w1, line, 1.6) + path(lo, w2, line, 1.6)
        o += g(path(up, 'none', line, 1, op=.8), 0, 0, 0, .62)
        o += circle(sd * s * .62, -s * .45, s * .09, spots, line, 1) + circle(sd * s * .38, s * .36, s * .07, spots, line, 1)
        for k in range(5):
            o += circle(sd * s * (.3 + k * .12), -s * (.12 + k * .06), 1.4, line)
    o += f'<ellipse cx="0" cy="0" rx="{s*.06:.1f}" ry="{s*.36:.1f}" fill="{body}"/>'
    o += path(f'M0 {-s*.32:.1f}Q{-s*.12:.1f} {-s*.6:.1f} {-s*.22:.1f} {-s*.68:.1f}M0 {-s*.32:.1f}Q{s*.12:.1f} {-s*.6:.1f} {s*.22:.1f} {-s*.68:.1f}', 'none', body, 1.4)
    return o

def moth(s=50, wing='#c9d94a', line='#f4ecc0', body='#e9e3b0', spot='#2f5a2a'):
    o = ''
    for sd in (1, -1):
        d = f'M0 -6C{sd*s*.3:.1f} {-s*.4:.1f} {sd*s*.95:.1f} {-s*.15:.1f} {sd*s*.85:.1f} {s*.35:.1f}C{sd*s*.6:.1f} {s*.45:.1f} {sd*s*.2:.1f} {s*.2:.1f} 0 6Z'
        o += path(d, wing, line, 1.6)
        o += circle(sd * s * .55, s * .02, s * .1, spot, line, 1.2) + circle(sd * s * .62, s * .24, s * .06, line)
    o += f'<ellipse cx="0" cy="{s*.1:.1f}" rx="{s*.09:.1f}" ry="{s*.42:.1f}" fill="{body}"/>'
    for k in range(4): o += path(f'M{-s*.08:.1f} {s*(.0+k*.12):.1f}H{s*.08:.1f}', 'none', spot, 1.2)
    o += path(f'M0 {-s*.3:.1f}Q{-s*.2:.1f} {-s*.55:.1f} {-s*.35:.1f} {-s*.55:.1f}M0 {-s*.3:.1f}Q{s*.2:.1f} {-s*.55:.1f} {s*.35:.1f} {-s*.55:.1f}', 'none', body, 1.3)
    return o

def fret(T=120, col='#3d5a9a', sw=3):
    """pola meander (tile T×T, 4 kait)."""
    u = T / 8
    o = ''
    for ox, oy in ((0, 0), (T / 2, T / 2)):
        d = (f'M{ox+u*.5:.1f} {oy+u*.5:.1f}h{u*3:.1f}v{u*3:.1f}h{-u*2:.1f}v{-u*2:.1f}h{u:.1f}v{u:.1f}'
             f'M{ox+u*.5:.1f} {oy+u*1.5:.1f}v{u*2.5:.1f}')
        o += path(d, 'none', col, sw, cap='square')
    return o

def damask(s=60, col='#f2f4f8'):
    o = ''
    for sd in (1, -1):
        d = (f'M0 {-s:.1f}C{sd*s*.25:.1f} {-s*.8:.1f} {sd*s*.1:.1f} {-s*.55:.1f} {sd*s*.35:.1f} {-s*.45:.1f}'
             f'C{sd*s*.6:.1f} {-s*.35:.1f} {sd*s*.55:.1f} {-s*.05:.1f} {sd*s*.3:.1f} 0C{sd*s*.55:.1f} {s*.15:.1f} {sd*s*.5:.1f} {s*.5:.1f} {sd*s*.2:.1f} {s*.55:.1f}'
             f'C{sd*s*.1:.1f} {s*.75:.1f} {sd*s*.05:.1f} {s*.85:.1f} 0 {s:.1f}')
        o += path(d, 'none', col, 2.4)
        o += path(f'M0 {-s*.2:.1f}C{sd*s*.2:.1f} {-s*.35:.1f} {sd*s*.32:.1f} {-s*.15:.1f} {sd*s*.18:.1f} {-s*.02:.1f}', 'none', col, 2)
        o += circle(sd * s * .42, -s * .28, 3, col) + circle(sd * s * .38, s * .3, 3, col)
    o += f'<ellipse cx="0" cy="{-s*.62:.1f}" rx="{s*.08:.1f}" ry="{s*.16:.1f}" fill="{col}"/>'
    o += path(f'M0 {-s*.3:.1f}L{s*.12:.1f} {s*.05:.1f}L0 {s*.4:.1f}L{-s*.12:.1f} {s*.05:.1f}Z', col)
    return o

def scroll_border(L=240, col='#f2f4f8'):
    o = ''
    n = int(L / 24)
    for i in range(n):
        y = i * 24
        sd = 1 if i % 2 else -1
        o += path(f'M0 {y:.1f}C{sd*10:.1f} {y+4:.1f} {sd*10:.1f} {y+14:.1f} 0 {y+12:.1f}C{-sd*6:.1f} {y+10:.1f} {-sd*2:.1f} {y+4:.1f} {sd*3:.1f} {y+6:.1f}', 'none', col, 1.6)
    return o

def vine(l=260, col='#4d9a80', leafcols=('#7fbfa0', '#4d9a80', '#a8d5bd'), n=9, seed=2, swirl=True):
    rnd = random.Random(seed)
    o = path(f'M0 0C{l*.25:.1f} {-l*.25:.1f} {-l*.25:.1f} {-l*.6:.1f} {l*.05:.1f} {-l:.1f}', 'none', col, 2.4)
    for i in range(1, n + 1):
        t = i / (n + 1)
        x = 3 * (1 - t) ** 2 * t * l * .25 + 3 * (1 - t) * t * t * (-l * .25) + t ** 3 * l * .05
        y = -l * (3 * (1 - t) ** 2 * t * .25 + 3 * (1 - t) * t * t * .6 + t ** 3)
        sd = 1 if i % 2 else -1
        o += g(leaf(rnd.uniform(26, 40), rnd.uniform(10, 15), rnd.choice(leafcols), col, 1), x, y, sd * rnd.uniform(40, 70))
        if swirl and i % 3 == 0:
            sp = 'M' + 'L'.join(f'{x+sd*14+math.cos(k/10*5)*(10-k*.4):.1f} {y+math.sin(k/10*5)*(10-k*.4):.1f}' for k in range(20))
            o += path(sp, 'none', col, 1.2, op=.7)
    return o

def branch(l=120, cols=('#9b2f4a', '#b8862f', '#6b7a3a', '#e8a07f'), seed=3, n=7, op=1):
    rnd = random.Random(seed)
    c = rnd.choice(cols)
    o = path(f'M0 0Q{l*.1:.1f} {-l*.5:.1f} 0 {-l:.1f}', 'none', '#5b3a2a', 1.6)
    for i in range(n):
        t = (i + 1) / (n + 1); y = -l * t; sd = 1 if i % 2 else -1
        o += g(leaf(l * .32, l * .13, c, None, 1, half=None) + path(f'M0 0L0 {-l*.3:.1f}', 'none', '#5b3a2a', .8, op=.5), 0, y, sd * 50)
    o += g(leaf(l * .3, l * .12, c), 0, -l)
    return g(o, extra=f' opacity="{op}"') if op != 1 else o

def veined_leaf(l=90, w=40, fill='#244e4e', vein='#ffffff', sw=1.3):
    d = f'M0 0C{w:.1f} {-l*.2:.1f} {w*.95:.1f} {-l*.7:.1f} 0 {-l:.1f}C{-w*.95:.1f} {-l*.7:.1f} {-w:.1f} {-l*.2:.1f} 0 0Z'
    o = path(d, fill)
    o += path(f'M0 {l*.15:.1f}L0 {-l*.92:.1f}', 'none', vein, sw)
    for i in range(1, 5):
        y = -l * i / 5.5
        o += path(f'M0 {y:.1f}Q{w*.35:.1f} {y-l*.08:.1f} {w*.7:.1f} {y-l*.16:.1f}M0 {y:.1f}Q{-w*.35:.1f} {y-l*.08:.1f} {-w*.7:.1f} {y-l*.16:.1f}', 'none', vein, sw * .8)
    return o

def striped_flower(r=70, n=6, fill='#9fe0c0', line='#2c7a5a', center='#1d4f3a', ring='#c9f0dc'):
    o = ''
    for i in range(n):
        p = path(petal_d(r, r * .55, 'round'), fill, line, 1.4)
        for k in range(5):
            dx = (k - 2) * r * .1
            p += path(f'M0 {-r*.25:.1f}Q{dx*1.5:.1f} {-r*.6:.1f} {dx:.1f} {-r*.9:.1f}', 'none', line, 1.1, op=.7)
        o += g(p, r=i * 360 / n)
    o += circle(0, 0, r * .3, center) + circle(0, 0, r * .3, 'none', ring, 2, op=.7)
    for i in range(10):
        a = i * math.pi / 5
        o += circle(math.cos(a) * r * .18, math.sin(a) * r * .18, 2, ring)
    return o

def cosmos(r=55, a='#f2933a', b='#fbd59c', c='#5a1a10'):
    o = flower(r, 8, 'round', a, None, 1, c, r * .26, inner=b, inner_scale=.62)
    for i in range(14):
        ang = i * 2 * math.pi / 14
        o += circle(math.cos(ang) * r * .16, math.sin(ang) * r * .16, 2, '#f0c040')
    return o

def bud(s=14, fill='#e35a4f', calyx='#2d7a5a'):
    return f'<ellipse cx="0" cy="{-s*.6:.1f}" rx="{s*.42:.1f}" ry="{s*.7:.1f}" fill="{fill}"/>' + path(f'M0 0L0 {s*1.4:.1f}', 'none', calyx, 1.4) + path(f'M{-s*.4:.1f} {-s*.1:.1f}Q0 {s*.25:.1f} {s*.4:.1f} {-s*.1:.1f}', calyx)

def fmn(r=26, fill='#3d9ad4', dark='#1f5f9e', star='#f2c230', edge='#bfe3f7'):
    """forget-me-not: 5 kelopak bulat, bintang kuning."""
    o = ''
    for i in range(5):
        o += g(path(petal_d(r, r * .62, 'round'), fill, edge, 1.2) + path(f'M0 {-r*.25:.1f}L0 {-r*.75:.1f}', 'none', dark, 1, op=.6), r=i * 72)
    pts = []
    for i in range(10):
        rr = r * (.26 if i % 2 == 0 else .11); a = math.radians(i * 36 - 90)
        pts.append(f'{math.cos(a)*rr:.1f} {math.sin(a)*rr:.1f}')
    o += path('M' + 'L'.join(pts) + 'Z', star)
    return o

def daisy2(r=40, n=14, fill='#ffffff', center='#e2b23a', edge=None, cdark='#b37f1a'):
    o = ''
    for i in range(n):
        o += g(path(petal_d(r, r * .2, 'round'), fill, edge, 1), r=i * 360 / n)
    o += circle(0, 0, r * .24, center)
    for i in range(12):
        a = i * math.pi / 6
        o += circle(math.cos(a) * r * .14, math.sin(a) * r * .14, r * .035, cdark)
    return o

def wild_daisy(r=40, fill='#f2fbf8', center='#1d2a2a', line='#1d2a2a'):
    o = ''
    for i in range(12):
        o += g(path(petal_d(r, r * .17, 'lance'), fill, line, .8), r=i * 30 + 5)
    o += circle(0, 0, r * .2, center)
    for i in range(16):
        a = i * math.pi / 8
        o += path(f'M{math.cos(a)*r*.2:.1f} {math.sin(a)*r*.2:.1f}L{math.cos(a)*r*.32:.1f} {math.sin(a)*r*.32:.1f}', 'none', center, 1.2)
    return o

def big_purple(r=80, a='#b76bc0', b='#8e3f9c', c='#f4c430'):
    o = ''
    for i in range(5):
        p = path(petal_d(r, r * .62, 'heart'), a, b, 1.2)
        for k in range(6):
            dx = (k - 2.5) * r * .08
            p += path(f'M0 {-r*.2:.1f}Q{dx*1.4:.1f} {-r*.55:.1f} {dx:.1f} {-r*.85:.1f}', 'none', b, 1, op=.65)
        for k in range(8):
            p += circle(rnd_off(k, r), -r * (.35 + (k % 4) * .13), 1.3, '#f6e6f6', op=.9)
        o += g(p, r=i * 72)
    o += circle(0, 0, r * .18, c)
    for i in range(14):
        ang = i * 2 * math.pi / 14
        o += path(f'M0 0L{math.cos(ang)*r*.32:.1f} {math.sin(ang)*r*.32:.1f}', 'none', c, 1.2) + circle(math.cos(ang) * r * .34, math.sin(ang) * r * .34, 2.2, c)
    return o

def rnd_off(k, r):
    return ((k * 37) % 9 - 4) * r * .05
