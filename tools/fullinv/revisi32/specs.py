"""Komposisi revisi 32 desain + Grey Monoline (22 Des 2026).
Acuan gaya Deni: Fine Line Rose, White Rose, Boho & Cream, Yellow Riso Flower, Indigo Bloom.
jenis: hero  = satu ilustrasi utama, teks di bawah (HP) / di kiri (laptop)
       tepi  = ilustrasi garis di tepi, teks di tengah lapang
       pola  = pola penuh + panel kotak, dua bunga besar menimpa sudut panel
Koordinat hero lokal: x -170..170, y -180..185 (HP skala 1, laptop skala 2.15)."""
from ink import *

SPECS = {}


class Comp:
    def __init__(s): s.bg, s.orn = '', []
    def blob(s, d, c, op=None): s.bg += fill(d, c, op); return s
    def raw(s, x): s.bg += x; return s
    def add(s, fn, *a, at=(0, 0), r=0, k=1, cls='breathe', piv=None, seed=1, **pen):
        s.orn.append((g(art(fn, *a, seed=seed, **pen), at[0], at[1], r, k), cls, piv or at)); return s


def spec(slug, kind, **k):
    def deco(fn): SPECS[slug] = dict(slug=slug, kind=kind, draw=fn, **k); return fn
    return deco


def shift(d, x, y): return d  # (blob selalu digambar lewat g)


def B(c, r, x, y, col, seed=1, op=None, sx=1, sy=1, j=.13, n=7):
    c.raw(g(fill(blob(r, seed, n, j, sx, sy), col, op), x, y))


# =============================================================== GREY MONOLINE (hiasan tambahan)
@spec('grey-monoline', 'tepi', bg='#ECEBE9', grey=True)
def _(c, W, H, m):
    ln = dict(mode='line', ink='#333333', w=1.7, paper='#ECEBE9')
    k = 1 if m else 1.55
    # ranting & bunga satu garis di dua sudut berlawanan, ikal khas Grey Monoline
    c.add(branch, 190, 46, 6, 46, 14, at=(-6, 150 * k if m else 330), r=22, k=k, cls='sway-l', **ln)
    c.add(rose, 54, at=(62 * k, 66 * k), k=k, seed=4, **ln)
    c.add(bud, 27, at=(136 * k, 52 * k), r=70, k=k, cls='sway-l', piv=(62 * k, 66 * k), **ln)
    c.add(euca, 140, 26, 6, 15, at=(80 * k, 30 * k), r=98, k=k, cls='sway-l', piv=(80 * k, 30 * k), **ln)
    c.add(branch, 180 if m else 210, -30, 6 if m else 7, 44, 14, at=(W + 4, H - (108 if m else 120) * k), r=-22, k=k, cls='sway-r', **ln)
    c.add(rose, 62, at=(W - 66 * k, H - 74 * k), k=k, seed=9, **ln)
    c.add(wild, 34, at=(W - 146 * k, H - 44 * k), k=k, seed=2, **ln)
    c.add(euca, 130, -24, 6, 15, at=(W - 120 * k, H - 24 * k), r=-88, k=k, cls='sway-r', **ln)
    c.add(bud, 24, at=(W - 34 * k, H - 158 * k), r=8, k=k, cls='sway-r', piv=(W - 60 * k, H - 74 * k), **ln)
    for x, y, r, cc in ([(W - 56, 96, 24, True), (44, H - 96, 26, False), (W - 26, 150, 9, False), (86, H - 52, 10, True)] if m else
                        [(W - 150, 150, 52, True), (150, H - 170, 56, False), (W - 78, 260, 18, False), (250, H - 92, 20, True), (W * .5, 74, 16, True)]):
        c.add(lambda: spiral(r, 2.4 if r > 12 else 1.7, max(.9, min(2.8, r * .09)), None, cc), at=(x, y), cls='float', **ln)
    for x, y in ([(W * .5, 62), (W * .56, 74), (W * .44, H - 58)] if m else [(W * .62, 110), (W * .635, 128), (W * .36, H - 100), (W * .345, H - 118)]):
        c.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3*k:.1f}" fill="#333"/>')


# =============================================================== TEPI (Fine Line Rose)
def edge_line(c, W, H, m, items, ln):
    """items: (fn, args, xm, ym, xd, yd, rot, km, kd, cls)"""
    for i, (fn, a, xm, ym, xd, yd, r, km, kd, cls) in enumerate(items):
        x, y, k = (W * xm, H * ym, km) if m else (W * xd, H * yd, kd)
        c.add(fn, *a, at=(x, y), r=r, k=k, cls=cls, seed=i + 3, **ln)


@spec('etsa-botani', 'tepi', bg='#F2F0EB', grain=True, sec=dict(head='classic', divider='leaf', edge='none', bg='paper'))
def _(c, W, H, m):
    ln = dict(mode='line', ink='#3F3F3C', w=1.15, paper='#F2F0EB')
    q = random.Random(5)
    def hatch(x, y, r, n):  # arsiran etsa di belakang rangkaian
        s = ''
        for i in range(n):
            a = q.uniform(-.7, .7); yy = y + (i / n - .5) * r * 1.7; hw = r * math.sqrt(max(0, 1 - ((yy - y) / r) ** 2)) * q.uniform(.7, 1)
            s += f'<path d="M{x-hw:.0f} {yy+hw*.35:.0f}L{x+hw:.0f} {yy-hw*.35:.0f}" stroke="#3F3F3C" stroke-width=".7" opacity=".22"/>'
        c.raw(s)
    k = 1 if m else 1.75
    hatch(70 * k, 90 * k, 120 * k, 44); hatch(W - 78 * k, H - 104 * k, 135 * k, 50)
    edge_line(c, W, H, m, [
        (branch, (200, 40, 7, 54, 17), .0, .22, -.0, .5, 14, 1, 1.75, 'sway-l'), (palm, (170, 20, 13, '#fff', 6), .3, .02, .16, .0, 118, 1, 1.75, 'sway-l'),
        (peony, (66,), .17, .1, .075, .16, 0, 1, 1.75, 'breathe'), (daisy, (36,), .45, .055, .2, .11, 0, 1, 1.75, 'breathe'),
        (leaf, (78, 25, '#fff', '#3F3F3C', 8, 7), .06, .22, .035, .33, 168, 1, 1.75, 'sway-l'),
        (branch, (190, -10, 6, 50, 16), 1.0, .87, 1.0, .62, -8, .85, 1.75, 'sway-r'), (palm, (180, -20, 13, '#fff', 6), .62, .99, .82, 1.0, -62, 1, 1.75, 'sway-r'),
        (monstera, (54,), .92, .985, .97, .98, -30, 1, 1.75, 'sway-r'), (peony, (76,), .8, .885, .925, .83, 0, 1, 1.75, 'breathe'),
        (daisy, (40,), .5, .955, .8, .9, 0, 1, 1.75, 'breathe'), (bud, (24, '#fff', '#fff'), .97, .73, .985, .58, 6, 1.2, 2, 'sway-r')], ln)


