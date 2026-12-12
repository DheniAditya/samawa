"""Motif vektor tambahan untuk batch undangan lengkap (12 Des 2026).
Semua digambar ulang dengan kode; gambar referensi hanya inspirasi gaya & warna."""
import math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'patterns'))
from motifs import f, g, path, circle, petal_d  # noqa: E402


# ---------- daisy padang (gaya datar, kelopak putih, putik kuning) ----------
def field_daisy(r=26, tilt=0.0, petal='#ffffff', shade='#dfe6f2', center='#f2b21c', center2='#d98f0c', n=16):
    """Daisy tampak depan/miring. tilt 0 = tampak depan, 0.6 = miring (elips)."""
    sy = 1 - tilt * .62
    out = []
    for i in range(n):
        a = i * 360 / n + random.uniform(-4, 4)
        rr = r * random.uniform(.88, 1.04)
        d = f'M0 {f(-r*.18)}C{f(r*.16)} {f(-r*.32)} {f(r*.13)} {f(-rr*.92)} 0 {f(-rr)}C{f(-r*.13)} {f(-rr*.92)} {f(-r*.16)} {f(-r*.32)} 0 {f(-r*.18)}Z'
        col = shade if (i % 3 == 0) else petal
        out.append(g(path(d, col), r=a))
    body = g(''.join(out), s=(1, sy))
    body += f'<ellipse cx="0" cy="{f(r*.04)}" rx="{f(r*.36)}" ry="{f(r*.36*sy+r*.04)}" fill="{center}"/>'
    body += f'<ellipse cx="{f(-r*.08)}" cy="{f(r*.1)}" rx="{f(r*.2)}" ry="{f(r*.16*sy+r*.03)}" fill="{center2}" opacity=".55"/>'
    return body


def cup_daisy(r=24, petal='#ffffff', shade='#d9e2f0', center='#f2b21c'):
    """Daisy tampak samping (kelopak membentuk mangkuk)."""
    out = []
    for i in range(9):
        a = -80 + i * 20
        rr = r * (1 - abs(a) / 400)
        d = f'M0 0C{f(r*.12)} {f(-rr*.3)} {f(r*.1)} {f(-rr*.9)} 0 {f(-rr)}C{f(-r*.1)} {f(-rr*.9)} {f(-r*.12)} {f(-rr*.3)} 0 0Z'
        out.append(g(path(d, shade if i in (0, 8) else petal), r=a))
    s = g(''.join(out), s=(1, .62))
    s += f'<ellipse cx="0" cy="{f(-r*.16)}" rx="{f(r*.42)}" ry="{f(r*.14)}" fill="{center}"/>'
    s += path(f'M{f(-r*.5)} {f(r*.02)}Q0 {f(r*.24)} {f(r*.5)} {f(r*.02)}', '#ffffff', None)
    return s


def bud(r=7, fill='#f2b21c', hi='#ffd25e'):
    return circle(0, 0, r, fill) + circle(-r * .3, -r * .32, r * .38, hi, op=.7)


def stem_to(x0, y0, x1, y1, col='#13244f', sw=1.6, bend=0.18):
    mx, my = (x0 + x1) / 2 + (y1 - y0) * bend, (y0 + y1) / 2
    return path(f'M{f(x0)} {f(y0)}Q{f(mx)} {f(my)} {f(x1)} {f(y1)}', 'none', col, sw)


def daisy_stalk(h=180, r=24, kind='face', lean=10, col='#13244f', buds=2, rnd=None, pal=None):
    """Satu tangkai daisy dari (0,0) ke atas, bunga di ujung + kuncup kecil. Pangkal di (0,0)."""
    rnd = rnd or random
    pal = pal or {}
    x1, y1 = lean, -h
    s = stem_to(0, 0, x1, y1, col, max(1.2, r * .07))
    for k in range(buds):
        t = rnd.uniform(.35, .7)
        bx, by = x1 * t, y1 * t
        ex, ey = bx + rnd.choice([-1, 1]) * rnd.uniform(14, 30), by - rnd.uniform(24, 46)
        s += stem_to(bx, by, ex, ey, col, max(1, r * .05), .1) + g(bud(r * .3, pal.get('bud', '#f2b21c'), pal.get('bud_hi', '#ffd25e')), ex, ey)
    fl = field_daisy(r, rnd.uniform(.1, .5), pal.get('petal', '#fff'), pal.get('shade', '#dfe6f2'), pal.get('center', '#f2b21c'), pal.get('center2', '#d98f0c')) if kind == 'face' \
        else cup_daisy(r, pal.get('petal', '#fff'), pal.get('shade', '#dfe6f2'), pal.get('center', '#f2b21c'))
    return s + g(fl, x1, y1)


