# Logo shafwah.id

Aset logo ada di `public/img/brand/` (favicon di `public/`). Dibuat dari papan logo kiriman Deni (21 Des 2026).

- `trace.py`: menjiplak tanda S (navy + emas) dari `sumber-konstruksi.png` menjadi path vektor (`paths.txt`). Butuh `pip install potracer opencv-python`.
- `build_brand.py`: membuat semua varian dari `paths.txt` + font Plus Jakarta Sans (teks diubah jadi path, jadi SVG tidak butuh font). Butuh `fonttools brotli` dan `rsvg-convert`. Font: file TTF ExtraBold (800) dan SemiBold (600) bernama `PJS-800.ttf` / `PJS-600.ttf` di satu folder.

```
python3 build_brand.py paths.txt <folder_font> <folder_keluaran>
```

| File | Pakai untuk |
|---|---|
| `logo.svg/png` | logo utama horizontal, latar terang |
| `logo-dark.svg/png` | logo horizontal, latar gelap/navy |
| `logo-stacked.svg/png` | versi bertumpuk |
| `logo-badge.svg/png` | lencana bundar |
| `logo-black.svg`, `logo-white.svg` | satu warna (tanpa tagline) |
| `mark.svg`, `mark-white.svg`, `mark-black.svg`, `mark-white-mono.svg` | tanda S saja |
| `icon.svg`, `icon-light.svg` | ikon aplikasi (sudut membulat) |
| `icon-square.svg`, `icon-192.png`, `icon-512.png` | ikon PWA / apple-touch-icon |
| `og-image.png` | gambar pratinjau tautan halaman situs (1200×630) |

Warna: Navy Shafwah `#0B2246`, Emas Cincin `#C9A25B`, Emas Tua `#B48A3C` (".id" di latar terang), Krem `#F7F4EE`.

## Paket logo (`paket/`)

Paket siap pakai untuk media sosial, cetak, dan vendor. Tidak dipakai langsung oleh situs (situs memakai `public/img/brand/`).

- `papan/`: papan presentasi berlabel (logo utama, latar gelap, bertumpuk, lencana bundar, satu warna, ikon aplikasi, panduan logo).
- `png/`: PNG besar tanpa label, kebanyakan berlatar transparan, plus `foto-profil-instagram.png`.
- `svg/`: vektor, teks sudah menjadi path.
