# Revisi 32 desain + Grey Monoline (22 Des 2026)

Permintaan Deni: 32 desain dibuat seperti favoritnya (Fine Line Rose, White Rose, Boho & Cream, Yellow Riso Flower, Indigo Bloom). Semua digambar dengan kode; warna dan font lama tiap desain dipertahankan.

- `ink.py`: pustaka motif (mawar, peony, lili, daun, awan, paisley, dll.) dengan gaya pena `ink`, `line`, `riso`/`riso2`, `flat`.
- `specs.py`: komposisi per desain. `hero` = satu ilustrasi utama; `tepi` = ilustrasi garis di tepi; `pola` = pola penuh + panel.
- `build.py [slug…]`: render lalu pasang ke `public/templates/` + `templates.json`. `--svg` = hanya tulis `out/`.
- `hidup.css`: animasi ornamen, poros gerak dihitung per ornamen.

**Jangan** menjalankan lagi `install.py` lama (`tools/patterns`, `tools/fullinv`, `dekor20`) untuk desain yang ada di `specs.py` ini, karena akan mengembalikan gambar lama.