def daisy_meadow(rnd, W, H, y0, density=1.0, pal=None, col='#13244f', hmin=.25, hmax=.72, rmin=14, rmax=28):
    """Padang daisy tumbuh dari bawah (y0 = garis tanah)."""
    out = []
    n = int(W / 22 * density)
    items = []
    for i in range(n):
        x = rnd.uniform(-20, W + 20)
        h = rnd.uniform(hmin, hmax) * H
        items.append((h, x))
    items.sort(reverse=True)  # yang tinggi digambar dulu (di belakang)
    for h, x in items:
        r = rmin + (rmax - rmin) * rnd.random()
        out.append(g(daisy_stalk(h, r, 'face' if rnd.random() < .78 else 'cup', rnd.uniform(-26, 26), col, rnd.randint(0, 2), rnd, pal), x, y0))
    # kuncup bebas
    for i in range(int(n * .5)):
        x = rnd.uniform(0, W); h = rnd.uniform(hmin * .8, hmax * .9) * H
        out.append(stem_to(x, y0, x + rnd.uniform(-20, 20), y0 - h, col, 1.1) + g(bud(rnd.uniform(5, 8), (pal or {}).get('bud', '#f2b21c'), (pal or {}).get('bud_hi', '#ffd25e')), x + rnd.uniform(-20, 20) * 0, y0 - h))
    return ''.join(out)


# ---------- daisy besar (gaya lukisan datar, kelopak berlapis dengan bayangan biru) ----------
def big_daisy(r=90, petal='#ffffff', shade='#c9dcf3', shade2='#a9c4e8', center='#f0b429', center2='#d8921a', n=22, tilt=0.0):
    sy = 1 - tilt * .5
    back, front = [], []
    for i in range(n):
        a = i * 360 / n + random.uniform(-5, 5)
        rr = r * random.uniform(.86, 1.04)
        w = r * random.uniform(.13, .17)
        d = f'M0 {f(-r*.2)}C{f(w)} {f(-r*.36)} {f(w*1.1)} {f(-rr*.86)} {f(w*.15)} {f(-rr)}L{f(-w*.15)} {f(-rr)}C{f(-w*1.1)} {f(-rr*.86)} {f(-w)} {f(-r*.36)} 0 {f(-r*.2)}Z'
        back.append(g(path(d, shade2), r=a + 360 / n / 2, s=.96))
        p = path(d, petal) + path(f'M{f(w*.1)} {f(-r*.3)}C{f(w*.7)} {f(-r*.5)} {f(w*.6)} {f(-rr*.8)} {f(w*.1)} {f(-rr*.95)}', shade, None, op=.9)
        front.append(g(p, r=a))
    s = g(''.join(back) + ''.join(front), s=(1, sy))
    s += f'<ellipse rx="{f(r*.3)}" ry="{f(r*.3*sy)}" fill="{center}"/>'
    s += f'<ellipse cx="{f(r*.06)}" cy="{f(r*.07)}" rx="{f(r*.2)}" ry="{f(r*.17*sy)}" fill="{center2}" opacity=".5"/>'
    s += f'<ellipse cx="{f(-r*.09)}" cy="{f(-r*.09)}" rx="{f(r*.1)}" ry="{f(r*.07*sy)}" fill="#ffd96a" opacity=".6"/>'
    return s


def daisy_stem(h, col='#2f6b3e', col2='#1f4d2c', sw=7, bend=.12):
    return path(f'M0 0Q{f(h*bend)} {f(-h*.5)} {f(h*bend*.3)} {f(-h)}', 'none', col, sw) + \
        path(f'M{f(sw*.25)} 0Q{f(h*bend+sw*.25)} {f(-h*.5)} {f(h*bend*.3+sw*.25)} {f(-h)}', 'none', col2, sw * .35, op=.6)


def daisy_bouquet(rnd, n=5, R=80, spread=150, h=260, pal=None):
    """Sekelompok daisy besar bertangkai, pangkal di (0,0) mengarah ke atas."""
    pal = pal or {}
    out = []
    for i in range(n):
        a = math.radians(-90 + (i - (n - 1) / 2) * spread / max(1, n - 1) + rnd.uniform(-8, 8))
        L = h * rnd.uniform(.7, 1.05)
        x, y = math.cos(a) * L, math.sin(a) * L
        out.append((y, x, L))
    out.sort()
    s = ''
    for y, x, L in out:
        s += path(f'M0 0Q{f(x*.2)} {f(y*.5)} {f(x)} {f(y)}', 'none', pal.get('stem', '#2f6b3e'), 6)
    for y, x, L in out:
        s += g(big_daisy(R * rnd.uniform(.75, 1.05), pal.get('petal', '#fff'), pal.get('shade', '#c9dcf3'), pal.get('shade2', '#a9c4e8'),
                         pal.get('center', '#f0b429'), pal.get('center2', '#d8921a'), tilt=rnd.uniform(0, .35)), x, y, rnd.uniform(-20, 20))
    return s


