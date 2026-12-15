"""Batch foto 20: bangun SVG undangan lengkap (laptop & HP) dengan foto sebagai latar cover dan semua section.
Memakai layout/sections dari ../bunga4 dan cover_parts dari ../dekor20.
python3 build.py [slug...]  ->  out/<Nama_Desain>-Desktop.svg, -Mobile.svg, out/<slug>/ (aset cover + photo.jpg)"""
import base64, io, os, sys
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'bunga4'))
sys.path.insert(0, os.path.join(HERE, '..', 'dekor20'))
sys.path.insert(0, HERE)
from specs_foto import SPECS
import importlib.util
_s = importlib.util.spec_from_file_location('dekor_build', os.path.join(HERE, '..', 'dekor20', 'build.py'))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)  # full, cover_parts, fname

OUT = os.path.join(HERE, 'out')
B.OUT = OUT


def crop(im, W, H, fx, fy):
    r = W / H
    if im.width / im.height > r:
        cw, ch = im.height * r, im.height
    else:
        cw, ch = im.width, im.width / r
    x = min(max(fx * im.width - cw / 2, 0), im.width - cw)
    y = min(max(fy * im.height - ch / 2, 0), im.height - ch)
    return im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((W, H), Image.LANCZOS)


def b64(im, q):
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()


def photos(sp):
    """Foto cover & foto section (sedikit diburamkan) untuk HP dan laptop. Disimpan juga ke out/<slug>/ untuk katalog."""
    im = Image.open(f"{HERE}/photos/{sp['slug']}.jpg").convert('RGB')
    dp = f"{HERE}/photos/{sp['slug']}-d.jpg"
    imd = Image.open(dp).convert('RGB') if os.path.exists(dp) else im
    fd, fm = sp['focus_d'], sp['focus_m']
    cov = {False: crop(imd, 1440, 900, *fd), True: crop(im, 780, 1688, *fm)}
    sec = {False: cov[False].filter(ImageFilter.GaussianBlur(2.5)), True: cov[True].filter(ImageFilter.GaussianBlur(2))}
    dst = f"{OUT}/{sp['slug']}"; os.makedirs(dst, exist_ok=True)
    sec[False].save(f'{dst}/photo.jpg', quality=80, optimize=True)
    sec[True].save(f'{dst}/photo-m.jpg', quality=80, optimize=True)
    return {m: (b64(cov[m], 80), b64(sec[m].resize((1200, 750) if not m else (520, 1125), Image.LANCZOS), 72)) for m in (False, True)}


def cover_tint(sp, W, H, m):
    """Gaya cover seperti White Full of Flowers / Velvet Rosé (veil), Beach Sunset (fade), Terracotta (low)."""
    st = sp.get('cover_style')
    if st == 'veil':
        k = sp.get('veil_k', 1)
        return (f'<linearGradient id="cvt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b0a" stop-opacity="{.46*k:.2f}"/>'
                f'<stop offset=".5" stop-color="#0d0b0a" stop-opacity="{.40*k:.2f}"/><stop offset="1" stop-color="#0d0b0a" stop-opacity="{.58*k:.2f}"/></linearGradient>'
                f'<rect width="{W}" height="{H}" fill="url(#cvt)"/>')
    if st == 'fade':
        bg = sp['colors']['bg']
        a, b = (.40, .62) if m else (.42, .68)
        return (f'<linearGradient id="cvt" x1="0" y1="0" x2="0" y2="1"><stop offset="{a}" stop-color="{bg}" stop-opacity="0"/>'
                f'<stop offset="{b}" stop-color="{bg}" stop-opacity=".96"/><stop offset="1" stop-color="{bg}" stop-opacity="1"/></linearGradient>'
                f'<rect width="{W}" height="{H}" fill="url(#cvt)"/>')
    if st == 'low':
        return (f'<linearGradient id="cvt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b0a" stop-opacity=".22"/>'
                f'<stop offset=".38" stop-color="#0d0b0a" stop-opacity=".12"/><stop offset=".72" stop-color="#0d0b0a" stop-opacity=".62"/>'
                f'<stop offset="1" stop-color="#0d0b0a" stop-opacity=".78"/></linearGradient><rect width="{W}" height="{H}" fill="url(#cvt)"/>')
    return ''


def attach(sp, ph):
    """Pasang fungsi latar foto ke spec: cover_bg, band_bg (ayat/terima kasih), sec_texture (section lain)."""
    c = sp['colors']; v = sp['veil']
    state = {'n': 0, 'iw': 1200, 'ih': 750}

    def cover_bg(rnd, W, H, m):
        cv, sc = ph[m]
        state.update(iw=520 if m else 1200, ih=1125 if m else 750)
        return (f'<defs><image id="phsec" width="{state["iw"]}" height="{state["ih"]}" href="{sc}" preserveAspectRatio="none"/>'
                f'<linearGradient id="phvg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".18"/>'
                f'<stop offset=".25" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient></defs>'
                f'<image width="{W}" height="{H}" href="{cv}" preserveAspectRatio="xMidYMid slice"/><rect width="{W}" height="{H}" fill="url(#phvg)"/>'
                + cover_tint(sp, W, H, m))

    def layer(W, H, alt):
        s = max(W / state['iw'], H / state['ih'])
        x, y = (W - state['iw'] * s) / 2, (H - state['ih'] * s) / 2
        col = c['alt'] if alt else c['bg']
        return (f'<use href="#phsec" transform="translate({x:.1f} {y:.1f}) scale({s:.4f})"/>'
                f'<rect width="{W}" height="{H:.1f}" fill="{col}" opacity="{v}"/>')

    def band_bg(rnd, W, H, m):
        state['n'] += 1
        return layer(W, H, False)

    def sec_texture(rnd, W, y0, H, m, dark):
        state['n'] += 1
        cid = f'phc{state["n"]}'
        return (f'<defs><clipPath id="{cid}"><rect x="0" y="{y0:.1f}" width="{W}" height="{H:.1f}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})"><g transform="translate(0 {y0:.1f})">{layer(W, H, state["n"] % 2 == 0)}</g></g>')

    sp.update(cover_bg=cover_bg, band_bg=band_bg, sec_texture=sec_texture)


if __name__ == '__main__':
    only = sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    for sp in SPECS:
        if only and sp['slug'] not in only: continue
        attach(sp, photos(sp))
        for mob in (False, True):
            open(os.path.join(OUT, f"{B.fname(sp)}-{'Mobile' if mob else 'Desktop'}.svg"), 'w').write(B.full(sp, mob))
            B.cover_parts(sp, mob)
        print('ok', sp['slug'])
