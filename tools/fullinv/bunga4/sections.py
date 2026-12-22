"""Isi tiap section undangan (dipakai layout.Doc.section)."""
import random, zlib
from layout import DATA as D, ARAB, ARTI, wrap
from motifs2 import f, g, path, circle


def cover(doc):
    """Cover: latar + panel + ornamen hidup + teks. Mengembalikan (base, orns, txt) agar bisa dipakai ulang untuk aset katalog."""
    sp, W, H, m = doc.sp, doc.W, doc.H0, doc.m
    rnd = random.Random(zlib.crc32(sp['slug'].encode()) % 10000 + (1 if m else 2))
    random.seed(zlib.crc32(sp['slug'].encode()) % 777)
    base = sp['cover_bg'](rnd, W, H, m)
    px, py, pw, ph = sp['panel_box'](W, H, m)
    kind, fill, stroke, op = sp['panel']
    if m and sp.get('panel_m'): kind = sp['panel_m']
    if kind != 'none':
        base += f'<path d="{doc.shape_d(kind, px, py, pw, ph, 30 if m else 40)}" fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-width="2"/>'
        i = 8
        base += f'<path d="{doc.shape_d(kind, px+i, py+i, pw-2*i, ph-2*i, 24 if m else 34)}" fill="none" stroke="{stroke}" stroke-width="1" opacity=".75"/>'
    orns = sp['cover_orn'](rnd, W, H, m, (px, py, pw, ph))
    # teks
    tc, ac = sp['tc'], sp.get('tc_accent', sp['colors']['accent'])
    cx = W / 2
    ns = 52 if m else 66
    nk = 'script' if sp['title'] == 'script' else 'head'
    if nk == 'script': ns += 8
    block = 330 if m else 380
    cy = py + ph * sp.get('text_y', .5)
    y = cy - block / 2
    t = ''
    t += doc.T('The Wedding of', cx, y + 10, 12 if m else 13, 'body', tc, weight=600, ls=3.6, up=True)
    t += doc.T(D['p1'], cx, y + 10 + ns * 1.1, ns, nk, tc)
    t += doc.T('&', cx, y + 10 + ns * 1.1 + 40, 34 if m else 40, 'script', ac)
    t += doc.T(D['p2'], cx, y + 10 + ns * 2.2 + 30, ns, nk, tc)
    yy = y + 10 + ns * 2.2 + 30 + 40
    t += doc.T(D['date_long'], cx, yy, 12 if m else 13, 'body', tc, weight=600, ls=2.6, up=True)
    t += doc.T('Kepada Yth. Bapak/Ibu/Saudara/i', cx, yy + 38, 12, 'body', tc, extra=' opacity=".8"')
    t += doc.T(D['guest'], cx, yy + 64, 20 if m else 22, 'head', tc, weight=600)
    c = sp['colors']
    bw = 200
    t += doc.rect(cx - bw / 2, yy + 84, bw, 42, 21 if sp['card'] != 'square' else 2, sp.get('btn_cover', c['primary']))
    t += doc.T('Buka Undangan', cx + 12, yy + 110, 12, 'body', sp.get('btn_cover_text', c['on_primary']), weight=600, ls=1.8, up=True)
    t += path(f'M{f(cx-76)} {f(yy+100)}h13v9h-13zM{f(cx-76)} {f(yy+100)}l6.5 5 6.5-5', 'none', sp.get('btn_cover_text', c['on_primary']), 1.3)
    return base, orns, t


def emit_cover(doc):
    base, orns, t = cover(doc)
    og = ''.join(f'<g id="orn_{cls}_{i+1}" class="orn orn-{cls}" style="animation-delay:{.15*i:.2f}s,{1.6+.2*i:.2f}s">{g(svg, x, y, r, s, " filter=\"url(#osh)\"")}</g>'
                 for i, (svg, cls, x, y, r, s) in enumerate(orns))
    doc.n_orn = len(orns)
    doc.out.append(f'<g id="cover_art">{base}</g>{og}<g id="txt_cover">{t}</g><rect id="sec_cover" x="0" y="0" width="{doc.W}" height="{doc.H0}" fill="none"/>')
    doc.y = doc.H0