# ---------- bunga lima kelopak merah-pink + daun teal ----------
def blossom5(r=40, fill='#d7262b', center='#a3121a', stamen='#ffffff', n=5, notch=True):
    out = []
    for i in range(n):
        a = i * 360 / n
        d = petal_d(r, r * .62, 'heart' if notch else 'round')
        out.append(g(path(d, fill), r=a))
    s = ''.join(out)
    s += circle(0, 0, r * .2, center)
    for i in range(14):  # benang sari
        a = i * 2 * math.pi / 14
        s += path(f'M{f(math.cos(a)*r*.1)} {f(math.sin(a)*r*.1)}L{f(math.cos(a)*r*.32)} {f(math.sin(a)*r*.32)}', 'none', center, max(.8, r * .03))
    for i in range(9):
        a = i * 2 * math.pi / 9 + .2
        s += circle(math.cos(a) * r * .14, math.sin(a) * r * .14, max(1, r * .045), stamen)
    return s


def teal_leaf_branch(l=110, col='#2f4a4a', stem='#2f4a4a', pairs=2):
    s = path(f'M0 0Q{f(l*.08)} {f(-l*.5)} 0 {f(-l)}', 'none', stem, 1.6)
    for k in range(pairs):
        t = .35 + k * .3
        for side in (-1, 1):
            lf = path(f'M0 0C{f(l*.12)} {f(-l*.08)} {f(l*.3)} {f(-l*.1)} {f(l*.42)} 0C{f(l*.3)} {f(l*.1)} {f(l*.12)} {f(l*.08)} 0 0Z', col)
            s += g(lf, 0, -l * t, -35 if side > 0 else -145)
    s += g(path(f'M0 0C{f(l*.12)} {f(-l*.08)} {f(l*.28)} {f(-l*.1)} {f(l*.38)} 0C{f(l*.28)} {f(l*.1)} {f(l*.12)} {f(l*.08)} 0 0Z', col), 0, -l, -90)
    return s


def grey_sprig(l=110, col='#8aa09a', n=7):
    s = path(f'M0 0Q{f(-l*.06)} {f(-l*.5)} {f(l*.04)} {f(-l)}', 'none', col, 1.3)
    for i in range(n):
        t = .2 + i * .78 / n
        for side in (-1, 1):
            ll = l * .22 * (1 - t * .5)
            s += g(path(f'M0 0C{f(ll*.35)} {f(-ll*.12)} {f(ll*.75)} {f(-ll*.12)} {f(ll)} 0C{f(ll*.75)} {f(ll*.1)} {f(ll*.35)} {f(ll*.1)} 0 0Z', col), 0, -l * t, -60 if side > 0 else -120)
    return s


def berry_sprig(l=70, col='#d7262b', stem='#8a3a3a'):
    s = path(f'M0 0Q{f(l*.1)} {f(-l*.5)} 0 {f(-l)}', 'none', stem, 1.1)
    for i, t in enumerate([.45, .62, .78, .9, 1.0]):
        dx = (-1) ** i * l * .16
        s += path(f'M{f(l*.02)} {f(-l*t*.9)}L{f(dx)} {f(-l*t)}', 'none', stem, .9) + circle(dx, -l * t, l * .055, col)
    return s


# ---------- bunga retro ungu ----------
def retro_flower(r=50, fill='#3a2470', n=10, center='#f4ecdc', ring=None, rays=None, kind='lance'):
    out = []
    for i in range(n):
        a = i * 360 / n
        out.append(g(path(petal_d(r, r * (.42 if kind == 'lance' else .55) * 8 / n * 1.25, kind), fill), r=a))
    s = ''.join(out)
    cr = r * .16
    s += circle(0, 0, cr, center)
    if ring:
        s += circle(0, 0, cr * .55, ring)
    if rays:
        k = 20
        for i in range(k):
            a = i * 2 * math.pi / k
            s += path(f'M{f(math.cos(a)*cr*1.3)} {f(math.sin(a)*cr*1.3)}L{f(math.cos(a)*r*.55)} {f(math.sin(a)*r*.55)}', 'none', rays, max(.7, r * .018))
    return s


def starburst(r=30, col='#3a2470', k=18):
    s = ''
    for i in range(k):
        a = i * 2 * math.pi / k
        s += path(f'M{f(math.cos(a)*r*.25)} {f(math.sin(a)*r*.25)}L{f(math.cos(a)*r)} {f(math.sin(a)*r)}', 'none', col, 1.1)
    return s + circle(0, 0, r * .12, col)