@spec('navy-doodle', 'tepi', bg='#F4F1EA', sec=dict(head='framed', divider='flower', edge='arch', bg='soft'), card='rounded')
def _(c, W, H, m):
    ln = dict(mode='line', ink='#24375C', w=2.0, paper='#F4F1EA'); fl = dict(mode='ink', ink='#1B2A47', w=1.9)
    k = 1 if m else 1.7
    B(c, 120 * k, W * (.96 if m else .95), H * (.08 if m else .1), '#C9D6EA', 3); B(c, 130 * k, W * (.04), H * (.95), '#C9D6EA', 5)
    def ins(items, pen): edge_line(c, W, H, m, items, pen)
    ins([(branch, (180, -36, 6, 50, 15), .98, .3, .98, .5, -20, 1, 1.7, 'sway-r'), (euca, (150, -20, 6, 16), .7, .0, .8, .0, -128, 1, 1.7, 'sway-r')], ln)
    ins([(daisy, (62, '#FFFFFF', '#5D7AA8', 14, 2, '#24375C'), .82, .1, .9, .17, 0, 1, 1.7, 'breathe')], fl)
    ins([(wild, (32, '#8FA9CF', '#5D7AA8', '#F4F1EA'), .55, .06, .77, .1, 0, 1, 1.7, 'breathe'), (tulip, (30, '#5D7AA8', '#3E5988'), .95, .26, .965, .36, 200, 1, 1.7, 'sway-r')], fl)
    ins([(branch, (180, 24, 6, 46, 14), .02, .86, .02, .62, 2, .82, 1.7, 'sway-l'), (euca, (150, 20, 6, 16), .38, 1.0, .24, 1.0, 52, 1, 1.7, 'sway-l')], ln)
    ins([(daisy, (72, '#FFFFFF', '#5D7AA8', 15, 2, '#24375C'), .2, .89, .11, .81, 0, 1, 1.7, 'breathe'), (wild, (36, '#8FA9CF', '#5D7AA8', '#F4F1EA'), .5, .95, .25, .91, 0, 1, 1.7, 'breathe'),
         (tulip, (30, '#5D7AA8', '#3E5988'), .13, .775, .04, .56, 14, .85, 1.7, 'sway-l')], fl)
    for x, y, r in ([(.1, .1, 15), (.9, .9, 17)] if m else [(.08, .16, 34), (.93, .84, 38)]):
        c.add(spiral, r, 2.2, 1.2, at=(W * x, H * y), cls='float', **ln)
    c.raw(''.join(f'<circle cx="{W*x:.0f}" cy="{H*y:.0f}" r="{2.6*k:.1f}" fill="#5D7AA8"/>' for x, y in [(.2, .07), (.17, .13), (.84, .94), (.8, .88), (.27, .045)]))


@spec('lily-lineart', 'tepi', bg='#FBFCFE', sec=dict(head='framed', divider='flower', edge='scallop', bg='plain'))
def _(c, W, H, m):
    ln = dict(mode='line', ink='#3F6FAE', w=1.5, paper='#FBFCFE')
    k = 1 if m else 1.75
    B(c, 105 * k, W * (.12 if m else .06), H * .1, '#E3EDF8', 4); B(c, 135 * k, W * (.86 if m else .94), H * .92, '#E3EDF8', 8); B(c, 34 * k, W * (.86 if m else .86), H * .1, '#DDE8C9', 2)
    edge_line(c, W, H, m, [
        (blade, (210, 12, 46), .0, .3, .0, .56, 10, 1, 1.75, 'sway-l'), (blade, (170, 11, -30), .04, .06, .02, .06, 108, 1, 1.75, 'sway-l'),
        (lily, (88,), .2, .12, .085, .2, 8, 1, 1.75, 'breathe'), (bud, (24, '#fff', '#fff'), .54, .04, .235, .07, 96, 1.1, 1.9, 'sway-l'),
        (blade, (230, 13, -50), 1.0, .86, 1.0, .74, -8, 1, 1.75, 'sway-r'), (blade, (200, 12, 40), .9, 1.0, .93, 1.0, -58, 1, 1.75, 'sway-r'), (blade, (180, 12, -30), .97, .99, .96, .99, -26, 1, 1.75, 'sway-r'),
        (lily, (104,), .78, .87, .905, .8, -14, 1, 1.75, 'breathe'), (lily, (52,), .4, .95, .775, .92, 24, 1, 1.75, 'breathe'), (bud, (26, '#fff', '#fff'), .95, .72, .965, .52, -6, 1.15, 1.9, 'sway-r')], ln)


@spec('sage-canopy', 'tepi', bg='#F9FAF6', sec=dict(head='script', divider='leaf', edge='wave', bg='soft', accent_dark='#E9D5B0', alt_dark=True), ty=(57, 57))
def _(c, W, H, m):
    fl = dict(mode='flat', ink='#33452E', w=1.5); ln = dict(mode='line', ink='#5F7A54', w=1.3, paper='#F9FAF6')
    k = 1 if m else 1.65; q = random.Random(8)
    B(c, 190 * k, W * .5, -40 * k, '#DDE6D3', 6, sx=1.25 if m else 2.0, sy=.85); B(c, 74 * k, W * (.86 if m else .88), H * .93, '#EBDCC2', 3); B(c, 100 * k, W * .06, H * .98, '#DDE6D3', 9)
    n = 9 if m else 13
    for i in range(n):  # kanopi daun menggantung
        t = i / (n - 1); x = W * (-.02 + 1.04 * t); L_ = (205 - 120 * math.sin(math.pi * t)) * q.uniform(.9, 1.1)
        fn, a = [(euca, (L_, q.uniform(-16, 16), 8, 17)), (branch, (L_, q.uniform(-18, 18), 7, 40, 11, '#5F7A54', '#A9BFA1', 1.2, 40)), (euca, (L_ * .85, 10, 7, 15, '#B9C9AE', '#7F9873', '#CBD7C2'))][i % 3]
        c.add(fn, *a, at=(x, -8), r=180 + q.uniform(-7, 7), k=k, cls='swing', seed=i, **(ln if i % 4 == 1 else fl))
    for x, y, r in [(.12, .02, 26), (.9, .018, 30), (.3, .0, 20), (.72, .0, 22)]:
        c.add(wild, r, '#FFFFFF', '#C6CDBB', '#D9B56A', at=(W * x, H * y + 14 * k), k=k, seed=int(r), mode='ink', ink='#33452E', w=1.3)
    for x, r_, s_ in ([(.0, 24, 'l'), (1.0, -24, 'r')]):
        c.add(branch, 150, 24 if s_ == 'l' else -24, 6, 40, 11, '#5F7A54', '#A9BFA1', at=(W * x, H + 6), r=r_, k=k, cls='sway-' + s_, **fl)
        c.add(euca, 115, 14, 6, 14, at=(W * x + (28 if s_ == 'l' else -28) * k, H + 6), r=r_ * 2.4, k=k, cls='sway-' + s_, **ln)


# =============================================================== HERO
@spec('yellow-red-crayon', 'hero', bg='#FBF7EC', grain=True, sec=dict(head='badge', divider='heart', edge='hill', bg='dots'), rough=2.2)
def _(c):
    p = dict(mode='riso', ink='#1C6584', w=3.0, off=(3.5, -3))
    B(c, 146, 0, -30, '#F6DE8E', 4, sx=1.08, sy=.92); B(c, 34, -138, 118, '#E9B7A6', 2); B(c, 24, 142, -150, '#BBD0D6', 3)
    for x, y, r, h in [(-78, -36, -24, 180), (0, -92, 0, 236), (80, -40, 23, 186)]:
        c.raw('')
    def stalk(h, col, col2, kk): return stem([(0, 0), (4, -h * .5), (0, -h)], 2.6, '#4F8A55') + g(tulip(48 * kk, col, col2), 0, -h)
    c.add(leaf, 128, 20, '#5E9A5C', '#1C6584', 34, 0, at=(8, 168), r=30, cls='sway-l', **p)
    c.add(leaf, 118, 19, '#5E9A5C', '#1C6584', -30, 0, at=(-6, 168), r=-32, cls='sway-r', **p)
    c.add(stalk, 178, '#F0B92E', '#E09E1C', .95, at=(-4, 166), r=-27, cls='sway-r', **p)
    c.add(stalk, 184, '#F0B92E', '#E09E1C', .95, at=(6, 166), r=26, cls='sway-l', **p)
    c.add(stalk, 214, '#D8503B', '#BC3C2C', 1.25, at=(0, 170), cls='sway-l', **p)
    for x, y, k in [(-128, -128, 1), (126, 74, .8)]:
        c.add(lambda: S(smooth([(0, 14), (-17, -3), (-10, -15), (0, -7), (10, -15), (17, -3)], k=.9), '#D8503B'), at=(x, y), k=k, cls='float', **p)