# ---------- section isi ----------
def ayat(doc):
    def b(y):
        m, c = doc.m, doc.sp['colors']
        w = doc.cw if m else 680
        x = doc.cx - w / 2
        pad = doc.card_top_pad()
        size = 21 if m else 26
        arab = wrap(ARAB, w - 50, size, .36)
        t = ''
        yy = y + pad + 20
        for i, l in enumerate(arab):
            t += doc.T(l, doc.cx, yy + i * size * 1.9, size, 'arab', c['text'], extra=' direction="rtl"')
        yy += len(arab) * size * 1.9 + 8
        p, ph = doc.para('“' + ARTI + '”', doc.cx, yy, w - 56, 15 if m else 17, 1.65, 'head', c['text'], italic=True)
        t += p; yy += ph + 10
        t += doc.T('QS. Ar-Rum: 21', doc.cx, yy, 11, 'body', c['accent'], weight=600, ls=3, up=True)
        h = yy - y + 34
        return doc.card(x, y, w, h), t, h
    doc.section('ayat', False, b, band=True)


def mempelai(doc):
    def person(x, y, w, who):
        c = doc.sp['colors']
        pw, ph = (170, 210) if doc.sp['photo'] != 'circle' else (180, 180)
        inner = ''
        t = ''
        yy = y + doc.card_top_pad()
        inner += doc.photo(x + w / 2 - pw / 2, yy, pw, ph)
        yy += ph + 56
        nk = 'script' if doc.sp['title'] == 'script' else 'head'
        t += doc.T(D[who], x + w / 2, yy, 46 if nk == 'script' else 40, nk, c['primary'])
        yy += 30
        t += doc.T(D[who + '_full'], x + w / 2, yy, 15, 'body', c['text'], weight=600)
        yy += 28
        a, bb = D[who + '_par']
        t += doc.T(a, x + w / 2, yy, 13, 'body', c['muted']); t += doc.T(bb, x + w / 2, yy + 20, 13, 'body', c['muted'])
        yy += 46
        t += doc.T(D[who + '_ig'], x + w / 2, yy, 13, 'body', c['accent'], weight=600)
        h = yy - y + 30
        return doc.card(x, y, w, h) + inner, t, h

    def b(y):
        m = doc.m
        lead, lh = doc.para('Maha suci Allah yang telah menciptakan makhluk-Nya berpasang-pasangan. Dengan memohon rahmat dan ridho-Nya, kami bermaksud menyelenggarakan pernikahan putra-putri kami:', doc.cx, y, doc.cw - 20 if m else 640, 14 if m else 15)
        y2 = y + lh + 20
        if m:
            i1, t1, h1 = person(doc.cx - doc.cw / 2, y2, doc.cw, 'p1')
            amp = doc.T('&', doc.cx, y2 + h1 + 56, 54, 'script', doc.pal['accent'])
            i2, t2, h2 = person(doc.cx - doc.cw / 2, y2 + h1 + 80, doc.cw, 'p2')
            return i1 + i2, lead + t1 + amp + t2, lh + 20 + h1 + 80 + h2
        w = 400
        i1, t1, h1 = person(doc.cx - 80 - w, y2, w, 'p1')
        i2, t2, h2 = person(doc.cx + 80, y2, w, 'p2')
        amp = doc.T('&', doc.cx, y2 + h1 / 2 + 22, 76, 'script', doc.pal['accent'])
        return i1 + i2, lead + t1 + t2 + amp, lh + 20 + max(h1, h2)
    doc.section('mempelai', True, b, eyebrow='Dengan penuh syukur', title='Yang Berbahagia')


