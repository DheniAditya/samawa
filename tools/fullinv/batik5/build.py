"""Bangun SVG undangan lengkap (laptop & HP) + aset katalog untuk batch batik5 (memakai layout & sections dari ../bunga4).
python3 build.py [slug...]  ->  out/<Nama_Desain>-Desktop.svg, -Mobile.svg, out/<slug>/ (aset cover)"""
import os, sys, random, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bunga4')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import Doc, STYLE
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from specs import SPECS
import specs as SP
HIDUP = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hidup.css')).read()
import sections as S
from motifs2 import g

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')


def full(sp, mobile):
    d = Doc(sp, mobile)
    S.emit_cover(d)
    for fn in (S.ayat, S.mempelai, S.acara, S.lokasi, S.kisah, S.galeri, S.amplop, S.ucapan, S.rsvp, S.terimakasih):
        fn(d)
    return d.svg()


def cover_parts(sp, mobile):
    """bg (tanpa teks & ornamen hidup), orn (lapisan beranimasi), cover (bg + ornamen diam), pola, sudut."""
    d = Doc(sp, mobile)
    SP.LIVE = []
    base, orns, _ = S.cover(d)
    live, SP.LIVE = SP.LIVE, None
    W, H = d.W, d.H0
    hdr = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
           '<defs><filter id="osh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".22"/></filter>'
           '<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#1b1b2f" flood-opacity=".12"/></filter>' + ''.join(d.defs) + '</defs>')
    og, st = [], []
    for i, (svg, cls, x, y, r, s) in enumerate(orns):
        inner = g(svg, x, y, r, s, ' filter="url(#osh)"')
        og.append(f'<g id="orn_{cls}_{i}" class="orn orn-{cls}" style="animation-delay:{.15*i:.2f}s,{1.6+.2*i:.2f}s">{inner}</g>')
        st.append(inner)
    # ornamen besar: tiap 2 (HP) / 3 (laptop) motif bertetangga bergerak bersama, porosnya di pangkal
    lg, ls, n = [], [], 2 if mobile else 3
    for edge in ('bawah', 'atas'):
        for row in sorted({o[1] for o in live if o[0] == edge}):
            it = [o for o in live if o[0] == edge and o[1] == row]
            for j in range(0, len(it), n):
                q = it[j:j + n]; i = len(lg); px = sum(o[2] for o in q) / len(q)
                py = max(o[3] for o in q) + 26 if edge == 'bawah' else min(o[3] for o in q) - 26
                cls = 'gantung' if edge == 'atas' else ('ayun-l', 'mekar', 'ayun-r')[(j // n + row) % 3]
                body = ''.join(o[4] for o in q)
                lg.append(f'<g class="orn hd-{cls}" style="transform-origin:{px:.0f}px {py:.0f}px;animation-delay:{.05 * i:.2f}s,{-.9 * i:.1f}s">{body}</g>'); ls.append(body)
    og, st = lg + og, ls + st
    sfx = '-m' if mobile else ''
    dst = os.path.join(OUT, sp['slug']); os.makedirs(dst, exist_ok=True)
    open(f'{dst}/bg{sfx}.svg', 'w').write(hdr + base + '</svg>')
    open(f'{dst}/orn{sfx}.svg', 'w').write(hdr + f'<style>{STYLE}{HIDUP}</style>' + ''.join(og) + '</svg>')
    open(f'{dst}/cover{sfx}.svg', 'w').write(hdr + base + ''.join(st) + '</svg>')
    if sp.get('pattern'):
        rnd = random.Random(zlib.crc32(sp['slug'].encode()) % 1000 + 7)
        open(f'{dst}/pattern{sfx}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + sp['pattern'](rnd, W, H, mobile) + '</svg>')
    if mobile:
        rnd = random.Random(5)
        c = sp['corner'](rnd)
        open(f'{dst}/corner-l.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible">{g(c, 20, 330, 0, 1.6)}</svg>')
        open(f'{dst}/corner-r.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="190" height="380" viewBox="0 0 190 380" overflow="visible"><g transform="translate(190 0) scale(-1 1)">{g(c, 20, 330, 0, 1.6)}</g></svg>')


def fname(sp):
    return sp['name'].replace(' ', '_').replace('&', 'dan')


if __name__ == '__main__':
    only = sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    for sp in SPECS:
        if only and sp['slug'] not in only: continue
        for mob in (False, True):
            open(os.path.join(OUT, f"{fname(sp)}-{'Mobile' if mob else 'Desktop'}.svg"), 'w').write(full(sp, mob))
            cover_parts(sp, mob)
        print('ok', sp['slug'])