@spec('pink-one-line', 'hero', bg='#FFFFFF', sec=dict(head='script', divider='rings', edge='wave', bg='wash'))
def _(c):
    ln = dict(mode='flat', ink='#1C1516', w=2.0)
    B(c, 128, -34, -36, '#F2C3C5', 5, sx=1.1); B(c, 84, 84, 44, '#F0D3B8', 9); B(c, 58, 104, -122, '#F8E0E0', 3); B(c, 20, -146, 112, '#E39AA0', 4)
    lr = dict(mode='line', ink='#1C1516', w=1.7, paper='#F2C3C5')
    c.add(lambda: L(smooth([(0, 0), (6, 40), (-4, 84), (-30, 122), (-74, 146)], False), 1.15), at=(-40, -28), cls='sway-l', piv=(-114, 118), **ln)
    c.add(rose, 66, at=(-38, -78), seed=6, **lr)
    lf = dict(mode='line', ink='#1C1516', w=2.0, paper='#F6D6D7')
    c.add(leaf, 66, 19, 'none', None, 12, 0, at=(-36, 34), r=66, cls='sway-l', **lf)
    c.add(leaf, 58, 17, 'none', None, -12, 0, at=(-50, 72), r=-62, cls='sway-r', **lf)
    c.add(rings, 46, '#1C1516', 1.1, at=(64, 78), cls='float', **ln)
    for x, y in [(118, -8), (132, 12), (-134, -120)]:
        c.add(lambda: L('M0 -9V9M-9 0H9', .9), at=(x, y), cls='float', **ln)


@spec('scribble-rose', 'hero', bg='#262B33', dark=True, sec=dict(head='script', divider='star', edge='none', bg='plain'))
def _(c):
    ln = dict(mode='line', ink='#F6EEDD', w=1.5, paper='#262B33'); ik = dict(mode='riso2', ink='#FFF6E6', w=1.5, off=(4, -4))
    B(c, 66, 104, -112, '#343C48', 2); B(c, 48, -126, 40, '#343C48', 6); B(c, 15, 140, 60, '#D9A055', 4)
    gd = dict(mode='flat', ink='#D9A055', w=1.7)
    c.add(twig, 190, 26, 9, '#D9A055', '#E9C68C', at=(10, -30), r=18, cls='sway-l', **gd); c.add(twig, 170, -26, 8, '#D9A055', '#E9C68C', at=(-10, 40), r=-104, cls='sway-r', **gd)
    c.add(branch, 178, 36, 6, 56, 18, at=(-10, 20), r=-68, cls='sway-r', **ln); c.add(branch, 170, -30, 6, 56, 18, at=(30, 20), r=62, cls='sway-l', **ln)
    c.add(branch, 112, 22, 5, 46, 15, at=(0, 60), r=152, cls='sway-l', **ln); c.add(branch, 100, -16, 4, 44, 15, at=(-20, 60), r=-150, cls='sway-r', **ln)
    c.add(rose, 88, ('#D9959A', '#C97F86', '#B5676F', '#96505A'), at=(-32, -40), seed=6, **ik)
    c.add(rose, 62, ('#EFDDA6', '#E6CD88', '#D9B86A', '#C49E4E'), at=(72, 38), seed=11, **ik)
    c.add(wild, 38, '#F6EEDD', '#C9B9A0', '#D9A055', at=(-34, 82), mode='ink', ink='#262B33', w=1.5)
    c.add(bud, 27, '#D9959A', '#343C48', at=(58, -84), r=26, cls='sway-l', piv=(20, -10), **ik)


# --------------------------------------------------------------- awan
@spec('awan-emas', 'hero', bg='#FBF3E2', grain=True, sec=dict(head='framed', divider='cloud', edge='cloud', bg='soft'))
def _(c):
    p = dict(mode='ink', ink='#8A5517', w=1.8)
    c.raw(g(fill(f'M-118 0a118 118 0 1 0 236 0a118 118 0 1 0 -236 0Z', '#E9B55C'), 24, -52)); B(c, 40, -132, -138, '#F3DDB0', 3); B(c, 26, 142, 108, '#E3C083', 6)
    c.add(scloud, 126, '#F7E2B5', '#EDCE8E', at=(92, -136), cls='float', **p)
    c.add(branch, 210, -50, 7, 50, 14, '#7E8A4C', '#F4E3B8', at=(-30, 60), r=8, cls='sway-l', mode='ink', ink='#5C4312', w=1.5)
    c.add(peony, 62, ('#FFF8E8', '#FBE8C4', '#F3D39A', '#E5B565'), '#A8691E', at=(-20, -78), **p)
    c.add(wild, 34, '#FFF8E8', '#E5B565', '#C98A2B', at=(56, -14), **p)
    c.add(scloud, 208, '#FFFDF6', '#F7E7C6', at=(-26, 88), cls='float', **p)
    c.add(scloud, 148, '#EFC777', '#F6DDA6', at=(84, 140), cls='float', **p)
    c.add(scloud, 84, '#FFFDF6', '#FBF0D6', at=(-128, 156), cls='float', **p)


@spec('awan-merah', 'hero', bg='#FFF6F2', grain=True, sec=dict(head='script', divider='cloud', edge='cloud', bg='soft'))
def _(c):
    p = dict(mode='riso2', ink='#7E1128', w=2.0, off=(3.4, -3))
    c.raw(g(fill('M-124 0a124 124 0 1 0 248 0a124 124 0 1 0 -248 0Z', '#E8495F'), -10, -40)); B(c, 30, 138, -136, '#F6C2CA', 3)
    c.add(scloud, 120, '#FBD3D8', '#F6B7C0', at=(-98, -128), cls='float', **p)
    def crane():  # bangau kertas terbang
        s = S(smooth([(-6, 4), (-40, -26), (-92, -66), (-60, -14), (-28, 12)], k=.8), '#FFFFFF') + S(smooth([(6, 2), (30, -40), (74, -88), (58, -26), (28, 12)], k=.8), '#FFFFFF')
        for t in (.3, .5, .7): s += L(f'M{-14-60*t:.0f} {-2-22*t:.0f}L{-30-52*t:.0f} {-22-34*t:.0f}', .5) + L(f'M{16+40*t:.0f} {-4-18*t:.0f}L{18+48*t:.0f} {-22-52*t:.0f}', .5)
        s += S(smooth([(-34, 14), (-8, -4), (24, -2), (40, 10), (10, 24), (-20, 24)], k=.9), '#FFFFFF') + S('M-32 14L-84 34L-74 40L-26 23Z', '#7E1128')
        s += L(smooth([(38, 8), (62, 0), (78, -14), (96, -12)], False), 2.2) + S('M96 -18a8 6 0 1 1 -2 11Z', '#E8495F') + S('M103 -14L122 -9L102 -8Z', '#E3A53A')
        return s
    c.add(crane, at=(-6, -56), k=1.12, cls='float', **p)
    c.add(scloud, 190, '#FFFFFF', '#FBD9DD', at=(38, 88), cls='float', **p)
    c.add(scloud, 128, '#F08FA0', '#F6B7C0', at=(-98, 124), cls='float', **p)
    c.add(scloud, 84, '#FFFFFF', '#FDE6E8', at=(118, 156), cls='float', **p)


@spec('seigaiha-biru', 'hero', bg='#FBF6EC', sec=dict(head='stacked', divider='wave', edge='scallop', bg='soft', alt_dark=True, accent_dark='#FFFFFF'))
def _(c):
    p = dict(mode='ink', ink='#163C70', w=1.7)
    c.raw('<defs><clipPath id="sgc"><circle r="132"/></clipPath></defs><g transform="translate(6 -26)"><circle r="140" fill="none" stroke="#1D4F91" stroke-width="1.6"/><g clip-path="url(#sgc)"><rect x="-140" y="-140" width="280" height="280" fill="#DCE7F5"/>'
          + seigaiha(290, 190, 30, ('#1D4F91', '#FFFFFF', '#8FB0DB', '#FFFFFF', '#1D4F91'), -140, 6) + '</g></g>')
    B(c, 26, -146, 122, '#C8D6EA', 4)
    c.add(lambda: C(0, 0, 34, '#F0C75E', 1), at=(-52, -92), cls='float', **p)
    c.add(branch, 220, 54, 7, 44, 13, '#5E8A63', '#D9E6C4', at=(-112, 148), r=16, cls='sway-l', **p)
    c.add(branch, 150, 30, 6, 38, 12, '#5E8A63', '#D9E6C4', at=(-104, 148), r=62, cls='sway-l', **p)
    c.add(peony, 60, ('#FFFFFF', '#F2F6FC', '#DCE7F5', '#B9CFEA'), '#E3A93C', at=(66, 62), **p)
    c.add(wild, 40, '#FFFFFF', '#8FB0DB', '#F0C75E', at=(-22, 112), **p)
    c.add(wild, 26, '#8FB0DB', '#FFFFFF', '#F0C75E', at=(124, 116), **p)
    c.add(bud, 20, '#FFFFFF', '#5E8A63', at=(120, 14), r=34, cls='sway-l', piv=(66, 62), **p)


