# Generator undangan lengkap (12 Des 2026, batch biru-hijau)

20 desain (Navy Doodle, Sekar Biru, Navy Gold Line, Royal Lilac, Cosmos Senja, Forget Me Not, Kupu Biru, Night Garden, Emerald Bloom, Biru Lukis, Sage Leaf Line, Mint Vine, Teal Panel, Damask Biru, Sky Blossom, Autumn Branch, Teal Cream, Leaf Mosaic, Mint Wildflower, Pink Meadow). Gambar referensi Deni hanya inspirasi motif dan warna; semua motif digambar dengan kode.

- `motifs2.py`: motif tambahan + `tile()` (ubin pola mulus). Memakai `../patterns/motifs.py`.
- `layout.py`: undangan lengkap 11 section sebagai satu SVG panjang (`build_page`) dan lapisan cover untuk katalog (`cover_layers`).
- `specs.py`: 20 desain (warna, font, ubin pola, ornamen hero/kluster/mini, panel, kartu, foto).
- `build.py [slug…]` → `$OUT/<Nama>-Desktop.svg` (1440) dan `<Nama>-Mobile.svg` (390), file sumber desain lengkap.
- `install.py [slug…]` → `public/templates/<slug>/` (cover, bg, orn, pattern, corner, thumb; HP DPR 3) + entri `templates.json` dengan `theme.sec` = pola + panel (gaya judul/pembatas/tepi per desain di dict `SEC`).
- `render.py file.svg…` → PNG pratinjau (Chrome).

Konvensi layer file sumber: `sec_cover`, `txt_<section>`, `orn_<gerak>_<n>` (sway-l, sway-r, grow, float); CSS animasi ikut di SVG.
