"""Motif dekorasi pelaminan (batch dekor 20, 12 Des 2026): tirai, swag, bunga kertas raksasa, hydrangea, gundukan bunga,
mawar, lili, janur, untaian, lilin, lampu gantung kristal, balon, panel lengkung, pampas, daun pisang, dll.
Semua digambar dengan kode; foto referensi Deni hanya inspirasi."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'bunga4'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'patterns'))
from motifs import f, g, path, circle, petal_d  # noqa: E402

_GID = [0]


def gid(p='d'):
    _GID[0] += 1
    return f'{p}{_GID[0]}'


def lin(c1, c2, vertical=True, stops=None):
    i = gid('lg')
    x2, y2 = ('0', '1') if vertical else ('1', '0')
    st = stops or [(0, c1), (1, c2)]
    return i, f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</linearGradient></defs>'


def rad(c1, c2, op2=0):
    i = gid('rg')
    return i, f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}" stop-opacity="{op2}"/></radialGradient></defs>'


def mix(a, b, t):
    a, b = a.lstrip('#'), b.lstrip('#')
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(round(x + (y - x) * t) for x, y in zip(ca, cb))


# ---------------- kain ----------------
def curtain(rnd, x, y, w, h, base, top='wave', folds=None, op=1.0):
    """Tirai berlipit vertikal."""
    dark, light = mix(base, '#000000', .18), mix(base, '#ffffff', .35)
    s = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{base}" opacity="{op}"/>'
    n = folds or max(4, int(w / 34))
    fw = w / n
    for i in range(n):
        x0 = x + i * fw + rnd.uniform(-3, 3)
        wob = rnd.uniform(-6, 6)
        sw = fw * rnd.uniform(.35, .55)
        s += path(f'M{f(x0)} {f(y)}Q{f(x0+wob)} {f(y+h*.5)} {f(x0+wob*.4)} {f(y+h)}H{f(x0+sw+wob*.4)}Q{f(x0+sw+wob)} {f(y+h*.5)} {f(x0+sw)} {f(y)}Z', dark, op=.28 * op)
        hx = x0 + sw + fw * .18
        s += path(f'M{f(hx)} {f(y)}Q{f(hx+wob)} {f(y+h*.5)} {f(hx+wob*.4)} {f(y+h)}', 'none', light, fw * .16, op=.45 * op)
    if top == 'wave':
        k = max(2, int(w / 120))
        d = f'M{f(x)} {f(y-2)}H{f(x+w)}V{f(y+16)}' + ''.join(f'Q{f(x+w-(j+.5)*w/k)} {f(y+30)} {f(x+w-(j+1)*w/k)} {f(y+16)}' for j in range(k)) + 'Z'
        s += path(d, dark, op=.55 * op)
    return s


def swag(x0, x1, y, depth, thick, base, folds=4):
    dark, light = mix(base, '#000000', .2), mix(base, '#ffffff', .3)
    mx = (x0 + x1) / 2
    d = f'M{f(x0)} {f(y)}Q{f(mx)} {f(y+depth*2)} {f(x1)} {f(y)}L{f(x1)} {f(y+thick)}Q{f(mx)} {f(y+depth*2+thick*1.6)} {f(x0)} {f(y+thick)}Z'
    s = path(d, base)
    for k in range(folds):
        t = (k + 1) / (folds + 1)
        yy = y + thick * t
        s += path(f'M{f(x0)} {f(yy)}Q{f(mx)} {f(y+depth*2+thick*1.6*t)} {f(x1)} {f(yy)}', 'none', dark if k % 2 else light, 2.2, op=.55)
    return s


def drape_side(x, y, h, w, base, side=1):
    """Kain menjuntai di sisi (side=1 kiri, -1 kanan), melebar ke bawah."""
    dark, light = mix(base, '#000000', .2), mix(base, '#ffffff', .3)
    x2 = x + side * w
    d = f'M{f(x)} {f(y)}C{f(x+side*w*.2)} {f(y+h*.3)} {f(x2-side*w*.2)} {f(y+h*.6)} {f(x2)} {f(y+h)}H{f(x)}Z'
    s = path(d, base)
    for k in range(4):
        t = .2 + k * .2
        s += path(f'M{f(x+side*w*t*.3)} {f(y+10)}C{f(x+side*w*t*.5)} {f(y+h*.4)} {f(x+side*w*t)} {f(y+h*.7)} {f(x+side*w*t*1.05)} {f(y+h)}', 'none', dark if k % 2 else light, 2.4, op=.5)
    return s


def fabric_swirl(rnd, W, H, base, n=7):
    """Lengkung kain melingkar bertumpuk (seperti tirai krem melengkung)."""
    dark, light = mix(base, '#000000', .12), mix(base, '#ffffff', .4)
    s = f'<rect width="{f(W)}" height="{f(H)}" fill="{base}"/>'
    cx, cy = W * 1.05, H * .1
    for i in range(n * 3):
        r = 120 + i * (max(W, H) / (n * 2.2))
        s += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="none" stroke="{dark if i % 2 else light}" stroke-width="{f(rnd.uniform(5, 14))}" opacity="{.35 if i % 2 else .5}"/>'
    return s


# ---------------- bunga ----------------
def paper_flower(r, col, shade=None, hi=None, n=7, center=None, rnd=None):
    rnd = rnd or random
    shade = shade or mix(col, '#000000', .18); hi = hi or mix(col, '#ffffff', .45)
    out = ''
    for L, sc in enumerate((1, .72, .45)):
        for i in range(n):
            a = i * 360 / n + L * 360 / n / 2 + rnd.uniform(-8, 8)
            rr = r * sc * rnd.uniform(.85, 1.05); w = rr * .48
            d = (f'M0 0C{f(w*.9)} {f(-rr*.2)} {f(w*1.15)} {f(-rr*.7)} {f(w*.6)} {f(-rr)}Q{f(w*.2)} {f(-rr*.9)} 0 {f(-rr*1.02)}'
                 f'Q{f(-w*.25)} {f(-rr*.88)} {f(-w*.6)} {f(-rr*.98)}C{f(-w*1.15)} {f(-rr*.7)} {f(-w*.9)} {f(-rr*.2)} 0 0Z')
            col2 = mix(col, '#ffffff', .1 * L)
            p = path(d, col2) + path(f'M0 {f(-rr*.1)}Q{f(w*.3)} {f(-rr*.5)} {f(w*.2)} {f(-rr*.9)}', 'none', shade, max(1, r * .012), op=.7) + \
                path(f'M0 {f(-rr*.15)}Q{f(-w*.35)} {f(-rr*.55)} {f(-w*.3)} {f(-rr*.85)}', 'none', hi, max(1, r * .015), op=.8)
            out += g(p, r=a)
    out += circle(0, 0, r * .14, center or shade)
    return out


def hydrangea(r, cols, rnd):
    s = circle(0, 0, r, cols[0])
    k = int(r * r / 44) + 6
    for _ in range(k):
        a = rnd.uniform(0, 2 * math.pi); d = r * math.sqrt(rnd.random()) * .92
        x, y = math.cos(a) * d, math.sin(a) * d
        c = rnd.choice(cols); fr = rnd.uniform(.16, .22) * r * .55 + 2
        pet = ''.join(g(path(petal_d(fr, fr * .75, 'round'), c), r=i * 90) for i in range(4))
        s += g(pet + circle(0, 0, fr * .18, mix(c, '#000000', .25)), x, y, rnd.uniform(0, 90))
    return s


def rose(r, col, dark=None):
    """Mawar tampak atas: kelopak luar membulat + lengkung kelopak dalam bertumpuk."""
    dark = dark or mix(col, '#000000', .32); mid = mix(col, '#000000', .14); lite = mix(col, '#ffffff', .22)
    s = ''.join(g(path(petal_d(r, r * .78, 'round'), mid), r=i * 72 + 12) for i in range(5))
    s += circle(0, 0, r * .74, col)
    for rr, a0, sw in ((.62, 200, .09), (.48, 20, .085), (.35, 250, .08), (.22, 80, .075)):
        a1, a2 = math.radians(a0), math.radians(a0 + 210)
        x1, y1, x2, y2 = math.cos(a1) * r * rr, math.sin(a1) * r * rr, math.cos(a2) * r * rr, math.sin(a2) * r * rr
        s += path(f'M{f(x1)} {f(y1)}A{f(r*rr)} {f(r*rr)} 0 1 1 {f(x2)} {f(y2)}', 'none', dark, max(.8, r * sw), op=.55)
        s += path(f'M{f(x1*1.06)} {f(y1*1.06)}A{f(r*rr*1.06)} {f(r*rr*1.06)} 0 0 1 {f(x1*.6+x2*.4)} {f(y1*.6+y2*.4)}', 'none', lite, max(.6, r * .05), op=.6)
    return s + circle(0, 0, r * .1, dark, op=.6)


def bloom_cluster(rnd, r, cols, kind='rose'):
    s = ''
    for _ in range(5):
        a = rnd.uniform(0, 6.28); d = r * rnd.uniform(.1, .55)
        if kind == 'rose':
            s += g(rose(r * rnd.uniform(.35, .5), rnd.choice(cols)), math.cos(a) * d, math.sin(a) * d, rnd.uniform(0, 90))
        else:
            s += g(hydrangea(r * rnd.uniform(.4, .55), cols, rnd), math.cos(a) * d, math.sin(a) * d)
    return s


def babys_breath(rnd, r, col='#ffffff', stem='#7a8f72'):
    s = ''
    for _ in range(7):
        a = rnd.uniform(-2.6, -.5); L = r * rnd.uniform(.5, 1)
        x, y = math.cos(a) * L, math.sin(a) * L
        s += path(f'M0 0L{f(x)} {f(y)}', 'none', stem, .8)
        for _ in range(6):
            s += circle(x + rnd.uniform(-r * .18, r * .18), y + rnd.uniform(-r * .18, r * .18), rnd.uniform(1.2, 2.6), col)
    return s


def spike(l, col, n=12, stem='#5f7a4f', rnd=None):
    rnd = rnd or random
    s = path(f'M0 0Q{f(l*.04)} {f(-l*.5)} 0 {f(-l)}', 'none', stem, 1.6)
    for i in range(n):
        t = .3 + .7 * i / n; rr = l * .055 * (1.1 - t * .6)
        s += circle(rnd.uniform(-rr, rr), -l * t, rr, mix(col, '#ffffff', rnd.uniform(0, .3)))
    return s


def leaf(l, col, w=.32):
    return path(f'M0 0C{f(l*w)} {f(-l*.25)} {f(l*w*.8)} {f(-l*.8)} 0 {f(-l)}C{f(-l*w*.8)} {f(-l*.8)} {f(-l*w)} {f(-l*.25)} 0 0Z', col) + \
        path(f'M0 0L0 {f(-l*.92)}', 'none', mix(col, '#000000', .2), max(.8, l * .02))


def fern(l, col):
    s = path(f'M0 0Q{f(l*.1)} {f(-l*.5)} {f(l*.02)} {f(-l)}', 'none', col, 1.4)
    for i in range(14):
        t = .1 + i * .064; ll = l * .22 * (1 - t * .6)
        for sd in (-1, 1):
            s += path(f'M{f(l*.05*t)} {f(-l*t)}l{f(sd*ll)} {f(-ll*.45)}', 'none', col, 1.6)
    return s


def floral_mound(rnd, x0, x1, y, h, pal, density=1.0, kinds=('hyd', 'rose', 'baby', 'spike', 'leaf')):
    """Gundukan bunga di lantai: hydrangea, mawar, baby's breath, bunga tegak, daun."""
    back, front = [], []
    w = x1 - x0
    n = int(w / 34 * density) + 2
    if 'hyd' in kinds:  # deretan dasar hydrangea besar
        x = x0
        while x < x1:
            back.append(g(hydrangea(rnd.uniform(30, 48), pal['hyd'], rnd), x, y - rnd.uniform(0, 14)))
            x += rnd.uniform(40, 62)
    for i in range(n * 2):
        x = x0 + rnd.uniform(0, w)
        yy = y - rnd.uniform(0, h) * (.5 + .5 * math.sin(math.pi * (x - x0) / max(w, 1)))
        k = rnd.choice(kinds)
        if k == 'hyd': back.append(g(hydrangea(rnd.uniform(24, 42), pal['hyd'], rnd), x, yy))
        elif k == 'rose': front.append(g(rose(rnd.uniform(11, 18), rnd.choice(pal['rose'])), x, yy, rnd.uniform(0, 90)))
        elif k == 'baby': front.append(g(babys_breath(rnd, rnd.uniform(26, 44), pal.get('baby', '#ffffff'), pal.get('stem', '#7a8f72')), x, yy))
        elif k == 'spike': back.insert(0, g(spike(rnd.uniform(60, 120), rnd.choice(pal['spike']), 12, pal.get('stem', '#5f7a4f'), rnd), x, yy + 10, rnd.uniform(-12, 12)))
        elif k == 'leaf': back.insert(0, g(leaf(rnd.uniform(30, 56), rnd.choice(pal['leaf'])), x, yy + 8, rnd.uniform(-60, 60)))
    return ''.join(back) + ''.join(front)


