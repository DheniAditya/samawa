"""Motif vektor original untuk template undangan (digambar dengan kode, terinspirasi gaya, bukan salinan)."""
import math, random

def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)

def g(content, x=0, y=0, r=0, s=1, extra=''):
    t = f'translate({f(float(x))} {f(float(y))})'
    if r: t += f' rotate({f(float(r))})'
    if s != 1: t += f' scale({f(float(s))})' if not isinstance(s, tuple) else f' scale({f(float(s[0]))} {f(float(s[1]))})'
    return f'<g transform="{t}"{extra}>{content}</g>'

def path(d, fill='none', stroke=None, sw=1, op=None, cap='round'):
    a = f'<path d="{d}" fill="{fill}"'
    if stroke: a += f' stroke="{stroke}" stroke-width="{f(float(sw))}" stroke-linecap="{cap}" stroke-linejoin="round"'
    if op is not None: a += f' opacity="{op}"'
    return a + '/>'

def circle(cx, cy, r, fill='none', stroke=None, sw=1, op=None):
    a = f'<circle cx="{f(float(cx))}" cy="{f(float(cy))}" r="{f(float(r))}" fill="{fill}"'
    if stroke: a += f' stroke="{stroke}" stroke-width="{f(float(sw))}"'
    if op is not None: a += f' opacity="{op}"'
    return a + '/>'

# ---------- bunga ----------
def petal_d(r, w, kind):
    if kind == 'pointed':
        return f'M0 0C{f(w)} {f(-r*.3)} {f(w*.85)} {f(-r*.78)} 0 {f(-r)}C{f(-w*.85)} {f(-r*.78)} {f(-w)} {f(-r*.3)} 0 0Z'
    if kind == 'round':
        return f'M0 0C{f(w*1.15)} {f(-r*.15)} {f(w*1.2)} {f(-r*.95)} 0 {f(-r)}C{f(-w*1.2)} {f(-r*.95)} {f(-w*1.15)} {f(-r*.15)} 0 0Z'
    if kind == 'lance':
        return f'M0 0C{f(w*.7)} {f(-r*.35)} {f(w*.5)} {f(-r*.8)} 0 {f(-r)}C{f(-w*.5)} {f(-r*.8)} {f(-w*.7)} {f(-r*.35)} 0 0Z'
    if kind == 'heart':  # ujung berlekuk
        return (f'M0 0C{f(w*1.2)} {f(-r*.2)} {f(w*1.25)} {f(-r*.9)} {f(w*.45)} {f(-r)}'
                f'C{f(w*.15)} {f(-r*1.02)} 0 {f(-r*.9)} 0 {f(-r*.86)}C0 {f(-r*.9)} {f(-w*.15)} {f(-r*1.02)} {f(-w*.45)} {f(-r)}'
                f'C{f(-w*1.25)} {f(-r*.9)} {f(-w*1.2)} {f(-r*.2)} 0 0Z')
    raise ValueError(kind)

def flower(r=60, n=8, kind='pointed', fill='#e86', stroke=None, sw=2, center='#333', cr=None,
           inner=None, inner_scale=.6, vein=None, dots=None, rot=0, w=None, layers=1):
    w = w or r * (math.pi / n) * .95
    out = []
    for L in range(layers):
        sc = 1 - L * .28
        off = (180 / n) * L
        col = fill if L == 0 else (inner or fill)
        for i in range(n):
            a = rot + off + i * 360 / n
            p = path(petal_d(r * sc, w * sc, kind), col, stroke, sw)
            if vein:
                p += path(f'M0 {f(-r*sc*.12)}L0 {f(-r*sc*.78)}', 'none', vein, max(1, sw * .7))
            out.append(g(p, r=a))
    if inner and layers == 1:
        for i in range(n):
            a = rot + i * 360 / n
            out.append(g(path(petal_d(r * inner_scale, w * inner_scale * .8, kind), inner), r=a))
    cr = cr if cr is not None else r * .2
    out.append(circle(0, 0, cr, center, stroke, sw))
    if dots:
        k = max(8, int(cr * .9))
        for i in range(k):
            a = i * 2 * math.pi / k
            out.append(circle(math.cos(a) * cr * 1.35, math.sin(a) * cr * 1.35, max(1.2, cr * .12), dots))
    return ''.join(out)

