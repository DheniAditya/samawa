"""Tata letak undangan lengkap (satu SVG panjang): cover + 10 section, versi laptop (1440) & HP (390).
Konvensi layer: sec_cover, txt_<section>, orn_<gerak>_<n> (id di <g> luar tanpa transform)."""
import math, random, re, os, sys, zlib
sys.path.insert(0, os.path.dirname(__file__))
from motifs2 import f, g, path, circle  # noqa: E402

STYLE = open(os.path.join(os.path.dirname(__file__), 'orn_style.css')).read()

DATA = dict(
    p1='Nadia', p2='Fikri', p1_full='Nadia Khairunnisa, S.Psi.', p2_full='Muhammad Fikri Ramadhan, S.T.',
    p1_par=('Putri pertama dari', 'Bapak Hasan Basri & Ibu Rina Marlina'), p2_par=('Putra kedua dari', 'Bapak Ahmad Fauzi & Ibu Siti Aminah'),
    p1_ig='@nadiakhn', p2_ig='@fikri.rmd', day='Sabtu', date='14', month='Februari 2027', date_long='Sabtu, 14 Februari 2027', guest='Nama Tamu',
)
ARAB = 'وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُمْ مِنْ أَنْفُسِكُمْ أَزْوَاجًا لِتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً'
ARTI = ('Dan di antara tanda-tanda kekuasaan-Nya ialah Dia menciptakan untukmu pasangan hidup dari jenismu sendiri, '
        'supaya kamu merasa tenteram kepadanya, dan dijadikan-Nya di antaramu rasa kasih dan sayang.')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(text, maxw, size, k=.52):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) * size * k > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines


class Doc:
    def __init__(self, sp, mobile):
        self.sp, self.m = sp, mobile
        self.W = 390 if mobile else 1440
        self.H0 = 844 if mobile else 900
        self.y = 0
        self.out = []
        self.defs = []
        self.n_orn = 0
        self.n_clip = 0
        self.rnd = random.Random(zlib.crc32(sp['slug'].encode()) % 999 + (1 if mobile else 2))
        self.cw = self.W - 40 if mobile else 1040
        self.cx = self.W / 2
        c = sp['colors']
        self.base = dict(bg=c['bg'], text=c['text'], muted=c['muted'], accent=c['accent'], line=c['line'], primary=c['primary'])
        self.pal = dict(self.base)

    # ---------- primitif ----------
    def font(self, k):
        fo = self.sp['fonts']
        return {'head': f"'{fo['heading']}', Georgia, serif", 'script': f"'{fo['script']}', cursive",
                'body': f"'{fo['body']}', Arial, sans-serif", 'arab': "'Amiri', 'Scheherazade New', serif"}[k]

    def T(self, s, x, y, size, k='body', fill=None, anchor='middle', weight=400, ls=0, italic=False, up=False, extra=''):
        a = f'<text x="{f(float(x))}" y="{f(float(y))}" font-family="{self.font(k)}" font-size="{f(float(size))}" fill="{fill or self.pal["text"]}" text-anchor="{anchor}"'
        if weight != 400: a += f' font-weight="{weight}"'
        if ls: a += f' letter-spacing="{f(float(ls))}"'
        if italic: a += ' font-style="italic"'
        return a + extra + f'>{esc(s.upper() if up else s)}</text>'

    def para(self, text, x, y, maxw, size, lh=1.6, k='body', fill=None, italic=False, anchor='middle'):
        lines = wrap(text, maxw, size, .56 if k == 'body' else .47)
        s = ''.join(self.T(l, x, y + i * size * lh, size, k, fill or self.pal['muted'], anchor, italic=italic) for i, l in enumerate(lines))
        return s, len(lines) * size * lh

    def rect(self, x, y, w, h, rx=0, fill='none', stroke=None, sw=1, op=None, extra=''):
        a = f'<rect x="{f(float(x))}" y="{f(float(y))}" width="{f(float(w))}" height="{f(float(h))}"'
        if rx: a += f' rx="{f(float(rx))}"'
        a += f' fill="{fill}"'
        if stroke: a += f' stroke="{stroke}" stroke-width="{f(float(sw))}"'
        if op is not None: a += f' opacity="{op}"'
        return a + extra + '/>'

    def shape_d(self, kind, x, y, w, h, rx=18):
        if kind == 'arch':
            r = w / 2
            return f'M{f(x)} {f(y+h)}V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h)}Z'
        if kind == 'oval':
            return f'M{f(x)} {f(y+h/2)}A{f(w/2)} {f(h/2)} 0 1 0 {f(x+w)} {f(y+h/2)}A{f(w/2)} {f(h/2)} 0 1 0 {f(x)} {f(y+h/2)}Z'
        if kind == 'circle':
            r = min(w, h) / 2; cx, cy = x + w / 2, y + h / 2
            return f'M{f(cx-r)} {f(cy)}A{f(r)} {f(r)} 0 1 0 {f(cx+r)} {f(cy)}A{f(r)} {f(r)} 0 1 0 {f(cx-r)} {f(cy)}Z'
        if kind == 'pill':
            r = min(w, h) / 2
            if h > w:
                return f'M{f(x)} {f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h-r)}A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y+h-r)}Z'
            return f'M{f(x+r)} {f(y)}H{f(x+w-r)}A{f(r)} {f(r)} 0 0 1 {f(x+w-r)} {f(y+h)}H{f(x+r)}A{f(r)} {f(r)} 0 0 1 {f(x+r)} {f(y)}Z'
        rx = min(rx, w / 2, h / 2)
        return (f'M{f(x+rx)} {f(y)}H{f(x+w-rx)}Q{f(x+w)} {f(y)} {f(x+w)} {f(y+rx)}V{f(y+h-rx)}Q{f(x+w)} {f(y+h)} {f(x+w-rx)} {f(y+h)}'
                f'H{f(x+rx)}Q{f(x)} {f(y+h)} {f(x)} {f(y+h-rx)}V{f(y+rx)}Q{f(x)} {f(y)} {f(x+rx)} {f(y)}Z')

    def card(self, x, y, w, h, kind=None, plain=False):
        c = self.sp['colors']; kind = kind or self.sp['card']
        if plain and kind in ('arch', 'pill'): kind = 'rounded'
        sh = f' filter="url(#shadow)"'
        if kind == 'rounded':
            return f'<path d="{self.shape_d("rect", x, y, w, h, 18)}" fill="{c["surface"]}" stroke="{c["line"]}" stroke-width="1"{sh}/>'
        if kind == 'pill':
            rx, ry = w / 2, min(150, h * .3)
            d = f'M{f(x)} {f(y+ry)}A{f(rx)} {f(ry)} 0 0 1 {f(x+w)} {f(y+ry)}V{f(y+h-ry)}A{f(rx)} {f(ry)} 0 0 1 {f(x)} {f(y+h-ry)}Z'
            return f'<path d="{d}" fill="{c["surface"]}" stroke="{c["line"]}" stroke-width="1"{sh}/>'
        if kind == 'arch':
            r = min(w / 2, 150)
            d = f'M{f(x)} {f(y+h-16)}V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+r)} {f(y)}H{f(x+w-r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h-16)}Q{f(x+w)} {f(y+h)} {f(x+w-16)} {f(y+h)}H{f(x+16)}Q{f(x)} {f(y+h)} {f(x)} {f(y+h-16)}Z'
            return f'<path d="{d}" fill="{c["surface"]}" stroke="{c["line"]}" stroke-width="1"{sh}/>'
        if kind == 'square':
            return self.rect(x, y, w, h, 0, c['surface'], c['line'], 1, extra=sh) + self.rect(x + 7, y + 7, w - 14, h - 14, 0, 'none', c['line'], .8)
        if kind == 'outline':
            return self.rect(x, y, w, h, 14, c['surface'], c['accent'], 1.4) + self.rect(x + 5, y + 5, w - 10, h - 10, 10, 'none', c['line'], .8)
        return self.rect(x, y, w, h, 12, c['surface'], c['line'])

    def card_top_pad(self, plain=False):
        return 56 if self.sp['card'] in ('arch', 'pill') and not plain else 30

    def photo(self, x, y, w, h, kind=None, seed=0):
        """Tempat foto: bentuk sesuai tema, isi gradasi + ikon pemandangan."""
        c = self.sp['colors']; kind = kind or self.sp['photo']
        self.n_clip += 1; cid = f'ph{self.n_clip}'
        d = self.shape_d({'circle': 'circle', 'arch': 'arch', 'pill': 'pill', 'rounded': 'rect', 'square': 'rect'}[kind], x, y, w, h, 22 if kind == 'rounded' else 0)
        self.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        gid = f'pg{self.n_clip}'
        self.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["alt"]}"/><stop offset="1" stop-color="{c["line"]}"/></linearGradient>')
        cx, cy = x + w / 2, y + h * .58
        s = f'<g clip-path="url(#{cid})">' + self.rect(x, y, w, h, 0, f'url(#{gid})')
        s += circle(x + w * .7, y + h * .3, min(w, h) * .08, c['surface'], op=.9)
        s += path(f'M{f(x)} {f(y+h*.82)}L{f(x+w*.32)} {f(y+h*.55)}L{f(x+w*.5)} {f(y+h*.7)}L{f(x+w*.7)} {f(y+h*.5)}L{f(x+w)} {f(y+h*.78)}V{f(y+h)}H{f(x)}Z', c['surface'], op=.75)
        s += '</g>' + f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
        return s

    def btn(self, cx, y, label, ghost=False, w=None, h=40):
        c = self.sp['colors']
        w = w or max(150, len(label) * 8.6 + 44)
        rx = 2 if self.sp['card'] in ('square',) else h / 2
        if ghost:
            s = self.rect(cx - w / 2, y, w, h, rx, 'none', c['primary'], 1.3)
            s += self.T(label, cx, y + h / 2 + 4.5, 11.5, 'body', c['primary'], weight=600, ls=1.6, up=True)
        else:
            s = self.rect(cx - w / 2, y, w, h, rx, c['primary'])
            s += self.T(label, cx, y + h / 2 + 4.5, 11.5, 'body', c['on_primary'], weight=600, ls=1.6, up=True)
        return s

    def motif_div(self, cx, y, col):
        """Pembatas judul: garis + motif tema."""
        s = path(f'M{f(cx-70)} {f(y)}H{f(cx-18)}M{f(cx+18)} {f(y)}H{f(cx+70)}', 'none', col, 1, op=.7)
        return s + g(self.sp['divider'](), cx, y)

    def orn(self, svg, cls, x, y, r=0, s=1, delay=0.0):
        self.n_orn += 1
        inner = g(svg, x, y, r, s)
        return f'<g id="orn_{cls}_{self.n_orn}" class="orn orn-{cls}" style="animation-delay:{delay:.2f}s,{delay+1.4:.2f}s">{inner}</g>'

    # ---------- section ----------
    def head(self, y, eyebrow, title, dark=False):
        p = self.pal; sp = self.sp
        s = ''; hs = sp.get('head', 'classic')
        if eyebrow:
            if hs == 'script':
                s += self.T(eyebrow, self.cx, y + 4, 28 if self.m else 32, 'script', p['accent'])
            elif hs == 'badge':
                w = len(eyebrow) * 7.6 + 34
                s += f'<g transform="rotate(-2 {f(self.cx)} {f(y)})">' + self.rect(self.cx - w / 2, y - 15, w, 26, 13, p['accent']) + \
                    self.T(eyebrow, self.cx, y + 2, 10.5, 'body', sp['colors']['on_primary'] if not dark else p['bg'], weight=700, ls=2.4, up=True) + '</g>'
            else:
                s += self.T(eyebrow, self.cx, y, 11, 'body', p['accent'], weight=600, ls=3.4, up=True)
                if hs == 'stacked':
                    tw = len(eyebrow) * 9.5 / 2 + 16
                    s += path(f'M{f(self.cx-tw-34)} {f(y-4)}H{f(self.cx-tw)}M{f(self.cx+tw)} {f(y-4)}H{f(self.cx+tw+34)}', 'none', p['accent'], 1)
        ts = (34 if self.m else 46) if hs != 'stacked' else (26 if self.m else 34)
        t = title.upper() if hs == 'stacked' else title
        kk = .74 if hs == 'stacked' else .5
        ts = min(ts, (self.cw - 16) / (len(t) * kk))
        s += self.T(t, self.cx, y + 46, ts, 'head', p['text'], ls=(3 if hs == 'stacked' else 0), weight=sp.get('head_w', 400))
        if hs == 'framed':
            w = min(self.cw, 330 if self.m else 480)
            for dy in (-22, -18, 70, 74):
                s += path(f'M{f(self.cx-w/2)} {f(y+dy)}H{f(self.cx+w/2)}', 'none', p['line'] if not dark else p['accent'], .9, op=.8)
        s += self.motif_div(self.cx, y + 72, p['accent'])
        return s, 100

    def section(self, key, alt, build, band=False, eyebrow=None, title=None):
        """build(y) -> (svg_isi, svg_teks, tinggi). Section menggambar latar, tepi, ornamen sudut."""
        sp, c = self.sp, self.sp['colors']
        dark = (alt and sp.get('alt_dark')) or (band and sp.get('band_dark'))
        self.pal = dict(self.base)
        if dark:
            self.pal.update(bg=c['primary'], text=c['on_primary'], muted=sp.get('muted_dark', c['on_primary']), accent=sp.get('accent_dark', c['accent']),
                            line=sp.get('line_dark', c['on_primary']))
        y0 = self.y
        top = 86 if self.m else 110
        bot = 84 if self.m else 110
        inner, txt, h = '', '', 0
        yy = y0 + top
        if title:
            hs, hh = self.head(yy + 10, eyebrow, title, dark)
            txt += hs; yy += hh + (14 if self.m else 26)
        i2, t2, h2 = build(yy)
        inner += i2; txt += t2
        H = (yy - y0) + h2 + bot
        if band and title and sp.get('band_panel'):
            kind, pf, ps = sp['band_panel']
            pw = self.cw + (0 if self.m else 0) if self.m else 980
            px, py, ph = self.cx - pw / 2, y0 + top - 34, (yy - y0) + h2 - top + 68
            rx = {'rect': 30, 'circle': 140, 'oval': 160, 'arch': 160, 'pill': 160}.get(kind, 30)
            if self.m: px, pw = 8, self.W - 16
            d1 = self.shape_d('rect', px, py, pw, ph, rx); d2 = self.shape_d('rect', px + 8, py + 8, pw - 16, ph - 16, rx - 8)
            inner = f'<path d="{d1}" fill="{pf}" stroke="{ps}" stroke-width="2" filter="url(#shadow)"/><path d="{d2}" fill="none" stroke="{ps}" stroke-width="1" opacity=".75"/>' + inner
            H += 10
        # latar
        bgcol = self.pal['bg'] if dark else (c['alt'] if alt else c['bg'])
        back = self.rect(0, y0, self.W, H, 0, bgcol)
        if band:
            self.n_clip += 1
            self.defs.append(f'<clipPath id="cl{self.n_clip}"><rect x="0" y="{f(float(y0))}" width="{self.W}" height="{f(float(H))}"/></clipPath>')
            back += f'<g clip-path="url(#cl{self.n_clip})"><g transform="translate(0 {f(float(y0))})">{sp["band_bg"](self.rnd, self.W, H, self.m)}</g></g>'
        elif sp.get('sec_texture'):
            back += sp['sec_texture'](self.rnd, self.W, y0, H, self.m, dark)
        # tepi atas
        edge = sp.get('edge', 'none')
        if edge != 'none' and key != 'ayat':
            back += self.edge(edge, y0, bgcol)
        # ornamen sudut (di luar area teks)
        orn = ''
        if not band or sp.get('band_corners', True):
            cs = sp['corner_size'] * (.76 if self.m else 1.9)
            mot = sp['corner'](self.rnd)
            if self.m:
                orn += self.orn(mot, 'sway-l', 6, y0 + 8 + cs, 0, cs / 100, .2)
                orn += self.orn(mot, 'sway-r', self.W - 6, y0 + H - 6, 0, (-cs / 100, cs / 100), .5)
            else:
                orn += self.orn(mot, 'sway-l', 40, y0 + 30 + cs, 0, cs / 100, .2)
                orn += self.orn(mot, 'sway-r', self.W - 40, y0 + H - 30, 0, (-cs / 100, cs / 100), .5)
                if self.rnd.random() < .6:
                    orn += self.orn(sp['accent_motif'](self.rnd), 'float', self.W - 150, y0 + 120, 0, 1, .8)
        self.out.append(f'<g id="sec_{key}">{back}{orn}{inner}<g id="txt_{key}">{txt}</g></g>')
        self.y += H

    def edge(self, kind, y, col):
        W = self.W
        if kind == 'wave':
            d = f'M0 {f(y+1)}' + ''.join(f'Q{f(x+30)} {f(y-14)} {f(x+60)} {f(y)}T{f(x+120)} {f(y)}' for x in range(0, W, 120)) + f'V{f(y+2)}H0Z'
        elif kind == 'scallop':
            d = f'M0 {f(y+1)}' + ''.join(f'A20 20 0 0 1 {f(x+40)} {f(y)}' for x in range(0, W, 40)) + f'V{f(y+2)}H0Z'
        elif kind == 'arch':
            d = f'M0 {f(y+1)}Q{f(W/2)} {f(y-46)} {f(W)} {f(y+1)}Z'
        else:
            return ''
        return path(d, col)

    # ---------- dokumen ----------
    def svg(self, extra_style=''):
        sp = self.sp
        fonts = '|'.join(dict.fromkeys([sp['fonts']['heading'], sp['fonts']['script'], sp['fonts']['body'], 'Amiri'])).replace(' ', '+')
        css = f"@import url('https://fonts.googleapis.com/css2?family={fonts.replace('|', '&family=')}&display=swap');" + STYLE + extra_style
        defs = ('<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#1b1b2f" flood-opacity=".12"/></filter>'
                '<filter id="osh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".22"/></filter>'
                + ''.join(self.defs))
        H = self.y
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W}" height="{f(float(H))}" viewBox="0 0 {self.W} {f(float(H))}">'
                f'<title>{esc(sp["name"])} – undangan digital Sakinah Invitation ({"HP" if self.m else "laptop"})</title>'
                f'<style><![CDATA[{css}]]></style><defs>{defs}</defs>' + ''.join(self.out) + '</svg>')