def acara(doc):
    EV = [('Akad Nikah', '08.00 – 10.00 WIB', 'Masjid Raya Al-Falah', 'Jl. Slamet Riyadi No. 120, Surakarta'),
          ('Resepsi', '11.00 – 14.00 WIB', 'Graha Saba Buana', 'Jl. Letjen Sutoyo No. 99, Surakarta')]

    def event(x, y, w, e):
        c = doc.sp['colors']; t = ''; cx = x + w / 2
        yy = y + doc.card_top_pad() + 20
        t += doc.T(e[0], cx, yy, 28, 'head', c['text'], italic=doc.sp.get('italic', False))
        yy += 34; t += doc.T(D['day'], cx, yy, 11, 'body', c['muted'], ls=3, up=True)
        yy += 56; t += doc.T(D['date'], cx, yy, 56, 'head', c['primary'])
        yy += 28; t += doc.T(D['month'], cx, yy, 13, 'body', c['text'], ls=2.4, up=True)
        yy += 30; t += doc.T(e[1], cx, yy, 14, 'body', c['text'], weight=700)
        yy += 30; t += doc.T(e[2], cx, yy, 14, 'body', c['text'], weight=700)
        p, ph = doc.para(e[3], cx, yy + 22, w - 50, 13.5, fill=c['muted'])
        t += p; yy += 22 + ph + 6
        t += doc.btn(cx, yy, 'Simpan ke Kalender', ghost=True)
        h = yy - y + 64
        return doc.card(x, y, w, h), t, h

    def b(y):
        m, c, p = doc.m, doc.sp['colors'], doc.pal
        bw, gap = (72, 10) if m else (96, 18)
        tot = 4 * bw + 3 * gap
        inner, t = '', ''
        for i, (n, l) in enumerate([('63', 'Hari'), ('12', 'Jam'), ('30', 'Menit'), ('45', 'Detik')]):
            x = doc.cx - tot / 2 + i * (bw + gap)
            inner += doc.rect(x, y, bw, bw * .95, 12 if doc.sp['card'] != 'square' else 0, c['surface'], c['line'])
            t += doc.T(n, x + bw / 2, y + bw * .52, 30 if m else 38, 'head', c['primary'])
            t += doc.T(l, x + bw / 2, y + bw * .8, 10, 'body', c['muted'], ls=2, up=True)
        y2 = y + bw + 30
        if m:
            i1, t1, h1 = event(doc.cx - doc.cw / 2, y2, doc.cw, EV[0])
            i2, t2, h2 = event(doc.cx - doc.cw / 2, y2 + h1 + 18, doc.cw, EV[1])
            return inner + i1 + i2, t + t1 + t2, bw + 30 + h1 + 18 + h2
        w = 440
        i1, t1, h1 = event(doc.cx - 20 - w, y2, w, EV[0])
        i2, t2, h2 = event(doc.cx + 20, y2, w, EV[1])
        return inner + i1 + i2, t + t1 + t2, bw + 30 + max(h1, h2)
    doc.section('acara', False, b, band=doc.sp.get('band_acara', False), eyebrow='Save the date', title='Rangkaian Acara')


