"""Pustaka ilustrasi untuk revisi 32 desain (22 Des 2026). Semua digambar dengan kode.
Satu motif bisa tampil dalam 4 gaya pena:
  ink  = isi warna + garis tegas (seperti White Rose)
  line = garis tipis, isi sewarna latar (seperti Fine Line Rose)
  riso = isi warna, garis dicetak bergeser (seperti Yellow Riso Flower)
  flat = isi warna, hanya garis detail tipis (seperti Boho & Cream / Indigo Bloom)
"""
import math, random

PEN = dict(mode='ink', ink='#161616', w=2.0, paper='#ffffff', part='all', off=(3.2, -2.6))
R = random.Random(1)


def n1(v):
    s = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def g(c, x=0, y=0, r=0, s=1):
    t = ''
    if x or y: t += f'translate({n1(x)} {n1(y)})'
    if r: t += f'rotate({n1(r)})'
    if s != 1: t += f'scale({s[0]:.3f} {s[1]:.3f})' if isinstance(s, tuple) else f'scale({s:.3f})'
    return f'<g transform="{t}">{c}</g>' if t else c


def pol(a, r):
    a = math.radians(a); return math.sin(a) * r, -math.cos(a) * r


def mix(a, b, t):
    f6 = lambda h: h if len(h) == 7 else '#' + ''.join(c * 2 for c in h[1:])
    a, b = f6(a), f6(b)
    return '#' + ''.join(f'{round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t):02x}' for i in (1, 3, 5))


def smooth(pts, close=True, k=.5):
    """Kurva Catmull-Rom melewati titik."""
    n = len(pts); d = f'M{n1(pts[0][0])} {n1(pts[0][1])}'
    for i in range(n if close else n - 1):
        p0, p1, p2, p3 = (pts[(i + j) % n] if close else pts[min(max(i + j, 0), n - 1)] for j in (-1, 0, 1, 2))
        a = (p1[0] + (p2[0] - p0[0]) * k / 5.2, p1[1] + (p2[1] - p0[1]) * k / 5.2)
        b = (p2[0] - (p3[0] - p1[0]) * k / 5.2, p2[1] - (p3[1] - p1[1]) * k / 5.2)
        d += f'C{n1(a[0])} {n1(a[1])} {n1(b[0])} {n1(b[1])} {n1(p2[0])} {n1(p2[1])}'
    return d + ('Z' if close else '')


def S(d, fill, w=1.0, line=True, op=None):
    """Bidang (isi + garis luar)."""
    m, p = PEN['mode'], PEN['part']
    o = f' opacity="{op}"' if op else ''
    st = f' stroke="{PEN["ink"]}" stroke-width="{n1(PEN["w"] * w)}" stroke-linejoin="round" stroke-linecap="round"' if line else ''
    if m == 'riso':
        if p == 'fill': return f'<path d="{d}" fill="{fill}"{o}/>'
        return f'<path d="{d}" fill="none"{st}/>' if line else ''
    if m == 'flat':
        e = f' stroke="{mix(fill, PEN["ink"], .22)}" stroke-width="{n1(max(.7, PEN["w"] * w * .5))}"' if line and fill[0] == '#' else ''
        return f'<path d="{d}" fill="{fill}"{e}{o}/>'
    if m == 'line': fill = PEN['paper']
    return f'<path d="{d}" fill="{fill}"{st}{o}/>'


def L(d, w=.6, col=None, op=None):
    """Garis detail."""
    if PEN['mode'] == 'riso' and PEN['part'] == 'fill' and col is None: return ''
    if PEN['mode'] == 'riso' and PEN['part'] == 'line' and col is not None: return ''
    o = f' opacity="{op}"' if op else ''
    c = PEN['ink'] if (col is None or PEN['mode'] == 'line') else col
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{n1(max(.7, PEN["w"] * w))}" stroke-linecap="round" stroke-linejoin="round"{o}/>'


def C(x, y, r, fill, w=1.0, line=True):
    return S(f'M{n1(x - r)} {n1(y)}a{n1(r)} {n1(r)} 0 1 0 {n1(2 * r)} 0a{n1(r)} {n1(r)} 0 1 0 {n1(-2 * r)} 0Z', fill, w, line)


