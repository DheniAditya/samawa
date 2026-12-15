# Batch foto 6 (15 Des 2026)

6 desain undangan dari 6 foto dekorasi pernikahan kiriman Deni. Atas permintaan Deni, foto **langsung** dipakai sebagai latar cover dan semua section (`photo_all`, sama seperti batch foto 20), tanpa versi vektor. Ornamen hidup tetap vektor buatan kode.

| Desain | Slug | Foto |
|---|---|---|
| Panggung Pastel | `panggung-pastel` | pelaminan taman pastel, lorong putih (nama pasangan di panel disamarkan) |
| Lengkung Malam | `lengkung-malam` | lengkung kain putih + mawar putih, malam berlampu |
| Kanopi Lampu | `kanopi-lampu` | kanopi lampu peri, lentera bintang, meja panjang |
| Lentera Bintang | `lentera-bintang` | pohon berlampu, lentera bintang, meja bunga |
| Tong Rustik | `tong-rustik` | tong kayu berbunga hydrangea & mawar pink |
| Gudang Kristal | `gudang-kristal` | gudang berkain putih, lampu kristal, meja panjang |

**Lisensi:** foto-foto ini karya vendor/fotografer lain (dua bertanda air WEDLUXE). Ganti `photos/<slug>.jpg` dengan foto milik sendiri/berlisensi sebelum dijual luas, lalu jalankan ulang `build.py` dan `install.py`.

- `prep.py /folder/foto` — foto 01.jpg … 06.jpg → `photos/<slug>.jpg` (perbesar ke sisi panjang 1800 px, samarkan area `blur`). Foto sumber beresolusi kecil (387–800 px), jadi tampak sedikit lembut di laptop.
- `build.py`, `render.py`, `install.py` — sama dengan `../foto20/`. Spesifikasi: `specs_foto6.py` (memakai `add()` dan motif dari `../foto20`).
