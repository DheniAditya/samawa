# Generator template pola vektor (12 Des 2026)

20 desain (Sogan Parang, Indigo Bloom, Merak Biru, Mega Mendung Biru, Awan Emas, Awan Merah, Peony Ceria, Tropical Blush, Folk Bloom, Teal Garden, Blue Floral, Daun Hijau, Retro Bloom, Blue Leaves, Autumn Pastel, Botanical Cream, Paisley Navy, Seigaiha Biru, Navy Blossom, Daisy Samudra) digambar dengan kode sebagai pola vektor original. Gambar referensi Deni hanya dipakai sebagai inspirasi motif dan warna, tidak ditempel.

- `motifs.py`: pustaka motif (bunga, daisy, peony, dahlia, daun, monstera, palem, pakis, awan mega mendung, awan bergulung, parang, kawung, gunungan, paisley, seigaiha, merak).
- `build.py`: spesifikasi tiap desain (warna, pola, bentuk panel teks, ornamen hidup, font). `python3 build.py [slug…]` → `out/<slug>/` berisi `bg(-m).svg`, `orn(-m).svg`, `cover(-m).svg`, `corner-l/r.svg`.
- `shot.py <dpr> in.svg out.jpg …`: render Chrome (HP DPR 3, laptop DPR 1).
- `install.py`: salin ke `public/templates/<slug>/`, buat `thumb.jpg`, tulis entri `templates.json`.
