# Generator undangan lengkap — batch dekor 20 (12 Des 2026)

20 desain dari 20 foto dekorasi pelaminan kiriman Deni (1 desain per foto). Foto **hanya inspirasi**; latar dan ornamen digambar ulang sebagai vektor original. Keputusan Deni: vektor dulu, nanti bisa diganti foto dekorasi milik sendiri/berlisensi (foto referensi berwatermark vendor lain, jadi tidak dipakai).

Desain: Biru Kertas, Navy Arcade, Lily Lineart, Cermin Mawar, Janur Mawar, Untai Kuning, Lemon Drapery, Bukit Kuning, Lilac Chandelier, Plum Velvet, Balon Plum, Ivory Arches, Cream Grandeur, Tropis Putih, Rose Crescent, Anthurium Jingga, Gapura Oranye, Pampas Senja, Sage Canopy, Zaitun Velvet.

- `motifs3.py` — motif dekorasi: tirai berlipit, swag & kain menjuntai, lengkung kain, bunga kertas raksasa, hydrangea, mawar, gundukan bunga lantai, baby's breath, bunga tegak, pakis, lili, lili bergaris, anthurium, daun pisang, palem, pampas, kanopi pohon, pegunungan, lilin & nyala, lampu kristal, balon, untaian, lentera, lampu bola, panel lengkung (polos/bergaris), janur kipas & kerucut, cermin lengkung, kursi kayu.
- `specs_dekor.py` — 20 spesifikasi (adegan cover, ornamen hidup, sudut, palet, font, panel, kartu, foto, `sec` untuk katalog). Nama file sengaja bukan `specs.py` agar tidak tertukar dengan `../bunga4/specs.py`.
- Tata letak & isi section memakai ulang `../bunga4/layout.py` dan `../bunga4/sections.py`.
- `build.py [slug…]` → `out/<Nama_Desain>-Desktop.svg` (1440) dan `-Mobile.svg` (390), plus `out/<slug>/` (bg, orn, cover, sudut).
- `render.py <dpr> in.svg out.png …` — render Chrome.
- `install.py` — render aset, salin ke `public/templates/<slug>/`, tulis entri `templates.json`. Gaya isi section: `art` (Ayat & Terima Kasih memakai artwork cover lengkap dengan panelnya). Lalu `php artisan db:seed`.

Konvensi layer: `sec_cover`, `txt_<section>`, `orn_<gerak>_<n>` (id di `<g>` luar tanpa transform). CSS animasi ikut di SVG dan menghormati `prefers-reduced-motion`.