def lily(r, col, stripe=None, n=6):
    stripe = stripe or mix(col, '#000000', .25)
    s = ''
    for i in range(n):
        p = path(petal_d(r, r * .32, 'pointed'), col) + path(f'M0 {f(-r*.1)}Q{f(r*.05)} {f(-r*.5)} 0 {f(-r*.85)}', 'none', stripe, max(.8, r * .03), op=.7)
        s += g(p, r=i * 360 / n + 30 * (i % 2) * .2)
    for i in range(6):
        a = i * 60 + 15
        s += path(f'M0 0L{f(math.cos(math.radians(a))*r*.55)} {f(math.sin(math.radians(a))*r*.55)}', 'none', stripe, 1) + circle(math.cos(math.radians(a)) * r * .55, math.sin(math.radians(a)) * r * .55, r * .05, '#7a3b16')
    return s


def line_lily(r, stroke, fill='#ffffff', sw=2.2):
    """Bunga lili bergaya garis (potongan papan putih bergaris biru)."""
    s = ''
    for i in range(5):
        p = path(petal_d(r, r * .55, 'round'), fill, stroke, sw)
        p += path(f'M0 {f(-r*.15)}Q{f(r*.12)} {f(-r*.55)} 0 {f(-r*.85)}M{f(r*.1)} {f(-r*.2)}Q{f(r*.3)} {f(-r*.5)} {f(r*.22)} {f(-r*.75)}', 'none', stroke, sw * .6)
        s += g(p, r=i * 72)
    s += circle(0, 0, r * .16, fill, stroke, sw) + circle(0, 0, r * .07, stroke)
    return s


