# Generator undangan lengkap — batch 5 batik (15 Des 2026)

Lima desain dari 5 gambar batik referensi Deni (sogan hitam-cokelat, kain pesisiran, paisley biru-peach, bunga navy-emas, henna koral). Gambar hanya inspirasi motif & warna; semua digambar ulang sebagai vektor dengan kode, memakai motif tradisional (kawung, parang, truntum, isen cecek, mega mendung).

| Desain | Slug | Ciri |
|---|---|---|
| Sekar Sogan | `sekar-sogan` | latar hitam, daun isen cecek + melati + kawung di atas gundukan cokelat (`cover.light`) |
| Mega Pesisir | `mega-pesisir` | latar kelabu krem berisen ukel, teratai jingga + pita mega teal + kawung ungu di atas gundukan marun |
| Buketan Koral | `buketan-koral` | putih, paisley + mandala + ulir + daun bergaris navy-teal-peach |
| Sulur Nila Emas | `sulur-nila-emas` | putih, bunga nila & emas + sulur + daun bergaris + beri di atas gundukan krem |
| Kembang Senja | `kembang-senja` | krem, hamparan bunga bergaris hitam bergaya henna di atas gundukan koral + percikan titik |

Komposisi cover kelimanya sama (permintaan Deni): cover lapang tanpa panel, teks di tengah, **hamparan motif padat tumbuh dari bawah** dan untaian lebih tipis menggantung dari atas (`hamparan()` di `specs.py`). Isi section: `theme.sec.band = pattern` (Ayat, Acara, Terima Kasih memakai pola desain).

- `motifs5.py` — motif batik: daun isen cecek, sekar/melati, ranting, kawung, truntum, mega mendung, teratai pesisir, parang, paisley, bunga mandala, ulir, daun bergaris, daisy garis.
- `specs.py` — spesifikasi 5 desain (palet, font, pola section, ornamen hidup cover, sudut).
- `build.py`, `render.py`, `install.py` — sama dengan `../bunga4/` (layout & isi section memakai ulang `../bunga4/layout.py` dan `sections.py`).

Jalankan dari folder ini: `python3 build.py` (→ `out/<Nama>-Desktop.svg`, `-Mobile.svg`, aset per slug), lalu `python3 install.py` (render aset, salin ke `public/templates/<slug>/`, tulis `templates.json`), lalu `php artisan db:seed`.

**22 Des 2026:** motif besar baris terdepan (hamparan bawah & untaian atas) tidak lagi dicetak ke `bg`, tetapi jadi ornamen hidup di `orn.svg` (`specs.LIVE`, `build.py`, `hidup.css`).
