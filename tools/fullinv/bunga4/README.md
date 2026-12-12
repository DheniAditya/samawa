# Generator undangan lengkap — batch 4 bunga (12 Des 2026)

Membuat **satu SVG panjang per desain** (cover + Ayat, Mempelai, Acara, Lokasi, Kisah, Galeri, Amplop Digital, Ucapan, RSVP, Terima Kasih) untuk laptop (1440, cover 1440×900) dan HP (390, cover 390×844), lalu memasang desainnya ke katalog.

Batch pertama: **Langit Kamomil, Marguerite, Delima Bloom, Violeta** (dari 4 gambar referensi Deni; hanya inspirasi motif & warna, semua digambar ulang dengan kode).

- `motifs2.py` — motif baru (daisy padang & kuncup, daisy besar bergaya lukisan, bunga lima kelopak, daun teal, ranting kelabu, beri, bunga retro, starburst); memakai ulang `../../patterns/motifs.py`.
- `layout.py` — kelas `Doc`: primitif (teks, kartu rounded/arch/square/outline, foto circle/arch/rounded, tombol), judul section (classic/script/framed/stacked/badge), latar section, tepi (wave/scallop/arch), ornamen sudut, panel di section band.
- `sections.py` — isi tiap section + cover.
- `specs.py` — spesifikasi desain (palet, font, panel cover, gaya kartu & foto, ornamen hidup, `sec` untuk gaya isi section di katalog).
- `build.py` — `python3 build.py [slug…]` → `out/<Nama_Desain>-Desktop.svg`, `-Mobile.svg`, dan `out/<slug>/` (bg, orn, cover, pattern, corner).
- `render.py <dpr> in.svg out.png …` — render Chrome.
- `install.py` — render aset cover, salin ke `public/templates/<slug>/`, tulis entri `templates.json` (termasuk `theme.sec`). Lalu `php artisan db:seed`.

Konvensi layer SVG: `sec_cover` (area cover), `txt_<section>` (teks contoh), `orn_<gerak>_<n>` (sway-l, sway-r, grow, float, swing, draw, breathe; id di `<g>` luar tanpa transform). CSS animasi ada di dalam SVG dan menghormati `prefers-reduced-motion`.

> Folder ini terpisah dari generator batch biru-hijau di `tools/fullinv/` (dibuat sesi lain di waktu yang sama). Jalankan dari folder ini: `python3 build.py`, lalu `python3 install.py`.