def line_bell(r, stroke, fill='#ffffff', sw=2):
    d = f'M0 0C{f(r*.5)} {f(-r*.2)} {f(r*.6)} {f(-r*.8)} {f(r*.25)} {f(-r)}L0 {f(-r*.75)}L{f(-r*.25)} {f(-r)}C{f(-r*.6)} {f(-r*.8)} {f(-r*.5)} {f(-r*.2)} 0 0Z'
    return path(d, fill, stroke, sw) + path(f'M0 {f(-r*.1)}V{f(-r*.7)}', 'none', stroke, sw * .6)


def line_leaf(l, stroke, fill='#ffffff', sw=2):
    return path(f'M0 0C{f(l*.35)} {f(-l*.25)} {f(l*.3)} {f(-l*.8)} 0 {f(-l)}C{f(-l*.3)} {f(-l*.8)} {f(-l*.35)} {f(-l*.25)} 0 0Z', fill, stroke, sw) + \
        path(f'M0 0Q{f(l*.05)} {f(-l*.5)} 0 {f(-l*.9)}', 'none', stroke, sw * .6)


def anthurium(r, col):
    d = f'M0 {f(r*.2)}C{f(r*1.1)} {f(-r*.2)} {f(r*.9)} {f(-r*1.1)} 0 {f(-r*.6)}C{f(-r*.9)} {f(-r*1.1)} {f(-r*1.1)} {f(-r*.2)} 0 {f(r*.2)}Z'
    return path(d, col) + path(f'M0 {f(-r*.2)}Q{f(r*.15)} {f(-r*.7)} {f(r*.05)} {f(-r*1.05)}', 'none', mix(col, '#ffffff', .5), r * .1) + \
        path(f'M0 {f(r*.1)}V{f(-r*.5)}', 'none', mix(col, '#000000', .25), 1)