def art(fn, *a, seed=1, **pen):
    """Gambar motif dengan gaya pena tertentu. riso = dua lintasan cetak."""
    old = dict(PEN); PEN.update(pen)
    try:
        R.seed(seed)
        if PEN['mode'] == 'riso2':  # bunga berlapis: siluet warna bergeser di bawah gambar bertinta
            PEN.update(mode='riso', part='fill'); s1 = fn(*a); R.seed(seed); PEN.update(mode='ink', part='all')
            return g(s1, -PEN['off'][0] * 1.3, -PEN['off'][1] * 1.6) + fn(*a)
        if PEN['mode'] == 'riso':
            PEN['part'] = 'fill'; s1 = fn(*a); R.seed(seed); PEN['part'] = 'line'
            s2 = fn(*a); return s1 + g(s2, *PEN['off'])
        PEN['part'] = 'all'
        return fn(*a)
    finally:
        PEN.clear(); PEN.update(old)


# ---------------------------------------------------------------- bunga
def petal(a, half, r0, r1, wav=.05, lip=True, fill='#fff', w=1.0, dip=.0):
    """Kelopak lebar: sudut tengah a, separuh lebar half, dari r0 ke r1, tepi bergelombang."""
    pts = [pol(a - half * .35, r0)]
    n = 7
    pts.append(pol(a - half * .95, r0 + (r1 - r0) * .45))
    for i in range(n):
        t = i / (n - 1) * 2 - 1
        rr = r1 * (1 - .13 * abs(t) ** 2.4 - dip * math.exp(-(t / .22) ** 2)) * (1 + R.uniform(-wav, wav))
        pts.append(pol(a + half * t, rr))
    pts += [pol(a + half * .95, r0 + (r1 - r0) * .45), pol(a + half * .35, r0)]
    s = S(smooth(pts, k=.9), fill, w)
    if lip:
        q = [pol(a + half * t, r1 * (.9 - .12 * abs(t) ** 2)) for t in (-.72, -.35, .05, .4, .74)]
        s += L(smooth(q, False, .9), .5)
    return s


def rose(r=60, cols=('#e9a9a0', '#d98276', '#c25f55', '#a8443f')):
    s = ''
    rot = R.uniform(0, 72)
    for k, (rad, n, half) in enumerate([(1, 5, 44), (.8, 5, 42), (.6, 4, 52), (.42, 3, 66)]):
        for i in range(n):
            s += petal(rot + i * 360 / n + k * 37 + R.uniform(-5, 5), half, r * .1, r * rad, .035, k < 3, cols[min(k, len(cols) - 1)], 1 - .08 * k)
    s += C(0, 0, r * .24, cols[-1], .85)
    sp = [pol(i * 38, r * .21 * (1 - i / 17)) for i in range(16)]
    return s + L(smooth(sp, False, .9), .7)


def peony(r=70, cols=('#f1d9c8', '#e7c2ab', '#d9a48a', '#c9876c'), heart='#e3b04a'):
    s = ''
    for k, (rad, n, half) in enumerate([(1, 7, 32), (.82, 7, 31), (.63, 6, 35), (.45, 5, 42)]):
        for i in range(n):
            s += petal(i * 360 / n + k * 27 + R.uniform(-4, 4), half, r * .1, r * rad, .06, True, cols[k], 1 - .08 * k, .06)
    for i in range(14):
        x, y = pol(i * 25.7, r * .17 * (1 + .25 * (i % 2)))
        s += L(f'M0 0L{n1(x)} {n1(y)}', .5) + C(x, y, r * .028, heart, .5)
    return s + C(0, 0, r * .07, heart, .7)


