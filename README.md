# shafwah.id — Undangan Digital dan Jasa Website

Website jasa undangan pernikahan digital, website sekolah, dan website perusahaan, dibangun dengan Laravel 12 (PHP 8.2+). Tanpa build frontend (tanpa npm/Vite), jadi bisa dipasang di shared hosting.

## Alamat halaman

| Alamat | Isi | File |
|---|---|---|
| `/` | Halaman depan: pilihan semua jasa | `resources/views/public/portal.blade.php`, `public/css/portal.css` |
| `/cara-order` | Cara Order: 5 langkah pemesanan semua jasa | `resources/views/public/cara-order.blade.php` |
| `/bantuan` | Bantuan: tanya jawab dan kontak admin | `resources/views/public/bantuan.blade.php` |
| `/invitation` | Shafwah Invitation, jasa undangan digital (sebelumnya di `/`) | `resources/views/public/home.blade.php` |
| `/website-sekolah` | Shafwah Website Sekolah, jasa website sekolah | `resources/views/jasa/sekolah.blade.php`, `public/jasa/sekolah/` |
| `/website-perusahaan` | Shafwah Website Perusahaan, jasa website perusahaan | `resources/views/jasa/perusahaan.blade.php`, `public/jasa/perusahaan/` |

- Alamat lama `/buatwebsekolah` dan `/buatwebperusahaan` dialihkan ke alamat barunya.
- Tautan undangan klien (`/nama-mempelai`), `/order/...`, `/desain/...`, dan `/admin` tidak berubah. Tautan lama `/#katalog`, `/#paket`, dan sejenisnya otomatis diteruskan ke `/invitation`.
- **Harga, daftar desain, daftar halaman, dan akun Instagram** kedua jasa website diatur di `config/jasa.php`. Nomor WhatsApp dan persen DP ikut `.env` (`SHAFWAH_ADMIN_WA`, `SHAFWAH_DP_PERCENT`).
- Menambah desain: simpan `judul-desain.webp` (1200×1500) dan `judul-desain-kecil.webp` (560×700) di `public/jasa/{sekolah,perusahaan}/desain/`, lalu tambah satu baris di `config/jasa.php`.
- Kedua jasa website bisa dipesan via WhatsApp atau via website: `/website-{sekolah,perusahaan}/pesan` (desain siap pakai) dan `/website-{sekolah,perusahaan}/custom` (Full Custom). Pesanan via website masuk ke tabel `orders` (kolom `service`) dan ke admin bersama pesanan undangan, dengan tahap yang sama. Sebelum menandai *Preview siap*, admin mengisi **Link website** di Rincian pesanan. Masa tayang website 365 hari.
- Jangan membuat folder `public/invitation`, `public/website-sekolah`, atau `public/website-perusahaan`: folder dengan nama yang sama akan menutupi halamannya.
- Demo lengkap tiap desain website ada di `/website-{sekolah,perusahaan}/desain/{desain}/{halaman}`. Halamannya (`resources/jasa/demo/`) dihasilkan oleh `python3 tools/jasa/demo.py`; ubah isi atau gayanya di `tools/jasa/`, lalu jalankan ulang. Fotonya di `public/jasa/foto/`. Video latar halaman utama (12 desain) diputar langsung dari Pexels, daftarnya di `tools/jasa/video.py`.

## Fitur

**Pengunjung**
- Katalog desain dengan pencarian (nama, kategori, hashtag), filter kategori, dan pratinjau mengambang (contoh undangan + pilihan paket + Pesan via WhatsApp).
- Hero dengan dua jalur (desain siap pakai / Full Custom); mockup HP utama memakai desain **Boho & Cream** dengan ornamen hidup versi HP (`$heroMain` di `resources/views/public/home.blade.php`, `partials/tthumb` dengan `live => true`).
- Navbar rata kanan (Katalog, Cara Pesan, Paket, Full Custom) dengan garis bawah saat diklik dan saat berada di section tersebut.
- Pratinjau HP di katalog dirender selebar HP asli (390px) lalu diperkecil, jadi form dan tombol undangan tidak terpotong.
- Full Custom ditonjolkan: jalur di hero, kartu pertama di katalog, kartu di Paket, section khusus dengan kalkulator estimasi, dan tombol WhatsApp mengambang (*Chat Admin*).
- Pesan desain: pilih paket dan section sesuai kuota, lalu isi kontak.
- Full Custom: kirim brief dan gambar referensi; harga dihitung per section dan revisi. Penawaran "boleh dijadikan aset katalog" (potongan 25%) muncul di tahap pelunasan.

