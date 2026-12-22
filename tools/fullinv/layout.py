"""Tata letak undangan lengkap (11 section) sebagai satu file SVG panjang.

Konvensi impor shafwah: teks contoh di grup id="txt_*", ornamen hidup id="orn_<gerak>_*",
batas cover id="sec_cover". Laptop lebar 1440, HP lebar 390.
"""
import math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'patterns'))
from motifs import f, g, path, circle  # noqa: E402

AR = 'وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُمْ مِنْ أَنْفُسِكُمْ أَزْوَاجًا لِتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً'
AYAT = ('Dan di antara tanda-tanda kebesaran-Nya ialah Dia menciptakan pasangan-pasangan untukmu dari jenismu sendiri, '
        'agar kamu cenderung dan merasa tenteram kepadanya, dan Dia menjadikan di antaramu rasa kasih dan sayang.')

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def wrap(text, size, maxw, k=.5):
    words, lines, cur = text.split(), [], ''
    lim = maxw / (size * k)
    for w in words:
        if len(cur) + len(w) + 1 > lim and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur: lines.append(cur)
    return lines


class Page:
    def __init__(self, S, mobile):
        self.S, self.m = S, mobile
        self.W = 390 if mobile else 1440
        self.C = S['colors']
        self.F = S['fonts']
        self.parts, self.defs = [], []
        self.y = 0
        self.n = 0
        self.rnd = random.Random(hash(S['slug']) % 9999 + (7 if mobile else 3))

    # ---------- dasar ----------
    def uid(self, p='u'):
        self.n += 1
        return f'{p}{self.n}'

    def text(self, x, y, s, size, fill=None, fam='body', weight=400, anchor='middle', ls=0, italic=False, op=None, extra=''):
        fam = {'head': self.F['heading'], 'script': self.F['script'], 'body': self.F['body'], 'arab': 'Amiri'}.get(fam, fam)
        a = (f'<text x="{f(float(x))}" y="{f(float(y))}" font-family="\'{fam}\'" font-size="{f(float(size))}" fill="{fill or self.C["text"]}"'
             f' text-anchor="{anchor}"')
        if weight != 400: a += f' font-weight="{weight}"'
        if ls: a += f' letter-spacing="{f(float(ls))}"'
        if italic: a += ' font-style="italic"'
        if op is not None: a += f' opacity="{op}"'
        return a + extra + f'>{esc(s)}</text>'

    def para(self, x, y, s, size, maxw, lh=1.6, **k):
        out = []
        kw = k.pop('kw', .5)
        lines = wrap(s, size, maxw, kw)
        for i, ln in enumerate(lines):
            out.append(self.text(x, y + i * size * lh, ln, size, **k))
        return ''.join(out), len(lines) * size * lh

    def card(self, x, y, w, h, kind=None, fill=None, stroke=None, shadow=True):
        kind = kind or self.S['card']
        fill = fill or self.C['surface']; stroke = stroke or self.C['line']
        sh = ' filter="url(#cardsh)"' if shadow else ''
        if kind == 'pill':
            rx, ry = w / 2, min(160, h * .3)
            d = f'M{f(x)} {f(y+ry)}A{f(rx)} {f(ry)} 0 0 1 {f(x+w)} {f(y+ry)}V{f(y+h-ry)}A{f(rx)} {f(ry)} 0 0 1 {f(x)} {f(y+h-ry)}Z'
            return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{sh}/>'
        if kind == 'arch':
            r = min(w / 2, 160)
            d = f'M{f(x)} {f(y+h-16)}V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+r)} {f(y)}H{f(x+w-r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h-16)}Q{f(x+w)} {f(y+h)} {f(x+w-16)} {f(y+h)}H{f(x+16)}Q{f(x)} {f(y+h)} {f(x)} {f(y+h-16)}Z'
            return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{sh}/>'
        if kind == 'square':
            return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{sh}/>'
                    f'<rect x="{f(x+7)}" y="{f(y+7)}" width="{f(w-14)}" height="{f(h-14)}" fill="none" stroke="{stroke}" stroke-width=".8"/>')
        if kind == 'outline':
            return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16" fill="{fill}" fill-opacity=".9" stroke="{stroke}" stroke-width="1.4"/>'
        return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="1"{sh}/>'

    def button(self, cx, y, label, ghost=False, w=None, h=None):
        h = h or (42 if self.m else 46)
        w = w or max(150, len(label) * (8.6 if self.m else 9.4) + 48)
        rx = 2 if self.S['card'] == 'square' else h / 2
        C = self.C
        fill, tc = (('none', C['primary']) if ghost else (C['primary'], C['on_primary']))
        b = f'<rect x="{f(cx-w/2)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}" stroke="{C["primary"]}" stroke-width="1.3"/>'
        t = self.text(cx, y + h / 2 + 4.5, label.upper(), 12 if self.m else 13, tc, weight=600, ls=1.4)
        return b, t, h

    def photo(self, cx, y, w, h, shape=None):
        shape = shape or self.S['photo']
        C = self.C
        cid = self.uid('ph')
        if shape == 'circle':
            r = min(w, h) / 2
            sh = f'<circle cx="{f(cx)}" cy="{f(y+r)}" r="{f(r)}"/>'; h = 2 * r
        elif shape == 'pill':
            x0 = cx - w / 2; r = w / 2
            sh = f'<path d="M{f(x0)} {f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x0+w)} {f(y+r)}V{f(y+h-r)}A{f(r)} {f(r)} 0 0 1 {f(x0)} {f(y+h-r)}Z"/>'
        elif shape == 'arch':
            x0 = cx - w / 2
            sh = f'<path d="M{f(x0)} {f(y+h)}V{f(y+w/2)}A{f(w/2)} {f(w/2)} 0 0 1 {f(x0+w)} {f(y+w/2)}V{f(y+h)}Z"/>'
        else:
            sh = f'<rect x="{f(cx-w/2)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{18 if shape == "rounded" else 0}"/>'
        self.defs.append(f'<clipPath id="{cid}">{sh}</clipPath>')
        # siluet placeholder
        hx, hy = cx, y + h * .42
        body = (f'<rect x="{f(cx-w)}" y="{f(y-5)}" width="{f(w*2)}" height="{f(h+10)}" fill="{C["alt"]}"/>'
                + circle(hx, hy, w * .17, C['line']) + f'<ellipse cx="{f(hx)}" cy="{f(y+h*.92)}" rx="{f(w*.36)}" ry="{f(h*.3)}" fill="{C["line"]}"/>')
        ring = sh.replace('/>', f' fill="none" stroke="{C["surface"]}" stroke-width="5"/>')
        ring2 = sh.replace('/>', f' fill="none" stroke="{C["line"]}" stroke-width="1.2" transform="translate({f(cx)} {f(y+h/2)}) scale(1.07) translate({f(-cx)} {f(-(y+h/2))})"/>')
        return f'<g clip-path="url(#{cid})">{body}</g>{ring}{ring2}', h

    def divider(self, cx, y, op=1):
        C = self.C
        L = 50 if self.m else 64
        o = path(f'M{f(cx-L-16)} {f(y)}H{f(cx-16)}M{f(cx+16)} {f(y)}H{f(cx+L+16)}', 'none', C['accent'], 1, op=.7 * op)
        o += g(self.S['mini'](), cx, y, 0, .32 if self.m else .38)
        return o

    def header(self, cx, y, eyebrow, title, dark=False):
        C = self.C
        tc = C['text']
        ts = 34 if self.m else 48
        tf = 'script' if self.S.get('title') == 'script' else 'head'
        if tf == 'script': ts *= 1.18
        t = self.text(cx, y, eyebrow.upper(), 11 if self.m else 12, C['accent'], weight=600, ls=3.2)
        t += self.text(cx, y + ts * 1.1 + 4, title, ts, tc, fam=tf)
        dv = self.divider(cx, y + ts * 1.1 + (26 if self.m else 34))
        return t, dv, ts * 1.1 + (50 if self.m else 64)

    def orn(self, cls, svg, x, y, r=0, s=1, origin='50% 50%', delay=0):
        i = self.uid('')
        return (f'<g id="orn_{cls}_{i}" class="orn orn-{cls}" style="transform-origin:{origin};animation-delay:{delay:.1f}s">'
                f'{g(svg, x, y, r, s)}</g>')

    # ---------- latar section ----------
    def bg(self, y, h, kind, color):
        W = self.W
        o = f'<rect x="0" y="{f(y)}" width="{W}" height="{f(h)}" fill="{color}"/>'
        if kind == 'pattern':
            o += f'<rect x="0" y="{f(y)}" width="{W}" height="{f(h)}" fill="url(#pat{"m" if self.m else ""})"/>'
        elif kind == 'faint':
            o += f'<rect x="0" y="{f(y)}" width="{W}" height="{f(h)}" fill="url(#pat{"m" if self.m else ""})" opacity="{self.S.get("faint", .09)}"/>'
        return o

    def corners(self, y, h, idx, big=False):
        """dua kluster ornamen di sudut section (bergantian sisi)."""
        W, S = self.W, self.S
        s = (.8 if self.m else 1.2) * (1.25 if big else 1) * S.get('ck', 1)
        cl = S['cluster']
        st = s * (.62 if self.m else 1)   # sudut atas lebih kecil agar tidak menabrak judul
        if idx % 2 == 0:
            a = self.orn('sway-l', cl(self.rnd), 0, y, 0, st, '0% 0%', .2)
            b = self.orn('sway-r', g(cl(self.rnd), 0, 0, 180), W, y + h, 0, s, '100% 100%', 1.1)
        else:
            a = self.orn('sway-l', g(cl(self.rnd), 0, 0, 90), 0, y + h, 0, s, '0% 100%', .4)
            b = self.orn('sway-r', g(cl(self.rnd), 0, 0, -90), W, y, 0, st, '100% 0%', 1.3)
        return a + b

    def section(self, key, h, bgkind, color, body, txt, idx, big=False, corners=True):
        y, W = self.y, self.W
        cid = self.uid('sc')
        self.defs.append(f'<clipPath id="{cid}"><rect x="0" y="{f(y)}" width="{W}" height="{f(h)}"/></clipPath>')
        orn = self.corners(y, h, idx, big) if corners else ''
        self.parts.append(f'<g id="sec_{key}" clip-path="url(#{cid})">{self.bg(y, h, bgkind, color)}{orn}{body}<g id="txt_{key}">{txt}</g></g>')
        self.y += h