def wild(r=60, fill='#ffffff', shade='#d9dedb', heart='#f0d43a', n=5, hatch=True):
    """Mawar liar berkelopak lekuk dengan benang sari."""
    s = ''
    for i in range(n):
        a = i * 360 / n
        s += petal(a, 180 / n * 1.13, r * .06, r, .012, False, fill, 1.1, .1)
        q = [pol(a + 180 / n * t, r * .87 * (1 - .09 * abs(t) ** 2 - .1 * math.exp(-(t / .25) ** 2))) for t in (-.8, -.45, -.15, 0, .15, .45, .8)]
        s += L(smooth(q, False, .9), .55, shade if PEN['mode'] == 'flat' else None)
        if hatch:
            for t in (-.42, -.2, 0, .2, .42):
                x0, y0 = pol(a + 180 / n * t, r * .3); x1, y1 = pol(a + 180 / n * t * 1.25, r * (.56 - abs(t) * .28))
                s += L(f'M{n1(x0)} {n1(y0)}L{n1(x1)} {n1(y1)}', .42, shade if PEN['mode'] == 'flat' else None)
    for i in range(22):
        x, y = pol(i * 16.4, r * (.27 if i % 2 else .21))
        s += L(f'M0 0L{n1(x)} {n1(y)}', .4, heart if PEN['mode'] == 'flat' else None) + C(x, y, r * .026, heart, .45)
    return s + C(0, 0, r * .1, heart, .8)


def daisy(r=60, fill='#fff6e4', heart='#e39a2b', n=18, rows=2, heart2='#b9691a'):
    s = ''
    for k in range(rows):
        for i in range(n):
            a = i * 360 / n + k * 180 / n; rr = r * (1 - k * .16) * R.uniform(.94, 1.03); h = 360 / n * .47
            pts = [pol(a, r * .12), pol(a - h * .8, rr * .55), pol(a - h * .75, rr * .86), pol(a - h * .2, rr), pol(a + h * .3, rr * .985), pol(a + h * .8, rr * .84), pol(a + h * .8, rr * .55)]
            s += S(smooth(pts, k=.9), fill, .85)
            x0, y0 = pol(a, rr * .4); x1, y1 = pol(a + 1, rr * .78)
            s += L(f'M{n1(x0)} {n1(y0)}L{n1(x1)} {n1(y1)}', .4, heart if PEN['mode'] == 'flat' else None)
    s += C(0, 0, r * .27, heart, 1)
    for i in range(26):
        x, y = pol(i * 137.5, r * .24 * math.sqrt(i / 26)); s += C(x, y, r * .02, heart2, .3, False)
    return s


def lancepetal(l, w, fill, bend=0, veins=3, lw=1.0, tipcurl=0):
    pts = [(0, 0), (w * .55, -l * .2), (w * .98 + bend * .3, -l * .5), (w * .62 + bend * .75, -l * .8), (bend + tipcurl, -l), (-w * .62 + bend * .65, -l * .8), (-w * .98 + bend * .25, -l * .5), (-w * .55, -l * .2)]
    s = S(smooth(pts, k=.95), fill, lw)
    for i in range(veins):
        t = (i - (veins - 1) / 2) * .42
        s += L(f'M{n1(t * w * .5)} {n1(-l * .1)}Q{n1(t * w * 1.4 + bend * .2)} {n1(-l * .5)} {n1(bend * .8 + t * w * .5)} {n1(-l * (.86 if t == 0 else .72))}', .5)
    return s


def lily(r=80, fill='#ffffff', fill2='#f1f4f8', heart='#d98f2b', spot=None):
    s = ''
    for k in (0, 1):
        for i in range(3):
            a = i * 120 + (60 if k == 0 else 0)
            s += g(lancepetal(r * (1 if k else .97), r * (.29 if k else .22), fill if k else fill2, R.uniform(-8, 8) * r / 80, 3), r=a)
    if spot:
        for i in range(3):
            for j in range(7):
                x, y = pol(i * 120 + R.uniform(-9, 9), r * R.uniform(.26, .5)); s += C(x, y, r * .014, spot, .3, False)
    for i in range(6):
        x, y = pol(i * 60 + 18, r * .4); cx, cy = pol(i * 60 + 2, r * .24)
        s += L(f'M0 0Q{n1(cx)} {n1(cy)} {n1(x)} {n1(y)}', .7, heart if PEN['mode'] == 'flat' else None)
        s += g(S(f'M{n1(-r*.055)} 0Q0 {n1(-r*.05)} {n1(r*.055)} 0Q0 {n1(r*.035)} {n1(-r*.055)} 0Z', heart, .6), x, y, i * 60 + 18)
    return s + C(0, 0, r * .045, heart, .6)