def lokasi(doc):
    def b(y):
        m, c = doc.m, doc.sp['colors']
        w = doc.cw if m else 760
        x = doc.cx - w / 2
        inner, t = doc.card(x, y, w, 10, plain=True), ''
        mh = 200 if m else 300
        mx, my, mw = x + 14, y + 14, w - 28
        doc.n_clip += 1
        doc.defs.append(f'<clipPath id="map{doc.n_clip}"><rect x="{f(mx)}" y="{f(my)}" width="{f(mw)}" height="{mh}" rx="12"/></clipPath>')
        mp = doc.rect(mx, my, mw, mh, 12, c['alt'])
        rnd = random.Random(3)
        for i in range(9):
            yy = my + rnd.uniform(0, mh); mp += path(f'M{f(mx)} {f(yy)}L{f(mx+mw)} {f(yy+rnd.uniform(-40,40))}', 'none', c['surface'], rnd.choice([3, 5, 8]))
        for i in range(7):
            xx = mx + rnd.uniform(0, mw); mp += path(f'M{f(xx)} {f(my)}L{f(xx+rnd.uniform(-60,60))} {f(my+mh)}', 'none', c['surface'], rnd.choice([3, 6]))
        mp += path(f'M{f(mx)} {f(my+mh*.7)}C{f(mx+mw*.3)} {f(my+mh*.5)} {f(mx+mw*.6)} {f(my+mh*.95)} {f(mx+mw)} {f(my+mh*.6)}', 'none', c['line'], 14, op=.8)
        px, py = doc.cx, my + mh * .45
        pin = path(f'M{f(px)} {f(py+22)}C{f(px-6)} {f(py+10)} {f(px-16)} {f(py)} {f(px-16)} {f(py-10)}A16 16 0 1 1 {f(px+16)} {f(py-10)}C{f(px+16)} {f(py)} {f(px+6)} {f(py+10)} {f(px)} {f(py+22)}Z', c['primary']) + circle(px, py - 10, 6, c['surface'])
        inner += f'<g clip-path="url(#map{doc.n_clip})">{mp}</g>' + pin
        yy = my + mh + 36
        t += doc.T('Akad & Resepsi', doc.cx, yy, 11, 'body', c['accent'], weight=600, ls=3, up=True)
        t += doc.T('Masjid Raya Al-Falah', doc.cx, yy + 36, 26, 'head', c['text'])
        p, ph = doc.para('Jl. Slamet Riyadi No. 120, Kemlayan, Serengan, Kota Surakarta, Jawa Tengah', doc.cx, yy + 64, w - 60, 13.5, fill=c['muted'])
        t += p; yy += 64 + ph + 8
        t += doc.btn(doc.cx, yy, 'Buka Google Maps')
        h = yy - y + 66
        inner = doc.card(x, y, w, h, plain=True) + inner[len(doc.card(x, y, w, 10, plain=True)):]
        return inner, t, h
    doc.section('lokasi', True, b, eyebrow='Lokasi acara', title='Sampai Jumpa di Sini')


def kisah(doc):
    MO = [('2019', 'Pertama Bertemu', 'Kami dipertemukan di sebuah kegiatan relawan kampus dan mulai berteman.'),
          ('2024', 'Saling Mengenal', 'Persahabatan tumbuh menjadi rasa saling percaya dan doa yang sama.'),
          ('2026', 'Lamaran', 'Dengan restu kedua keluarga, kami melangkah ke jenjang berikutnya.')]

    def moment(x, y, w, mo):
        c = doc.sp['colors']; t = ''; cx = x + w / 2
        yy = y + (44 if doc.sp['card'] in ('arch', 'pill') else 26) + 30
        t += doc.T(mo[0], cx, yy, 34, 'head', c['primary'])
        yy += 30; t += doc.T(mo[1], cx, yy, 12.5, 'body', c['text'], weight=700, ls=2.6, up=True)
        p, ph = doc.para(mo[2], cx, yy + 28, w - 44, 14, fill=c['muted'])
        t += p
        h = yy + 28 + ph - y + 16
        return doc.card(x, y, w, h), t, h

    def b(y):
        m, c, pal = doc.m, doc.sp['colors'], doc.pal
        inner, t = '', ''
        if m:
            yy = y
            for i, mo in enumerate(MO):
                i1, t1, h1 = moment(doc.cx - doc.cw / 2 + 18, yy, doc.cw - 18, mo)
                inner += i1; t += t1
                inner += circle(doc.cx - doc.cw / 2 + 4, yy + 40, 6, pal['accent'])
                yy += h1 + 18
            inner = path(f'M{f(doc.cx-doc.cw/2+4)} {f(y+40)}V{f(yy-60)}', 'none', pal['accent'], 1.4, op=.6) + inner
            return inner, t, yy - y - 18
        w, gap = 320, 40
        x0 = doc.cx - (3 * w + 2 * gap) / 2
        inner += path(f'M{f(x0+w/2)} {f(y)}H{f(x0+2.5*w+2*gap)}', 'none', pal['accent'], 1.4, op=.6)
        hmax = 0
        for i, mo in enumerate(MO):
            x = x0 + i * (w + gap)
            inner += circle(x + w / 2, y, 7, pal['accent'])
            i1, t1, h1 = moment(x, y + 28, w, mo); inner += i1; t += t1; hmax = max(hmax, h1)
        return inner, t, hmax + 28
    doc.section('kisah', False, b, eyebrow='Kisah kami', title='Perjalanan Cinta')