**Klien (tautan rahasia `/order/{token}`, tanpa akun)**
- Alur: DP → isi data → preview → revisi → pelunasan → tayang.
- DP **minimal 25%** dari total. Klien boleh membayar lebih; admin mencatat nominal yang diterima saat verifikasi, dan sisa pelunasan ikut menyesuaikan.
- Unggah bukti transfer DP dan pelunasan.
- Editor data undangan: mempelai, acara, lokasi, story, galeri, rekening, alamat kirim kado (nama, nomor HP, alamat), RSVP, lagu YouTube, dan link undangan.
- Revisi desain sesuai kuota paket.
- Rating bintang + ulasan (tanpa diskon).
- Setelah tayang: link per tamu (`?to=Nama`), versi PDF/JPG/PNG untuk keperluan cetak, rekap RSVP + CSV dan link video (Platinum).

**Undangan**
- Satu mesin responsif untuk semua desain, dengan tema per desain (warna, font, gaya kartu, bentuk foto, artwork cover dari SVG).
- 11 section: cover, ayat, mempelai, acara (+ hitung mundur, simpan ke kalender), lokasi (+ peta), story, galeri, amplop digital (salin nomor), ucapan & doa, RSVP, dan terima kasih.
- Backsong dari YouTube (IFrame API), mulai saat tamu menekan "Buka Undangan", dengan tombol play/jeda. Pemutar 16:9 di bagian paling bawah.
- Petunjuk "Geser ke bawah untuk melihat selengkapnya" muncul 2 detik setelah undangan dibuka; scrollbar disembunyikan.
- **Ornamen hidup (Gold & Platinum):** ornamen vektor di cover bergerak sesuai posisinya (berayun, bergoyang, tumbuh, garis tergambar), dan dipakai sebagai hiasan sudut setiap section. Desain berbasis foto memakai efek kamera bergerak dan kelopak jatuh.
- Masa tayang otomatis. Setelah habis, undangan pindah ke History dan menampilkan "Undangan telah berakhir".
- `noindex` supaya undangan tidak muncul di Google.

**Admin (`/admin`)**
- Template: daftar desain; **Add** (unggah SVG/JPG/PNG → teks contoh dibuang otomatis, palet & font terdeteksi); **Edit tema** dengan pratinjau; **Buat** untuk pesanan yang masuk lewat chat; **hashtag**; **Hapus** (ditolak bila masih dipakai pesanan).
- Full Custom (permintaan konsultasi), Order berjalan, Sedang tayang (edit untuk revisi, perpanjang masa tayang), History. Semua daftar punya tombol **Hapus** permanen.
- Harga Full Custom: harga dasar, revisi gratis, harga per revisi, dan fitur tambahan untuk kalkulator.
- Verifikasi DP (isi nominal DP yang diterima, minimal sebesar DP minimal) dan pelunasan, penawaran full custom, proses revisi, moderasi ucapan, rekap RSVP.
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

Buka http://localhost:8000. Admin ada di http://localhost:8000/admin dengan login dari `ADMIN_EMAIL` / `ADMIN_PASSWORD` di `.env` (bawaan `admin@shafwah.id` / `shafwah123`). **Ganti sebelum online.**

## Pengaturan (`.env`)