# ---------- section ----------
NAMES = ('Nadia', 'Fikri')

def sec_cover(P):
    S, C, W, m = P.S, P.C, P.W, P.m
    H = 844 if m else 900
    y = P.y
    body = f'<rect id="sec_cover" x="0" y="0" width="{W}" height="{H}" fill="{S["bg"]}"/>'
    body += f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#pat{"m" if m else ""})"/>'
    if S.get('cover_extra'): body += S['cover_extra'](P, W, H)
    pw, ph = (300, 520) if m else (520, 640)
    cy = H * (.52 if m else .5)
    x0, y0 = W / 2 - pw / 2, cy - ph / 2
    shape, pf, ps = S['panel']
    body += panel_shape(shape, x0, y0, pw, ph, pf, ps, m)
    # ornamen hidup di sudut panel
    s = (1.0 if m else 1.5) * S.get('pk', 1)
    hero = S['hero']
    orns = [P.orn('sway-l', hero(P.rnd), x0 + 8, y0 + 18, -30, s, '50% 90%', 0),
            P.orn('grow', hero(P.rnd), x0 + pw - 8, y0 + ph - 14, 150, s * 1.05, '50% 50%', .5),
            P.orn('sway-r', S['cluster'](P.rnd), W, 0, 180, s * .8, '100% 0%', .9),
            P.orn('sway-l', S['cluster'](P.rnd), 0, H, 0, s * .8, '0% 100%', 1.2)]
    for i, (fx, fy) in enumerate([(.86, .1), (.14, .9)] if m else [(.82, .14), (.18, .86), (.9, .62)]):
        orns.append(P.orn('float', S['mini'](), W * fx, H * fy, 0, (.8 if m else 1.1), '50% 50%', i * .7))
    body += ''.join(orns)
    tc = S.get('tc', C['text'])
    ns = 50 if m else 68
    t = P.text(W / 2, cy - (150 if m else 180), 'THE WEDDING OF', 11 if m else 13, tc, weight=600, ls=4)
    t += P.text(W / 2, cy - (88 if m else 102), NAMES[0], ns, tc, fam='script' if S.get('title') == 'script' else 'head')
    t += P.text(W / 2, cy - (40 if m else 40), '&', ns * .6, C['accent'], fam='script')
    t += P.text(W / 2, cy + (18 if m else 34), NAMES[1], ns, tc, fam='script' if S.get('title') == 'script' else 'head')
    t += P.text(W / 2, cy + (60 if m else 84), 'SABTU, 14 FEBRUARI 2027', 11 if m else 13, tc, weight=600, ls=2.6)
    t += P.text(W / 2, cy + (100 if m else 130), 'Kepada Yth. Bapak/Ibu/Saudara/i', 11 if m else 13, C['muted'])
    t += P.text(W / 2, cy + (126 if m else 160), 'Nama Tamu', 18 if m else 22, tc, fam='head', weight=600)
    b, bt, bh = P.button(W / 2, cy + (148 if m else 186), 'Buka Undangan', w=180 if m else 210)
    P.defs.append('')
    P.parts.append(f'<g id="sec_cover_group">{body}{b}<g id="txt_cover">{t}{bt}</g></g>')
    P.y += H