def daisy(r=60, n=20, fill='#f6e2c8', stroke='#2b2b2b', center='#d9822b', center2='#a95314', sw=1.4):
    out = []
    for i in range(n):
        a = i * 360 / n + random.uniform(-3, 3)
        rr = r * random.uniform(.92, 1.05)
        p = f'M0 {f(-r*.2)}C{f(r*.11)} {f(-r*.3)} {f(r*.1)} {f(-rr*.9)} 0 {f(-rr)}C{f(-r*.1)} {f(-rr*.9)} {f(-r*.11)} {f(-r*.3)} 0 {f(-r*.2)}Z'
        o = path(p, fill, stroke, sw)
        o += path(f'M0 {f(-r*.42)}L0 {f(-rr*.72)}', 'none', center, sw * 1.6, op=.55)
        out.append(g(o, r=a))
    out.append(circle(0, 0, r * .36, center))
    for i in range(int(r * .9)):
        a = random.uniform(0, 2 * math.pi); d = random.uniform(0, r * .32)
        out.append(circle(math.cos(a) * d, math.sin(a) * d, r * .045, center2))
    return ''.join(out)

def peony(r=70, cols=('#d6457a', '#b02a5e', '#f08bb0'), stroke='#ffffff', sw=1.6):
    out = []
    for L, (sc, col) in enumerate([(1, cols[0]), (.78, cols[1]), (.56, cols[0]), (.36, cols[2])]):
        n = 7 - (L > 1)
        for i in range(n):
            a = i * 360 / n + L * 23
            out.append(g(path(petal_d(r * sc, r * sc * .55, 'heart'), col, stroke, sw), r=a))
    out.append(circle(0, 0, r * .14, '#f7c948'))
    return ''.join(out)

def dahlia(r=60, cols=('#2fb3a6', '#1d8d83'), stroke='#ffffff', center='#e3a21a'):
    out = []
    for L in range(4):
        sc = 1 - L * .22; n = 16 - L * 2
        for i in range(n):
            a = i * 360 / n + L * 9
            out.append(g(path(petal_d(r * sc, r * sc * .2, 'round'), cols[L % 2], stroke, 1.2), r=a))
    out.append(circle(0, 0, r * .16, center, stroke, 1.2))
    return ''.join(out)

# ---------- daun ----------
def leaf(l=100, w=30, fill='#4a7', vein='#2a5', sw=1.6, veins=6, half=None, stroke=None, curve=0):
    c = curve * l
    d = f'M0 0C{f(w+c)} {f(-l*.25)} {f(w*.9+c)} {f(-l*.75)} {f(c*.6)} {f(-l)}C{f(-w*.9+c)} {f(-l*.75)} {f(-w+c)} {f(-l*.25)} 0 0Z'
    out = path(d, fill, stroke, sw)
    if half:
        dh = f'M0 0C{f(w+c)} {f(-l*.25)} {f(w*.9+c)} {f(-l*.75)} {f(c*.6)} {f(-l)}Q{f(c*.5)} {f(-l*.5)} 0 0Z'
        out += path(dh, half)
    if vein:
        out += path(f'M0 {f(l*.08)}Q{f(c*.4)} {f(-l*.5)} {f(c*.6)} {f(-l*.97)}', 'none', vein, sw)
        for i in range(1, veins + 1):
            y = -l * i / (veins + 1.3)
            xo = c * (i / veins) * .5
            ww = w * math.sin(math.pi * i / (veins + 1.3)) * .82
            out += path(f'M{f(xo)} {f(y)}Q{f(xo+ww*.5)} {f(y-l*.04)} {f(xo+ww)} {f(y-l*.11)}', 'none', vein, sw * .8)
            out += path(f'M{f(xo)} {f(y)}Q{f(xo-ww*.5)} {f(y-l*.04)} {f(xo-ww)} {f(y-l*.11)}', 'none', vein, sw * .8)
    return out