| Kunci | Isi |
|---|---|
| `SHAFWAH_ADMIN_WA` | Nomor WA admin, format `62…` (bawaan 6285198215605) |
| `SHAFWAH_INSTAGRAM` | Tautan Instagram di footer situs (bawaan https://www.instagram.com/shafwah.invitation/) |
| `SHAFWAH_BANK_1`, `_NO`, `_NAME` | Rekening tujuan DP & pelunasan |
| `SHAFWAH_DP_PERCENT` | Persen DP minimal (bawaan 25). Bila `.env` lama masih berisi `50`, ganti ke `25` lalu `php artisan config:clear` |
| `APP_URL` | Domain, misalnya `https://shafwah.id` |

Aturan lain (potongan aset, daftar section, kategori) ada di `config/shafwah.php`.

## Deploy ke shared hosting (cPanel, tanpa SSH)

Susunan di hosting: isi folder `public/` ditaruh di `public_html/`, sisanya (termasuk `vendor/` dan `.env`) di `~/shafwah/` di luar `public_html`. `public/index.php` mencari folder `shafwah` sendiri, jadi tidak ada kode yang perlu diedit.

1. Buat database MySQL di cPanel, lalu isi `.env` (contoh: `.env.hosting.example`): `DB_*`, `APP_URL`, `ADMIN_PASSWORD`.
2. Pilih PHP 8.3 (minimal 8.2).
3. Tanpa SSH, pasang lewat Cron Job setiap menit, lalu hapus cron-nya setelah log menampilkan `SELESAI`:
   `/usr/local/bin/php /home/USER/shafwah/artisan shafwah:pasang >> /home/USER/shafwah/storage/logs/pasang.log 2>&1`
   Perintah ini membuat `APP_KEY`, menjalankan migrate + db:seed, dan membuat folder unggahan. Aman terpanggil berulang.
4. Cron tetap (tiap jam) supaya masa tayang berakhir otomatis:
   `/usr/local/bin/php /home/USER/shafwah/artisan shafwah:expire > /dev/null 2>&1`

Saat memperbarui, jangan menimpa `~/shafwah/.env`, `~/shafwah/storage`, dan `public_html/uploads`. Bila ada migrasi / desain baru, pasang lagi cron nomor 3 sebentar.

**Lupa kata sandi admin:** `/admin/lupa-sandi` mengirim tautan sekali pakai (60 menit) ke email admin; perlu `MAIL_*` di `.env`. `db:seed` tidak menimpa kata sandi yang sudah ada. Darurat tanpa email: isi `ADMIN_EMAIL` & `ADMIN_PASSWORD` di `.env`, lalu jalankan `php artisan shafwah:admin` sekali.

Unggahan klien disimpan di `public_html/uploads` (tidak perlu `storage:link`).

## Nomor urut katalog

Ubah di Admin → Template → Edit tema → *Urutan di katalog*. Desain yang nomornya tertimpa otomatis bergeser (`Template::moveTo()`), jadi nomor selalu 1, 2, 3, … tanpa ganda. `php artisan db:seed` tidak lagi menimpa urutan yang diatur di admin.

## Menambah desain baru

Admin → Template → **Add template**. Format yang disarankan: **SVG** (lebar 1440, versi desktop cukup; tampilan HP disesuaikan otomatis).

Konvensi layer di Figma (opsional, tapi membuat hasil impor lebih rapi):

| Nama layer/ID | Arti |
|---|---|
| `txt_…` | teks contoh, selalu dibuang |
| `orn_…` | ornamen hidup (Gold & Platinum). Jenis gerak: `orn_swing_…`, `orn_sway-l_…`, `orn_sway-r_…`, `orn_grow_…`, `orn_float_…`, `orn_draw_…`, `orn_breathe_…` |
| `sec_cover` | persegi panjang penanda tinggi area cover |

**Versi HP (disarankan):** unggah juga file desain mobile (lebar 390) di kolom *File versi HP*. Cover di HP lalu memakai artwork mobile asli, bukan potongan versi desktop. Posisi teks di HP diatur lewat *Posisi vertikal teks di HP*.

Saat impor, semua `<text>`, tombol contoh, dan garis aksen pendek dibuang, lalu bagian atas desain dipotong menjadi artwork cover. Jika server punya `rsvg-convert`, cover dan thumbnail diubah ke JPG; jika tidak, SVG dipakai langsung. Setelah impor, rapikan warna dan font di **Edit tema**.

Desain awal (49 desain; 47 di antaranya punya artwork versi HP, semua kecuali Garden Cream dan Blue Crayon. 20 desain berpola vektor original dibuat dengan generator `tools/patterns/`: `cover-m.jpg`, `bg-m.jpg`, `orn-m.svg`) sudah termasuk di `public/templates` (cover, latar, lapisan ornamen `orn.svg`, hiasan sudut), dengan datanya di `database/seeders/data/templates.json`. Lapisan ornamennya dibuat dengan skrip analisis berbasis Chrome; untuk desain baru gunakan konvensi `orn_…` di atas. Pipeline artwork HP dari file desain HP lengkap ada di `tools/mobile/`.

Sembilan desain (Pink Lily, Ivory Hibiscus, Pink One Line, Terracotta, White Peony, Scribble Rose, Blue Ribbon, Yellow Riso Flower, Yellow & Red Crayon) baru punya file HP. Tampilan laptopnya sementara memakai artwork HP di tengah dengan latar blur; ganti lewat Admin → Template → Edit bila file desktop sudah ada.

### Desain berlatar foto mempelai

Sepuluh desain (Endless Road, Pine Promise, Daisy Crown, Golden Hour, Lilac Duet, Azure Vow, Marigold Story, Garden Vow, Blossom Letter, Lily Letter) memakai **foto klien sendiri** di cover dan di latar Ayat, Acara, dan Terima Kasih. Foto di katalog dan demo hanya contoh.

- Endless Road dan Pine Promise memakai satu foto berdua (kolom *Foto berdua untuk cover* di form data; bila kosong, foto galeri pertama). Desain lain memakai foto mempelai wanita dan pria.
- Klien/admin bisa menggeser dan memperbesar foto lewat *Atur posisi foto di cover*.
- Tata letak ada di `theme.cover.couple` (`kind`: `joint`, `pill`, `split`, `slant`, `stamp`) dan `theme.people`; kodenya `app/Support/CoupleCover.php`, `resources/views/invite/_couple.blade.php`, dan `public/css/couple.css`. Thumbnail katalog memakai kode yang sama.
- Di `templates.json`, `replaces` membuat desain baru menempati nomor desain lama (keduanya bertukar) dan `position` memastikan nomor tertentu. Keduanya hanya berlaku saat desain pertama kali masuk database.

### Gaya isi section (senada dengan cover)

Setiap desain punya `theme.sec` (Admin → Template → Edit → **Gaya isi section**), jadi isi undangan tidak lagi seragam:

- **Section pilihan memakai cover** (bawaan: Ayat & Terima Kasih; desain pola juga Acara): `art` = artwork cover layar penuh dengan teks di posisi teks cover, `photo` = foto cover berkabut + panel kaca, `pattern` = pola cover (`pattern.jpg` / `pattern-m.jpg`) + panel berbingkai ganda sesuai bentuk panel cover (arch/oval/circle/rect).
- **Section lain:** latar (`plain`, `paper`, `wash`, `dots`, `lines`, `soft` = pola samar), tepi atas (`wave`, `scallop`, `arch`, `cloud`, `zigzag`, `torn`, `hill`), gaya judul (`classic`, `script`, `framed`, `stacked`, `badge`), motif pembatas (daun, bunga, cincin, hati, bintang, daisy, ombak, awan, parang, …), dan opsi section selang-seling gelap memakai warna utama.
- Hiasan sudut (`corner-*.svg`) kini tampil di semua paket; paket berornamen hidup menambah gerak.

Kode: `Template::sec()`, kelas `band-*`, `sx-*` di `<body>` (`invite/show.blade.php`), CSS di bagian akhir `public/css/invite.css`. Pola untuk 20 desain vektor dirender dari `tools/patterns/pat.py`.

## Bekerja bersama (Deni + Claude)

1. Sebelum mulai mengedit: `git pull`.
2. Selesai mengedit: `git add .` → `git commit -m "..."` → `git pull --no-rebase` → `git push`. Bila Vim terbuka untuk pesan merge: tekan Esc, ketik `:wq`, Enter.
3. Bila muncul `CONFLICT`: `git add .` → `git commit -m "Merge (ada conflict)"` → `git push`, lalu minta Claude merapikan.
4. Setelah ada perubahan dari Claude: `git pull` → `php artisan migrate` → `php artisan db:seed` → refresh browser (Ctrl+F5).

Catatan teknis: di dalam `<script>` pada file Blade, jangan menulis `@json(...)` atau `{{ ... }}` (editor menandainya merah). Oper nilai lewat atribut `data-*` pada elemen HTML, lalu baca dengan `element.dataset`. Untuk menyembunyikan bagian halaman, pakai komentar Blade `{{-- ... --}}`, bukan `<!-- ... -->` (isi komentar HTML tetap diproses dan ikut terkirim ke browser).

## Catatan backsong YouTube

- Lagu diputar dari YouTube tanpa diunduh. Pemutar kecil tetap terlihat di section Terima Kasih, sesuai aturan YouTube API.
- Sebagian video tidak bisa diputar di situs lain (pembatasan dari pemiliknya). Bila begitu, tombol musik otomatis disembunyikan; ganti link lagunya.
- Iklan YouTube bisa muncul sebelum lagu untuk pengunjung non-Premium.