def hibiscus(r=70, fill='#ffffff', shade='#e9b7ae', heart='#e3a53a'):
    s = ''
    for i in range(5):
        a = i * 72 + 12
        s += petal(a, 43, r * .05, r, .05, False, fill, 1)
        for t in (-.55, -.28, 0, .28, .55):
            x0, y0 = pol(a + t * 18, r * .16); x1, y1 = pol(a + t * 52, r * .74); cx, cy = pol(a + t * 28, r * .5)
            s += L(f'M{n1(x0)} {n1(y0)}Q{n1(cx)} {n1(cy)} {n1(x1)} {n1(y1)}', .42, shade if PEN['mode'] == 'flat' else None)
    s += C(0, 0, r * .15, shade, .6)
    x, y = r * .5, -r * .42
    s += S(smooth([(0, 0), (x * .5, y * .72), (x, y * 1.02), (x * 1.04, y * .9), (x * .56, y * .5)], k=.9), heart, .8)
    for i in range(12):
        t = .5 + i * .045; s += C(x * t + (r * .06 if i % 2 else -r * .045), y * t + (r * .035 if i % 2 else -r * .06), r * .028, heart, .5)
    return s


def tulip(r=50, fill='#e2543f', fill2='#c93f30'):
    s = S(smooth([(0, r * .1), (-r * .5, -r * .1), (-r * .62, -r * .7), (-r * .42, -r * 1.25), (-r * .1, -r * .8), (0, -r * .3)], k=.9), fill2)
    s += S(smooth([(0, r * .1), (r * .5, -r * .1), (r * .62, -r * .7), (r * .42, -r * 1.25), (r * .1, -r * .8), (0, -r * .3)], k=.9), fill2)
    s += S(smooth([(0, r * .14), (-r * .4, -r * .16), (-r * .37, -r * .75), (0, -r * 1.36), (r * .37, -r * .75), (r * .4, -r * .16)], k=.9), fill)
    for t in (-.5, 0, .5): s += L(f'M{n1(t*r*.3)} {n1(-r*.05)}Q{n1(t*r*.62)} {n1(-r*.6)} {n1(t*r*.3)} {n1(-r*(1.12 - abs(t)*.3))}', .5)
    return s


def anthurium(r=60, fill='#e4572e', spad='#f3c44f'):
    pts = [(0, r * .12), (r * .34, r * .34), (r * .82, r * .1), (r * .86, -r * .5), (r * .45, -r * 1.05), (0, -r * 1.5), (-r * .45, -r * 1.05), (-r * .86, -r * .5), (-r * .82, r * .1), (-r * .34, r * .34)]
    s = S(smooth(pts, k=.92), fill)
    for sd in (1, -1):
        for k, (x, y) in enumerate([(.62, .06), (.68, -.42), (.4, -.86)]):
            s += L(f'M0 {n1(-r*.02 - k*r*.1)}Q{n1(sd*x*r*.6)} {n1(y*r*.5 - k*r*.08)} {n1(sd*x*r)} {n1(y*r)}', .45)
    s += L(f'M0 0L0 {n1(-r*1.3)}', .5)
    s += g(S(smooth([(0, r * .06), (-r * .1, -r * .1), (-r * .09, -r * .6), (0, -r * .78), (r * .09, -r * .6), (r * .1, -r * .1)], k=.9), spad, .9), 0, 0, 16)
    for i in range(12):
        x, y = pol(16, r * (.05 + i * .056)); s += C(x + (r * .035 if i % 2 else -r * .035), y, r * .016, PEN['ink'], .3, False)
    return s