def galeri(doc):
    def b(y):
        m = doc.m
        cols, gap = (2, 10) if m else (3, 16)
        w = doc.cw if m else 1000
        cw = (w - (cols - 1) * gap) / cols
        chh = cw * (4 / 3 if m else .8)
        inner = ''
        for i in range(6):
            r, cl = divmod(i, cols)
            x = doc.cx - w / 2 + cl * (cw + gap); yy = y + r * (chh + gap)
            inner += doc.photo(x, yy, cw, chh, 'rounded' if doc.sp['card'] != 'square' else 'square', i)
        rows = 6 // cols
        return inner, '', rows * chh + (rows - 1) * gap
    doc.section('galeri', True, b, eyebrow='Galeri', title='Momen Bahagia')


def amplop(doc):
    AC = [('BCA', '1234 5678 90', 'Nadia Khairunnisa'), ('Bank Mandiri', '9876 5432 1012', 'Muhammad Fikri Ramadhan')]

    def bank(x, y, w, a):
        c = doc.sp['colors']; t = ''; cx = x + w / 2
        yy = y + doc.card_top_pad() + 10
        inner = doc.rect(cx - 22, yy - 6, 44, 30, 5, c['accent'], op=.9) + doc.rect(cx - 14, yy + 2, 14, 11, 2, c['surface'], op=.8)
        yy += 54
        t += doc.T(a[0], cx, yy, 11, 'body', c['accent'], weight=700, ls=3, up=True)
        t += doc.T(a[1], cx, yy + 38, 26, 'head', c['text'])
        t += doc.T('a.n. ' + a[2], cx, yy + 64, 13, 'body', c['muted'])
        t += doc.btn(cx, yy + 84, 'Salin Nomor', ghost=True)
        h = yy + 84 + 40 - y + 30
        return doc.card(x, y, w, h) + inner, t, h

    def b(y):
        m = doc.m
        lead, lh = doc.para('Doa restu Anda adalah karunia terindah bagi kami. Bila ingin memberi tanda kasih, dapat melalui:', doc.cx, y, doc.cw - 20 if m else 600, 14 if m else 15)
        y2 = y + lh + 20
        if m:
            i1, t1, h1 = bank(doc.cx - doc.cw / 2, y2, doc.cw, AC[0])
            i2, t2, h2 = bank(doc.cx - doc.cw / 2, y2 + h1 + 16, doc.cw, AC[1])
            return i1 + i2, lead + t1 + t2, lh + 20 + h1 + 16 + h2
        w = 400
        i1, t1, h1 = bank(doc.cx - 16 - w, y2, w, AC[0]); i2, t2, h2 = bank(doc.cx + 16, y2, w, AC[1])
        return i1 + i2, lead + t1 + t2, lh + 20 + max(h1, h2)
    doc.section('amplop', False, b, eyebrow='Tanda kasih', title='Amplop Digital')


def field(doc, x, y, w, label, h=44):
    c = doc.sp['colors']
    t = doc.T(label, x, y, 11, 'body', c['text'], 'start', 700, 2, up=True)
    inner = doc.rect(x, y + 10, w, h, 10 if doc.sp['card'] != 'square' else 0, c['bg'], c['line'])
    return inner, t, h + 32