@spec('navy-blossom', 'hero', bg='#FBF7EC', sec=dict(head='script', divider='flower', edge='arch', bg='soft', alt_dark=True, accent_dark='#E3A93C'))
def _(c):
    p = dict(mode='ink', ink='#0D1830', w=2.1); nv = ('#27477F', '#5C7FBC', '#E3A93C')
    for x, y, r, k in [(-96, -52, -62, 1), (-104, 38, -100, 1), (-42, 128, -158, .95), (104, 26, 72, 1), (96, 112, 118, .95), (36, -140, 24, .9)]:
        c.add(leaf, 82, 27, '#3D6B57' if k == 1 else '#5D8A6B', '#CFE0B8', 6, 5, True, at=(x * .62, y * .62), r=r, k=k, cls='sway-l', **p)
    c.add(bud, 27, nv[1], '#3D6B57', at=(-98, -112), r=-30, cls='sway-r', piv=(-30, -30), **p)
    c.add(bud, 27, nv[1], '#3D6B57', at=(134, -40), r=58, cls='sway-l', piv=(40, 0), **p)
    c.add(bud, 24, nv[1], '#3D6B57', at=(-122, 108), r=-112, cls='sway-r', piv=(-30, 60), **p)
    c.add(wild, 80, *nv, at=(42, -74), seed=3, **p)
    c.add(wild, 86, *nv, at=(-30, 58), seed=5, **p)
    c.add(wild, 44, '#FFFFFF', '#8FA6CC', '#E3A93C', at=(76, 74), seed=7, **p)


@spec('daisy-samudra', 'hero', bg='#FDF3E3', grain=True, sec=dict(head='badge', divider='sun', edge='wave', bg='soft', alt_dark=True, accent_dark='#FFFFFF'))
def _(c):
    p = dict(mode='riso2', ink='#0F3F5A', w=1.9, off=(3.2, -2.8))
    B(c, 142, 0, -34, '#7FB4C4', 6, sx=1.06, sy=.95); B(c, 28, 146, 118, '#F2BE73', 4)
    def st(h, r, *a): return stem([(0, 0), (5, -h * .5), (0, -h)], 2.6, '#2F7A6B') + g(daisy(r, *a), 0, -h)
    c.add(leaf, 110, 18, '#2F7A6B', '#0F3F5A', 26, 4, at=(10, 172), r=44, cls='sway-l', **p)
    c.add(leaf, 104, 18, '#3F9483', '#0F3F5A', -26, 4, at=(-8, 172), r=-46, cls='sway-r', **p)
    c.add(st, 190, 50, '#FFF6E4', '#E08A2A', at=(-6, 172), r=-28, cls='sway-r', seed=2, **p)
    c.add(st, 170, 42, '#F7C98A', '#C96A1C', at=(6, 172), r=33, cls='sway-l', seed=4, **p)
    c.add(st, 226, 84, '#FFF6E4', '#E08A2A', 20, at=(0, 176), r=2, cls='sway-l', seed=3, **p)
    c.add(st, 92, 30, '#FFF6E4', '#E08A2A', 14, 1, at=(-2, 172), r=-14, cls='sway-r', seed=5, **p)


@spec('royal-lilac', 'hero', bg='#FBFAFF', sec=dict(head='script', divider='flower', edge='wave', bg='soft', alt_dark=True, accent_dark='#F2DC9A'))
def _(c):
    p = dict(mode='ink', ink='#1A2F78', w=1.9); L1 = ('#EDE8FB', '#D9CFF5', '#C0B1EC', '#A08CDD')
    B(c, 118, 40, -70, '#DDE5FA', 5); 
    c.add(euca, 190, -30, 8, 18, '#7F97D6', '#1A2F78', '#A9BBEA', at=(-20, 20), r=-38, cls='sway-r', **p)
    c.add(euca, 180, 30, 8, 18, '#7F97D6', '#1A2F78', '#A9BBEA', at=(24, 20), r=52, cls='sway-l', **p)
    c.add(euca, 150, 20, 7, 16, '#7F97D6', '#1A2F78', '#A9BBEA', at=(10, 60), r=140, cls='sway-l', **p)
    c.add(twig, 170, 20, 8, '#C9A24A', '#E4C46E', at=(0, 0), r=8, cls='sway-l', **p)
    c.add(twig, 150, -20, 8, '#C9A24A', '#E4C46E', at=(-20, 50), r=-108, cls='sway-r', **p)
    c.add(peony, 88, L1, '#E4C46E', at=(-28, -34), seed=4, **p)
    c.add(peony, 64, ('#FFFFFF', '#F4F1FD', '#E2DBF8', '#C0B1EC'), '#E4C46E', at=(68, 62), seed=8, **p)
    c.add(wild, 38, '#C0B1EC', '#8A74D2', '#E4C46E', at=(-60, 94), **p)
    c.add(wild, 26, '#FFFFFF', '#C0B1EC', '#E4C46E', at=(76, -62), **p)


@spec('cermin-mawar', 'hero', bg='#FBF8F4', sec=dict(head='framed', divider='flower', edge='none', bg='paper', alt_dark=True, accent_dark='#E8C38A'))
def _(c):
    p = dict(mode='flat', ink='#4A1D22', w=1.8); ma = ('#B23A48', '#9A2838', '#7E1B2A', '#5F1220'); pe = ('#F6D3BF', '#EFBEA4', '#E3A285', '#CF8567')
    B(c, 70, 122, -126, '#F3DDD3', 4); B(c, 44, -138, 26, '#EAD9D2', 7)
    c.raw('<g transform="translate(0 -22) rotate(6)"><rect x="-88" y="-148" width="176" height="296" rx="88" fill="#B8873A"/><rect x="-80" y="-140" width="160" height="280" rx="80" fill="#F0D9A6"/><rect x="-76" y="-136" width="152" height="272" rx="76" fill="#E7EDF0"/>'
          '<path d="M-52 -60L30 -128M-56 -20L62 -118M-10 118L70 50" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".75"/></g>')
    c.add(branch, 170, -40, 7, 44, 13, '#5D7352', '#C6D3B4', at=(-54, 118), r=-22, cls='sway-r', **p)
    c.add(euca, 150, 24, 7, 16, at=(-20, 128), r=78, cls='sway-l', **p)
    c.add(twig, 150, 30, 8, '#B8873A', '#E3B96C', at=(-60, 110), r=20, cls='sway-l', **p)
    c.add(euca, 130, 26, 6, 15, at=(74, -120), r=120, cls='sway-l', **p)
    c.add(branch, 110, -20, 5, 36, 11, '#5D7352', '#C6D3B4', at=(70, -128), r=-70, cls='sway-r', **p)
    c.add(rose, 54, pe, at=(12, 126), seed=5, **p); c.add(rose, 66, ma, at=(-66, 98), seed=2, **p)
    c.add(rose, 34, ma, at=(66, 146), seed=8, **p); c.add(rose, 38, ma, at=(88, -118), seed=9, **p); c.add(rose, 27, pe, at=(50, -146), seed=3, **p)