def bud(r=26, fill='#e9806e', leafc='#2f6b3a'):
    s = S(smooth([(0, 0), (-r * .52, -r * .35), (-r * .42, -r * 1.05), (0, -r * 1.5), (r * .42, -r * 1.05), (r * .52, -r * .35)], k=.9), fill)
    s += L(f'M{n1(-r*.14)} {n1(-r*1.3)}Q{n1(r*.36)} {n1(-r*.8)} {n1(-r*.04)} {n1(-r*.14)}', .6)
    for sd in (1, -1): s += S(smooth([(0, r * .16), (sd * r * .52, -r * .1), (sd * r * .62, -r * .78), (sd * r * .2, -r * .32)], k=.9), leafc, .85)
    return s


# ---------------------------------------------------------------- daun & ranting
def leaf(l=80, w=26, fill='#2f6b3a', vein='#8fb35a', bend=0, veins=5, serr=False):
    n = 9; lf, rt = [], []
    for i in range(1, n):
        t = i / n; ww = w * math.sin(math.pi * t ** .82) ** .85; x = bend * t * t
        k = (1.1 if i % 2 else .88) if serr else 1
        rt.append((x + ww * k, -l * t)); lf.append((x - ww * k, -l * t))
    s = S(smooth([(0, 0)] + rt + [(bend, -l)] + lf[::-1], k=.55 if serr else .95), fill)
    v = vein if PEN['mode'] in ('flat', 'ink') else None
    s += L(f'M0 {n1(l*.1)}Q{n1(bend*.12)} {n1(-l*.5)} {n1(bend*.94)} {n1(-l*.93)}', .6, v)
    for i in range(1, veins + 1):
        t = i / (veins + 1.4); ww = w * math.sin(math.pi * t ** .82) * .74; x = bend * t * t
        for sd in (1, -1): s += L(f'M{n1(x)} {n1(-l*t)}Q{n1(x+sd*ww*.55)} {n1(-l*(t+.03))} {n1(x+sd*ww)} {n1(-l*(t+.1))}', .42, v)
    return s


def stem(pts, w=1.6, col='#2f6b3a'):
    c = col if PEN['mode'] != 'line' else None
    return L(smooth(pts, False, .95), w, c)


def along(pts, t):
    """Titik & arah pada polyline kasar."""
    n = len(pts) - 1; i = min(int(t * n), n - 1); u = t * n - i
    a, b = pts[i], pts[i + 1]
    return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1])))


def branch(l=170, bend=30, n=6, ll=44, lw=13, fill='#2f6b3a', vein='#8fb35a', sw=1.4, ang=48, taper=.45, fill2=None, tip=True, berry=None):
    pts = [(bend * (t / 6) ** 2, -l * t / 6) for t in range(7)]
    s = stem(pts, sw, fill)
    for i in range(n):
        t = .2 + .74 * i / max(1, n - 1); x, y, a = along(pts, min(t, .99)); k = 1 - taper * t
        sd = 1 if i % 2 else -1
        for q in ((sd, -sd) if berry is None else (sd,)):
            s += g(leaf(ll * k, lw * k, fill2 if (fill2 and (i + (q > 0)) % 2) else fill, vein, q * 5 * k, 3), x, y, a + q * ang)
        if berry: 
            bx, by = pol(a - sd * 55, 14); s += L(f'M{n1(x)} {n1(y)}L{n1(x+bx)} {n1(y+by)}', .6) + C(x + bx, y + by, 4.2, berry, .7)
    if tip: x, y, a = along(pts, .999); s += g(leaf(ll * .6, lw * .55, fill, vein, 0, 3), x, y, a)
    return s


def euca(l=170, bend=30, n=7, r=17, fill='#8fa98a', vein='#5f7a5c', fill2='#a9bfa1'):
    pts = [(bend * (t / 6) ** 2, -l * t / 6) for t in range(7)]
    s = stem(pts, 1.2, vein)
    for i in range(n):
        t = .1 + .86 * i / (n - 1); x, y, a = along(pts, min(t, .99)); k = 1 - .5 * t
        for sd in (1, -1):
            q = [(0, 0), (r * .8 * k, -r * .5 * k), (r * .85 * k, -r * 1.35 * k), (0, -r * 1.8 * k), (-r * .85 * k, -r * 1.35 * k), (-r * .8 * k, -r * .5 * k)]
            s += g(S(smooth(q, k=.95), fill if (i + sd) % 2 else fill2, .85) + L(f'M0 0L0 {n1(-r*1.4*k)}', .4, vein if PEN['mode'] != 'line' else None), x, y, a + sd * 66)
    return s