def ucapan(doc):
    W2 = [('Rahma & Keluarga', 'Barakallahu lakuma wa baraka alaikuma. Semoga menjadi keluarga sakinah, mawaddah, warahmah.', '2 jam lalu'),
          ('Bagas', 'Selamat menempuh hidup baru, Nadia & Fikri! Semoga lancar sampai hari H.', '5 jam lalu')]

    def b(y):
        m, c = doc.m, doc.sp['colors']
        w = doc.cw if m else 640
        x = doc.cx - w / 2
        pad = 28
        yy = y + doc.card_top_pad(True) + 6
        inner, t = '', ''
        a, b_, h = field(doc, x + pad, yy, w - 2 * pad, 'Nama'); inner += a; t += b_; yy += h
        a, b_, h = field(doc, x + pad, yy, w - 2 * pad, 'Ucapan & doa', 96); inner += a; t += b_; yy += h + 4
        t += doc.btn(doc.cx, yy, 'Kirim Ucapan', w=w - 2 * pad, h=44)
        hf = yy + 44 + 26 - y
        inner = doc.card(x, y, w, hf, plain=True) + inner
        yy = y + hf + 32
        t += doc.T('2 ucapan', doc.cx, yy, 13, 'body', doc.pal['muted'])
        yy += 18
        for n, msg, tm in W2:
            lines = wrap(msg, w - 44, 14, .5)
            hh = 50 + len(lines) * 22 + 22
            inner += doc.rect(x, yy, w, hh, 14 if doc.sp['card'] != 'square' else 0, c['surface'], c['line'])
            t += doc.T(n, x + 22, yy + 32, 14.5, 'body', c['text'], 'start', 700)
            for i, l in enumerate(lines):
                t += doc.T(l, x + 22, yy + 58 + i * 22, 14, 'body', c['text'], 'start')
            t += doc.T(tm, x + 22, yy + hh - 16, 11.5, 'body', c['muted'], 'start')
            yy += hh + 12
        return inner, t, yy - y - 12
    doc.section('ucapan', True, b, eyebrow='Doa restu', title='Ucapan & Doa')


def rsvp(doc):
    def b(y):
        m, c = doc.m, doc.sp['colors']
        w = doc.cw if m else 640
        x = doc.cx - w / 2; pad = 28
        lead = doc.T('Mohon konfirmasi kehadiran sebelum 7 Februari 2027.', doc.cx, y, 14 if m else 15, 'body', doc.pal['muted'])
        y2 = y + 30
        yy = y2 + doc.card_top_pad(True) + 6
        inner, t = '', ''
        a, b_, h = field(doc, x + pad, yy, w - 2 * pad, 'Nama'); inner += a; t += b_; yy += h
        t += doc.T('Kehadiran', x + pad, yy, 11, 'body', c['text'], 'start', 700, 2, up=True)
        yy += 16
        hw = (w - 2 * pad - 12) / 2
        for i, lab in enumerate(['Hadir', 'Berhalangan']):
            bx = x + pad + i * (hw + 12)
            inner += doc.rect(bx, yy, hw, 44, 10, c['bg'] if i else c['alt'], c['primary'] if i == 0 else c['line'], 1.4 if i == 0 else 1)
            inner += circle(bx + 22, yy + 22, 7, 'none', c['primary'], 1.5)
            if i == 0: inner += circle(bx + 22, yy + 22, 3.6, c['primary'])
            t += doc.T(lab, bx + 38, yy + 27, 14, 'body', c['text'], 'start')
        yy += 44 + 26
        a, b_, h = field(doc, x + pad, yy, w - 2 * pad, 'Jumlah tamu'); inner += a; t += b_
        t += doc.T('2 orang', x + pad + 16, yy + 37, 14, 'body', c['text'], 'start')
        inner += path(f'M{f(x+w-pad-26)} {f(yy+28)}l6 6 6-6', 'none', c['muted'], 1.6)
        yy += h
        a, b_, h = field(doc, x + pad, yy, w - 2 * pad, 'Pesan (opsional)', 72); inner += a; t += b_; yy += h + 4
        t += doc.btn(doc.cx, yy, 'Konfirmasi via WhatsApp', w=w - 2 * pad, h=44)
        hf = yy + 44 + 26 - y2
        return doc.card(x, y2, w, hf, plain=True) + inner, lead + t, hf + 30
    doc.section('rsvp', False, b, eyebrow='Kehadiran', title='Konfirmasi Kehadiran')