@spec('janur-mawar', 'hero', bg='#FBF7EF', sec=dict(head='badge', divider='flower', edge='scallop', bg='paper'))
def _(c):
    p = dict(mode='ink', ink='#2C1B12', w=1.9); rd = ('#D9283C', '#BE1A2E', '#A10F22', '#7C0918')
    c.add(janur, 156, '#F3E6BF', '#DCC27E', 23, 330, at=(8, -34), cls='breathe', **p)
    c.add(janur, 82, '#EAD79C', '#CDB067', 15, 330, at=(8, -34), cls='breathe', **p)
    for x, y, r in [(-70, 40, -120), (86, 34, 112), (-10, 96, -172)]:
        c.add(leaf, 84, 26, '#2F5B34', '#A9C48A', 6, 5, True, at=(x * .7, y), r=r, cls='sway-l', **p)
    c.add(palm, 150, 20, 11, '#3C6E40', 5, at=(-40, 96), r=-134, cls='sway-r', **p); c.add(palm, 150, -20, 11, '#3C6E40', 5, at=(50, 96), r=134, cls='sway-l', **p)
    c.add(rose, 76, rd, at=(-20, 16), seed=4, **p); c.add(rose, 56, ('#FFFDF6', '#FBF0DC', '#F2DFBD', '#E2C48F'), at=(66, 64), seed=7, **p)
    c.add(rose, 42, rd, at=(-64, 92), seed=9, **p); c.add(wild, 28, '#FFFFFF', '#DCC27E', '#E3B04A', at=(6, 112), **p)
    c.add(bud, 24, '#D9283C', '#2F5B34', at=(104, -8), r=44, cls='sway-l', piv=(60, 40), **p)


@spec('untai-kuning', 'hero', bg='#FFFDF6', sec=dict(head='script', divider='flower', edge='wave', bg='dots'),
      motif=lambda p=dict(mode='flat', ink='#6B4E0A', w=1.2): ([art(rose, 19, ('#FBD75A', '#F5C433', '#E3A91A', '#C98A0E'), **p), art(wild, 17, '#FBD75A', '#E3A91A', '#C9780E', 5, False, **p), art(wild, 14, '#FFFFFF', '#EFDDA0', '#C9780E', 5, False, **p)], [art(branch, 60, 10, 5, 16, 5, '#7F9A5A', '#DFE6C9', 1, **p), art(leaf, 30, 9, '#A9BF86', '#DFE6C9', **p)]))
def _(c):
    p = dict(mode='flat', ink='#6B4E0A', w=1.5)
    B(c, 150, 70, -110, '#DFE6C9', 5, sx=1.15, sy=.8); B(c, 62, -124, 54, '#FBEBB4', 3); B(c, 26, 134, 122, '#C9D6AE', 7)
    c.add(branch, 330, 60, 11, 60, 17, '#7F9A5A', '#DFE6C9', 2.2, at=(-190, -112), r=78, cls='sway-l', **p)
    q = random.Random(3)
    def untai(l, r0, cols):
        s = L(f'M0 0L0 {n1(l)}', .7, '#9C8A4A'); y = 10; i = 0
        while y < l:
            rr = r0 * (.55 + .45 * math.sin(math.pi * min(1, y / l * .9 + .1))); s += g(rose(rr, cols) if i % 3 == 2 else wild(rr, cols[0], cols[2], '#C9780E', 5, False), 0, y); y += rr * 1.75; i += 1
        return s + g(bud(9, cols[1], '#7F9A5A'), 0, l + 2, 180)
    ye = ('#FBD75A', '#F5C433', '#E3A91A', '#C98A0E'); wh = ('#FFFFFF', '#FBF3D6', '#EFDDA0', '#D9BE6A')
    for i, (x, y, l, r0, co) in enumerate([(-122, -118, 170, 15, wh), (-74, -128, 268, 20, ye), (-20, -142, 206, 17, ye), (34, -148, 300, 22, ye), (88, -146, 184, 16, wh), (136, -134, 246, 19, ye)]):
        c.add(untai, l, r0, co, at=(x, y), cls='swing', seed=i, **p)
    c.add(euca, 160, -30, 8, 16, '#A9BF86', '#6F8A4A', '#C3D3A6', at=(60, -140), r=-62, cls='sway-r', **p)
    c.add(branch, 150, 30, 7, 42, 12, '#7F9A5A', '#DFE6C9', at=(60, -146), r=96, cls='sway-l', **p)


@spec('lemon-drapery', 'hero', bg='#FFFDF3', grain=True, sec=dict(head='classic', divider='leaf', edge='none', bg='soft', alt_dark=True, accent_dark='#F2D97A'))
def _(c):
    p = dict(mode='riso', ink='#24502E', w=2.3, off=(3.4, -3))
    B(c, 140, 4, -30, '#FBEFAE', 4, sx=1.1); B(c, 26, -142, 124, '#CFE0B4', 5)
    c.add(lambda: stem([(-120, -40), (-60, -66), (10, -62), (80, -88), (150, -140)], 3.2, '#6B5A32'), cls='still', **p)
    for x, y, r, l in [(-108, -42, -58, 92), (-70, -62, 14, 88), (-26, -66, -30, 96), (30, -66, 20, 94), (70, -84, -24, 84), (112, -110, 62, 92), (-60, -62, 206, 80), (96, -98, 150, 86), (146, -138, 30, 66)]:
        c.add(leaf, l, l * .27, '#5F9A54' if int(l) % 4 else '#7FB56A', '#24502E', 8, 5, at=(x, y), r=r, cls='sway-l', **p)
    def gant(rr, h): return stem([(0, 0), (2, h * .5), (0, h)], 1.8, '#6B5A32') + g(lemon(rr), 0, h + rr * .98, 180)
    c.add(gant, 47, 26, at=(-46, -64), r=4, cls='swing', **p); c.add(gant, 53, 44, at=(24, -64), r=-3, cls='swing', **p); c.add(gant, 40, 24, at=(88, -92), r=-6, cls='swing', **p)
    c.add(lemonslice, 36, at=(-78, 112), cls='float', **p)
    c.add(wild, 26, '#FFFFFF', '#CFE0B4', '#F0C52A', at=(-94, -34), mode='riso2', ink='#24502E', w=1.9); c.add(wild, 21, '#FFFFFF', '#CFE0B4', '#F0C52A', at=(60, -112), mode='riso2', ink='#24502E', w=1.9)


@spec('bukit-kuning', 'hero', bg='#FFFDF5', grain=True, sec=dict(head='script', divider='sun', edge='hill', bg='paper'))
def _(c):
    p = dict(mode='riso2', ink='#33452A', w=1.8, off=(3, -2.6))
    c.raw('<defs><clipPath id="bkc"><path d="' + blob(158, 11, 8, .06, 1.03, .93) + '"/></clipPath></defs><g transform="translate(0 -30)"><g clip-path="url(#bkc)"><rect x="-200" y="-200" width="400" height="400" fill="#FBEFC6"/><circle cx="46" cy="-66" r="40" fill="#F0B429"/>'
          '<path d="M-200 0C-140 -60 -90 -50 -40 -14C10 -70 70 -56 200 6V200H-200Z" fill="#C9D9A6"/><path d="M-200 42C-120 0 -60 20 0 40C70 8 130 10 200 44V200H-200Z" fill="#8FB45F"/><path d="M-200 92C-130 60 -40 66 20 88C90 62 140 70 200 90V200H-200Z" fill="#5F8A3E"/>'
          '<path d="M-150 26q30 -14 60 -2M60 34q34 -16 70 -2M-60 76q40 -12 70 0M70 84q30 -12 60 0" stroke="#FFFDF5" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".7"/></g></g>')
    def st(h, r, a, kind): return stem([(0, 0), (3, -h * .5), (0, -h)], 2, '#3F6B2E') + g(leaf(38, 10, '#5F8A3E', '#33452A', 8, 0), 1, -h * .35, 52) + g(kind(r, *a), 0, -h)
    ye = ('#F7C93E', '#C97A12')
    for i, (x, h, r, a, ro) in enumerate([(-118, 96, 25, ye, -8), (-72, 140, 34, ye, -5), (-22, 98, 24, ('#FFFFFF', '#F0B429'), 3), (28, 158, 40, ye, 2), (80, 108, 28, ('#FFFFFF', '#F0B429'), 6), (122, 134, 30, ye, 9)]):
        c.add(st, h, r, a + (15,), daisy, at=(x, 180), r=ro, cls='sway-l' if i % 2 else 'sway-r', seed=i, **p)