def blade(l=170, w=11, bend=30, fill='#3f6e68'):
    """Helai panjang ala buket boho."""
    pts = [(0, 0), (w * .5 + bend * .02, -l * .2), (w + bend * .2, -l * .48), (w * .6 + bend * .6, -l * .78), (bend, -l), (-w * .35 + bend * .5, -l * .74), (-w * .8 + bend * .14, -l * .44), (-w * .45, -l * .18)]
    return S(smooth(pts, k=.95), fill) + (L(f'M0 0Q{n1(bend*.05)} {n1(-l*.5)} {n1(bend*.92)} {n1(-l*.94)}', .4) if PEN['mode'] != 'flat' else '')


def twig(l=150, bend=20, n=7, col='#d9a441', dot=None):
    pts = [(bend * (t / 6) ** 2, -l * t / 6) for t in range(7)]
    s = L(smooth(pts, False, .95), .8, col)
    for i in range(n):
        t = .35 + .6 * i / n; x, y, a = along(pts, t); sd = 1 if i % 2 else -1; q = l * .22 * (1.15 - t)
        ex, ey = pol(a + sd * 38, q); s += L(f'M{n1(x)} {n1(y)}Q{n1(x+ex*.3)} {n1(y+ey*.7)} {n1(x+ex)} {n1(y+ey)}', .6, col)
        if dot: s += C(x + ex, y + ey, 3.4, dot, .5)
    if dot: s += C(pts[-1][0], pts[-1][1], 3.6, dot, .5)
    return s


def pampas(l=220, w=26, bend=34, fill='#ecd9b8', dark='#c9a271'):
    pts = [(bend * (t / 8) ** 2, -l * t / 8) for t in range(9)]
    s = stem(pts, 1.2, dark)
    for lay, (c, k) in enumerate([(dark, 1), (fill, .86)]):
        for i in range(26):
            t = .36 + .62 * i / 26; x, y, a = along(pts, min(t, .99)); q = w * k * math.sin(math.pi * (t - .3) / .74) ** .6 * 1.6 + 5
            for sd in (1, -1):
                ex, ey = pol(a + sd * (30 + 6 * lay), q * R.uniform(.85, 1.15)); dx, dy = pol(a + sd * 70, q * .16)
                s += S(f'M{n1(x)} {n1(y)}Q{n1(x+ex*.3+dx)} {n1(y+ey*.55+dy)} {n1(x+ex)} {n1(y+ey)}Q{n1(x+ex*.55-dx)} {n1(y+ey*.4)} {n1(x)} {n1(y)}Z', c, .3, PEN['mode'] == 'line')
    return s


def monstera(r=90, fill='#2f6b4a', vein='#8fbf9a'):
    s = ''
    pts = []
    for sd in (1, -1):
        side = []
        for i in range(5):
            a0 = 158 - i * 31; rr = r * (1.02 + .16 * math.sin(i * .8))
            side += [pol(sd * (a0 + 8), rr * .97), pol(sd * (a0 - 7), rr * 1.02), pol(sd * (a0 - 13), rr * .8), pol(sd * (a0 - 16), rr * .47), pol(sd * (a0 - 20), rr * .8)]
        pts.append(side[:-3])
    P = [(0, r * .42)] + pts[0] + [(0, -r * 1.3)] + pts[1][::-1]
    s = S(smooth(P, k=.55), fill)
    v = vein if PEN['mode'] != 'line' else None
    s += L(f'M0 {n1(r*.62)}L0 {n1(-r*1.12)}', .8, v)
    for sd in (1, -1):
        for i in range(5):
            x, y = pol(sd * (158 - i * 31), r * .9); s += L(f'M0 {n1(r*(.3-i*.2))}Q{n1(x*.5)} {n1(y*.5+r*.1)} {n1(x)} {n1(y)}', .5, v)
    return s