# ---------------- tanaman ----------------
def banana_leaf(l, col):
    w = l * .26
    s = path(f'M0 0C{f(w)} {f(-l*.2)} {f(w*1.1)} {f(-l*.75)} 0 {f(-l)}C{f(-w*1.1)} {f(-l*.75)} {f(-w)} {f(-l*.2)} 0 0Z', col)
    dk = mix(col, '#000000', .25); lt = mix(col, '#ffffff', .25)
    for i in range(10):
        t = .1 + i * .085
        s += path(f'M0 {f(-l*t)}l{f(w*.9)} {f(-l*.06)}M0 {f(-l*t)}l{f(-w*.9)} {f(-l*.06)}', 'none', dk, 1, op=.5)
    return s + path(f'M0 0Q{f(w*.05)} {f(-l*.5)} 0 {f(-l*.98)}', 'none', lt, 2.4)


def palm_frond(l, col):
    s = path(f'M0 0Q{f(l*.15)} {f(-l*.5)} {f(l*.05)} {f(-l)}', 'none', col, 2)
    for i in range(16):
        t = .12 + i * .055; ll = l * .32 * (1 - t * .55)
        x = l * .15 * math.sin(t * math.pi) * .8
        for sd in (-1, 1):
            s += path(f'M{f(x)} {f(-l*t)}q{f(sd*ll*.5)} {f(-ll*.1)} {f(sd*ll)} {f(ll*.15)}', 'none', col, 3.2)
    return s