@spec('balon-plum', 'hero', bg='#FBF7FA', sec=dict(head='badge', divider='heart', edge='scallop', bg='wash'))
def _(c):
    p = dict(mode='flat', ink='#3A1A4C', w=2.2)
    B(c, 124, 56, -76, '#EBD9EC', 5); B(c, 58, -122, 28, '#F6DCCF', 8); B(c, 22, 138, 90, '#D98D6E', 3)
    bal = [(-104, -40, 40, '#D9A7D0', -14), (104, -52, 42, '#EFB79F', 13), (-54, -104, 46, '#7B3F8C', -7), (54, -118, 48, '#A56BB5', 7), (0, -56, 54, '#532063', 0)]
    for i, (x, y, r, co, ro) in enumerate(bal):
        c.add(lambda: L(smooth([(x, y + r * 1.25), (x * .55, y * .3 + 60), (2, 118)], False, .95), .55, '#3A1A4C') + g(balloon(r, co), x, y, ro), cls='sway-l' if i % 2 else 'sway-r', piv=(2, 118), **p)
    c.add(lambda: L(smooth([(2, 118), (-8, 140), (4, 162), (-10, 184)], False, .95) + smooth([(2, 118), (14, 146), (4, 176)], False, .95), .6), cls='sway-l', piv=(2, 118), **p)
    c.add(euca, 74, 12, 5, 12, '#9DB08A', '#5F7A54', '#B9C9AE', at=(2, 122), r=-66, cls='sway-r', **p); c.add(euca, 74, -12, 5, 12, '#9DB08A', '#5F7A54', '#B9C9AE', at=(2, 122), r=66, cls='sway-l', **p)
    c.add(rose, 25, ('#F3C5B2', '#EBAF97', '#D98D6E', '#BE6F50'), at=(-10, 122), seed=2, **p); c.add(rose, 20, ('#B98AC6', '#A06DB0', '#7B3F8C', '#532063'), at=(24, 126), seed=5, **p)


@spec('ivory-arches', 'hero', bg='#FBFAF7', grain=True, sec=dict(head='stacked', divider='leaf', edge='none', bg='paper'))
def _(c):
    p = dict(mode='ink', ink='#3A342B', w=1.5)
    for x, y, w, h, co in [(-150, -96, 112, 240, '#EDE5D6'), (-52, -170, 128, 320, '#E2D5BF'), (62, -118, 104, 256, '#F1EBDF')]:
        c.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2}" fill="{co}"/><rect x="{x+7}" y="{y+7}" width="{w-14}" height="{h-14}" rx="{w/2-7}" fill="none" stroke="#B59C73" stroke-width=".9"/>')
    c.add(branch, 230, 50, 8, 48, 12, '#A9AC8E', '#F1EBDF', at=(-30, 150), r=6, cls='sway-l', **p)
    c.add(pampas, 220, 20, -40, '#EFE3CC', '#C4AE86', at=(-34, 150), r=-20, cls='sway-r', **p); c.add(pampas, 180, 18, 30, '#EFE3CC', '#C4AE86', at=(-16, 150), r=42, cls='sway-l', **p)
    c.add(branch, 140, -20, 6, 40, 11, '#A9AC8E', '#F1EBDF', at=(-40, 146), r=-74, cls='sway-r', **p)
    c.add(wild, 66, '#FFFFFF', '#D9D2C4', '#3A342B', 6, at=(18, 58), seed=3, **p); c.add(wild, 54, '#FFFFFF', '#D9D2C4', '#3A342B', 6, at=(-52, 106), seed=5, **p)
    c.add(wild, 38, '#FFFFFF', '#D9D2C4', '#3A342B', 6, at=(62, 128), seed=7, **p); c.add(bud, 22, '#FFFFFF', '#A9AC8E', at=(88, 14), r=30, cls='sway-l', piv=(20, 60), **p)


@spec('cream-grandeur', 'hero', bg='#FDFBF5', sec=dict(head='script', divider='flower', edge='wave', bg='paper'))
def _(c):
    p = dict(mode='ink', ink='#5A4526', w=1.8); cr = ('#FFFBEF', '#FAF0D6', '#F0DFB4', '#E0C687')
    B(c, 128, 26, -60, '#F3E8CC', 6)
    for x, y, r in [(-50, -60, -56), (-70, 20, -96), (64, 30, 84), (56, -70, 40), (-20, 96, -160), (60, 96, 140)]:
        c.add(leaf, 88, 25, '#C4AE72', '#FFFBEF', 8, 6, at=(x, y), r=r, cls='sway-l', **p)
    c.add(twig, 150, 20, 8, '#A88A4C', '#E0C687', at=(20, -80), r=14, cls='sway-l', **p); c.add(twig, 130, -20, 7, '#A88A4C', '#E0C687', at=(-60, 60), r=-124, cls='sway-r', **p)
    c.add(peony, 104, cr, '#C9973A', at=(-24, -40), seed=4, **p); c.add(peony, 72, ('#F6E3B4', '#EFD598', '#E0C073', '#C9A24E'), '#8A6420', at=(74, 66), seed=6, **p)
    c.add(peony, 46, cr, '#C9973A', at=(-66, 98), seed=9, **p); c.add(rose, 26, cr, at=(84, -62), seed=3, **p)


@spec('tropis-putih', 'hero', bg='#FAFBFA', sec=dict(head='classic', divider='leaf', edge='wave', bg='soft'))
def _(c):
    p = dict(mode='ink', ink='#17301D', w=1.9)
    B(c, 60, 124, 112, '#F6DDE5', 3); B(c, 40, -136, -132, '#DCE9DD', 5)
    c.add(palm, 210, 30, 15, '#5F9A6A', 7, at=(20, 40), r=24, cls='sway-l', **p); c.add(palm, 190, -30, 14, '#5F9A6A', 7, at=(-20, 40), r=-52, cls='sway-r', **p)
    c.add(monstera, 82, '#2F6B45', '#A9D0AE', at=(-74, 46), r=-104, cls='sway-r', piv=(0, 40), **p); c.add(monstera, 88, '#3F7D50', '#BFDDC0', at=(84, -10), r=74, cls='sway-l', piv=(0, 30), **p)
    c.add(palm, 122, 14, 11, '#3F7D50', 5, at=(10, 60), r=140, cls='sway-l', **p)
    c.add(hibiscus, 82, '#FFFFFF', '#E39AB2', '#F0B94A', at=(-22, -22), seed=2, **p); c.add(hibiscus, 58, '#FBE3EA', '#D98FA8', '#F0B94A', at=(52, 74), seed=4, **p)
    c.add(wild, 30, '#FFFFFF', '#F3D9A0', '#F0C75E', 5, False, at=(-58, 86), **p); c.add(wild, 24, '#FFFFFF', '#F3D9A0', '#F0C75E', 5, False, at=(-18, 122), **p)


@spec('rose-crescent', 'hero', bg='#FFFBF8', sec=dict(head='script', divider='flower', edge='scallop', bg='paper', alt_dark=True, accent_dark='#F0CF8A'))
def _(c):
    p = dict(mode='flat', ink='#4A0A12', w=1.8)
    c.raw('<g transform="translate(14 -24)"><circle r="146" fill="#F8E4DE"/><circle r="140" fill="none" stroke="#C9A24E" stroke-width="1.8"/><circle r="133" fill="none" stroke="#C9A24E" stroke-width=".8"/></g>')
    q = random.Random(4); pal = [('#D2202E', '#B5121F', '#930C18', '#6E0711'), ('#E88F88', '#D96E69', '#BF4B4A', '#9A3035'), ('#FBE7DC', '#F6D3C4', '#EBB7A4', '#D99782')]
    pts = [(a, 26 + 34 * math.sin(math.pi * (a - 70) / 225) ** 1.2) for a in (86, 106, 130, 160, 194, 226, 252, 272, 288)]
    for a, r in pts[::1]:
        x, y = pol(a, 138)
        for d in (-1, 1): c.add(leaf, r * 1.25 + 12, r * .4 + 4, '#4F6B45', '#B9C9A0', 5, 4, at=(x + 14, y - 24), r=a + d * 62 + q.uniform(-14, 14), cls='sway-l' if d > 0 else 'sway-r', **p)
    for i, (a, r) in enumerate(sorted(pts, key=lambda t: t[1])):
        x, y = pol(a, 138); c.add(rose, r, pal[[1, 2, 0, 1, 0, 2, 0, 1, 0][i]], at=(x + 14, y - 24), seed=i + 2, **p)
    c.add(twig, 90, 20, 7, '#C9A24E', '#E4C47A', at=(154, -30), r=-6, cls='sway-l', **p); c.add(twig, 90, 20, 7, '#C9A24E', '#E4C47A', at=(-116, -72), r=14, cls='sway-l', **p)