def palm(l=170, bend=24, n=13, fill='#2f7a55', lw=6):
    pts = [(bend * (t / 6) ** 2, -l * t / 6) for t in range(7)]
    s = stem(pts, 1.4, fill)
    for i in range(n):
        t = .14 + .84 * i / (n - 1); x, y, a = along(pts, min(t, .99)); q = l * .42 * math.sin(math.pi * (t * .72 + .2))
        for sd in (1, -1): s += g(lancepetal(q, lw, fill, sd * -q * .12, 0, .7), x, y, a + sd * (58 - t * 18))
    return s


# ---------------------------------------------------------------- motif khas
def spiral(r, turns=2.3, w=1.0, col=None, ccw=False):
    n = int(turns * 12)
    return L(smooth([(math.cos(i / 12 * 2 * math.pi) * r * (1 - i / (n + 2)) * (-1 if ccw else 1), math.sin(i / 12 * 2 * math.pi) * r * (1 - i / (n + 2))) for i in range(n)], False, .98), w, col)


def cloud(w=220, bands=('#16305e', '#3f6bb0', '#8fb4e3', '#d5e4f6'), gold=None, curls=3):
    """Mega mendung: siluet awan bersusun mengecil + ikal."""
    base = [(-.5, .16), (-.56, .02), (-.47, -.12), (-.36, -.12), (-.34, -.27), (-.2, -.36), (-.07, -.28), (.02, -.41), (.18, -.44), (.28, -.31), (.38, -.29), (.45, -.16), (.55, -.1), (.55, .06), (.46, .15), (.3, .13), (.18, .2), (.0, .15), (-.16, .22), (-.32, .15)]
    s = ''
    for i, c in enumerate(bands):
        k = 1 - i * .15; pts = [(x * w * k, (y + .1) * w * k * .92 - w * .1) for x, y in base]
        s += S(smooth(pts, k=.98), c, 1 if i == 0 else .55, True)
    for (x, y, r, cc) in [(-.2, -.13, .085, False), (.13, -.18, .11, True), (.31, -.08, .06, False)][:curls]:
        s += g(spiral(w * r, 2.2, .9, gold, cc), x * w, y * w)
    return s


def scloud(w=200, fill='#fff', shade=None):
    """Awan ukiyo-e: bulatan bertumpuk dengan ikal dan ekor."""
    s = S(smooth([(-w * .78, w * .1), (-w * .45, w * .02), (0, w * .05), (w * .5, w * .02), (w * .82, w * .12), (w * .4, w * .16), (0, w * .15), (-w * .45, w * .17)], k=.95), shade or fill)
    for x, y, r in [(-.36, -.04, .13), (.38, -.05, .14), (-.17, -.13, .17), (.19, -.14, .19), (0, -.05, .16)]:
        s += C(x * w, y * w, r * w, fill) + g(spiral(r * w * .7, 2, .75, None, x > 0), x * w, y * w)
    return s


def seigaiha(W, H, r=34, cols=('#1f4f96', '#ffffff', '#6d9ad0', '#ffffff', '#1f4f96'), x0=0, y0=0):
    s = ''
    for j in range(int(H / (r * .5)) + 3):
        for i in range(int(W / (2 * r)) + 2):
            cx, cy = x0 + i * 2 * r + (r if j % 2 else 0), y0 + j * r * .5
            for k, c in enumerate(cols): s += f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(r*(1-k*.2))}" fill="{c}"/>'
    return s


