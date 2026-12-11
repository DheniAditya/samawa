# Pipeline artwork versi HP (dipakai 11 Des 2026)

Untuk file desain HP (lebar 390) yang berisi undangan lengkap. Jalankan dari folder kerja (skrip memakai jalur `/home/claude/mob` dan `/home/claude/samawa`; sesuaikan bila perlu).

1. `COVER.json`: tinggi area cover tiap slug (batas section pertama di file HP).
2. `step1.sh <slug>`: `tools/clean_text_decor.py` + `imp.php` (menjalankan `SvgImporter` tanpa Laravel, `suffix -m`) → `out/templates/<slug>/cover-m.svg` tanpa teks/tombol.
3. `fix.py file.svg '[[x1,y1,x2,y2]]'`: hapus sisa elemen di area tertentu (mis. huruf nama yang berupa path).
4. `tools/orn_split.py <split_in> <split_out> <slug…>` (cover-m.svg disalin sebagai `split_in/<slug>/cover.svg`) → `bg.svg`, `orn.svg`, `corner-*.svg`.
5. `render.py in.svg out.jpg 3 …`: render Chrome DPR 3 → `cover-m.jpg`, `bg-m.jpg`; `orn.svg` dipakai sebagai `orn-m.svg`.
6. `mids.py`: posisi teks (`m_text_y`, `m_pos`, `thumb_text_y`) dari teks contoh di file asli.
7. `assemble.py`: salin ke `public/templates/<slug>/`, buat `thumb.jpg` dari versi HP, dan untuk desain yang belum punya file desktop membuat `cover.jpg`/`bg.jpg`/`orn.svg` 1440×900 (latar blur + artwork HP di tengah).
8. Tambah/ubah entri di `database/seeders/data/templates.json`.

Catatan: bila urutan tumpukan ornamen salah (contoh Pink One Line), pakai cover statis (tanpa `orn-m.svg`).
