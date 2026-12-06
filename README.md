# samawa.com — Jasa Undangan Digital

Website pemesanan undangan pernikahan digital, dibangun dengan Laravel 12 (PHP 8.2+). Tanpa build frontend (tanpa npm/Vite), jadi bisa dipasang di shared hosting.

## Fitur

**Pengunjung**
- Katalog desain dengan filter kategori dan pratinjau mengambang (contoh undangan + pilihan paket).
- Pesan desain: pilih paket dan section sesuai kuota, lalu isi kontak.
- Full Custom: kirim brief dan gambar referensi, dengan opsi "boleh jadi aset" (diskon 25%).

**Klien (tautan rahasia `/order/{token}`, tanpa akun)**
- Alur: DP → isi data → preview → revisi → pelunasan → tayang.
- Unggah bukti transfer DP dan pelunasan.
- Editor data undangan: mempelai, acara, lokasi, story, galeri, rekening, RSVP, lagu YouTube, dan link undangan.
- Revisi desain sesuai kuota paket. Ganti kalimat/ayat tidak memotong kuota (maks. 2x).
- Ulasan minimal 4 kalimat → diskon 5% bila dikirim sebelum pelunasan (tanpa syarat bintang).
- Setelah tayang: link per tamu (`?to=Nama`), unduh PDF, rekap RSVP + CSV (Platinum ke atas), link video (Ruby).

**Undangan**
- Satu mesin responsif untuk semua desain, dengan tema per desain (warna, font, gaya kartu, bentuk foto, artwork cover dari SVG).
- 11 section: cover, ayat, mempelai, acara (+ hitung mundur, simpan ke kalender), lokasi (+ peta), story, galeri, amplop digital (salin nomor), ucapan & doa, RSVP, dan terima kasih.
- Backsong dari YouTube (IFrame API), mulai saat tamu menekan "Buka Undangan", dengan tombol play/jeda.
- Platinum ke atas: animasi (ken burns di cover, kelopak jatuh, ornamen `orn_*` bergoyang).
- Masa tayang otomatis. Setelah habis, undangan pindah ke History dan menampilkan "Undangan telah berakhir".
- `noindex` supaya undangan tidak muncul di Google.

**Admin (`/admin`)**
- Template: daftar desain; **Add** (unggah SVG/JPG/PNG → teks contoh dibuang otomatis, palet & font terdeteksi); **Edit tema** dengan pratinjau; **Buat** untuk pesanan yang masuk lewat chat.
- Order berjalan, Sedang tayang (edit untuk revisi, perpanjang masa tayang), History.
- Verifikasi DP/pelunasan, penawaran full custom, proses revisi, moderasi ucapan, rekap RSVP.
- Paket: harga, kuota section/revisi, masa tayang, fitur.
- Ulasan: tampilkan/sembunyikan di halaman depan.

## Instalasi lokal

```bash
git clone https://github.com/DheniAditya/samawa.git
cd samawa
composer install
cp .env.example .env
php artisan key:generate
touch database/database.sqlite      # Windows: buat file kosong database/database.sqlite
php artisan migrate --seed
php artisan serve
```

Buka http://localhost:8000. Admin ada di http://localhost:8000/admin dengan login dari `ADMIN_EMAIL` / `ADMIN_PASSWORD` di `.env` (bawaan `admin@samawa.com` / `samawa123`). **Ganti sebelum online.**

## Pengaturan (`.env`)

| Kunci | Isi |
|---|---|
| `SAMAWA_ADMIN_WA` | Nomor WA admin, format `62…` |
| `SAMAWA_BANK_1`, `_NO`, `_NAME` | Rekening tujuan DP & pelunasan |
| `SAMAWA_DP_PERCENT` | Persen DP (bawaan 50) |
| `APP_URL` | Domain, misalnya `https://samawa.com` |

Aturan lain (diskon, batas ganti kalimat, daftar section, kategori) ada di `config/samawa.php`.

## Deploy ke shared hosting (cPanel)

1. Buat database MySQL, lalu isi `DB_CONNECTION=mysql`, `DB_HOST`, `DB_DATABASE`, `DB_USERNAME`, dan `DB_PASSWORD` di `.env`. Set `APP_ENV=production`, `APP_DEBUG=false`, dan `APP_URL`.
2. Unggah proyek (tanpa folder `vendor` bila hosting punya Composer, lalu jalankan `composer install --no-dev`).
3. Arahkan document root domain ke folder `public/`.
4. Jalankan `php artisan migrate --seed --force`.
5. Pastikan folder `storage/`, `bootstrap/cache/`, `public/uploads/`, dan `public/templates/` bisa ditulis.
6. Tambahkan cron agar masa tayang berakhir otomatis:
   `* * * * * cd /path/ke/samawa && php artisan schedule:run >> /dev/null 2>&1`

Unggahan klien disimpan di `public/uploads` (tidak perlu `storage:link`).

## Menambah desain baru

Admin → Template → **Add template**. Format yang disarankan: **SVG** (lebar 1440, versi desktop cukup; tampilan HP disesuaikan otomatis).

Konvensi layer di Figma (opsional, tapi membuat hasil impor lebih rapi):

| Nama layer/ID | Arti |
|---|---|
| `txt_…` | teks contoh, selalu dibuang |
| `orn_…` | ornamen yang dianimasikan di paket Platinum ke atas |
| `sec_cover` | persegi panjang penanda tinggi area cover |

Saat impor, semua `<text>`, tombol contoh, dan garis aksen pendek dibuang, lalu bagian atas desain dipotong menjadi artwork cover. Jika server punya `rsvg-convert`, cover dan thumbnail diubah ke JPG; jika tidak, SVG dipakai langsung. Setelah impor, rapikan warna dan font di **Edit tema**.

Desain awal (12 desain) sudah termasuk di `public/templates`, dengan datanya di `database/seeders/data/templates.json`.

## Catatan backsong YouTube

- Lagu diputar dari YouTube tanpa diunduh. Pemutar kecil tetap terlihat di section Terima Kasih, sesuai aturan YouTube API.
- Sebagian video tidak bisa diputar di situs lain (pembatasan dari pemiliknya). Bila begitu, tombol musik otomatis disembunyikan; ganti link lagunya.
- Iklan YouTube bisa muncul sebelum lagu untuk pengunjung non-Premium.