def terimakasih(doc):
    def b(y):
        m, p, c = doc.m, doc.pal, doc.sp['colors']
        sp = doc.sp
        inner, t = '', ''
        panel = sp.get('band_panel')
        w = doc.cw if m else 640
        kind = panel[0] if panel else None
        ext = {'arch': w / 2 - 20, 'pill': w / 2 - 20, 'oval': 100, 'circle': 70}.get(kind, 50) if panel else 0
        yy = y + ext + 40
        t += doc.T('Terima Kasih', doc.cx, yy, 40 if m else 54, 'head', p['text'])
        inner2 = doc.motif_div(doc.cx, yy + 28, p['accent'])
        pp, ph = doc.para('Merupakan suatu kehormatan dan kebahagiaan bagi kami apabila Bapak/Ibu/Saudara/i berkenan hadir dan memberikan doa restu.', doc.cx, yy + 66, w - 70, 14.5 if m else 16, fill=p['muted'])
        t += pp; yy += 66 + ph + 14
        t += doc.T('Kami yang berbahagia', doc.cx, yy, 11, 'body', p['accent'], weight=600, ls=3, up=True)
        nk = 'script' if sp['title'] == 'script' else 'head'
        t += doc.T(f"{D['p1']} & {D['p2']}", doc.cx, yy + 58, 48 if m else 64, nk, p['text'] if sp.get('band_dark') else sp.get('names_col', c['primary']))
        yy += 100
        t += doc.T('Lagu pengiring', doc.cx, yy, 12, 'body', p['muted'])
        vw = (w - 40) if m else 440
        vh = vw * 9 / 16
        inner2 += doc.rect(doc.cx - vw / 2, yy + 14, vw, vh, 12, '#141414')
        inner2 += circle(doc.cx, yy + 14 + vh / 2, 26, '#ff0033') + path(f'M{f(doc.cx-8)} {f(yy+14+vh/2-11)}l19 11-19 11z', '#ffffff')
        yy += 14 + vh + 40
        t += doc.T('Undangan digital oleh Sakinah Invitation', doc.cx, yy, 12, 'body', p['muted'])
        h = yy - y + ({'oval': 80, 'circle': 60, 'pill': w / 2 - 20}.get(kind, 34) if panel else 10)
        if panel:
            _, fill, stroke = panel
            k2 = {'circle': 'pill'}.get(kind, kind)
            px = doc.cx - w / 2
            if kind == 'pill':
                d1 = doc.shape_d('pill', px, y, w, h); d2 = doc.shape_d('pill', px + 8, y + 8, w - 16, h - 16)
            elif k2 == 'oval':
                d1 = doc.shape_d('rect', px, y, w, h, min(w / 2, 150)); d2 = doc.shape_d('rect', px + 8, y + 8, w - 16, h - 16, min(w / 2, 150) - 8)
            elif k2 == 'pill':
                d1 = doc.shape_d('rect', px, y, w, h, 120); d2 = doc.shape_d('rect', px + 8, y + 8, w - 16, h - 16, 112)
            else:
                d1 = doc.shape_d(k2, px, y, w, h, 30); d2 = doc.shape_d(k2, px + 8, y + 8, w - 16, h - 16, 24)
            inner = f'<path d="{d1}" fill="{fill}" stroke="{stroke}" stroke-width="2" filter="url(#shadow)"/><path d="{d2}" fill="none" stroke="{stroke}" stroke-width="1" opacity=".75"/>'
        return inner + inner2, t, h
    doc.section('terimakasih', False, b, band=True)