def paisley(r=70, cols=('#f3e7d0', '#2ba3b5', '#12285a', '#d9a441'), dots='#ffffff'):
    base = [(0, .62), (.42, .5), (.62, .1), (.52, -.34), (.24, -.74), (.3, -1.12), (.62, -1.2), (.34, -1.42), (-.08, -1.22), (-.4, -.72), (-.6, -.2), (-.56, .28), (-.3, .56)]
    s = ''
    for i, k in enumerate((1, .8, .6)):
        s += S(smooth([(x * r * k + (1 - k) * r * .02, y * r * k + (1 - k) * r * .02) for x, y in base], k=.95), cols[i], 1 - .15 * i)
    q = [(x * r * .9, y * r * .9) for x, y in base]
    for i in range(30):
        x, y, _ = along(q + [q[0]], i / 30); s += C(x, y, r * .022, cols[2], .3, False)
    return s + g(daisy(r * .3, cols[0], cols[3], 9, 1), 0, r * .08) + C(-r * .02, -r * .42, r * .05, cols[3], .6) + C(r * .02, -r * .56, r * .035, cols[3], .5)


def balloon(r=40, fill='#6b3f8f', hi='#ffffff'):
    s = S(smooth([(0, r * 1.12), (-r * .56, r * .72), (-r * .96, 0), (-r * .72, -r * .78), (0, -r * 1.1), (r * .72, -r * .78), (r * .96, 0), (r * .56, r * .72)], k=.95), fill)
    s += S(f'M0 {n1(r*1.1)}L{n1(-r*.13)} {n1(r*1.28)}L{n1(r*.13)} {n1(r*1.28)}Z', fill, .8)
    return s + L(smooth([(-r * .62, -r * .12), (-r * .55, -r * .5), (-r * .28, -r * .8)], False, .9), 1.6, hi if PEN['mode'] != 'line' else None, .75)


def lemon(r=44, fill='#f4cf3a', shade='#d9a81e'):
    s = S(smooth([(0, r * .92), (-r * .5, r * .72), (-r * .84, r * .08), (-r * .6, -r * .62), (-r * .16, -r * .98), (0, -r * 1.22), (r * .16, -r * .98), (r * .6, -r * .62), (r * .84, r * .08), (r * .5, r * .72)], k=.95), fill)
    for i in range(16):
        x, y = pol(60 + i * 8, r * R.uniform(.35, .72)); s += C(x, y, r * .02, shade, .3, False)
    return s + L(smooth([(r * .55, r * .3), (r * .3, r * .62), (0, r * .72)], False, .9), .6)


def lemonslice(r=34, fill='#f9e27a', rind='#f0c52a'):
    s = C(0, 0, r, rind) + C(0, 0, r * .87, '#fffbe6', .4)
    for i in range(9): s += g(S(smooth([(0, -r * .1), (r * .2, -r * .55), (r * .17, -r * .76), (-r * .17, -r * .76), (-r * .2, -r * .55)], k=.8), fill, .5), r=i * 40)
    return s


def janur(r=80, fill='#efe0b4', shade='#d2b773', n=19, spread=300):
    s = ''
    for i in range(n):
        a = -spread / 2 + i * spread / (n - 1); s += g(lancepetal(r * (1 if i % 2 else .84), r * .085, fill if i % 2 else shade, 0, 1, .8), r=a)
    return s


def rings(r=60, col='#1c1c1c', w=2.2):
    def ring(x, rx): return L(f'M{n1(x-rx)} 0a{n1(rx)} {n1(r)} 0 1 0 {n1(2*rx)} 0a{n1(rx)} {n1(r)} 0 1 0 {n1(-2*rx)} 0', w, col)
    s = ring(-r * .42, r * .92) + ring(-r * .42, r * .8) + ring(r * .55, r * .92) + ring(r * .55, r * .8)
    return s + g(L('M-13 0L-7 -9H7L13 0L0 15ZM-13 0H13M-5 0L0 15L5 0L0 -9Z', w * .7, col), -r * .42, -r * 1.2, 0, r / 60)


def blob(r, seed=1, n=7, j=.16, sx=1, sy=1):
    q = random.Random(seed)
    return smooth([(pol(i * 360 / n, r * q.uniform(1 - j, 1 + j))[0] * sx, pol(i * 360 / n, r)[1] * sy * q.uniform(1 - j, 1 + j)) for i in range(n)], k=.98)


def fill(d, c, op=None): return f'<path d="{d}" fill="{c}"' + (f' opacity="{op}"' if op else '') + '/>'