def pampas(l, col='#efe2c8', stem='#c9b48e'):
    s = path(f'M0 0Q{f(l*.05)} {f(-l*.5)} {f(l*.02)} {f(-l)}', 'none', stem, 1.5)
    rnd = random.Random(int(l))
    for i in range(46):
        t = .4 + .6 * rnd.random(); a = rnd.uniform(-.9, .9)
        x, y = l * .02 * t, -l * t
        ll = l * .12 * (1.2 - t * .5)
        s += path(f'M{f(x)} {f(y)}q{f(math.sin(a)*ll*.6)} {f(-ll*.4)} {f(math.sin(a)*ll)} {f(-ll*.9)}', 'none', col, 2.2, op=.85)
    return s


def tree_canopy(rnd, W, y, h, col):
    s = ''
    for i in range(int(W / 40)):
        s += circle(rnd.uniform(0, W), y + rnd.uniform(0, h), rnd.uniform(40, 90), mix(col, rnd.choice(['#000000', '#ffffff']), rnd.uniform(0, .18)))
    return s


def mountains(W, y, col, col2):
    return path(f'M0 {f(y)}L{f(W*.12)} {f(y-90)}L{f(W*.25)} {f(y-40)}L{f(W*.4)} {f(y-150)}L{f(W*.55)} {f(y-70)}L{f(W*.7)} {f(y-130)}L{f(W*.86)} {f(y-50)}L{f(W)} {f(y-110)}V{f(y+60)}H0Z', col2) + \
        path(f'M0 {f(y+10)}L{f(W*.18)} {f(y-40)}L{f(W*.33)} {f(y+5)}L{f(W*.5)} {f(y-60)}L{f(W*.68)} {f(y-10)}L{f(W*.85)} {f(y-55)}L{f(W)} {f(y-20)}V{f(y+80)}H0Z', col)


# ---------------- properti ----------------
def candle(h, w=16, col='#fff8ec', glass=False):
    s = ''
    if glass:
        s += f'<rect x="{f(-w*.9)}" y="{f(-h-6)}" width="{f(w*1.8)}" height="{f(h+6)}" rx="3" fill="#ffffff" opacity=".28" stroke="#ffffff" stroke-opacity=".6"/>'
    s += f'<rect x="{f(-w/2)}" y="{f(-h)}" width="{f(w)}" height="{f(h)}" rx="{f(w*.2)}" fill="{col}"/>'
    s += f'<rect x="{f(-w/2)}" y="{f(-h)}" width="{f(w*.3)}" height="{f(h)}" fill="#ffffff" opacity=".5"/>'
    return s


