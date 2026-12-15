"""Motif batik vektor untuk batch batik5 (15 Des 2026).
Digambar ulang dengan kode; 5 gambar referensi Deni hanya inspirasi motif & warna."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patterns'))
from motifs import f, g, path, circle  # noqa: E402


def P(pts, close=True):
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + ('Z' if close else '')


# ---------- daun batik: garis tepi, tulang daun, isen cecek ----------
def leaf_d(l, w):
    return (f'M0 0C{f(w*.9)} {f(-l*.12)} {f(w)} {f(-l*.55)} 0 {f(-l)}'
            f'C{f(-w)} {f(-l*.55)} {f(-w*.9)} {f(-l*.12)} 0 0Z')


def bleaf(l=80, w=None, fill='#1a1410', line='#b8733a', dot='#f3e9d6', hatch=True, sw=None):
    w = w or l * .32
    sw = sw or max(1.2, l / 45)
    s = path(leaf_d(l, w), fill, line, sw)
    s += path(f'M0 {f(-l*.04)}Q{f(w*.12)} {f(-l*.5)} 0 {f(-l*.94)}', 'none', line, sw * .8)
    n = 6
    for i in range(1, n + 1):
        t = i / (n + 1)
        y = -l * t
        ww = w * math.sin(math.pi * (t * .92 + .04)) * .82
        for sgn in (1, -1):
            if hatch:
                s += path(f'M{f(sgn*1.5)} {f(y)}Q{f(sgn*ww*.5)} {f(y - l*.03)} {f(sgn*ww)} {f(y - l*.09)}', 'none', line, sw * .6)
            s += circle(sgn * ww * .52, y - l * .045, max(.9, l / 80), dot)
    return s


# ---------- sekar (melati/bunga kecil batik) ----------
def sekar(r=14, n=5, fill='#f6efe2', line='#b8733a', center='#b8733a', sw=None, dots=None):
    sw = sw or max(1, r / 10)
    pd = f'M0 0C{f(r*.42)} {f(-r*.28)} {f(r*.34)} {f(-r*.9)} 0 {f(-r)}C{f(-r*.34)} {f(-r*.9)} {f(-r*.42)} {f(-r*.28)} 0 0Z'
    s = ''.join(g(path(pd, fill, line, sw), r=i * 360 / n) for i in range(n))
    s += circle(0, 0, r * .22, center)
    if dots:
        s += ''.join(circle(math.sin(math.radians(i * 360 / n + 180 / n)) * r * .55, -math.cos(math.radians(i * 360 / n + 180 / n)) * r * .55, r * .06, dots) for i in range(n))
    return s


def sprig(l=90, line='#b8733a', fill='#1a1410', dot='#f3e9d6', flowers=3, rnd=None, fcol='#f6efe2'):
    """Ranting melengkung dengan daun batik + sekar di ujung."""
    s = path(f'M0 0Q{f(l*.18)} {f(-l*.5)} {f(l*.05)} {f(-l)}', 'none', line, max(1.4, l / 60))
    for i, t in enumerate([.3, .55, .78]):
        x, y = l * .18 * 2 * t * (1 - t) + l * .05 * t * t, -l * t
        s += g(bleaf(l * .34, fill=fill, line=line, dot=dot), x, y, 60 if i % 2 else -60)
    for k in range(flowers):
        s += g(sekar(l * (.1 - k * .02), 5, fcol, line, line), l * .05 + (k - 1) * l * .09, -l - k * l * .06)
    return s


# ---------- kawung ----------
def kawung_tile(s=40, fill='#a8642f', line='#f3e9d6', center='#f3e9d6', bg='#1a1410'):
    """Satu sel kawung (4 elips menyilang + titik pusat); s = lebar sel."""
    out = f'<rect x="{f(-s/2)}" y="{f(-s/2)}" width="{f(float(s))}" height="{f(float(s))}" fill="{bg}"/>'
    for a in (45, 135, 225, 315):
        out += g(f'<ellipse cx="0" cy="{f(-s*.27)}" rx="{f(s*.16)}" ry="{f(s*.25)}" fill="{fill}" stroke="{line}" stroke-width="{f(s*.035)}"/>'
                 + circle(0, -s * .27, s * .045, line), r=a)
    out += circle(0, 0, s * .05, center)
    return out


def kawung_field(W, H, s=40, **k):
    out = []
    for r in range(int(H / s) + 2):
        for c in range(int(W / s) + 2):
            out.append(g(kawung_tile(s, **k), c * s, r * s))
    return ''.join(out)


# ---------- truntum / titik-bintang ----------
def ring_dot(r=4, col='#e9e2d6'):
    return circle(0, 0, r, 'none', col, r * .35) + circle(0, 0, r * .3, col)


def star8(r=6, col='#a8642f'):
    out = ''
    for i in range(8):
        out += g(path(f'M0 0L{f(r*.12)} {f(-r*.5)}L0 {f(-r)}L{f(-r*.12)} {f(-r*.5)}Z', col), r=i * 45)
    return out


def truntum_field(W, H, cell=30, a='#e9e2d6', b='#a8642f', bg='#141010'):
    out = f'<rect width="{f(float(W))}" height="{f(float(H))}" fill="{bg}"/>'
    for r in range(int(H / cell) + 2):
        for c in range(int(W / cell) + 2):
            x, y = c * cell + (cell / 2 if r % 2 else 0), r * cell
            out += g(ring_dot(cell * .12, a) if (r + c) % 2 == 0 else star8(cell * .2, b), x, y)
    return out


# ---------- mega mendung (pita awan bergulung) ----------
def mega(l=160, col='#1e8c7e', inner='#bfe4dc', w=None):
    w = w or l * .085
    d = (f'M0 0C{f(l*.18)} {f(-w*1.6)} {f(l*.34)} {f(w*1.4)} {f(l*.52)} 0'
         f'C{f(l*.68)} {f(-w*1.3)} {f(l*.8)} {f(-w*.2)} {f(l*.86)} {f(w*.6)}'
         f'C{f(l*.92)} {f(w*1.5)} {f(l*1.02)} {f(w*.6)} {f(l*.97)} {f(-w*.3)}'
         f'C{f(l*.93)} {f(-w)} {f(l*.84)} {f(-w*.4)} {f(l*.88)} {f(w*.2)}')
    s = path(d, 'none', col, w)
    s += path(d, 'none', inner, w * .22)
    return s


# ---------- lotus / teratai pesisir ----------
def lotus(r=30, outer='#e9612f', mid='#f6b23b', inner='#fff3d6', line='#5a1a2b', n=8):
    pd = lambda rr, ww: f'M0 0C{f(ww)} {f(-rr*.3)} {f(ww*.8)} {f(-rr*.8)} 0 {f(-rr)}C{f(-ww*.8)} {f(-rr*.8)} {f(-ww)} {f(-rr*.3)} 0 0Z'
    s = ''.join(g(path(pd(r, r * .34), outer, line, max(1, r / 22)), r=i * 360 / n) for i in range(n))
    s += ''.join(g(path(pd(r * .68, r * .26), mid, line, max(.8, r / 30)), r=i * 360 / n + 180 / n) for i in range(n))
    s += ''.join(g(path(pd(r * .4, r * .16), inner, line, max(.6, r / 40)), r=i * 360 / n) for i in range(n))
    s += circle(0, 0, r * .14, line) + circle(0, 0, r * .07, mid)
    return s


# ---------- parang (pita diagonal) ----------
def parang_strip(L=300, h=36, a='#7a1f3d', b='#f3ece4', c='#c9a77a'):
    """Pita parang horizontal (diputar sendiri bila perlu), panjang L, tinggi h."""
    s = f'<rect x="0" y="{f(-h/2)}" width="{f(float(L))}" height="{f(float(h))}" fill="{b}"/>'
    step = h * .9
    for i in range(int(L / step) + 1):
        x = i * step
        s += path(f'M{f(x)} {f(h/2)}C{f(x+h*.1)} {f(h*.05)} {f(x+h*.5)} {f(h*.05)} {f(x+h*.55)} {f(-h*.2)}C{f(x+h*.6)} {f(-h*.45)} {f(x+h*.9)} {f(-h*.5)} {f(x+h*.95)} {f(-h/2)}'
                  f'L{f(x+h*.75)} {f(-h/2)}C{f(x+h*.55)} {f(-h*.3)} {f(x+h*.4)} {f(h*.1)} {f(x+h*.2)} {f(h/2)}Z', a)
        s += circle(x + h * .62, h * .25, h * .07, c)
    s += f'<rect x="0" y="{f(-h/2)}" width="{f(float(L))}" height="{f(h*.08)}" fill="{a}"/><rect x="0" y="{f(h*.42)}" width="{f(float(L))}" height="{f(h*.08)}" fill="{a}"/>'
    return s


# ---------- paisley / buketan ----------
def paisley(r=40, fill='#1f4e6b', ring='#2ba8a0', inner='#f2b8a2', dot='#ffffff', line='#1f4e6b'):
    d = (f'M0 {f(r)}C{f(-r*.95)} {f(r)} {f(-r*1.05)} {f(-r*.1)} {f(-r*.55)} {f(-r*.6)}'
         f'C{f(-r*.2)} {f(-r*.95)} {f(r*.35)} {f(-r*1.25)} {f(r*.55)} {f(-r*1.55)}'
         f'C{f(r*.5)} {f(-r*1.1)} {f(r*.95)} {f(-r*.65)} {f(r*.9)} {f(0)}C{f(r*.85)} {f(r*.6)} {f(r*.5)} {f(r)} 0 {f(r)}Z')
    s = path(d, fill, line, max(1, r / 25))
    s += g(path(d, ring), 0, r * .12, 0, .72)
    s += g(path(d, inner), 0, r * .22, 0, .46)
    for i in range(14):
        a = math.radians(-160 + i * 22)
        s += circle(math.cos(a) * r * .82, math.sin(a) * r * .82 + r * .1, r * .045, dot)
    s += circle(0, r * .3, r * .1, fill)
    return s


def mandala(r=40, cols=('#1f4e6b', '#2ba8a0', '#f2b8a2', '#e9735b'), dot='#ffffff', line='#1f4e6b', n=12):
    """Bunga bulat berlapis (gaya buketan/henna)."""
    s = ''
    for L, (rr, col) in enumerate(zip((1, .78, .56, .34), cols)):
        k = n if L % 2 == 0 else n
        pd = f'M0 0C{f(r*rr*.36)} {f(-r*rr*.3)} {f(r*rr*.34)} {f(-r*rr*.92)} 0 {f(-r*rr)}C{f(-r*rr*.34)} {f(-r*rr*.92)} {f(-r*rr*.36)} {f(-r*rr*.3)} 0 0Z' if L % 2 == 0 else \
             f'M0 0C{f(r*rr*.5)} {f(-r*rr*.2)} {f(r*rr*.5)} {f(-r*rr)} 0 {f(-r*rr)}C{f(-r*rr*.5)} {f(-r*rr)} {f(-r*rr*.5)} {f(-r*rr*.2)} 0 0Z'
        s += ''.join(g(path(pd, col, line, max(.8, r / 40)), r=i * 360 / k + (180 / k if L % 2 else 0)) for i in range(k))
    for i in range(n):
        a = math.radians(i * 360 / n)
        s += circle(math.sin(a) * r * .68, -math.cos(a) * r * .68, r * .035, dot)
    s += circle(0, 0, r * .16, cols[0]) + circle(0, 0, r * .07, dot)
    return s


def swirl(r=30, col='#1f4e6b', w=None, turns=1.6):
    """Ulir sulur (spiral meruncing)."""
    w = w or r * .16
    pts = []
    N = 40
    for i in range(N + 1):
        t = i / N
        a = t * turns * 2 * math.pi
        rr = r * (1 - t * .82)
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    d = 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts)
    return path(d, 'none', col, w) + circle(pts[-1][0], pts[-1][1], w * .9, col)


def feather_leaf(l=80, fill='#2ba8a0', line='#1f4e6b', stripe='#ffffff'):
    w = l * .3
    s = path(leaf_d(l, w), fill, line, max(1, l / 40))
    for i in range(1, 8):
        t = i / 8
        y = -l * t
        ww = w * math.sin(math.pi * t) * .9
        s += path(f'M{f(-ww)} {f(y + l*.06)}L{f(ww)} {f(y - l*.06)}', 'none', stripe, max(1, l / 50))
    s += path(f'M0 0L0 {f(-l*.95)}', 'none', line, max(1, l / 50))
    return s


def dots_arc(r=30, n=9, col='#1f4e6b', a0=-150, a1=-30, dr=2.2):
    return ''.join(circle(math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))) * r, math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))) * r, dr, col) for i in range(n))


def daisy_line(r=10, col='#1f4e6b', fill='#ffffff', n=8):
    pd = f'M0 0C{f(r*.3)} {f(-r*.3)} {f(r*.3)} {f(-r)} 0 {f(-r)}C{f(-r*.3)} {f(-r)} {f(-r*.3)} {f(-r*.3)} 0 0Z'
    return ''.join(g(path(pd, fill, col, max(.8, r / 9)), r=i * 360 / n) for i in range(n)) + circle(0, 0, r * .25, col)
