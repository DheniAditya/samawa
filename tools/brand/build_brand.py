"""Bangun aset logo shafwah.id (SVG + PNG) dari jejak vektor tanda S dan font Plus Jakarta Sans.

Pakai: python3 build_brand.py <paths.txt> <font_dir> <out_dir>
"""
import sys, os, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

paths_txt, font_dir, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
NAVY_D, GOLD_D = open(paths_txt).read().strip().split("\n")

NAVY, GOLD, GOLD_DARK, CREAM = "#0B2246", "#C9A25B", "#B48A3C", "#F7F4EE"
GREY, GREY_LIGHT, INK = "#5B6478", "#C8D0E0", "#111111"

# Kotak tanda S dalam koordinat jejak (sudah termasuk berlian & kilau)
MX, MY, MW, MH = 32, 16, 568, 596

fonts = {w: TTFont(f"{font_dir}/PJS-{w}.ttf") for w in ("600", "800")}


def text_path(s, weight, size, x, y, spacing_em=0.0):
    """Teks -> path SVG (baseline di y). Kembalikan (d, lebar)."""
    f = fonts[weight]
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    upm = f["head"].unitsPerEm
    sc = size / upm
    pen = SVGPathPen(gs)
    cx = 0.0
    for i, ch in enumerate(s):
        gname = cmap[ord(ch)]
        tp = TransformPen(pen, (sc, 0, 0, -sc, x + cx, y))
        gs[gname].draw(tp)
        cx += hmtx[gname][0] * sc
        if i < len(s) - 1:
            cx += spacing_em * size
    return pen.getCommands(), cx


def mark_group(x, y, h, body, ring):
    """Tanda S setinggi h dengan sudut kiri atas (x, y)."""
    s = h / MH
    tr = f"translate({x - MX * s:.2f} {y - MY * s:.2f}) scale({s:.5f})"
    return (f'<g transform="{tr}"><path fill="{body}" d="{NAVY_D}"/>'
            f'<path fill="{ring}" d="{GOLD_D}"/></g>')


def svg(w, h, inner, bg=None, title="shafwah.id"):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{b}{inner}</svg>\n")


def save(name, content):
    with open(f"{out}/{name}", "w") as fh:
        fh.write(content)


def png(name, width, src=None):
    src = src or name.replace(".png", ".svg")
    subprocess.run(["rsvg-convert", "-w", str(width), f"{out}/{src}", "-o", f"{out}/{name}"], check=True)


# ---------- Tanda S saja ----------
pad = 10
def mark_only(body, ring):
    return svg(MW + 2 * pad, MH + 2 * pad, mark_group(pad, pad, MH, body, ring), title="shafwah.id")

save("mark.svg", mark_only(NAVY, GOLD))            # latar terang
save("mark-white.svg", mark_only("#FFFFFF", GOLD))  # latar gelap
save("mark-black.svg", mark_only(INK, INK))
save("mark-white-mono.svg", mark_only("#FFFFFF", "#FFFFFF"))


# ---------- Logo horizontal ----------
# Proporsi dari papan "Logo utama": tanda 317 tinggi, x-height huruf 120, jarak 100.
def horizontal(word, tld, tag_col, mono=None, tagline=True, bg=None, mark_cols=(NAVY, GOLD)):
    H = 317.0
    k = 120.0 / 0.546                      # ukuran font wordmark (x-height 120)
    pad_x, pad_y = 40.0, 40.0
    mx, my = pad_x, pad_y
    tx = mx + 300.0 + 100.0
    base = my + 230.0                      # baseline wordmark (setara 723-493)
    d1, w1 = text_path("shafwah", "800", k, tx, base, -0.01)
    d2, w2 = text_path(".id", "800", k, tx + w1 - 0.07 * k, base, -0.01)
    parts = [mark_group(mx, my, H, *(mark_cols if not mono else (mono, mono)))]
    parts.append(f'<path fill="{mono or word}" d="{d1}"/><path fill="{mono or tld}" d="{d2}"/>')
    right = tx + w1 + w2 - 0.06 * k
    if tagline:
        ts = 30.0 / 0.745
        d3, w3 = text_path("UNDANGAN PERNIKAHAN DIGITAL", "600", ts, tx + 4, my + 322.0, 0.32)
        parts.append(f'<path fill="{mono or tag_col}" d="{d3}"/>')
        right = max(right, tx + 4 + w3)
    W = right + pad_x
    Hh = my + H + pad_y
    return svg(W, Hh, "".join(parts), bg=bg)

save("logo.svg", horizontal(NAVY, GOLD_DARK, GREY))
save("logo-dark.svg", horizontal("#FFFFFF", GOLD, GREY_LIGHT, mark_cols=("#FFFFFF", GOLD)))
save("logo-black.svg", horizontal(None, None, None, mono=INK, tagline=False))
save("logo-white.svg", horizontal(None, None, None, mono="#FFFFFF", tagline=False))