def panel_shape(shape, x0, y0, w, h, fill, stroke, m):
    def sh(d):
        a, b, ww, hh = x0 + d, y0 + d, w - 2 * d, h - 2 * d
        if shape == 'pill':
            r = ww / 2
            return f'<path d="M{f(a)} {f(b+r)}A{f(r)} {f(r)} 0 0 1 {f(a+ww)} {f(b+r)}V{f(b+hh-r)}A{f(r)} {f(r)} 0 0 1 {f(a)} {f(b+hh-r)}Z"'
        if shape == 'arch':
            r = ww / 2
            return f'<path d="M{f(a)} {f(b+hh)}V{f(b+r)}A{f(r)} {f(r)} 0 0 1 {f(a+ww)} {f(b+r)}V{f(b+hh)}Z"'
        if shape == 'oval':
            return f'<ellipse cx="{f(x0+w/2)}" cy="{f(y0+h/2)}" rx="{f(ww/2)}" ry="{f(hh/2)}"'
        if shape == 'circle':
            r = min(ww, hh) / 2 + (24 if m else 40)
            return f'<circle cx="{f(x0+w/2)}" cy="{f(y0+h/2)}" r="{f(r)}"'
        if shape == 'scallop':
            return f'<rect x="{f(a)}" y="{f(b)}" width="{f(ww)}" height="{f(hh)}" rx="{f(ww/2)}"'
        return f'<rect x="{f(a)}" y="{f(b)}" width="{f(ww)}" height="{f(hh)}" rx="{f(24 if m else 32)}"'
    return (sh(0) + f' fill="{fill}" fill-opacity=".97" stroke="{stroke}" stroke-width="2.2" filter="url(#cardsh)"/>'
            + sh(9) + f' fill="none" stroke="{stroke}" stroke-width="1" opacity=".75"/>')

def sec_ayat(P, idx):
    C, W, m = P.C, P.W, P.m
    cw = 330 if m else 760
    x0 = W / 2 - cw / 2
    txt, th = P.para(W / 2, 0, AYAT, 15 if m else 19, cw - (50 if m else 120), lh=1.7, fam='head', italic=True)
    ar = P.para(W / 2, 0, AR, 22 if m else 30, cw - (40 if m else 100), lh=1.9, fam='arab', kw=.38)
    ch = (50 if m else 70) + ar[1] + 14 + th + 50
    h = ch + (150 if m else 220)
    y = P.y; cy0 = y + (h - ch) / 2
    body = P.card(x0, cy0, cw, ch, {'outline': 'outline', 'arch': 'rounded', 'pill': 'rounded'}.get(P.S['card']))
    yy = cy0 + (56 if m else 82)
    t = g(ar[0], 0, yy) ; yy += ar[1] + 10
    t += g(txt, 0, yy); yy += th + 10
    t += P.text(W / 2, yy, 'QS. AR-RUM: 21', 11 if m else 13, C['accent'], weight=600, ls=3)
    P.section('ayat', h, 'pattern', P.S['bg'], body, t, idx, corners=False)