_mid = [0]
def monstera(r=110, fill='#3f8f6e', vein='#2b6e52', bg='#fff', slits=6):
    _mid[0] += 1; mid = f'mm{_mid[0]}'
    d = f'M0 0C{f(r*.9)} {f(-r*.05)} {f(r*1.05)} {f(-r*.9)} {f(r*.1)} {f(-r*1.25)}C{f(-r*.2)} {f(-r*1.35)} {f(-r*.35)} {f(-r*1.0)} {f(-r*.2)} {f(-r*1.05)}C{f(-r*1.05)} {f(-r*.85)} {f(-r*.85)} {f(-r*.05)} 0 0Z'
    cuts = ''
    for side in (1, -1):
        for i in range(slits // 2):
            y = -r * (.25 + i * .28)
            cuts += path(f'M{f(side*r*.16)} {f(y)}L{f(side*r*1.3)} {f(y-r*.2)}L{f(side*r*1.3)} {f(y-r*.07)}Z', '#000')
    m = f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="{f(-r*1.4)}" y="{f(-r*1.5)}" width="{f(r*2.8)}" height="{f(r*1.7)}"><rect x="{f(-r*1.4)}" y="{f(-r*1.5)}" width="{f(r*2.8)}" height="{f(r*1.7)}" fill="#fff"/>{cuts}</mask>'
    body = path(d, fill) + path(f'M0 0Q{f(r*.05)} {f(-r*.6)} {f(-r*.1)} {f(-r*1.15)}', 'none', vein, 2.2)
    for side in (1, -1):
        for i in range(slits // 2):
            y = -r * (.25 + i * .28)
            body += path(f'M{f(side*r*.02)} {f(y+r*.02)}Q{f(side*r*.4)} {f(y+r*.03)} {f(side*r*.75)} {f(y+r*.12)}', 'none', vein, 1.4)
    return m + f'<g mask="url(#{mid})">{body}</g>'

def palm(r=110, fill='#2f8c6d', vein='#1f6a50', n=13, spread=150):
    out = []
    for i in range(n):
        a = -spread / 2 + i * spread / (n - 1)
        out.append(g(path(petal_d(r, r * .07, 'lance'), fill) + path(f'M0 0L0 {f(-r*.95)}', 'none', vein, 1.1), r=a))
    return ''.join(out)

def fern(l=150, fill='#3b8', n=11, curve=.25, lw=None):
    out = [path(f'M0 0Q{f(l*curve)} {f(-l*.5)} 0 {f(-l)}', 'none', fill, 2.2)]
    lw = lw or l * .16
    for i in range(1, n + 1):
        t = i / (n + 1)
        y = -l * t; x = l * curve * 2 * t * (1 - t)
        ll = lw * (1 - t * .55)
        out.append(g(leaf(ll, ll * .32, fill), x, y, 62))
        out.append(g(leaf(ll, ll * .32, fill), x, y, -62))
    out.append(g(leaf(lw * .5, lw * .2, fill), 0, -l))
    return ''.join(out)

def sprig(l=90, fill='#c97', n=5, berry=None):
    out = [path(f'M0 0Q{f(l*.15)} {f(-l*.5)} 0 {f(-l)}', 'none', fill, 1.8)]
    for i in range(n):
        t = (i + 1) / (n + 1); y = -l * t
        side = 1 if i % 2 else -1
        if berry:
            out.append(circle(side * l * .1, y, l * .055, berry))
        else:
            out.append(g(leaf(l * .26, l * .1, fill), 0, y, side * 45))
    return ''.join(out)

# ---------- awan mega mendung ----------
def cloud(w=220, h=90, bands=('#123', '#456', '#89a'), fill='#cde', curl='#c9a227', seed=1, bw=7):
    rnd = random.Random(seed)
    circs = []
    n = max(4, int(w / 45))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n
        rr = h * rnd.uniform(.42, .62) * (1 - abs(x) / w * .6)
        circs.append((x, -rr * .55 + rnd.uniform(-8, 8), rr))
    circs.append((-w * .3, 0, h * .3)); circs.append((w * .3, 0, h * .3))
    out = []
    nb = len(bands)
    for k, col in enumerate(bands):
        width = bw * (nb - k) * 2
        out.append(''.join(circle(x, y, r, col, col, width) for x, y, r in circs))
    out.append(''.join(circle(x, y, r, fill) for x, y, r in circs))
    # ekor bergelombang
    out.append(path(f'M{f(-w*.5)} {f(h*.18)}Q{f(-w*.75)} {f(h*.32)} {f(-w*.95)} {f(h*.15)}', 'none', bands[0], bw * 1.6))
    # spiral
    x, y, r = max(circs, key=lambda c: c[2])
    sp = []
    for i in range(46):
        t = i / 45 * 3.2 * math.pi
        rad = r * .78 * (1 - i / 50)
        sp.append(f'{f(x+math.cos(t)*rad)} {f(y+math.sin(t)*rad)}')
    out.append(path('M' + 'L'.join(sp), 'none', curl, bw * .55))
    return ''.join(out)

def swirl_cloud(w=200, h=80, fill='#fff', line='#e88', seed=2):
    rnd = random.Random(seed)
    out = []
    n = max(3, int(w / 55))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; r = h * rnd.uniform(.4, .55)
        out.append(circle(x, -r * .4, r, fill))
        sp = []
        for j in range(30):
            t = j / 29 * 2.6 * math.pi; rad = r * .8 * (1 - j / 32)
            sp.append(f'{f(x+math.cos(t)*rad)} {f(-r*.4+math.sin(t)*rad)}')
        out.append(path('M' + 'L'.join(sp), 'none', line, 2.2))
    out.append(path(f'M{f(-w*.5)} 0Q{f(-w*.7)} {f(h*.25)} {f(-w*.85)} {f(h*.05)}', 'none', fill, h * .16))
    return ''.join(out)

# ---------- batik ----------
def parang_band(L=900, w=60, cols=('#e3a83f', '#1b120d', '#c7782b'), step=70):
    """pita zigzag diagonal (sumbu x)."""
    out = []
    pts = []
    for i in range(int(L / step) + 2):
        pts.append(f'{f(i*step - L/2)} {f((-1)**i * w*.5)}')
    d = 'M' + 'L'.join(pts)
    for k, col in enumerate(cols):
        out.append(path(d, 'none', col, w * (1 - k * .32), cap='butt'))
    return ''.join(out)

def kawung(s=40, fill='#e3a83f', stroke='#1b120d', dot='#1b120d'):
    out = []
    for a in (0, 90, 180, 270):
        out.append(g(f'<ellipse cx="0" cy="{f(-s*.5)}" rx="{f(s*.3)}" ry="{f(s*.48)}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>' + circle(0, -s * .55, s * .07, dot), r=a + 45))
    out.append(circle(0, 0, s * .08, dot))
    return ''.join(out)

def gunungan(h=300, fill='#1b120d', line='#e3a83f'):
    """bentuk daun/gunungan bergaya, isi sulur."""
    d = f'M0 {f(-h)}C{f(h*.22)} {f(-h*.82)} {f(h*.42)} {f(-h*.45)} {f(h*.38)} {f(-h*.12)}L{f(h*.32)} 0L{f(-h*.32)} 0L{f(-h*.38)} {f(-h*.12)}C{f(-h*.42)} {f(-h*.45)} {f(-h*.22)} {f(-h*.82)} 0 {f(-h)}Z'
    out = path(d, fill, line, 3)
    out += path(d, 'none', line, 1.2, op=.6).replace('d="', 'transform="scale(.9) translate(0 -8)" d="')
    for i in range(6):
        y = -h * (.18 + i * .12); sc = h * (.09 + .02 * math.sin(i))
        for sd in (1, -1):
            out += path(f'M0 {f(y)}C{f(sd*sc)} {f(y-sc*.4)} {f(sd*sc*1.6)} {f(y+sc*.3)} {f(sd*sc*.9)} {f(y+sc*.7)}', 'none', line, 2)
            out += circle(sd * sc * .9, y + sc * .7, 2.6, line)
    out += path(f'M0 {f(-h*.08)}L0 {f(-h*.9)}', 'none', line, 2)
    return out

def batik_dots(w=120, h=120, col='#e3a83f', step=12, r=1.6):
    return ''.join(circle(x, y, r, col) for y in range(0, h, step) for x in range(0, w, step))

# ---------- lain ----------
def paisley(s=100, fill='#e9e3d4', line='#2b3d6b', acc='#4cb5c9', gold='#c39a5a'):
    d = f'M0 0C{f(s*.55)} {f(-s*.05)} {f(s*.62)} {f(-s*.7)} {f(s*.2)} {f(-s*1.15)}C{f(s*.05)} {f(-s*1.3)} {f(-s*.18)} {f(-s*1.25)} {f(-s*.12)} {f(-s*1.08)}C{f(-s*.05)} {f(-s*.92)} {f(s*.12)} {f(-s*.96)} {f(s*.06)} {f(-s*.8)}C{f(-s*.55)} {f(-s*.7)} {f(-s*.55)} {f(-s*.08)} 0 0Z'
    out = path(d, fill, line, 2)
    out += g(path(d, acc, line, 1.5), 0, -s * .12, 0, .62)
    out += g(path(d, gold, line, 1.2), 0, -s * .2, 0, .34)
    for i in range(9):
        t = i / 8
        x = s * (.45 * math.sin(t * 2.6) - .05); y = -s * (.12 + t * .85)
        out += circle(x + s * .08, y, 2.2, line)
    return out

def seigaiha(r=34, cols=('#1d4f91', '#5b85bf', '#f4ede0', '#2c62a8'), fan='#d9dde3'):
    out = []
    for k, col in enumerate(cols):
        out.append(circle(0, 0, r * (1 - k * .22), col))
    for i in range(9):
        a = math.radians(-160 + i * 17.5)
        out.append(path(f'M0 {f(r*.05)}L{f(math.cos(a)*r*.32)} {f(math.sin(a)*r*.32)}', 'none', fan, 2.4))
    out.append(circle(0, 0, r * .07, fan))
    return out and ''.join(out)

def peacock(s=1, body='#26357a', line='#ffffff', eye='#ffffff'):
    out = []
    tail = 'M40 40C120 120 140 260 70 360C40 400 -10 410 -40 380C-10 330 10 260 -10 190C-25 130 -10 80 40 40Z'
    out.append(path(tail, body, line, 2))
    for i in range(12):
        t = i / 11
        x = 40 - 60 * t + 50 * math.sin(t * 3); y = 80 + 290 * t
        out.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="9" ry="13" fill="none" stroke="{eye}" stroke-width="2"/>' + circle(x, y + 2, 3.2, eye))
    bodyd = 'M10 60C-30 40 -40 -10 -10 -40C10 -60 30 -70 40 -110C45 -140 70 -150 85 -132C95 -120 88 -104 76 -100C66 -96 60 -80 64 -60C70 -20 60 30 10 60Z'
    out.append(path(bodyd, body, line, 2))
    out.append(path('M-20 -20C10 -10 30 10 40 30M-25 0C5 10 20 25 28 45', 'none', line, 1.8))
    out.append(circle(78, -124, 3, line))
    out.append(path('M90 -130L104 -126L90 -122', '#e6a23c'))
    for i in range(3):
        out.append(path(f'M72 -146L{66+i*8} -170', 'none', body, 2) + circle(66 + i * 8, -172, 4, body))
    for i in range(14):
        a = i / 13
        out.append(circle(30 - 20 * a + 8 * math.sin(a * 9), -80 + 120 * a, 1.8, line))
    return g(''.join(out), s=s)