def flame(sz=10):
    i, d = rad('#fff3c4', '#ffd36b', 0)
    return d + f'<circle r="{f(sz*2.6)}" fill="url(#{i})" opacity=".8"/>' + path(f'M0 0C{f(sz*.6)} {f(-sz*.6)} {f(sz*.2)} {f(-sz*1.4)} 0 {f(-sz*2)}C{f(-sz*.2)} {f(-sz*1.4)} {f(-sz*.6)} {f(-sz*.6)} 0 0Z', '#ffb43b') + \
        path(f'M0 {f(-sz*.2)}C{f(sz*.3)} {f(-sz*.6)} {f(sz*.1)} {f(-sz*1.1)} 0 {f(-sz*1.3)}C{f(-sz*.1)} {f(-sz*1.1)} {f(-sz*.3)} {f(-sz*.6)} 0 {f(-sz*.2)}Z', '#fff4cf')


def chandelier(w, h, col='#ffffff', metal='#d9c7a0', rnd=None):
    rnd = rnd or random
    s = path(f'M0 0V{f(h*.12)}', 'none', metal, 2)
    s += f'<ellipse cx="0" cy="{f(h*.15)}" rx="{f(w/2)}" ry="{f(w*.08)}" fill="none" stroke="{metal}" stroke-width="2.4"/>'
    for i in range(int(w / 7)):
        x = -w / 2 + i * 7 + 3; L = h * (.55 + .45 * math.cos((x / (w / 2)) * 1.3)) * rnd.uniform(.85, 1)
        s += path(f'M{f(x)} {f(h*.15)}V{f(h*.15+L)}', 'none', col, 1, op=.6)
        for k in range(int(L / 14)):
            s += circle(x, h * .15 + 8 + k * 14, 1.8, col, op=.85)
        s += path(f'M{f(x)} {f(h*.15+L)}l3 6-3 6-3-6z', col, op=.9)
    return s


def balloon(r, col):
    i, d = rad(mix(col, '#ffffff', .45), col, 1)
    return d + f'<circle r="{f(r)}" fill="{col}"/><circle cx="{f(-r*.25)}" cy="{f(-r*.25)}" r="{f(r*.8)}" fill="url(#{i})" opacity=".55"/>' + \
        f'<ellipse cx="{f(-r*.38)}" cy="{f(-r*.42)}" rx="{f(r*.18)}" ry="{f(r*.1)}" fill="#ffffff" opacity=".55" transform="rotate(-35 {f(-r*.38)} {f(-r*.42)})"/>'


def strand(l, col, br=5, gap=None, hi='#ffffff'):
    gap = gap or br * 2.3
    s = path(f'M0 0V{f(l)}', 'none', mix(col, '#000000', .2), .8, op=.6)
    for k in range(int(l / gap)):
        s += circle(0, k * gap + br, br, col) + circle(-br * .3, k * gap + br * .7, br * .3, hi, op=.6)
    return s


def lantern(h, col='#8a6a3a', glow='#ffd98a'):
    w = h * .5
    i, d = rad(glow, glow, 0)
    s = d + f'<circle cy="{f(-h*.45)}" r="{f(h*.5)}" fill="url(#{i})" opacity=".55"/>'
    s += f'<rect x="{f(-w/2)}" y="{f(-h*.85)}" width="{f(w)}" height="{f(h*.85)}" fill="#ffffff" opacity=".15" stroke="{col}" stroke-width="2"/>'
    for k in (1, 2):
        s += path(f'M{f(-w/2+k*w/3)} {f(-h*.85)}V0', 'none', col, 1.5)
    s += path(f'M{f(-w*.6)} {f(-h*.85)}L0 {f(-h*1.05)}L{f(w*.6)} {f(-h*.85)}Z', col) + f'<rect x="{f(-w*.55)}" y="-4" width="{f(w*1.1)}" height="6" fill="{col}"/>'
    s += candle(h * .3, w * .3) + g(flame(w * .1), 0, -h * .3)
    return s


def globe_lamp(r):
    i, d = rad('#ffffff', '#fff3d6', 0)
    return d + f'<circle r="{f(r*2)}" fill="url(#{i})" opacity=".6"/><circle r="{f(r)}" fill="#fffdf6"/><circle cx="{f(-r*.3)}" cy="{f(-r*.3)}" r="{f(r*.35)}" fill="#ffffff"/>'