@spec('anthurium-jingga', 'hero', bg='#FFFAF5', grain=True, sec=dict(head='badge', divider='leaf', edge='none', bg='wash'))
def _(c):
    p = dict(mode='riso', ink='#8E1F1A', w=2.4, off=(3.6, -3)); q = dict(p, ink='#1F4A2C')
    B(c, 142, 2, -34, '#FBD9B4', 6, sx=1.04); B(c, 28, -142, 120, '#CFDDBE', 4)
    c.add(monstera, 70, '#5C8F55', '#1F4A2C', at=(-86, 66), r=-66, cls='sway-r', piv=(0, 160), **q); c.add(leaf, 150, 34, '#3F6B3A', '#1F4A2C', 20, 7, at=(8, 176), r=52, cls='sway-l', **q)
    def st(h, rr, co): return stem([(0, 0), (5, -h * .5), (0, -h)], 2.8, '#3F6B3A') + g(anthurium(rr, co), 0, -h)
    c.add(st, 200, 44, '#F28A4B', at=(-4, 178), r=-24, cls='sway-r', **p); c.add(st, 184, 48, '#D2402A', at=(8, 178), r=27, cls='sway-l', **p); c.add(st, 224, 66, '#EE6A2E', at=(0, 180), r=0, cls='sway-l', **p)


@spec('gapura-oranye', 'hero', bg='#FFF9F3', sec=dict(head='script', divider='flower', edge='hill', bg='paper'))
def _(c):
    p = dict(mode='ink', ink='#3E1A0E', w=1.9)
    for x, y, r, col in [(-40, -60, -40, '#4F7A3C'), (-70, 10, -88, '#5F8E48'), (70, -10, 74, '#4F7A3C'), (50, 70, 128, '#5F8E48'), (-30, 90, -160, '#4F7A3C'), (20, -90, 18, '#5F8E48')]:
        c.add(leaf, 92, 24, col, '#CFE0A8', 8, 5, at=(x * .6, y * .6), r=r, cls='sway-l', **p)
    c.add(branch, 150, 26, 6, 36, 10, '#7FA05F', '#3E1A0E', 1.3, 48, .45, None, True, '#E8902E', at=(40, -40), r=48, cls='sway-l', **p)
    c.add(branch, 150, -26, 6, 36, 10, '#7FA05F', '#3E1A0E', 1.3, 48, .45, None, True, '#E8902E', at=(-40, 40), r=-124, cls='sway-r', **p)
    c.add(lily, 108, '#F58A3C', '#EE7428', '#7E2A10', '#8E2A12', at=(-20, -48), r=12, seed=3, **p); c.add(lily, 78, '#FBB45E', '#F39C3C', '#7E2A10', '#B5521E', at=(62, 72), r=40, seed=6, **p)
    c.add(rose, 48, ('#FFE9D2', '#FBD3AE', '#F2B27F', '#DE8C52'), at=(-64, 74), seed=4, **p); c.add(rose, 30, ('#E4572E', '#CF4420', '#AE3214', '#87220B'), at=(-14, 116), seed=8, **p)


@spec('pampas-senja', 'hero', bg='#FDF8F2', sec=dict(head='stacked', divider='leaf', edge='hill', bg='paper', alt_dark=True, accent_dark='#F1CFA0'))
def _(c):
    p = dict(mode='flat', ink='#4F2A18', w=1.8)
    c.raw(g(fill('M-96 0a96 96 0 1 0 192 0a96 96 0 1 0 -192 0Z', '#E9A66B'), 34, -78)); B(c, 72, -112, 6, '#F1DCC4', 5); B(c, 34, 134, 72, '#D9B493', 3)
    c.add(pampas, 300, 30, -54, '#F3E3C6', '#D0AA78', at=(6, 134), r=-14, cls='sway-r', **p); c.add(pampas, 310, 32, 50, '#F3E3C6', '#D0AA78', at=(10, 134), r=8, cls='sway-l', **p); c.add(pampas, 230, 26, 40, '#EBD3AC', '#C09560', at=(14, 134), r=40, cls='sway-l', **p)
    c.add(blade, 220, 12, -40, '#A8522A', at=(4, 134), r=-44, cls='sway-r', **p); c.add(blade, 200, 12, 30, '#7A3B1E', at=(14, 134), r=58, cls='sway-l', **p); c.add(blade, 230, 11, 16, '#C97B4A', at=(8, 134), r=-2, cls='sway-l', **p)
    c.add(twig, 200, -20, 9, '#B98B4E', '#D9B06A', at=(4, 134), r=-28, cls='sway-r', **p); c.add(twig, 200, 20, 9, '#B98B4E', '#D9B06A', at=(12, 134), r=26, cls='sway-l', **p)
    c.add(rose, 46, ('#D98A5E', '#C46F42', '#A8522A', '#7F3A1A'), at=(-14, 74), seed=3, **p); c.add(rose, 34, ('#F6E3CF', '#EFD0B2', '#E0B48C', '#C9935F'), at=(42, 92), seed=6, **p)
    c.add(lambda: L(smooth([(-22, 128), (4, 122), (32, 130), (30, 140), (4, 136), (-20, 140), (-22, 128)], False), 1, '#4F2A18') + L(smooth([(6, 132), (40, 146), (62, 138), (92, 160)], False), .8, '#4F2A18') + L(smooth([(4, 132), (-22, 154), (-14, 172), (-52, 184)], False), .8, '#4F2A18')
          + ''.join(L(f'M{4+i*3} 136L{-14+i*13} 186', .8, '#7A3B1E') for i in range(4)), cls='still', **p)


@spec('zaitun-velvet', 'hero', bg='#F8F8F4', sec=dict(head='framed', divider='leaf', edge='none', bg='paper', alt_dark=True, accent_dark='#E2CE98'))
def _(c):
    p = dict(mode='ink', ink='#26301E', w=1.7); ol = ('#6F7F52', '#D3D9B8')
    B(c, 116, 40, -64, '#DDE2CD', 5); B(c, 34, -134, 116, '#E9DDB9', 3)
    for (x, y, l, b, r, cl) in [(-6, 40, 210, 40, -34, 'sway-r'), (10, 30, 220, 40, 28, 'sway-l'), (10, 50, 170, -30, 92, 'sway-l'), (-10, 60, 170, 30, -104, 'sway-r'), (0, 80, 92, 8, 160, 'sway-l')]:
        c.add(branch, l, b, 7, 52, 10, ol[0], ol[1], 1.5, 40, .4, '#8A9A68', True, '#3F4A2C' if l > 180 else '#B59A5A', at=(x, y), r=r, cls=cl, **p)
    wh = ('#FFFFFF', '#F7F6EC', '#EAE8D6', '#D6D2B4')
    c.add(rose, 78, wh, at=(-24, 2), seed=4, **p); c.add(rose, 58, wh, at=(60, 62), seed=7, **p); c.add(rose, 40, ('#E9DDB9', '#DCCB9A', '#C9B377', '#B59A5A'), at=(-44, 90), seed=9, **p); c.add(rose, 27, wh, at=(56, -26), seed=3, **p)