# ---------- Logo bertumpuk ----------
def stacked(bg=None):
    k = 100.0 / 0.546
    d1, w1 = text_path("shafwah", "800", k, 0, 0, -0.01)
    d2, w2 = text_path(".id", "800", k, 0, 0, -0.01)
    ts = 24.0 / 0.745
    d3, w3 = text_path("UNDANGAN PERNIKAHAN DIGITAL", "600", ts, 0, 0, 0.32)
    W = max(w1 + w2, w3) + 120
    MHs = 340.0
    mx = (W - MW * MHs / MH) / 2
    parts = [mark_group(mx, 60, MHs, NAVY, GOLD)]
    base = 60 + MHs + 70 + 100 / 0.546 * 0.745 * 0.75
    x0 = (W - (w1 + w2 - 0.01 * k)) / 2
    d1, _ = text_path("shafwah", "800", k, x0, base, -0.01)
    d2, _ = text_path(".id", "800", k, x0 + w1 - 0.07 * k, base, -0.01)
    tb = base + 70
    d3, _ = text_path("UNDANGAN PERNIKAHAN DIGITAL", "600", ts, (W - w3) / 2, tb, 0.32)
    parts.append(f'<path fill="{NAVY}" d="{d1}"/><path fill="{GOLD_DARK}" d="{d2}"/><path fill="{GREY}" d="{d3}"/>')
    return svg(W, tb + 60, "".join(parts), bg=bg)

save("logo-stacked.svg", stacked())


# ---------- Lencana bundar ----------
def badge():
    S = 1000.0
    c = S / 2
    parts = [f'<circle cx="{c}" cy="{c}" r="{c - 8}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="14"/>',
             f'<circle cx="{c}" cy="{c}" r="{c - 42}" fill="none" stroke="{GOLD}" stroke-width="3"/>']
    MHs = 300.0
    parts.append(mark_group(c - MW * MHs / MH / 2, 190, MHs, NAVY, GOLD))
    k = 92.0 / 0.546 * 0.74
    _, w1 = text_path("shafwah", "800", k, 0, 0, -0.01)
    _, w2 = text_path(".id", "800", k, 0, 0, -0.01)
    x0 = c - (w1 + w2 - 0.01 * k) / 2
    base = 640
    d1, _ = text_path("shafwah", "800", k, x0, base, -0.01)
    d2, _ = text_path(".id", "800", k, x0 + w1 - 0.07 * k, base, -0.01)
    ts = 19.0 / 0.745
    _, w3 = text_path("UNDANGAN PERNIKAHAN DIGITAL", "600", ts, 0, 0, 0.28)
    tx = c - w3 / 2
    d3, _ = text_path("UNDANGAN PERNIKAHAN DIGITAL", "600", ts, tx, 712, 0.28)
    parts.append(f'<path fill="{NAVY}" d="{d1}"/><path fill="{GOLD_DARK}" d="{d2}"/><path fill="{GREY}" d="{d3}"/>')
    parts.append(f'<rect x="{tx - 70}" y="704" width="46" height="3" fill="{GOLD}"/>'
                 f'<rect x="{tx + w3 + 24}" y="704" width="46" height="3" fill="{GOLD}"/>')
    return svg(S, S, "".join(parts))

save("logo-badge.svg", badge())


# ---------- Ikon aplikasi / favicon ----------
def app_icon(bg, body, ring, rx_ratio=0.22, mark_ratio=0.66, border=None):
    S = 512.0
    h = S * mark_ratio
    w = MW * h / MH
    rx = S * rx_ratio
    st = f' stroke="{border}" stroke-width="8"' if border else ""
    inner = f'<rect x="{4 if border else 0}" y="{4 if border else 0}" width="{S - (8 if border else 0)}" height="{S - (8 if border else 0)}" rx="{rx}" fill="{bg}"{st}/>'
    inner += mark_group((S - w) / 2, (S - h) / 2 + S * 0.01, h, body, ring)
    return svg(S, S, inner)

save("icon.svg", app_icon(NAVY, "#FFFFFF", GOLD))
save("icon-light.svg", app_icon("#FFFFFF", NAVY, GOLD, border="#E5E7EB"))
# Ikon penuh (tanpa sudut membulat) untuk apple-touch-icon & PWA (sistem membulatkan sendiri)
save("icon-square.svg", app_icon(NAVY, "#FFFFFF", GOLD, rx_ratio=0.0, mark_ratio=0.62))

# ---------- Gambar pratinjau tautan (Open Graph) ----------
def og():
    W, H = 1200, 630
    k = 0.62
    inner = horizontal("#FFFFFF", GOLD, GREY_LIGHT, mark_cols=("#FFFFFF", GOLD))
    # sisipkan logo-dark sebagai <svg> bersarang
    import re
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', inner)
    lw, lh = float(vb.group(1)), float(vb.group(2))
    tw = W * 0.78
    th = lh * tw / lw
    body = inner.split("</title>", 1)[1].rsplit("</svg>", 1)[0]
    g = f'<svg x="{(W - tw) / 2:.1f}" y="{(H - th) / 2:.1f}" width="{tw:.1f}" height="{th:.1f}" viewBox="0 0 {lw} {lh}">{body}</svg>'
    return svg(W, H, g, bg=NAVY)

save("og-image.svg", og())

# PNG
png("logo.png", 1600)
png("logo-dark.png", 1600)
png("logo-stacked.png", 1200)
png("logo-badge.png", 1000)
png("mark.png", 512)
png("mark-white.png", 512)
png("og-image.png", 1200)
png("icon-192.png", 192, "icon-square.svg")
png("icon-512.png", 512, "icon-square.svg")
png("apple-touch-icon.png", 180, "icon-square.svg")
for s in (16, 32, 48):
    png(f"_fav{s}.png", s, "icon.svg")
subprocess.run(["convert", f"{out}/_fav16.png", f"{out}/_fav32.png", f"{out}/_fav48.png", f"{out}/favicon.ico"], check=True)
for s in (16, 32, 48):
    os.remove(f"{out}/_fav{s}.png")
print("ok")