def arch_panel(x, y, w, h, fill, fluted=None, op=1):
    r = w / 2
    s = path(f'M{f(x)} {f(y+h)}V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h)}Z', fill, op=op)
    if fluted:
        cid = gid('cp')
        s += f'<clipPath id="{cid}"><path d="M{f(x)} {f(y+h)}V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h)}Z"/></clipPath><g clip-path="url(#{cid})">'
        for k in range(int(w / 9)):
            s += path(f'M{f(x+k*9+4)} {f(y)}V{f(y+h)}', 'none', fluted, 2.2, op=.5)
        s += '</g>'
    return s


def janur_fan(r, col='#f3e6c4', shade='#d8c493', n=26):
    s = ''
    for i in range(n):
        a = i * 360 / n
        p = path(f'M0 0L{f(r*.07)} {f(-r*.8)}L0 {f(-r)}L{f(-r*.07)} {f(-r*.8)}Z', col) + path(f'M0 {f(-r*.2)}L0 {f(-r*.92)}', 'none', shade, 1)
        s += g(p, r=a)
    for i in range(n):
        s += g(path(f'M0 0L{f(r*.06)} {f(-r*.55)}L0 {f(-r*.62)}L{f(-r*.06)} {f(-r*.55)}Z', mix(col, '#ffffff', .3)), r=i * 360 / n + 360 / n / 2)
    return s


def janur_cone(h, w, col='#f3e6c4', shade='#d8c493'):
    s = path(f'M{f(-w*.18)} {f(-h)}L{f(w*.18)} {f(-h)}L{f(w*.5)} {f(-h*.35)}L{f(-w*.5)} {f(-h*.35)}Z', col)
    for k in range(9):
        x = -w * .45 + k * w * .9 / 8
        s += path(f'M{f(x*.4)} {f(-h)}L{f(x)} {f(-h*.35)}', 'none', shade, 1.2)
    # lapisan bawah berlubang (rok)
    s += path(f'M{f(-w*.5)} {f(-h*.35)}Q0 {f(-h*.45)} {f(w*.5)} {f(-h*.35)}L{f(w*.6)} 0H{f(-w*.6)}Z', col)
    for k in range(10):
        x = -w * .55 + k * w * 1.1 / 9
        s += f'<rect x="{f(x-w*.025)}" y="{f(-h*.25)}" width="{f(w*.05)}" height="{f(h*.18)}" rx="{f(w*.02)}" fill="{shade}" opacity=".8"/>'
    return s


def mirror_arch(w, h, frame='#c99b45', glass='#e8eef2'):
    r = w / 2
    i, d = lin('#f4f7f9', glass)
    return d + path(f'M{f(-r)} 0V{f(-h+r)}A{f(r)} {f(r)} 0 0 1 {f(r)} {f(-h+r)}V0Z', f'url(#{i})', frame, 8) + \
        path(f'M{f(-r*.6)} {f(-h*.2)}L{f(-r*.1)} {f(-h*.75)}', 'none', '#ffffff', 6, op=.5)


def sofa(w, h, col='#f3efe7'):
    sh = mix(col, '#000000', .1)
    return path(f'M{f(-w/2)} 0V{f(-h*.55)}Q{f(-w/2)} {f(-h)} {f(-w*.38)} {f(-h)}H{f(w*.38)}Q{f(w/2)} {f(-h)} {f(w/2)} {f(-h*.55)}V0Z', col) + \
        path(f'M{f(-w*.42)} {f(-h*.38)}H{f(w*.42)}', 'none', sh, 3) + f'<rect x="{f(-w/2)}" y="-6" width="{f(w)}" height="6" fill="{sh}"/>'


def chair(h=60, col='#7a4a2a'):
    return f'<ellipse cx="0" cy="{f(-h*.8)}" rx="{f(h*.22)}" ry="{f(h*.25)}" fill="none" stroke="{col}" stroke-width="3"/>' + \
        path(f'M{f(-h*.2)} {f(-h*.45)}L{f(-h*.22)} 0M{f(h*.2)} {f(-h*.45)}L{f(h*.22)} 0M{f(-h*.26)} {f(-h*.45)}H{f(h*.26)}', 'none', col, 3)
