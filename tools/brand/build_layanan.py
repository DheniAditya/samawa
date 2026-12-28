"""Logo tiap layanan: tanda S + shafwah.id + nama layanan di bawahnya (teks sudah menjadi path).

Pakai: python3 build_layanan.py <paths.txt> <font_dir> <out_dir>
Font: PJS-800 dan PJS-600 (.ttf atau .woff2). Hasil: layanan-<slug>.svg (latar terang) dan layanan-<slug>-dark.svg (latar gelap).
"""
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

paths_txt, font_dir, out = sys.argv[1:4]
S_BADAN, S_CINCIN = open(paths_txt).read().strip().split("\n")
LAYANAN = ["Invitation", "Website Sekolah", "Website Perusahaan"]
MX, MY, MW, MH = 32, 16, 568, 596
font = {w: TTFont(next(p for e in ("ttf", "woff2") if os.path.exists(p := f"{font_dir}/PJS-{w}.{e}"))) for w in ("600", "800")}


def teks(s, w, ukuran, x, y, spasi=0.0):
    f = font[w]; gs, cm, k = f.getGlyphSet(), f.getBestCmap(), ukuran / f["head"].unitsPerEm
    pen, bp = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), BoundsPen(gs)
    for c in s:
        g = cm[ord(c)]
        for p in (pen, bp):
            gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y)))
        x += f["hmtx"][g][0] * k + spasi * ukuran
    return pen.getCommands(), x, bp.bounds


def logo(nama, badan, cincin, kata, tld, sub):
    H = 317.0; s = H / MH; k = 212.0; tx = 372.0; dasar = 180.0
    d1, x1, b1 = teks("shafwah", "800", k, tx, dasar, -0.01)
    d2, x2, b2 = teks(".id", "800", k, x1 - 0.06 * k, dasar, -0.01)
    # ukuran sama untuk semua layanan: "Website Perusahaan" selebar shafwah.id
    lebar = b2[2] - b1[0]
    _, _, bp = teks(LAYANAN[-1], "600", 100, 0, 0)
    u = 100 * lebar / (bp[2] - bp[0])
    _, _, b = teks(nama, "600", u, 0, 0)
    d3, _, b3 = teks(nama, "600", u, b1[0] - b[0], dasar + 109)
    W = b2[2] + 6
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="shafwah.id {nama}">'
            f'<title>shafwah.id {nama}</title><g transform="translate({-MX * s:.2f} {-MY * s:.2f}) scale({s:.5f})"><path fill="{badan}" d="{S_BADAN}"/><path fill="{cincin}" d="{S_CINCIN}"/></g>'
            f'<path fill="{kata}" d="{d1}"/><path fill="{tld}" d="{d2}"/><path fill="{sub}" d="{d3}"/></svg>\n')


for nama in LAYANAN:
    slug = nama.lower().replace(" ", "-")
    open(f"{out}/layanan-{slug}.svg", "w").write(logo(nama, "#0B2246", "#C9A25B", "#0B2246", "#B48A3C", "#4A5670"))
    open(f"{out}/layanan-{slug}-dark.svg", "w").write(logo(nama, "#FFFFFF", "#C9A25B", "#FFFFFF", "#C9A25B", "#DCE3EF"))
