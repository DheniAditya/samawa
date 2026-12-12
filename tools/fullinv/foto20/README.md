# Batch foto 20 (12 Des 2026)

20 desain undangan dari 20 foto dekorasi pernikahan (Pexels, lisensi bebas pakai komersial) kiriman Deni.
Foto dipakai sebagai latar cover dan semua section (`photo_all`, seperti White Full of Flowers);
ornamen hidup tetap vektor buatan kode.

- `prep.py /folder/foto` — perkecil foto (01.jpg … 20.jpg) ke `photos/<slug>.jpg` dan samarkan area wajah, merek, tulisan nama.
- `build.py [slug…]` — SVG lengkap laptop & HP ke `out/` (foto disematkan base64) + aset cover + photo.jpg/photo-m.jpg.
- `render.py` — render SVG dengan Chrome.
- `install.py` — pasang ke `public/templates/<slug>` dan `templates.json`.

Spesifikasi desain: `specs_foto.py`. Motif tambahan: `motifs4.py` (krisan, marigold, calla, cendrawasih, wisteria, pita, gelas amber).
Memakai `../bunga4` (layout, sections) dan `../dekor20` (motif, cover_parts).
