"""Motif vektor tambahan batch foto 20 (12 Des 2026): krisan, marigold, calla, cendrawasih (bird of paradise),
wisteria gantung, pita, mangkuk lilin. Semua digambar dengan kode; foto Deni hanya inspirasi warna & motif."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dekor20'))
from motifs3 import (f, g, path, circle, petal_d, mix, rose, hydrangea, lily, leaf, fern, spike, babys_breath, anthurium,  # noqa: F401,E402
                     paper_flower, bloom_cluster, candle, flame, chandelier, strand, pampas, palm_frond, banana_leaf, globe_lamp, lantern)
sys.path.insert(0, os.path.join(HERE, '..', 'bunga4'))
from motifs2 import blossom5, berry_sprig, grey_sprig, teal_leaf_branch  # noqa: F401,E402


def chrys(r, col, n=22, center=None, rnd=None):
    """Krisan/dahlia pom: tiga lapis kelopak tipis memanjang."""
    rnd = rnd or random
    s = ''
    for L, sc in enumerate((1, .74, .48)):
        c = mix(col, '#000000', .08 * (2 - L)) if L < 2 else mix(col, '#ffffff', .15)
        k = int(n * (1 - L * .22))
        for i in range(k):
            a = i * 360 / k + L * 7 + rnd.uniform(-4, 4)
            rr = r * sc * rnd.uniform(.9, 1.05)
            s += g(path(petal_d(rr, rr * .2, 'round'), c, mix(col, '#000000', .2), max(.4, r * .008)), r=a)
    return s + circle(0, 0, r * .16, center or mix(col, '#c9a400', .55))


def marigold(r, col, rnd=None):
    """Marigold: bola kelopak bergerigi bertumpuk."""
    rnd = rnd or random
    dk = mix(col, '#7a2a00', .35)
    s = circle(0, 0, r, dk)
    for L, sc in enumerate((1, .8, .6, .4, .22)):
        k = 9 + 3 * (4 - L)
        for i in range(k):
            a = math.radians(i * 360 / k + L * 11)
            x, y = math.cos(a) * r * sc * .78, math.sin(a) * r * sc * .78
            s += circle(x, y, r * (.26 - L * .03) * rnd.uniform(.85, 1.1), mix(col, '#ffffff', .05 * L + rnd.uniform(0, .12)), mix(col, '#7a2a00', .3), max(.4, r * .02))
    return s


def garland(l, cols, r, rnd=None, swing=0):
    """Untaian marigold vertikal menggantung dari titik (0,0) ke bawah."""
    rnd = rnd or random
    s = path(f'M0 0Q{f(swing)} {f(l*.5)} 0 {f(l)}', 'none', '#6b4a1e', 1.2)
    y = r
    while y < l:
        x = swing * math.sin(math.pi * y / l) * .5
        s += g(marigold(r * rnd.uniform(.85, 1.05), rnd.choice(cols), rnd), x, y)
        y += r * 1.55
    return s


def calla(r, col):
    """Calla lily tampak samping: corong melengkung + tangkai."""
    dk = mix(col, '#000000', .3); lt = mix(col, '#ffffff', .3)
    s = path(f'M0 0Q{f(r*.06)} {f(r*.9)} {f(-r*.04)} {f(r*1.8)}', 'none', '#5e7d3a', max(1.2, r * .07))
    s += path(f'M{f(-r*.18)} 0C{f(-r*.55)} {f(-r*.5)} {f(-r*.3)} {f(-r*1.15)} {f(r*.25)} {f(-r*1.3)}C{f(r*.1)} {f(-r*.9)} {f(r*.55)} {f(-r*.45)} {f(r*.2)} 0Z', col)
    s += path(f'M{f(-r*.05)} {f(-r*.1)}C{f(-r*.2)} {f(-r*.5)} {f(-r*.05)} {f(-r*.95)} {f(r*.25)} {f(-r*1.3)}', 'none', dk, max(.8, r * .05), op=.7)
    s += path(f'M{f(r*.02)} {f(-r*.2)}Q{f(r*.12)} {f(-r*.6)} {f(r*.04)} {f(-r*.8)}', 'none', '#e6c34a', max(1.4, r * .1))
    s += path(f'M{f(r*.12)} {f(-r*.25)}C{f(r*.4)} {f(-r*.5)} {f(r*.2)} {f(-r*.9)} {f(r*.25)} {f(-r*1.25)}', 'none', lt, max(.6, r * .04), op=.7)
    return s


def bird_of_paradise(l, orange='#f07a1a', blue='#3b5bb5', beak='#3f7a4a'):
    """Strelitzia: paruh hijau-merah memanjang + jambul kelopak jingga + lidah biru."""
    s = path(f'M0 {f(l*.9)}Q{f(-l*.05)} {f(l*.4)} 0 0', 'none', '#4f7a3a', max(1.4, l * .03))
    s += path(f'M0 0C{f(l*.25)} {f(-l*.12)} {f(l*.6)} {f(-l*.05)} {f(l*.82)} {f(l*.02)}C{f(l*.55)} {f(l*.06)} {f(l*.2)} {f(l*.08)} 0 0Z', beak)
    s += path(f'M{f(l*.1)} {f(-l*.02)}C{f(l*.35)} {f(-l*.07)} {f(l*.6)} {f(-l*.03)} {f(l*.8)} {f(l*.02)}', 'none', '#c0392b', max(1, l * .015))
    for i, (a, ln) in enumerate([(-80, .55), (-62, .62), (-45, .58), (-30, .5)]):
        p = path(f'M0 0C{f(ln*l*.08)} {f(-ln*l*.3)} {f(ln*l*.06)} {f(-ln*l*.8)} 0 {f(-ln*l)}C{f(-ln*l*.05)} {f(-ln*l*.7)} {f(-ln*l*.06)} {f(-ln*l*.3)} 0 0Z',
                 mix(orange, '#ffd060', .1 * i))
        s += g(p, l * (.18 + .02 * i), -l * .04, a + 70)
    s += g(path(f'M0 0C{f(l*.04)} {f(-l*.2)} {f(l*.03)} {f(-l*.4)} 0 {f(-l*.5)}C{f(-l*.03)} {f(-l*.35)} {f(-l*.03)} {f(-l*.2)} 0 0Z', blue), l * .26, -l * .03, 35)
    return s


def wisteria(l, col, rnd=None, hi='#ffffff'):
    """Tandan wisteria menggantung dari (0,0) ke bawah, mengecil di ujung."""
    rnd = rnd or random
    s = path(f'M0 0Q{f(l*.05)} {f(l*.5)} 0 {f(l)}', 'none', '#6a7f4a', 1)
    for i in range(int(l / 5)):
        t = i / (l / 5)
        rr = l * .07 * (1.05 - t * .75)
        for sd in (-1, 1):
            x = sd * rr * rnd.uniform(.3, 1.0)
            s += g(path(petal_d(rr, rr * .7, 'round'), mix(col, hi, rnd.uniform(0, .45))), x, l * t + rr, 180 + sd * 25)
    return s


def ribbon(l, col):
    """Pita satin menjuntai dari simpul."""
    dk = mix(col, '#000000', .14)
    s = path(f'M0 0C{f(-l*.18)} {f(-l*.12)} {f(-l*.3)} {f(l*.02)} {f(-l*.2)} {f(l*.08)}C{f(-l*.12)} {f(l*.06)} {f(-l*.06)} {f(l*.02)} 0 0Z', col, dk, .8)
    s += path(f'M0 0C{f(l*.18)} {f(-l*.12)} {f(l*.3)} {f(l*.02)} {f(l*.2)} {f(l*.08)}C{f(l*.12)} {f(l*.06)} {f(l*.06)} {f(l*.02)} 0 0Z', col, dk, .8)
    s += path(f'M-2 2C{f(-l*.06)} {f(l*.3)} {f(l*.06)} {f(l*.6)} {f(-l*.04)} {f(l)}L{f(l*.03)} {f(l*.94)}C{f(l*.1)} {f(l*.6)} {f(-l*.02)} {f(l*.3)} 4 2Z', col, dk, .8)
    s += path(f'M2 2C{f(l*.12)} {f(l*.25)} {f(l*.02)} {f(l*.5)} {f(l*.12)} {f(l*.8)}L{f(l*.18)} {f(l*.74)}C{f(l*.1)} {f(l*.5)} {f(l*.2)} {f(l*.25)} 6 2Z', mix(col, '#ffffff', .2), dk, .8)
    return s + circle(0, 1, l * .035, dk)


def goblet(h, col='#e0a326'):
    """Gelas kaki berwarna amber."""
    w = h * .32
    s = path(f'M{f(-w)} {f(-h)}Q{f(-w)} {f(-h*.45)} 0 {f(-h*.42)}Q{f(w)} {f(-h*.45)} {f(w)} {f(-h)}Z', col, mix(col, '#7a4a00', .4), 1, op=.88)
    s += path(f'M0 {f(-h*.42)}V{f(-h*.08)}M{f(-w*.7)} 0H{f(w*.7)}', 'none', mix(col, '#7a4a00', .3), max(1.2, h * .05))
    return s + path(f'M{f(-w*.6)} {f(-h*.92)}L{f(-w*.45)} {f(-h*.6)}', 'none', '#ffffff', 1.2, op=.6)