def sec_mempelai(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y
    top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Dengan penuh syukur', 'Yang Berbahagia')
    intro, ih = P.para(W / 2, y + top + hh + 10, 'Maha suci Allah yang telah menciptakan makhluk-Nya berpasang-pasangan. '
                       'Kami bermaksud menyelenggarakan pernikahan putra-putri kami:', 14 if m else 16, 320 if m else 640, fill=C['muted'])
    t += intro
    body = dv
    cy = y + top + hh + ih + (30 if m else 50)
    ppl = [('Nadia', 'Nadia Putri Rahmawati', 'Putri pertama dari', 'Bapak Ahmad Fauzi & Ibu Siti Aminah', '@nadiaputri'),
           ('Fikri', 'Muhammad Fikri Ramadhan', 'Putra kedua dari', 'Bapak Hasan Basri & Ibu Nur Aini', '@fikriramadhan')]
    cw, chh = (320, 420) if m else (400, 470)
    if m:
        pos = [(W / 2, cy), (W / 2, cy + chh + 70)]
        amp = (W / 2, cy + chh + 50)
    else:
        pos = [(W / 2 - 250, cy), (W / 2 + 250, cy)]
        amp = (W / 2, cy + chh / 2 + 20)
    for (cx, py), (nick, full, rel, par, ig) in zip(pos, ppl):
        body += P.card(cx - cw / 2, py, cw, chh)
        ph, phh = P.photo(cx, py + 34, 170 if m else 190, 220 if m else 240)
        body += ph
        ty = py + 34 + phh + (50 if m else 56)
        tf = 'script' if P.S.get('title') == 'script' else 'head'
        t += P.text(cx, ty, nick, 40 if m else 46, C['primary'] if not P.S.get('dark') else C['text'], fam=tf)
        t += P.text(cx, ty + 32, full, 15 if m else 17, C['text'], weight=600)
        t += P.text(cx, ty + 58, rel, 13 if m else 14, C['muted'])
        t += P.text(cx, ty + 78, par, 13 if m else 14, C['muted'])
        t += P.text(cx, ty + 104, ig, 13, C['accent'])
    t += P.text(amp[0], amp[1], '&', 56 if m else 70, C['accent'], fam='script')
    end = (pos[1][1] + chh) if m else (cy + chh)
    h = end - y + (80 if m else 110)
    P.section('mempelai', h, 'faint', color, body, t, idx)

def sec_acara(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Save the date', 'Rangkaian Acara')
    body = dv
    cy = y + top + hh + 6
    bw, bh, gap = (66, 70, 10) if m else (84, 88, 14)
    tot = 4 * bw + 3 * gap
    for i, (v, l) in enumerate([('63', 'HARI'), ('12', 'JAM'), ('45', 'MENIT'), ('30', 'DETIK')]):
        bx = W / 2 - tot / 2 + i * (bw + gap)
        body += f'<rect x="{f(bx)}" y="{f(cy)}" width="{bw}" height="{bh}" rx="{0 if P.S["card"] == "square" else 12}" fill="{C["surface"]}" stroke="{C["line"]}"/>'
        t += P.text(bx + bw / 2, cy + bh * .52, v, 28 if m else 34, C['primary'] if not P.S.get('dark') else C['accent'], fam='head')
        t += P.text(bx + bw / 2, cy + bh * .8, l, 9 if m else 10, C['muted'], ls=2)
    cy += bh + (34 if m else 50)
    evs = [('Akad Nikah', '08.00 - 10.00 WIB', 'Masjid Agung Al-Falah', 'Jl. Slamet Riyadi No. 12, Surakarta'),
           ('Resepsi', '11.00 - 14.00 WIB', 'Gedung Graha Saba', 'Jl. Adi Sucipto No. 45, Surakarta')]
    cw, chh = (330, 380) if m else (420, 420)
    pos = [(W / 2, cy), (W / 2, cy + chh + 24)] if m else [(W / 2 - 230, cy), (W / 2 + 230, cy)]
    for (cx, py), (nm, tm, pl, ad) in zip(pos, evs):
        body += P.card(cx - cw / 2, py, cw, chh)
        yy = py + (70 if P.S['card'] in ('arch', 'pill') else 56)
        tf = 'script' if P.S.get('title') == 'script' else 'head'
        t += P.text(cx, yy, nm, 32 if m else 38, C['text'], fam=tf)
        t += P.text(cx, yy + 34, 'SABTU', 12, C['muted'], ls=3)
        t += P.text(cx, yy + 96, '14', 62 if m else 70, C['primary'] if not P.S.get('dark') else C['accent'], fam='head')
        t += P.text(cx, yy + 126, 'FEBRUARI 2027', 13, C['text'], ls=2)
        t += P.text(cx, yy + 156, tm, 14, C['text'], weight=600)
        t += P.text(cx, yy + 186, pl, 14, C['text'], weight=600)
        t += P.text(cx, yy + 206, ad, 12.5 if m else 13, C['muted'])
        b, bt, _ = P.button(cx, py + chh - (66 if m else 70), 'Simpan ke Kalender', ghost=True)
        body += b; t += bt
    end = (pos[1][1] + chh) if m else (cy + chh)
    P.section('acara', end - y + (80 if m else 110), 'faint', color, body, t, idx)

def sec_lokasi(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Lokasi acara', 'Sampai Jumpa di Sini')
    body = dv
    cw = 330 if m else 640
    chh = 440 if m else 500
    cy = y + top + hh + 6
    x0 = W / 2 - cw / 2
    body += P.card(x0, cy, cw, chh, 'rounded' if P.S['card'] in ('arch', 'pill') else None)
    mx, my, mw, mh = x0 + 18, cy + 18, cw - 36, (200 if m else 250)
    cid = P.uid('map')
    P.defs.append(f'<clipPath id="{cid}"><rect x="{f(mx)}" y="{f(my)}" width="{f(mw)}" height="{mh}" rx="{0 if P.S["card"] == "square" else 12}"/></clipPath>')
    mp = f'<rect x="{f(mx)}" y="{f(my)}" width="{f(mw)}" height="{mh}" fill="{C["alt"]}"/>'
    rnd = random.Random(5)
    for i in range(9):
        x = mx + rnd.uniform(0, mw); mp += path(f'M{f(x)} {f(my-10)}L{f(x+rnd.uniform(-80,80))} {f(my+mh+10)}', 'none', C['surface'], rnd.choice([4, 7, 10]))
    for i in range(6):
        yv = my + rnd.uniform(0, mh); mp += path(f'M{f(mx-10)} {f(yv)}L{f(mx+mw+10)} {f(yv+rnd.uniform(-50,50))}', 'none', C['surface'], rnd.choice([4, 8]))
    pcx, pcy = mx + mw / 2, my + mh / 2
    mp += g(path('M0 0C-14 -18 -20 -28 -20 -38A20 20 0 1 1 20 -38C20 -28 14 -18 0 0Z', C['primary']) + circle(0, -38, 7, C['surface']), pcx, pcy + 14)
    body += f'<g clip-path="url(#{cid})">{mp}</g>'
    yy = my + mh + (40 if m else 50)
    t += P.text(W / 2, yy, 'AKAD & RESEPSI', 11, C['accent'], weight=600, ls=3)
    tf = 'script' if P.S.get('title') == 'script' else 'head'
    t += P.text(W / 2, yy + 38, 'Masjid Agung Al-Falah', 26 if m else 32, C['text'], fam=tf)
    t += P.text(W / 2, yy + 68, 'Jl. Slamet Riyadi No. 12, Surakarta', 13 if m else 14, C['muted'])
    b, bt, _ = P.button(W / 2, cy + chh - (66 if m else 74), 'Buka Google Maps')
    body += b; t += bt
    P.section('lokasi', cy + chh - y + (80 if m else 110), 'faint', color, body, t, idx)

def sec_story(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Kisah kami', 'Perjalanan Cinta')
    body = dv
    mo = [('2019', 'Pertama Bertemu', 'Kami dipertemukan dalam sebuah kegiatan kampus dan mulai saling mengenal.'),
          ('2023', 'Lamaran', 'Dengan restu kedua keluarga, Fikri datang melamar Nadia di hari yang hangat.'),
          ('2027', 'Menikah', 'Kami memutuskan untuk melangkah bersama dalam ikatan suci pernikahan.')]
    cw, chh = (330, 200) if m else (320, 270)
    cy = y + top + hh + 16
    if m:
        pos = [(W / 2, cy + i * (chh + 30)) for i in range(3)]
        # garis waktu
        body += path(f'M{f(W/2)} {f(cy-10)}V{f(cy+3*(chh+30)-30)}', 'none', C['accent'], 1.2, op=.5)
    else:
        pos = [(W / 2 + (i - 1) * 350, cy) for i in range(3)]
        body += path(f'M{f(W/2-350)} {f(cy-14)}H{f(W/2+350)}', 'none', C['accent'], 1.2, op=.5)
    tf = 'head'
    for (cx, py), (yr, tl, ds) in zip(pos, mo):
        body += P.card(cx - cw / 2, py, cw, chh)
        body += circle(cx, py, 13, C['surface'], C['line'], 1.2) + g(path('M0 7C-5 4 -9 1 -9 -3A4.5 4.5 0 0 1 0 -5A4.5 4.5 0 0 1 9 -3C9 1 5 4 0 7Z', C['primary']), cx, py)
        yy = py + (58 if m else 76)
        t += P.text(cx, yy, yr, 34 if m else 40, C['primary'] if not P.S.get('dark') else C['accent'], fam=tf)
        t += P.text(cx, yy + 32, tl.upper(), 12.5, C['text'], weight=700, ls=2.4)
        tt, _ = P.para(cx, yy + 60, ds, 13 if m else 14, cw - 50, lh=1.55, fill=C['muted'])
        t += tt
    end = (pos[2][1] + chh) if m else (cy + chh)
    P.section('story', end - y + (80 if m else 110), 'faint', color, body, t, idx)

def sec_galeri(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Galeri', 'Momen Bahagia')
    body = dv
    cy = y + top + hh + 6
    gap = 8 if m else 12
    rr = 0 if P.S['card'] == 'square' else (12 if m else 16)
    if m:
        cw = 340; x0 = W / 2 - cw / 2; c2 = (cw - gap) / 2
        cells = [(x0, cy, cw, 250), (x0, cy + 250 + gap, c2, 220), (x0 + c2 + gap, cy + 250 + gap, c2, 220),
                 (x0, cy + 478 + gap, cw, 250), (x0, cy + 736 + gap * 2, c2, 220), (x0 + c2 + gap, cy + 736 + gap * 2, c2, 220)]
    else:
        cw = 1000; x0 = W / 2 - cw / 2; c3 = (cw - 2 * gap) / 3; rh = 300
        cells = [(x0, cy, c3 * 2 + gap, rh * 2 + gap), (x0 + 2 * (c3 + gap), cy, c3, rh), (x0 + 2 * (c3 + gap), cy + rh + gap, c3, rh),
                 (x0, cy + 2 * (rh + gap), c3, rh), (x0 + c3 + gap, cy + 2 * (rh + gap), c3, rh), (x0 + 2 * (c3 + gap), cy + 2 * (rh + gap), c3, rh)]
    for i, (x, yy, w, h) in enumerate(cells):
        body += f'<rect x="{f(x)}" y="{f(yy)}" width="{f(w)}" height="{f(h)}" rx="{rr}" fill="{C["alt"]}" stroke="{C["line"]}"/>'
        # ikon foto
        ix, iy = x + w / 2, yy + h / 2
        body += g(f'<rect x="-22" y="-16" width="44" height="32" rx="5" fill="none" stroke="{C["muted"]}" stroke-width="1.6" opacity=".6"/>'
                  + path('M-16 10L-4 -2L4 6L10 0L18 10', 'none', C['muted'], 1.6, op=.6) + circle(9, -7, 3.5, C['muted'], op=.6), ix, iy)
    end = max(c[1] + c[3] for c in cells)
    P.section('galeri', end - y + (80 if m else 110), 'faint', color, body, t, idx)

def sec_gift(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Tanda kasih', 'Amplop Digital')
    body = dv
    it, ih = P.para(W / 2, y + top + hh + 8, 'Doa restu Anda merupakan karunia yang sangat berarti bagi kami. Namun jika memberi adalah ungkapan tanda kasih, Anda dapat memberi kado secara cashless.',
                    13.5 if m else 16, 320 if m else 640, fill=C['muted'])
    t += it
    cy = y + top + hh + ih + (26 if m else 40)
    cw, chh = (320, 250) if m else (400, 270)
    pos = [(W / 2, cy), (W / 2, cy + chh + 22)] if m else [(W / 2 - 220, cy), (W / 2 + 220, cy)]
    for (cx, py), (bank, no, nm) in zip(pos, [('BANK BCA', '1234 5678 90', 'a.n. Nadia Putri Rahmawati'), ('BANK MANDIRI', '9876 5432 10', 'a.n. Muhammad Fikri Ramadhan')]):
        body += P.card(cx - cw / 2, py, cw, chh)
        # ikon kado
        body += g(f'<rect x="-15" y="-8" width="30" height="22" rx="3" fill="none" stroke="{C["accent"]}" stroke-width="1.6"/>'
                  + path('M-15 -1H15M0 -8V14M0 -8C-4 -16 -12 -16 -12 -11S-4 -8 0 -8M0 -8C4 -16 12 -16 12 -11S4 -8 0 -8', 'none', C['accent'], 1.6), cx, py + 48)
        t += P.text(cx, py + 98, bank, 12, C['accent'], weight=700, ls=3)
        t += P.text(cx, py + 138, no, 28 if m else 32, C['text'], fam='head', ls=1)
        t += P.text(cx, py + 166, nm, 13, C['muted'])
        b, bt, _ = P.button(cx, py + chh - 64, 'Salin Nomor', ghost=True)
        body += b; t += bt
    end = (pos[1][1] + chh) if m else (cy + chh)
    P.section('gift', end - y + (80 if m else 110), 'faint', color, body, t, idx)

def field(P, x, y, w, label, h=44, placeholder=''):
    C = P.C
    t = P.text(x, y, label.upper(), 11, C['muted'], weight=600, anchor='start', ls=1.6)
    b = f'<rect x="{f(x)}" y="{f(y+10)}" width="{f(w)}" height="{h}" rx="{0 if P.S["card"] == "square" else 10}" fill="{C["bg"]}" stroke="{C["line"]}"/>'
    if placeholder: t += P.text(x + 14, y + 10 + 27, placeholder, 14, C['muted'], anchor='start', op=.7)
    return b, t, h + 30

def sec_ucapan(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Doa restu', 'Ucapan & Doa')
    body = dv
    cw = 330 if m else 620
    x0 = W / 2 - cw / 2; cy = y + top + hh + 6
    pad = 24 if m else 34
    fw = cw - 2 * pad
    parts = []
    yy = cy + pad + 10
    b1, t1, h1 = field(P, x0 + pad, yy, fw, 'Nama', placeholder='Nama Anda'); yy += h1
    b2, t2, h2 = field(P, x0 + pad, yy, fw, 'Ucapan & doa', 90, 'Tulis ucapan dan doa...'); yy += h2
    bb, bt, bh = P.button(W / 2, yy, 'Kirim Ucapan', w=fw); yy += bh + pad
    body += P.card(x0, cy, cw, yy - cy, 'rounded' if P.S['card'] in ('arch', 'pill') else None) + b1 + b2 + bb
    t += t1 + t2 + bt
    yy += 30
    t += P.text(W / 2, yy, '128 ucapan', 13, C['muted']); yy += 22
    for nm, msg, tm in [('Rina Andriani', 'Selamat menempuh hidup baru, semoga menjadi keluarga sakinah, mawaddah, warahmah.', '2 jam lalu'),
                        ('Budi Santoso', 'Barakallahu lakuma wa baraka alaikuma. Ikut bahagia untuk kalian berdua!', '5 jam lalu')]:
        mt, mh = P.para(x0 + 20, yy + 52, msg, 13.5, cw - 48, lh=1.5, anchor='start', fill=C['text'], kw=.53)
        wh = 52 + mh + 26
        body += f'<rect x="{f(x0)}" y="{f(yy)}" width="{f(cw)}" height="{f(wh)}" rx="{0 if P.S["card"] == "square" else 14}" fill="{C["surface"]}" stroke="{C["line"]}"/>'
        t += P.text(x0 + 20, yy + 30, nm, 14.5, C['text'], weight=700, anchor='start') + mt
        t += P.text(x0 + 20, yy + wh - 14, tm, 11, C['muted'], anchor='start')
        yy += wh + 10
    P.section('ucapan', yy - y + (70 if m else 100), 'faint', color, body, t, idx)

def sec_rsvp(P, idx, color):
    C, W, m = P.C, P.W, P.m
    y = P.y; top = 104 if m else 110
    t, dv, hh = P.header(W / 2, y + top, 'Kehadiran', 'Konfirmasi Kehadiran')
    body = dv
    it, ih = P.para(W / 2, y + top + hh + 8, 'Mohon konfirmasi kehadiran Anda sebelum 7 Februari 2027.', 13.5 if m else 16, 320 if m else 620, fill=C['muted'])
    t += it
    cw = 330 if m else 620
    x0 = W / 2 - cw / 2; cy = y + top + hh + ih + 20
    pad = 24 if m else 34; fw = cw - 2 * pad
    yy = cy + pad + 10
    # ikon surat
    body += g(f'<rect x="-16" y="-11" width="32" height="22" rx="3" fill="none" stroke="{C["accent"]}" stroke-width="1.6"/>' + path('M-16 -8L0 3L16 -8', 'none', C['accent'], 1.6), W / 2, yy + 8)
    yy += 44
    b1, t1, h1 = field(P, x0 + pad, yy, fw, 'Nama', placeholder='Nama Anda'); yy += h1
    t1 += P.text(x0 + pad, yy, 'KEHADIRAN', 11, C['muted'], weight=600, anchor='start', ls=1.6)
    for i, lb in enumerate(['Hadir', 'Berhalangan']):
        rx = x0 + pad + i * (110 if m else 140)
        b1 += circle(rx + 8, yy + 28, 8, C['bg'], C['primary'], 1.4) + (circle(rx + 8, yy + 28, 4, C['primary']) if i == 0 else '')
        t1 += P.text(rx + 24, yy + 33, lb, 14.5, C['text'], anchor='start')
    yy += 56
    b2, t2, h2 = field(P, x0 + pad, yy, fw, 'Jumlah tamu', placeholder='1 orang'); yy += h2
    b2 += path(f'M{f(x0+pad+fw-26)} {f(yy-h2+28)}l6 6l6 -6', 'none', C['muted'], 1.6)
    bb, bt, bh = P.button(W / 2, yy, 'Konfirmasi via WhatsApp', w=fw); yy += bh + pad
    body = dv + P.card(x0, cy, cw, yy - cy, 'rounded' if P.S['card'] in ('arch', 'pill') else None) + body[len(dv):] + b1 + b2 + bb
    t += t1 + t2 + bt
    P.section('rsvp', yy - y + (80 if m else 110), 'faint', color, body, t, idx)

def sec_terimakasih(P, idx):
    S, C, W, m = P.S, P.C, P.W, P.m
    y = P.y
    H = 780 if m else 860
    pw, ph = (310, 560) if m else (560, 640)
    x0, y0 = W / 2 - pw / 2, y + (H - ph) / 2
    shape, pf, ps = S['panel']
    body = panel_shape(shape if shape != 'circle' else 'oval', x0, y0, pw, ph, pf, ps, m)
    s = (1.0 if m else 1.45) * S.get('pk', 1)
    body += P.orn('sway-r', S['hero'](P.rnd), x0 + pw - 10, y0 + 20, 30, s, '50% 90%', .3)
    body += P.orn('sway-l', S['hero'](P.rnd), x0 + 10, y0 + ph - 16, -150, s, '50% 10%', .9)
    tc = S.get('tc', C['text'])
    cy = y0 + ph * .5
    tf = 'script' if S.get('title') == 'script' else 'head'
    t = P.text(W / 2, cy - (150 if m else 180), 'Terima Kasih', 44 if m else 60, tc, fam=tf)
    body += P.divider(W / 2, cy - (118 if m else 142))
    pt, phh = P.para(W / 2, cy - (80 if m else 96), 'Merupakan suatu kehormatan dan kebahagiaan bagi kami apabila Bapak/Ibu/Saudara/i berkenan hadir dan memberikan doa restu.',
                     13.5 if m else 16, pw - (60 if m else 140), fill=C['muted'])
    t += pt
    t += P.text(W / 2, cy + (40 if m else 50), 'KAMI YANG BERBAHAGIA', 11 if m else 12, C['accent'], weight=600, ls=3)
    t += P.text(W / 2, cy + (96 if m else 116), 'Nadia & Fikri', 40 if m else 56, tc, fam=tf)
    # pemutar lagu (placeholder 16:9)
    vw = 240 if m else 320; vh = vw * 9 / 16
    vy = cy + (130 if m else 150)
    body += f'<rect x="{f(W/2-vw/2)}" y="{f(vy)}" width="{f(vw)}" height="{f(vh)}" rx="10" fill="#111" opacity=".85"/>'
    body += g(path('M-8 -10L12 0L-8 10Z', '#fff'), W / 2, vy + vh / 2)
    P.section('terimakasih', H, 'pattern', S['bg'], body, t, idx, corners=False)
    # kredit kecil di bawah
<<<<<<< Updated upstream
    P.parts.append(f'<g id="txt_credit">{P.text(W/2, y + H - 18, "Undangan digital oleh shafwah.id", 11, S.get("credit", "#ffffff"), op=.7)}</g>')
=======
    P.parts.append(f'<g id="txt_credit">{P.text(W/2, y + H - 18, "Undangan digital oleh shafwah", 11, S.get("credit", "#ffffff"), op=.7)}</g>')
>>>>>>> Stashed changes


STYLE = '''<style>
.orn{transform-box:fill-box}
.orn-sway-l{animation:swl 5.5s ease-in-out infinite alternate}
.orn-sway-r{animation:swr 6s ease-in-out infinite alternate}
.orn-grow{animation:grow 1.6s cubic-bezier(.2,.8,.3,1.2) both,breathe 5s ease-in-out 1.6s infinite}
.orn-float{animation:flt 4.5s ease-in-out infinite alternate}
@keyframes swl{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
@keyframes swr{from{transform:rotate(3deg)}to{transform:rotate(-3deg)}}
@keyframes grow{from{transform:scale(.2);opacity:0}}
@keyframes breathe{50%{transform:scale(1.04)}}
@keyframes flt{from{transform:translateY(-6px) rotate(-6deg)}to{transform:translateY(6px) rotate(6deg)}}
@media (prefers-reduced-motion:reduce){.orn{animation:none!important}}
</style>'''

def build_page(S, mobile):
    P = Page(S, mobile)
    C = S['colors']
    order = ['cover', 'ayat', 'mempelai', 'acara', 'lokasi', 'story', 'galeri', 'gift', 'ucapan', 'rsvp', 'terimakasih']
    sec_cover(P)
    alt = 0
    for i, k in enumerate(order[1:], 1):
        col = C['alt'] if alt % 2 else C['bg']
        if k == 'ayat': sec_ayat(P, i)
        elif k == 'terimakasih': sec_terimakasih(P, i)
        else:
            globals()['sec_' + k](P, i, col); alt += 1
    W, H = P.W, P.y
    tile = S['tile']  # (svg, size)
    ts = tile[1]
    fonts = '&amp;'.join('family=' + n.replace(' ', '+') for n in sorted({S['fonts']['heading'], S['fonts']['script'], S['fonts']['body'], 'Amiri'}))
    defs = (f'<defs><filter id="cardsh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0b1a33" flood-opacity=".14"/></filter>'
            f'<pattern id="pat" patternUnits="userSpaceOnUse" width="{ts}" height="{ts}">{tile[0]}</pattern>'
            f'<pattern id="patm" patternUnits="userSpaceOnUse" width="{ts}" height="{ts}" patternTransform="scale(.62)">{tile[0]}</pattern>'
            + ''.join(P.defs) + '</defs>')
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{f(H)}" viewBox="0 0 {W} {f(H)}">'
            f'<title>{esc(S["name"])} — {"Mobile 390" if mobile else "Desktop 1440"}</title>'
            f'<style>@import url(\'https://fonts.googleapis.com/css2?{fonts}&amp;display=swap\');</style>{STYLE}')
    return head + defs + ''.join(P.parts) + '</svg>'


# ---------- aset cover untuk katalog shafwah ----------
def cover_layers(S, mobile, style):
    """→ dict svg: bg (pola+panel, tanpa teks/ornamen), orn (ornamen hidup saja), cover (statis), pattern (pola saja)."""
    P = Page(S, mobile)
    W, H, m = P.W, (844 if mobile else 900), mobile
    pat = f'<rect width="{W}" height="{H}" fill="{S["bg"]}"/><rect width="{W}" height="{H}" fill="url(#pat{"m" if m else ""})"/>'
    extra = S['cover_extra'](P, W, H) if S.get('cover_extra') else ''
    pw, ph = (300, 520) if m else (520, 640)
    cy = H * (.52 if m else .5)
    x0, y0 = W / 2 - pw / 2, cy - ph / 2
    shape, pf, ps = S['panel']
    panel = panel_shape(shape, x0, y0, pw, ph, pf, ps, m)
    s = (1.0 if m else 1.5) * S.get('pk', 1)
    spots = [('sway-l', S['hero'](P.rnd), x0 + 8, y0 + 18, -30, s, '50% 90%'),
             ('grow', S['hero'](P.rnd), x0 + pw - 8, y0 + ph - 14, 150, s * 1.05, '50% 50%'),
             ('sway-r', S['cluster'](P.rnd), W, 0, 180, s * .8, '100% 0%'),
             ('sway-l', S['cluster'](P.rnd), 0, H, 0, s * .8, '0% 100%')]
    for fx, fy in ([(.86, .1), (.14, .9)] if m else [(.82, .14), (.18, .86), (.9, .62)]):
        spots.append(('float', S['mini'](), W * fx, H * fy, 0, .8 if m else 1.1, '50% 50%'))
    og, stat = [], []
    for i, (cls, svg, x, y, r, sc, org) in enumerate(spots):
        inner = g(svg, x, y, r, sc)
        og.append(f'<g id="orn_{cls}_{i}" class="orn orn-{cls}" style="transform-origin:{org};animation-delay:{.15*i:.2f}s,{1.6+.2*i:.2f}s">{inner}</g>')
        stat.append(inner)
    ts = S['tile'][1]
    defs = (f'<defs><filter id="cardsh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0b1a33" flood-opacity=".14"/></filter>'
            f'<pattern id="pat" patternUnits="userSpaceOnUse" width="{ts}" height="{ts}">{S["tile"][0]}</pattern>'
            f'<pattern id="patm" patternUnits="userSpaceOnUse" width="{ts}" height="{ts}" patternTransform="scale(.62)">{S["tile"][0]}</pattern>{"".join(P.defs)}</defs>')
    hdr = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">{defs}'
    # sudut section: kluster desain
    cs = .8
    corner_l = f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible">{g(S["cluster"](random.Random(4)), 12, 12, 0, cs)}</svg>'
    corner_r = f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible">{g(S["cluster"](random.Random(4)), 178, 368, 180, cs)}</svg>'
    plain = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
    return dict(bg=hdr + pat + extra + panel + '</svg>', orn=plain + style + ''.join(og) + '</svg>',
                cover=hdr + pat + extra + panel + ''.join(stat) + '</svg>', pattern=hdr + pat + '</svg>',
                corner_l=corner_l, corner_r=corner_r)