# =============================================================== POLA + PANEL (Indigo Bloom)
@spec('sogan-parang', 'pola', bg='#1B110B', panel=('#F8EEDB', '#C7782B'), sec=dict(head='framed', divider='parang', edge='zigzag', bg='soft', alt_dark=True, accent_dark='#E9BE7E'))
def _(c, W, H, m):
    p = dict(mode='flat', ink='#2A170B', w=1.6)
    def par():  # bidang parang: pita diagonal berisi lekuk S
        s, st, h = '', 92 if m else 116, 1 if m else 1.26
        for i in range(-2, 22):
            x = i * st * 1.35
            row = ''.join(g(f'<path d="M-{26*h:.0f} {14*h:.0f}C-{16*h:.0f} -{22*h:.0f} {4*h:.0f} -{20*h:.0f} 0 0C-{4*h:.0f} {20*h:.0f} {16*h:.0f} {22*h:.0f} {26*h:.0f} -{14*h:.0f}" fill="none" stroke="#7A4A22" stroke-width="{9*h:.0f}" stroke-linecap="round"/><path d="M-{26*h:.0f} {14*h:.0f}C-{16*h:.0f} -{22*h:.0f} {4*h:.0f} -{20*h:.0f} 0 0C-{4*h:.0f} {20*h:.0f} {16*h:.0f} {22*h:.0f} {26*h:.0f} -{14*h:.0f}" fill="none" stroke="#C7893F" stroke-width="1.6"/>', 0, j * 40 * h) for j in range(-22, 22))
            s += g(row + f'<path d="M{42*h:.0f} -1200V1200M{49*h:.0f} -1200V1200" stroke="#A8692E" stroke-width="1.6"/>', x - 60, H / 2, 38)
        return s
    return dict(base=par(), big=[(lambda k: g(art(daisy, 46 * k, '#D98B3A', '#3B2010', 12, 2, '#F6DDAE', **p))), (lambda k: g(art(wild, 40 * k, '#F3D9A8', '#B5713A', '#8A4B1C', **p)))],
                small=[lambda k: art(wild, 17 * k, '#F6E6C8', '#B5713A', '#C7782B', 5, False, **p), lambda k: art(leaf, 50 * k, 14 * k, '#8A4B1C', '#F3D9A8', 5, 5, **p), lambda k: art(leaf, 42 * k, 12 * k, '#A8642F', '#F3D9A8', 4, 4, **p)],
                ntry=26, hero=[(daisy, (74, '#D98B3A', '#3B2010', 14, 2, '#F6DDAE')), (daisy, (92, '#E09A48', '#3B2010', 16, 2, '#F6DDAE'))], leafs=(leaf, (118, 31, '#8A4B1C', '#F3D9A8', 8, 8)), pen=p)


@spec('mega-mendung-biru', 'pola', bg='#23407A', panel=('#FFFAF0', '#C9A227'), sec=dict(head='framed', divider='cloud', edge='cloud', bg='soft'))
def _(c, W, H, m):
    p = dict(mode='flat', ink='#0F2148', w=1.5); b1 = ('#132A5C', '#33589C', '#6F98D2', '#C3D9F2'); b2 = ('#C9A227', '#F3E3B0', '#FFFAF0', '#FFFFFF')
    return dict(base='', big=[lambda k: art(cloud, 150 * k, b1, '#FFFFFF', **p), lambda k: art(cloud, 130 * k, ('#5E86C4', '#8FB0DE', '#C3D9F2', '#FFFFFF'), '#C9A227', **p)],
                small=[lambda k: art(cloud, 76 * k, b2, '#C9A227', 1, **p), lambda k: g(art(spiral, 13 * k, 2, 1.4, '#C9A227', **p)), lambda k: fill(f'M{-3*k} 0a{3*k} {3*k} 0 1 0 {6*k} 0a{3*k} {3*k} 0 1 0 {-6*k} 0Z', '#F3E3B0')],
                rot=(-8, 8), hero=[(cloud, (178, b1, '#FFFFFF')), (cloud, (232, b1, '#FFFFFF'))], leafs=(cloud, (112, b2, '#C9A227', 2)), leafrot=(0, 0), cls='float', pen=p, hero_off=(-6, 30))


@spec('paisley-navy', 'pola', bg='#14265C', panel=('#FAF5EA', '#C39A5A'), sec=dict(head='framed', divider='flower', edge='arch', bg='soft', alt_dark=True, accent_dark='#E3C48C'))
def _(c, W, H, m):
    p = dict(mode='flat', ink='#0B1740', w=1.5); A_ = ('#F6EBD3', '#2BA3B5', '#17306E', '#E3A93C'); B_ = ('#2BA3B5', '#F6EBD3', '#E3A93C', '#C2543A')
    return dict(base='', big=[lambda k: art(paisley, 40 * k, A_, **p), lambda k: art(paisley, 36 * k, B_, **p), lambda k: art(daisy, 30 * k, '#F6EBD3', '#E3A93C', 12, 2, '#C2543A', **p)],
                small=[lambda k: art(wild, 16 * k, '#7FCBD6', '#17306E', '#E3A93C', 5, False, **p), lambda k: art(branch, 56 * k, 8 * k, 4, 16 * k, 5 * k, '#C39A5A', '#F6EBD3', 1, **p), lambda k: art(leaf, 38 * k, 11 * k, '#2BA3B5', '#F6EBD3', 4, 4, **p)],
                hero=[(paisley, (70, A_)), (paisley, (88, B_))], herorot=(-38, 142), leafs=(branch, (128, 18, 6, 38, 12, '#C39A5A', '#F6EBD3', 1.6)), pen=p)


@spec('sekar-biru', 'pola', bg='#1F3A5A', panel=('#FBF4EA', '#B5672F'), sec=dict(head='framed', divider='flower', edge='scallop', bg='soft', alt_dark=True, accent_dark='#E9B98A'))
def _(c, W, H, m):
    p = dict(mode='flat', ink='#12243C', w=1.6); bl = ('#BFD6EE', '#6F98C4', '#D97B3A')
    return dict(base='', big=[lambda k: art(wild, 44 * k, *bl, **p), lambda k: art(peony, 40 * k, ('#DCE9F6', '#BFD6EE', '#9DBCDD', '#6F98C4'), '#D97B3A', **p)],
                small=[lambda k: art(daisy, 17 * k, '#FBF4EA', '#D97B3A', 11, 1, **p), lambda k: art(leaf, 54 * k, 15 * k, '#B5672F', '#F3CDA6', 5, 5, **p), lambda k: art(leaf, 44 * k, 12 * k, '#8E4A1C', '#F3CDA6', 4, 4, **p)],
                hero=[(peony, (74, ('#DCE9F6', '#BFD6EE', '#9DBCDD', '#6F98C4'), '#D97B3A')), (peony, (94, ('#DCE9F6', '#BFD6EE', '#9DBCDD', '#6F98C4'), '#D97B3A'))], leafs=(leaf, (122, 32, '#B5672F', '#F3CDA6', 8, 8)), pen=p)


@spec('plum-velvet', 'pola', bg='#3A1546', panel=('#FBF6F9', '#C9A24E'), sec=dict(head='framed', divider='flower', edge='none', bg='soft', alt_dark=True, accent_dark='#E2C27A'))
def _(c, W, H, m):
    p = dict(mode='ink', ink='#E2C27A', w=1.25); P1 = ('#8A3F96', '#73307F', '#5A2464', '#43174C'); P2 = ('#C98BB8', '#B26FA2', '#96508A', '#73307F')
    return dict(base='', big=[lambda k: art(rose, 40 * k, P1, **p), lambda k: art(peony, 42 * k, P2, '#E2C27A', **p)],
                small=[lambda k: art(rose, 18 * k, ('#E9CBDD', '#DDB3CC', '#C98BB8', '#B26FA2'), **p), lambda k: art(leaf, 54 * k, 14 * k, '#4E2A5E', '#E2C27A', 5, 5, **p), lambda k: art(twig, 60 * k, 8 * k, 6, '#C9A24E', '#E2C27A', **p)],
                hero=[(peony, (76, P2, '#E2C27A')), (peony, (96, P1, '#E2C27A'))], leafs=(leaf, (120, 30, '#5E3470', '#E2C27A', 8, 8)), pen=p)
